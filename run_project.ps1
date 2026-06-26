$root = Split-Path -Parent $MyInvocation.MyCommand.Definition
Set-Location $root

$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) {
    $python = Get-Command py -ErrorAction SilentlyContinue
}

if (-not $python) {
    Write-Host "Python not found. Install Python 3.10+ and add it to PATH."
    exit 1
}

Write-Host "Installing dependencies..."
& $python.Path -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) {
    Write-Host "Failed to install dependencies."
    exit $LASTEXITCODE
}

Write-Host "Running traffic pattern analysis..."
& $python.Path .\Source_Code\main.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "The script exited with an error."
    exit $LASTEXITCODE
}

Write-Host "Completed successfully."
