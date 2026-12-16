import time

from datetime import datetime

from monitors.cpu import get_cpu_usage
from monitors.memory import get_memory_details
from monitors.disk import get_disk_details
from monitors.network import get_network_details
from monitors.processes import get_top_processes

from utils.alerts import check_alerts


REFRESH_INTERVAL = 3


def run_live_monitor():

    # Initialize process CPU measurements
    get_top_processes()

    try:

        while True:

            start_time = time.monotonic()

            cpu = get_cpu_usage()
            memory = get_memory_details()
            disk = get_disk_details()
            network = get_network_details()

            processes = get_top_processes()

            alerts = check_alerts(
                cpu,
                memory["ram_usage"],
                disk["disk_usage"]
            )

            print("\033[2J\033[H", end="")

            print("=" * 70)
            print("             LINUX SYSTEM MONITOR")
            print("=" * 70)

            print(
                datetime.now().strftime(
                    "%d/%m/%Y %H:%M:%S"
                )
            )

            print("\n--- SYSTEM RESOURCES ---")

            print(f"CPU Usage : {cpu}%")
            print(f"RAM Usage : {memory['ram_usage']}%")
            print(f"Disk Usage: {disk['disk_usage']}%")

            print(
                f"Upload    : "
                f"{network['upload_speed']} KiB/s"
            )

            print(
                f"Download  : "
                f"{network['download_speed']} KiB/s"
            )

            print("\n--- TOP PROCESSES ---")

            print(
                f"{'PID':<8}"
                f"{'NAME':<22}"
                f"{'CPU %':>10}"
                f"{'RAM MiB':>12}"
                f"{'THREADS':>10}"
            )

            print("-" * 62)

            for process in processes:

                print(
                    f"{process['pid']:<8}"
                    f"{process['name'][:20]:<22}"
                    f"{process['cpu_percent']:>10.1f}"
                    f"{process['memory_mib']:>12.2f}"
                    f"{process['threads']:>10}"
                )

            print("\n--- SYSTEM ALERTS ---")

            if alerts:

                for alert in alerts:
                    print(alert)

            else:
                print("No threshold exceeded.")

            print("\nPress Ctrl+C to exit.")

            elapsed = time.monotonic() - start_time

            time.sleep(
                max(0, REFRESH_INTERVAL - elapsed)
            )

    except KeyboardInterrupt:
        print("\nSystem monitoring stopped.")
