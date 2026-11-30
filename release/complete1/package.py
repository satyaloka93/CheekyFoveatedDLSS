"""Repackage verified published payloads; run after building matching OpenXR/Vulkan layers and installer.
Usage: python release/complete1/package.py --inputs <directory containing the three published ZIPs>
"""
import argparse
import hashlib
import json
import re
from pathlib import Path
import zipfile

parser = argparse.ArgumentParser()
parser.add_argument("--inputs", type=Path, required=True)
a = parser.parse_args()
root = Path(__file__).resolve().parents[2]
out = root / "build/complete1"
out.mkdir(parents=True, exist_ok=True)
source = {
 "Cheeky-Cyberpunk-RC5-Test-20261105.zip": "81e6baab5dbf268b3626b259362cc0c8ff7db4da981272e2826e09cd91576674",
 "Cheeky-UEVR-Preview8-20261106.zip": "5acaadd717c59f1119678fa6bc709a42702aa85f0a4166c4a0bf2026797a819d",
 "Cheeky-Loader-Diagnostics-20261109.zip": "6408b188a20435f6e992e9d346585fffb2680f7ceb2692d2265af263a0cfed01",
}
def digest(data): return hashlib.sha256(data).hexdigest()
archives = {}
for name, expected in source.items():
    path = a.inputs / name
    assert digest(path.read_bytes()) == expected, f"Published archive hash mismatch: {name}"
    with zipfile.ZipFile(path) as z:
        archives[name] = {i.filename: z.read(i) for i in z.infolist() if not i.is_dir()}
standalone, uevr, loader = [archives[n] for n in source]
setup = (root / "bin/installer/CheekyOpenXRSetup.exe").read_bytes()
shared = {
 "INSTALLATION.md": re.sub(r"\]\((?!https?://|#)([^)]+)\)", r"](https://github.com/satyaloka93/CheekyFoveatedDLSS/blob/main/\1)", (root / "README.md").read_text()).encode(),
 "OpenXR/CheekyOpenXRSetup.exe": setup,
 "NR-VERSION-SWITCH.txt": (root / "NR-VERSION-SWITCH.txt").read_bytes(),
 "LECRAM-CONTROLS.md": (root / "LECRAM-CONTROLS.md").read_bytes(),
 "SOURCE.json": (json.dumps({"rendering_source": "f60d266896342185016e45c400f70f02abb61fae", "release_tag": "v0.5.5-complete.1", "published_inputs": source, "rebuilt_from_same_source": {n: digest((root/"bin/Release"/n).read_bytes()) for n in ["CheekyOpenXRLayer.dll", "CheekyVulkanLayer.dll"]}, "note": "Preview8 rendering payloads unchanged. No RenoDX addon or unpublished rendering work."}, indent=2)+"\n").encode(),
}
packages = {}
s = dict(shared)
s.update({"game-files/"+n: data for n,data in standalone.items() if n.startswith("CheekyFoveatedDLSS/")})
s.update({n:data for n,data in standalone.items() if n.startswith("licenses/")})
s["game-files/dxgi.dll"] = loader["dxgi/dxgi.dll"]
s["advanced/alternative-version-loader/version.dll"] = loader["version/version.dll"]
s["advanced/alternative-version-loader/READ-ME.txt"] = b"Alternative Cheeky loader only. Not ASI Loader. Do not install both Cheeky loaders or overwrite another mod's version.dll. See INSTALLATION.md.\n"
s["advanced/vulkan-game-files/CheekyVulkanLayer.dll"] = (root/"bin/Release/CheekyVulkanLayer.dll").read_bytes()
s["advanced/vulkan-game-files/CheekyFoveatedDLSS/Vulkan/Cheeky.json"] = (root/"vulkan_layer/Cheeky.json").read_bytes()
s["advanced/VULKAN.txt"] = b"For a Vulkan game, install normal game-files first, then merge contents of advanced/vulkan-game-files beside the executable, preserving folders. The loader enables this layer for the game process. This is separate from OpenXR support. No fresh Vulkan gameplay validation is claimed for this repack.\n"
s["licenses/Vulkan-Headers.txt"] = (root/"third_party/vulkan/LICENSE.txt").read_bytes()
s["game-files/Setup-CheekyMenu.ps1"] = (root/"standalone/Setup-CheekyMenu.ps1").read_bytes()
s["game-files/defaults/CheekyOverlay.ini"] = (root/"standalone/CheekyOverlay.ini").read_bytes()
s["OVERLAY-MENU.txt"] = (root/"standalone/OVERLAY-MENU.txt").read_bytes()
s["START-HERE.txt"] = b"STANDALONE COMPLETE - NO RESHADE REQUIRED\n1. Close game. Copy contents of game-files beside the actual executable (Cyberpunk: bin/x64). Identify an existing dxgi.dll before replacing it.\n2. Run Setup-CheekyMenu.ps1 there to create F11 only when missing. Preserve existing INIs and other mods.\n3. For OpenXR gaze/calibration run OpenXR/CheekyOpenXRSetup.exe once.\n4. Launch normally, enable game DLSS, press your saved key (F11 after setup).\nUEVR users: use the UEVR Complete ZIP instead. Read INSTALLATION.md for upgrades, conflicts and optional NR.\n"
packages["Standalone"] = s
u = dict(shared)
u.update({"profile-files/"+n: data for n,data in uevr.items() if n.startswith(("plugins/", "scripts/"))})
u.update({n:data for n,data in uevr.items() if n.startswith("licenses/")})
u["START-HERE.txt"] = b"UEVR COMPLETE - NO RESHADE REQUIRED\n1. Close game. Merge contents of profile-files into %APPDATA%/UnrealVRMod/<actual-executable-profile>/. Preserve plugins/scripts nesting.\n2. For OpenXR gaze/calibration run OpenXR/CheekyOpenXRSetup.exe once.\n3. Launch, inject UEVR, open LuaLoader > Script UI > Cheeky Foveated DLSS.\nDo not install a standalone root loader or a second Cheeky addon. Preserve INIs and NVIDIA libraries. Full instructions: INSTALLATION.md.\n"
packages["UEVR"] = u
hashes = []
for mode, files in packages.items():
    target = out / f"Cheeky-{mode}-Complete-20261130.zip"
    if target.exists(): raise RuntimeError(f"Refusing to overwrite {target}")
    files["SHA256SUMS.txt"] = ("".join(f"{digest(v)}  {k}\n" for k,v in sorted(files.items()))).encode()
    with zipfile.ZipFile(target,"w",zipfile.ZIP_DEFLATED) as z:
        for name,data in sorted(files.items()): z.writestr(name,data)
    with zipfile.ZipFile(target) as z:
        assert set(z.namelist()) == set(files)
        for name,data in files.items(): assert z.read(name) == data, name
        assert not any(n.endswith(".addon64") for n in z.namelist())
        assert not any(n.endswith("/CheekyOverlay.ini") and "/defaults/" not in n for n in z.namelist())
        assert not any(n.lower().endswith("nvngx_dlssnr.dll") for n in z.namelist())
        if mode == "UEVR": assert not any(n.endswith(("dxgi.dll", "version.dll")) for n in z.namelist())
    hashes.append(f"{digest(target.read_bytes())}  {target.name}\n")
    print(f"Verified {target.name}: {len(files)} files")
(out/"SHA256SUMS.txt").write_text("".join(hashes))
