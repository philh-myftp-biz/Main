
$PID_json = "$PSScriptRoot\__pycache__\PID.json"

Get-Content -Path $PID_json -Raw | ConvertFrom-Json | ForEach-Object {
    
    Stop-Process -Id $_ -Force

}

