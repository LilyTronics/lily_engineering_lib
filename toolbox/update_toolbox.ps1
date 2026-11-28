# This script can be used to update the toobox directly from github.
# It will download the given version.
# It will extract to the location of this script.

$version = (Get-Content "$PSScriptRoot/lily_toolbox_version.txt").Trim()
$releaseUrl = "https://github.com/LilyTronics/lily_toolbox/releases/download/V$version/LilyToolbox_windows_portable_$Version.zip"

$toolboxDir = $PSScriptRoot
$zipFile = "$env:TEMP\LilyToolbox.zip"

Write-Host "Update Lily Toolbox to $version . . ."

Write-Host "Download Lily Toolbox to $zipfile . . ."
curl.exe -L $releaseUrl -o $zipFile
if ($LASTEXITCODE -ne 0) {
    throw "Download failed"
}

Remove-Item "$PSScriptRoot/lib" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item "$PSScriptRoot/LilyToolbox.exe" -Force -ErrorAction SilentlyContinue

Write-Host "Extract Lily Toolbox to $toolboxDir . . ."
Expand-Archive -Path $zipFile -DestinationPath $toolboxDir -Force
Remove-Item $zipFile -Force -ErrorAction SilentlyContinue

Write-Host "Update complete."
