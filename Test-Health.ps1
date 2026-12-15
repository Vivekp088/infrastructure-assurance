$ErrorActionPreference = 'Stop'
$r = & "$PSScriptRoot/Health.ps1" -Fixture "$PSScriptRoot/drives.json" | ConvertFrom-Json
if (($r.State -join ',') -ne 'Low,OK,Unknown') { throw 'Threshold regression' }
