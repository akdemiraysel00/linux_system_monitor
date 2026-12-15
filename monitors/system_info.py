import platform
import socket
import time
import psutil

from datetime import datetime, timedelta


def get_system_info():

    boot_time = datetime.fromtimestamp(psutil.boot_time())

    uptime_seconds = time.time() - psutil.boot_time()

    uptime = timedelta(seconds=int(uptime_seconds))

    system_info = {
        "operating_system": platform.system(),
        "hostname": socket.gethostname(),
        "kernel_version": platform.release(),
        "architecture": platform.machine(),
        "processor": platform.processor() or "Unknown",
        "physical_cores": psutil.cpu_count(logical=False),
        "logical_cores": psutil.cpu_count(logical=True),
        "boot_time": boot_time.strftime("%d/%m/%Y %H:%M:%S"),
        "uptime": str(uptime),
        "python_version": platform.python_version()
    }

    return system_info
