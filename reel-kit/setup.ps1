$ErrorActionPreference = 'Stop'
$kit = $PSScriptRoot
py -3.12 -m venv "$kit/.venv"
if ($LASTEXITCODE) { throw 'Install Python 3.12 first.' }
& "$kit/.venv/Scripts/python.exe" -m pip install -r "$kit/requirements.txt"
if ($LASTEXITCODE) { throw 'Dependency installation failed.' }
New-Item -ItemType Directory -Force "$kit/models" | Out-Null
$base = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0'
foreach ($file in 'voices-v1.0.bin','kokoro-v1.0.int8.onnx') {
 if (!(Test-Path "$kit/models/$file")) { Invoke-WebRequest "$base/$file" -OutFile "$kit/models/$file" }
}
Write-Host 'Setup complete. Install Blender 5.3 and configure ASCEL_BLENDER if needed.'
