param([string]$TaskName = "EmployeeAgent")
Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false
