# Complete installation refresh validation

Rendering source baseline: f60d266896342185016e45c400f70f02abb61fae, already published as loader-diagnostics1. No changes to renderer, gaze, NR or host source in this refresh. Preview8 Host/Runtime/UEVR payloads and diagnostic loader extracted from published ZIPs after matching GitHub SHA256 digests. See package.py and per-archive SOURCE.json for provenance.

Rebuilt matching OpenXR DLL and optional Vulkan layer with MSVC Release x64/v143. Rebuilt OpenXR installer with Inno Setup6.5.4, changing only UI wording from ReShade to Standalone/UEVR. Did not run the installer or change local OpenXR registration.

Passed OpenXR binding/input/startup/menu-policy executable. Packaged menu setup creates F11 if missing, preserves a modified existing INI byte-for-byte, and rejects a missing Host. Python packaging checks every archived file's bytes, complete required layouts, manifest hashes, absence of active settings/NVIDIA DLLs/.addon64 and absence of root loaders in UEVR. Both complete packages include OpenXR setup. Alternative VERSION loader and optional Vulkan extras are separated from default game-files.

No new game/headset run or performance/quality improvement is claimed. Reuses prior preview8/diagnostic-loader validation for unchanged published binaries. No private November16 RenoDX integration or uncommitted fork experiments are included. Runtime settings, game installs and global registry were not modified by this publication task.

Reproduction: download the three archives named/hash-checked by package.py, build OpenXR/Vulkan and installer from this tag with the existing scripts/projects, then run `python release/complete1/package.py --inputs <archive-directory>`. Outputs appear under build/complete1. Build artifacts and input archives are not committed.
