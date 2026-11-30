// big_analog.h - shared BIG1990 analogue-behaviour building blocks (Sprocket, Overtime, Druid).
//
// SPDX-License-Identifier: MIT
//
// Original code written for these plugins (not derived from any other synth's source).
//   big::Ladder      4-pole low-pass: zero-delay-feedback loop with a saturating stage in front of EVERY pole,
//                    as in the real transistor/OTA ladders (the old model saturated only the loop input).
//   big::VoiceAnalog  per-voice component "tolerances" (static) plus slow random drift (moving), so eight voices
//                    never tune, open or decay identically. Everything scales with one amount (0..1).
//   big::DcBlock     12 Hz one-pole high-pass for the oscillator bus.
//   big::PinkNoise   cheap pink-noise filter for a white source.
#ifndef BIG1990_ANALOG_H
#define BIG1990_ANALOG_H

#include <cmath>
#include <cstdint>
#include "dsp/math.h"

namespace big {

struct Rng
{
    uint32_t s = 0x9E3779B9u;
    void seed(uint32_t v) { s = v * 2654435761u + 0x85EBCA6Bu; if (!s) s = 1; }
    uint32_t u32() { s ^= s << 13; s ^= s >> 17; s ^= s << 5; return s; }
    float bipolar() { return (float)(u32() >> 8) * (2.0f / 16777216.0f) - 1.0f; }   // -1..1
    float unit() { return (float)(u32() >> 8) * (1.0f / 16777216.0f); }              // 0..1
};

// 4-pole ladder low-pass. set(): control rate; process(): per sample. res01 0..1 (self-oscillation near 1).
class Ladder
{
public:
    void setSampleRate(double sr) { sr_ = (float)sr; }
    void reset() { s_[0] = s_[1] = s_[2] = s_[3] = 0.0f; y2_ = y4_ = 0.0f; }
    void set(float hz, float res01)
    {
        using namespace mpc::dsp;
        hz = clamp(hz, 20.0f, sr_ * 0.45f);
        const float g = std::tan(kPi * hz / sr_);
        G_ = g / (1.0f + g); b_ = 1.0f - G_;
        G2_ = G_ * G_; G3_ = G2_ * G_; G4_ = G2_ * G2_;
        k_ = clamp(res01, 0.0f, 1.0f) * 4.1f;
        invDen_ = 1.0f / (1.0f + k_ * G4_);
        comp_ = 1.0f + 0.25f * k_;
    }
    float process(float x)
    {
        using namespace mpc::dsp;
        const float S = b_ * (G3_ * s_[0] + G2_ * s_[1] + G_ * s_[2] + s_[3]);
        const float y4lin = (G4_ * x + S) * invDen_;                 // linear estimate of the loop output
        const float u = fastTanh(x - k_ * y4lin);
        const float v1 = fastTanh(u - s_[0]) * G_;  const float y1 = v1 + s_[0]; s_[0] = flushDenormal(y1 + v1);
        const float v2 = fastTanh(y1 - s_[1]) * G_; const float y2 = v2 + s_[1]; s_[1] = flushDenormal(y2 + v2);
        const float v3 = fastTanh(y2 - s_[2]) * G_; const float y3 = v3 + s_[2]; s_[2] = flushDenormal(y3 + v3);
        const float v4 = fastTanh(y3 - s_[3]) * G_; const float y4 = v4 + s_[3]; s_[3] = flushDenormal(y4 + v4);
        y2_ = y2; y4_ = y4;
        return y4 * comp_;
    }
    float tap2() const { return y2_ * comp_; }       // 12 dB tap of the last sample (for band-pass use)
    float tap4() const { return y4_ * comp_; }
private:
    float sr_ = 44100.0f, s_[4] = {0, 0, 0, 0}, y2_ = 0.0f, y4_ = 0.0f;
    float G_ = 0.1f, b_ = 0.9f, G2_ = 0.01f, G3_ = 0.001f, G4_ = 0.0001f, k_ = 0.0f, invDen_ = 1.0f, comp_ = 1.0f;
};

// Static tolerances + slow drift for one voice. Each of the voice's (up to 3) oscillators drifts independently,
// so two oscillators on the same note slowly beat instead of staying phase-locked. amount 0..1 scales everything.
struct VoiceAnalog
{
    Rng rng;
    float tune[3] = {0, 0, 0};                                 // static oscillator tuning tolerance, -1..1
    float cutOct = 0, envScale = 0, level = 0;                 // static filter / envelope / level tolerance, -1..1
    float wP[3] = {0, 0, 0}, tP[3] = {0, 0, 0}, wC = 0, tC = 0;  // drift state and targets, -1..1
    int hold = 0;
    void seed(int voiceIndex)
    {
        rng.seed((uint32_t)(voiceIndex + 1) * 7919u);
        for (int i = 0; i < 3; ++i) { tune[i] = rng.bipolar(); wP[i] = tP[i] = rng.bipolar() * 0.5f; }
        cutOct = rng.bipolar(); envScale = rng.bipolar(); level = rng.bipolar();
        wC = tC = rng.bipolar() * 0.5f; hold = 0;
    }
    // call once per control tick; dtSec = seconds between ticks.
    void tick(float dtSec)
    {
        if (--hold <= 0) { for (int i = 0; i < 3; ++i) tP[i] = rng.bipolar(); tC = rng.bipolar(); hold = (int)((3.0f + 6.0f * rng.unit()) / dtSec); }
        const float a = dtSec / 2.5f;
        for (int i = 0; i < 3; ++i) wP[i] += (tP[i] - wP[i]) * a;
        wC += (tC - wC) * a;
    }
    // Pitch offset in cents for oscillator i, cutoff offset in octaves, envelope time multiplier, level multiplier.
    float cents(int i, float amt) const { return (tune[i] * 6.0f + wP[i] * 3.0f) * amt; }
    float cutoffOct(float amt) const { return (cutOct * 0.08f + wC * 0.04f) * amt; }
    float envMul(float amt) const { return 1.0f + envScale * 0.10f * amt; }
    float gainMul(float amt) const { return 1.0f + level * 0.03f * amt; }
    // Random start phase for oscillator i relative to oscillator 0's: never opposed, so notes never start cancelled.
    float startPhase(float first) { float p = first + rng.bipolar() * 0.2f; return p - std::floor(p); }
};

struct DcBlock
{
    float a = 0.0017f, z = 0.0f;
    void setSampleRate(float sr) { a = 1.0f - std::exp(-2.0f * 3.14159265f * 12.0f / sr); }
    void reset() { z = 0.0f; }
    float process(float x) { z += a * (x - z); return x - z; }
};

struct PinkNoise
{
    float b0 = 0, b1 = 0, b2 = 0, b3 = 0, b4 = 0, b5 = 0, b6 = 0;
    float process(float white)     // white in -1..1, returns roughly -1..1
    {
        b0 = 0.99886f * b0 + white * 0.0555179f; b1 = 0.99332f * b1 + white * 0.0750759f;
        b2 = 0.96900f * b2 + white * 0.1538520f; b3 = 0.86650f * b3 + white * 0.3104856f;
        b4 = 0.55000f * b4 + white * 0.5329522f; b5 = -0.7616f * b5 - white * 0.0168980f;
        const float p = b0 + b1 + b2 + b3 + b4 + b5 + b6 + white * 0.5362f; b6 = white * 0.115926f;
        return p * 0.11f;
    }
};

} // namespace big
#endif
