<p align="center"><img src="branding/big1990-logo.png" alt="BIG1990" width="220"></p>

# Overtime

## Screens (approximate previews)
Mock-ups rendered from the real skin graphics with sample values; the plugin runs on the MPC touchscreen (1280x628).

**OSC**

![Overtime OSC](docs/previews/overtime-osc.jpg)

**FILTER ENV**

![Overtime FILTER ENV](docs/previews/overtime-filter-env.jpg)

**LFO MOD**

![Overtime LFO MOD](docs/previews/overtime-lfo-mod.jpg)

**MOD FX**

![Overtime MOD FX](docs/previews/overtime-mod-fx.jpg)


An 8-voice analog-style polysynth for the Akai MPC in the tradition of the Oberheim OB-Xa. Original design: it is not an emulation or sample copy of any hardware. Black panel, blue pinstripes and walnut cheeks echo the original's look.

## Sound engine
- **Analog behaviour:** free-running oscillators; each voice and oscillator has slowly drifting tuning, cutoff, envelope-time and level tolerances (the **Drift** knob scales them); a 12 Hz high-pass on the oscillator bus.
- **Voices:** 16 in Poly. Modes: **Poly**, **Unison** (8 voices on one note, detuned and spread) and **Mono** (last-note priority, glide).
- **Two oscillators per voice:** each with a range (16' 8' 4' 2'), a **Saw** switch and a **Pulse** switch (both can be on). Shared **Pulse Width**, Osc 2 semitone and detune, **Osc 2 Sync**, and **Env > Osc2** (filter envelope sweeps Osc 2 pitch). No mixer, as on the original: the two oscillators are summed.
- **Filter:** resonant **2-Pole** (with a **Multimode** control that blends low-pass, notch and high-pass) or **4-Pole** low-pass ladder that saturates at every pole, with cutoff, resonance, envelope amount, key follow, velocity (amp) and **Vel > Filter**. Separate filter and amp ADSR.
- **LFO:** Triangle, Square or Sample & Hold, with rate, delay, and depths to pitch, filter and pulse width; Osc 1 / Osc 2 switches for the pitch depth. The mod wheel adds vibrato and filter sweep.
- Glide stays at 4 or below on every factory program. Program Change (or CC 3) selects programs.

## Programs (64, 8 banks of 8)
The original's factory memory lists were not available to me, so these programs are my own recreations of the sounds the instrument was known for (brass, strings, pads, sync leads, funk bass, clav and pluck sounds), arranged in banks A to H. Program A1 is a brass patch in the style of the famous 1980s OB-Xa brass.
- **A** (1-8): A1 Brass, A2 Brass Swell, A3 Trumpet, A4 Soft Horn, A5 Fanfare, A6 Bright Stab, A7 Octave Brass, A8 Section Brass
- **B** (9-16): B1 Poly Strings, B2 Slow Strings, B3 Warm Pad, B4 PWM Pad, B5 Choir Pad, B6 Glass Pad, B7 Soft Sweep Pad, B8 Dark Pad
- **C** (17-24): C1 Sync Lead, C2 Mono Lead, C3 Pulse Lead, C4 Square Solo, C5 Fat Unison Lead, C6 Glide Lead, C7 Whistle Lead, C8 Bright Lead
- **D** (25-32): D1 Funk Bass, D2 Sub Bass, D3 Pulse Bass, D4 Pluck Bass, D5 Sync Bass, D6 Octave Bass, D7 Rubber Bass, D8 Fretless
- **E** (33-40): E1 Clavinet, E2 Harpsichord, E3 Pizzicato, E4 Electric Piano, E5 Organ, E6 Marimba, E7 Bell Pluck, E8 Mallet
- **F** (41-48): F1 Resonance Sweep, F2 Filter Rise, F3 S&H Computer, F4 Wind, F5 Laser, F6 Siren, F7 Sci-Fi Drop, F8 Alarm
- **G** (49-56): G1 Unison Brass, G2 Super Saw, G3 Unison Bass, G4 Unison Sync, G5 Unison Pad, G6 Octave Stack, G7 Funk Unison, G8 Unison PWM
- **H** (57-64): H1 Shimmer Pad, H2 Shimmer Keys, H3 Hall Strings, H4 Angel Choir, H5 Space Pluck, H6 Plate Brass, H7 Cathedral Pad, H8 Shimmer Lead

## 2.1.1 - cleaner full chords

- Lookahead bus limiter (smooth, no audio-rate gain ripple) and a gentle chord level compensation: full chords no longer get hot or crispy. Single notes are unchanged.

## 2.1.0 - Chorus and Phaser back, 16 voices

- New **MOD FX** page: Chorus (speed, depth, spread, intensity, mix) and Phaser (rate, depth, center, feedback, 2-12 stages, mix). Both default to off, and the programs that used a chorus have it switched on again. Delay and Reverb stay removed for the future multi-effects plugin. The new controls are added at the end of the parameter list, so 2.0.0 automation keeps working.
- Poly mode is now **16 voices** (was 8). Unison still stacks 8 voices on one note.
- All 64 programs re-levelled against a perceptual (K-weighted) loudness measure, played as triads and six-note chords, so patches sit within about 1 dB of each other.
- A smooth bus limiter ahead of the output soft clipper keeps big chords from clipping. Volume now goes up to +24 dB (was +6 dB).

## 2.0.0 - engine update, effects removed

- Effects (Chorus, Delay, Reverb with Shimmer) removed; they will return as a separate multi-effects plugin. Parameter numbering changed, so projects saved with 1.x need their automation re-assigned.
- Per-voice analog behaviour: each voice and each oscillator has its own small, slowly drifting tuning, cutoff, envelope-time and level tolerance (the Drift knob scales it), and oscillators free-run instead of restarting at zero.
- The 4-pole ladder now saturates at every pole. The 2-pole filter has a new Multimode control that blends low-pass, notch and high-pass.
- A 12 Hz high-pass on the oscillator bus. New Vel > Filter control (default 25%).
- All 64 programs re-levelled for the new engine.

## 1.1.0 - new front panel

Redesigned screens: black panel with cream lettering, blue pinstripes, numbered knobs and wood cheeks. Same sound and parameters as the previous version.

## Install
Copy the "BIG1990 - VST - Overtime" folder into a "VST2 Plugins" folder on your MPC drive. MPC OS 3.10.1 or later with External plugins enabled (Preferences > Enhancements (Beta) > Enable Enhancements and External Plugin Support). Instrument: does not run on the MPC Sample.

## Not implemented
Split and layer (bi-timbral) modes, the original's programmer pages, and noise. CPU on the 32-bit MPC models is untested.

## Repository layout
- `src/`, `plugin.json`, `ui.json`, `assets/`, `skins/`: the plugin project (build with the MPC Plugin SDK `tools/build.py`).
- `presets/presets_over/`: preset spec and generator (`python3 gen_presets.py spec` writes `src/presets.inc`); `presets/tests/`: loudness and sweep tests.
- `tools/`: skin generators and fonts. `releases/`: packaged zip.
