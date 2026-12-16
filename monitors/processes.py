import psutil

from utils.converter import bytes_to_mib


def get_top_processes(limit=10):

    processes = []

    for process in psutil.process_iter():

        try:
            if not process.is_running():
                continue

            process_info = {
                "pid": process.pid,
                "name": process.name(),
                "status": process.status(),
                "cpu_percent": process.cpu_percent(interval=None),
                "memory_mib": bytes_to_mib(
                    process.memory_info().rss
                ),
                "threads": process.num_threads()
            }

            processes.append(process_info)

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            continue

    processes.sort(
        key=lambda process: process["cpu_percent"],
        reverse=True
    )

    return processes[:limit]
