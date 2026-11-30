# Start here: complete Standalone and UEVR packages

**ReShade is not required. These downloads work for first-time installs as well as updates.**

| Download | Use it for |
|---|---|
| **Cheeky-Standalone-Complete-20261130.zip** | Cyberpunk VR Port / games without UEVR |
| **Cheeky-UEVR-Complete-20261130.zip** | Games injected with UEVR |
| SHA256SUMS.txt | Verify downloaded archives |

**[Installation guide](https://github.com/satyaloka93/CheekyFoveatedDLSS#installation)**

### Standalone / Cyberpunk

Close the game. Copy the contents of `game-files/` beside the actual executable (Cyberpunk: `bin/x64`). Identify any existing `dxgi.dll` before replacing it. Keep RED4ext `winmm.dll`, ASI Loader `version.dll`, settings and NVIDIA DLLs. Run the included `Setup-CheekyMenu.ps1` there to create an F11 binding only if missing. F10 belongs to the VR port. Alternate loaders stay under `advanced/`; do not install both.

### UEVR

Close the game. Merge contents of `profile-files/` into `%APPDATA%/UnrealVRMod/<actual-game-executable-name>/`. Keep nested `plugins/` and `scripts/` intact. Open UEVR → LuaLoader → Script UI → Cheeky Foveated DLSS. No root dxgi/version loader required.

### OpenXR and optional NR

Both ZIPs include `OpenXR/CheekyOpenXRSetup.exe` for shared OpenXR gaze/calibration. Close VR games before installing; existing compatible setups do not need re-registration every launch. Native OpenVR, LibOVR and flat play do not need this layer. NVIDIA NR DLLs, UEVR and the Cyberpunk VR Port are not included. NR requires your compatible `nvngx_dlssnr.dll`; SR does not.

### What this release changes

Packaging and documentation refresh of **preview8**, using the already-published loader diagnostics1. Host/Runtime/UEVR binaries are copied byte-for-byte from the hash-verified published archives; no new rendering algorithm or quality/performance fix. Matching OpenXR and optional Vulkan layers rebuilt from the same published source; OpenXR installer wording corrected. Full file provenance and checksums are inside each ZIP.

Still experimental. Known NR scale, F5 reuse and temporal-stability limits remain. This is our maintained fork, **not upstream0.6.3**. It does not include the separate RenoDX LUT addon or unpublished November16 rendering/integration experiments.

### Update / rollback

Back up first. Replace matching Cheeky files together, preserve all active INIs/NVIDIA libraries and other mods, and fully restart. Restore the backup to roll back. No personal tuning INI is shipped in an active location.

The November9 loader-only diagnostic and older upgrade-only releases are historical troubleshooting/rollback downloads. New users should start here.

### Validation

Published payload digests verified against GitHub; archive manifests/layouts and preservation of an existing menu INI checked. Matching OpenXR binding tests passed. No new end-to-end headset/gameplay validation is claimed for this repack.
