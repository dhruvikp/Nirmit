param(
  [string]$ExePath = "C:\Program Files\run_agent.exe",
  [string]$TaskName = "EmployeeAgent"
)

$action = New-ScheduledTaskAction -Execute $ExePath
$trigger = New-ScheduledTaskTrigger -AtLogOn
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
Register-ScheduledTask -TaskName $TaskName -Action $action -Trigger $trigger -Settings $settings -Description "Employee monitoring agent" -Force
Write-Host "Task '$TaskName' installed for current user."