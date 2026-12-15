[CmdletBinding()]
param([string]$Fixture,[ValidateRange(1,99)][int]$MinimumFree = 15)
$ErrorActionPreference = 'Stop'
if ($Fixture) {
    $drives = Get-Content -LiteralPath $Fixture -Raw | ConvertFrom-Json
} else {
    $drives = Get-PSDrive -PSProvider FileSystem
}
$results = foreach ($disk in $drives) {
    $free = [double]$disk.Free
    $used = [double]$disk.Used
    $total = $free + $used
    $valid = $null -ne $disk.Free -and $null -ne $disk.Used -and $free -ge 0 -and $used -ge 0 -and $total -gt 0
    $state = 'Unknown'
    $percent = $null
    if ($valid) {
        $percent = 100 * $free / $total
        $state = if ($percent -lt $MinimumFree) { 'Low' } else { 'OK' }
    }
    [pscustomobject]@{Drive=$disk.Name; FreePercent=$percent; State=$state; Threshold=$MinimumFree}
}
ConvertTo-Json -InputObject @($results)
