# Overtime (BIG1990)

An 8-voice analog-style polysynth for the Akai MPC in the tradition of the Oberheim OB-Xa. Original design: it is not an emulation or sample copy of any hardware. Black faceplate, orange section tabs, white legends, numbered black knobs and walnut cheeks echo the OB-series look.

## Sound engine
- **Voices:** 8. Modes: **Poly**, **Unison** (all 8 voices on one note, detuned and spread) and **Mono** (glide). **Note Priority** (Low / High / Last, default Last) picks which held note sounds in Unison and Mono; Poly plays every note.
- **Two oscillators per voice:** each with a range (16' 8' 4' 2'), and **Saw**, **Pulse** and **Triangle** switches (any combination can be on). A **Noise** level is mixed in ahead of the filter. Shared **Pulse Width**, Osc 2 semitone and detune, **Osc 2 Sync**, and **Env > Osc2** (filter envelope sweeps Osc 2 pitch). No mixer, as on the original: the two oscillators are summed.
- **Filter:** resonant low-pass, **2-Pole** or **4-Pole**, with cutoff, resonance, envelope amount, key follow and velocity. Separate filter and amp ADSR.
- **LFO:** Triangle, Square or Sample & Hold, with rate, delay, and depths to pitch, filter and pulse width; Osc 1 / Osc 2 switches for the pitch depth. The mod wheel adds vibrato and filter sweep.
- **Effects:** **Chorus** and **Phaser**.
- Glide stays at 4 or below on every factory program. 

## Programs (272, 3 banks)
Select with MIDI: CC 0 picks the bank (0 = OBXa, 1 = OB8, 2 = Original), then Program Change (or CC 3) picks the program inside it. On the MPC, use the plugin's program list.

- **OBXa** (bank 0, 104 programs): my own programs, one for each OB-Xa/120 factory title (A1 Brass Ensemble to ACD8 Pong), designed for how each would be built on this engine.
- **OB8** (bank 1, 104 programs): the same for the OB-8 factory titles.
- **Original** (bank 2, 64 programs): the earlier Overtime programs, in groups A to H.

Order follows the instruments' factory lists. Overtime's engine is not identical to the originals (one LFO, 2-/4-pole filter only, no split or double programs), so these are close in spirit, not exact copies.

## Install
Copy the "BIG1990 - VST - Overtime" folder into a "VST2 Plugins" folder on your MPC drive. MPC OS 3.10.1 or later with External plugins enabled (Preferences > Enhancements (Beta) > Enable Enhancements and External Plugin Support). Instrument: does not run on the MPC Sample.

## Not implemented
Split and layer (bi-timbral) modes and the original's programmer pages. CPU on the 32-bit MPC models is untested.

## 2.2.0

- New **Note Priority** switch (Low / High / Last) on the LFO MOD page.
- Factory programs are now the OB-X (32) and OB-8 (104) program lists in their own banks, plus the earlier set as **Original**. Bank select by CC 0.

## 2.3.0

- New **Osc1 / Osc2 Triangle** switches and a **Noise** level (LFO MOD page). The OB-8 bank uses them where the original does.
- New OB-style panel: black faceplate, orange section tabs, numbered knobs, amber-lit buttons.

## 2.4.0

- Bank 0 is now **OBXa** (104 programs) decoded from the OB-Xa patch book, replacing my earlier OB-X recreations.

## 2.4.1

- Patch leveling: all three banks measured and trimmed to a common loudness; a few too-dark OBXa programs opened up.

## 2.5.0

- New OB-Xa look: ruled section titles, red-LED rectangular keys, all envelope controls are knobs like the original panel, no colour arcs on the knobs.

## 2.6.0

- Two new banks of my own programs, **XaAlt** and **OB8Alt**, one per factory list. The decoded OBXa and OB8 banks are unchanged.

## 2.7.0

- Removed the banks decoded from the OB-Xa book and OB-8 dump. Banks 0 and 1 are now my own programs by factory title.
