# Cheeky Foveated DLSS — this fork

**ReShade is NOT required for the Standalone or UEVR downloads.**

Cheeky applies DLSS-SR to a smaller central region and supports optional experimental DLSS-NR. This fork includes Cyberpunk VR compatibility, shared gaze and NR controls. Performance and image quality depend on the game and settings.

## Download — start here

**[Download the complete packages](https://github.com/satyaloka93/CheekyFoveatedDLSS/releases/tag/v0.5.5-complete.1)** — no older Cheeky installation required.

| Your game | Choose this download | Menu |
|---|---|---|
| Cyberpunk VR Port, or another game without UEVR | **Cheeky-Standalone-Complete-20261130.zip** | **F11** after menu setup; an existing binding is preserved |
| A game you inject with UEVR | **Cheeky-UEVR-Complete-20261130.zip** | UEVR → LuaLoader → Script UI → Cheeky Foveated DLSS |

Choose **one Cheeky integration per game**. The OpenXR installer is included in both ZIPs. NVIDIA DLLs, UEVR itself and the Cyberpunk VR Port are separate dependencies.

These are the published **preview 8** rendering binaries, repackaged with the published diagnostic loader and a matching OpenXR installer. This remains experimental software, not a new rendering fix or upstream 0.6.3. The November 9 loader-only diagnostic release and older upgrade-only ZIPs are **not** the starting point for a new installation.

## Installation

### Standalone / Cyberpunk VR

1. Close the game. Extract the **Standalone Complete** ZIP somewhere temporary.
2. Find the folder containing the actual game executable. For Cyberpunk: `Cyberpunk 2077/bin/x64/`, beside `Cyberpunk2077.exe`.
3. Copy the **contents of `game-files/`** there. The included `dxgi.dll` belongs to **Cheeky**, not ReShade. If a `dxgi.dll` already exists, follow [existing loaders and upgrades](#existing-loaders-and-upgrades) first; do not blindly overwrite another mod.
4. Run `Setup-CheekyMenu.ps1` from that game executable folder:
   ```powershell
   powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Setup-CheekyMenu.ps1
   ```
   It creates an **F11** binding only if the overlay INI is missing. Alternatively copy `defaults/CheekyOverlay.ini` into `CheekyFoveatedDLSS/` only if no file exists there. Without either step or an existing INI, the runtime falls back to F8.
5. For OpenXR VR, run the included `OpenXR/CheekyOpenXRSetup.exe` once; see [OpenXR setup](#openxr-setup).
6. Launch normally, enable DLSS in the game, focus the game window and press your Cheeky menu key. In Cyberpunk, **F10 is the VR port menu; F11 is Cheeky** after the setup above.

Expected layout:

```text
Cyberpunk2077.exe             (or your game executable)
dxgi.dll                     (Cheeky loader)
Setup-CheekyMenu.ps1
defaults/CheekyOverlay.ini    (template only)
CheekyFoveatedDLSS/
  CheekyFoveatedDLSSHost.dll
  CheekyFoveatedDLSSRuntime.dll
  CheekyOverlay.ini          (created by menu setup, or your existing file)
```

Mouse navigation works in the desktop overlay. Headset display/input depends on the VR integration. See [menu keys and logs](standalone/OVERLAY-MENU.txt). For Vulkan, see `advanced/VULKAN.txt` in the Standalone ZIP before copying its extra layer files.

### UEVR

1. Close the game. Extract the **UEVR Complete** ZIP somewhere temporary.
2. Open the game's profile folder through UEVR, normally `%APPDATA%/UnrealVRMod/<actual-game-executable-name>/`.
3. Merge the **contents of `profile-files/`** into that profile. Keep both nested folders intact:
   ```text
   <game profile>/
     plugins/CheekyFoveatedDLSS.dll
     plugins/CheekyFoveatedDLSS/CheekyFoveatedDLSSRuntime.dll
     scripts/cheeky_foveated_dlss.lua
   ```
4. For OpenXR gaze/automatic calibration, install the included OpenXR support below. Fixed AFW coverage can use UEVR projections without the layer; OpenXR eye tracking still needs it.
5. Launch the game, inject UEVR, and open **LuaLoader → Script UI → Cheeky Foveated DLSS**. Enable UEVR's Show Advanced Options if needed.

Do **not** put UEVR files beside the game executable. Do not add the Standalone loader or a second Cheeky `.addon64`. ReShade is not a prerequisite. [UEVR details](uevr/README.md)

## OpenXR setup

For OpenXR eye tracking and automatic stereo calibration, run **`OpenXR/CheekyOpenXRSetup.exe`** from your chosen ZIP. Close OpenXR games first. It installs shared Cheeky OpenXR support; it does not install ReShade or the per-game plugin.

- Shared across OpenXR games: install once, update with the matching package.
- SteamVR can be the OpenXR runtime; using SteamVR does not by itself remove this requirement.
- Native OpenVR, LibOVR and flat play do not use this OpenXR installer.
- An existing working layer does not need re-registration on every game launch. Preserve custom arrangements unless intentionally updating them.
- Gaze also requires working headset/runtime eye-tracking support. The installer cannot supply missing headset drivers.

## Existing loaders and upgrades

**Already working? Back up first, then replace only matching Cheeky files. Preserve your INIs, NVIDIA libraries and other mods.**

- Standalone: replace Host and Runtime together. Replace the root loader only after confirming it is Cheeky's loader. Run menu setup to create a missing INI; it never replaces an existing one.
- UEVR: replace the plugin, Runtime and Lua script together in the existing profile. Avoid a second copy in UEVR's global profile.
- Cyberpunk: preserve RED4ext's `winmm.dll` and any ASI Loader `version.dll`. These filenames are not interchangeable. The inspected RC5 arrangement is an example, not a requirement to install ASI Loader solely for Cheeky.
- An existing `dxgi.dll` may belong to Cheeky, ReShade, another VR mod or another injector. Identify its owner first.
- `advanced/alternative-version-loader/version.dll` is an **alternative Cheeky loader**, not ASI Loader. Do not install both Cheeky loaders. It works only when the game's load path loads that DLL, and must not overwrite an existing `version.dll`.
- Chaining another DXGI mod as `dxgi2.dll` is an advanced compatibility path, not required setup and not guaranteed to work. See [loader details](standalone/README.md#optional-second-dxgi-mod).

## Optional DLSS-NR

DLSS-SR does not require the NR library. For NR, supply a compatible `nvngx_dlssnr.dll` beside `CheekyFoveatedDLSSRuntime.dll` (or the game executable), then fully restart and enable NR. NVIDIA libraries are not included. Check the menu's loaded DLL path/version and successful evaluations.

[Current/previous NR DLL switching](NR-VERSION-SWITCH.txt) · [Lecram controls](LECRAM-CONTROLS.md) · [Settings reference](USAGE.md)

The published build targets NR 310.9.16.0 in the Current slot and 310.8.0.0 in the Previous slot; it does not promise compatibility with arbitrary newer DLLs. Extremely low working scales caused GPU hangs in testing. F5 reuse and temporal stability are experimental; keep them off when establishing a baseline.

## Where ReShade fits

**Only the historical Cheeky `.addon64` integration requires ReShade.** It is not in these recommended packages.

Our separate experimental **RenoDX image/LUT addon** also uses ReShade. That integration is optional, not required for Cheeky SR or NR, and is **not included in this release**. Its unresolved blur/performance investigation is not part of these packages.

## Troubleshooting and removal

- No standalone menu: verify the folder layout and configured key. Inspect `CheekyFoveatedDLSS-Loader.log` beside the executable, plus `CheekyFoveatedDLSS/CheekyFoveatedDLSS-Host.log` and `CheekyFoveatedDLSS-Standalone.log`. A failure before loader entry can produce no loader log.
- Menu present but no effect: enable game DLSS, then check successful DLSS evaluations. NR additionally needs its compatible library and NR enabled.
- No UEVR menu: check the actual executable profile, the plugin/Runtime/Lua trio and UEVR's log. Fully restart after changing DLLs.
- No gaze: check OpenXR support, runtime/headset gaze availability, and existing disable flags such as `CHEEKY_OPENXR_LAYER_DISABLE=1`.
- Remove only files owned by this Cheeky installation, or restore your backup. Uninstall **Cheeky OpenXR Support** through Windows Apps only if you want to remove the shared layer from all games.

Historical releases remain available for rollback. Use the complete-package link above for current installation instructions.
