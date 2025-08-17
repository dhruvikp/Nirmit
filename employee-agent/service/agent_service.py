import win32serviceutil, win32service, win32event, servicemanager, sys, threading, time
from run_agent import main as agent_main

class AgentService(win32serviceutil.ServiceFramework):
    _svc_name_ = "EmployeeAgentSvc"
    _svc_display_name_ = "Employee Agent Service"
    _svc_description_ = "Background service for employee agent (no desktop capture)."

    def __init__(self, args):
        super().__init__(args)
        self.hWaitStop = win32event.CreateEvent(None, 0, 0, None)
        self.thread = None

    def SvcDoRun(self):
        servicemanager.LogMsg(servicemanager.EVENTLOG_INFORMATION_TYPE,
                              servicemanager.PYS_SERVICE_STARTED,
                              (self._svc_name_, ""))
        self.thread = threading.Thread(target=agent_main, daemon=True)
        self.thread.start()

        # Wait for stop
        win32event.WaitForSingleObject(self.hWaitStop, win32event.INFINITE)

    def SvcStop(self):
        self.ReportServiceStatus(win32service.SERVICE_STOP_PENDING)
        win32event.SetEvent(self.hWaitStop)
        time.sleep(1)
        self.ReportServiceStatus(win32service.SERVICE_STOPPED)

if __name__ == '__main__':
    win32serviceutil.HandleCommandLine(AgentService)
