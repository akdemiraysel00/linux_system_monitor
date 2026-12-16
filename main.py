import sys
from live import run_live_monitor
from monitors.system_info import get_system_info
from monitors.cpu import get_cpu_details
from monitors.memory import get_memory_details
from monitors.disk import get_disk_details
from monitors.network import get_network_details

def main():

    print("=" * 50)
    print("          LINUX SYSTEM MONITOR")
    print("=" * 50)

    system_info = get_system_info()

    print("\n--- SYSTEM INFORMATION ---")

    for key, value in system_info.items():
        label = key.replace("_", " ").title()
        print(f"{label:<25}: {value}")

    cpu = get_cpu_details()

    print("\n--- CPU INFORMATION ---")

    print(f"CPU Usage: {cpu['usage_percent']}%")
    print(f"Physical Cores: {cpu['physical_cores']}")
    print(f"Logical Cores: {cpu['logical_cores']}")

    print("\n--- PER-CPU USAGE ---")

    for index, usage in enumerate(cpu["per_cpu_usage"]):
        print(f"CPU {index}: {usage}%")

    print("\n--- CPU FREQUENCY ---")

    for key in (
        "current_frequency",
        "min_frequency",
        "max_frequency"
    ):
        value = cpu[key]
        label = key.replace("_", " ").title()

        if value is not None and value > 0:
            print(f"{label}: {value:.2f} MHz")
        else:
            print(f"{label}: N/A")

    print("\n--- CPU TIMES ---")

    print(f"User Time: {cpu['user_time']}%")
    print(f"System Time: {cpu['system_time']}%")
    print(f"Idle Time: {cpu['idle_time']}%")

    if cpu["iowait"] is not None:
        print(f"I/O Wait: {cpu['iowait']}%")
    else:
        print("I/O Wait: N/A")

    print("\n--- LOAD AVERAGE ---")

    print(f"1 Minute : {cpu['load_1min']}")
    print(f"5 Minutes: {cpu['load_5min']}")
    print(f"15 Minutes: {cpu['load_15min']}")

    print("\n--- CPU STATISTICS ---")

    print(f"Context Switches: {cpu['context_switches']:,}")
    print(f"Interrupts: {cpu['interrupts']:,}")
    print(f"Soft Interrupts: {cpu['soft_interrupts']:,}")

    memory = get_memory_details()

    print("\n--- MEMORY INFORMATION ---")

    print(f"Total RAM: {memory['total_ram']} GiB")
    print(f"Used RAM: {memory['used_ram']} GiB")
    print(f"Available RAM: {memory['available_ram']} GiB")
    print(f"RAM Usage: {memory['ram_usage']}%")
    print(f"Cached RAM: {memory['cached_ram']} GiB")
    print(f"Buffer RAM: {memory['buffer_ram']} GiB")

    print(f"Total Swap: {memory['total_swap']} GiB")
    print(f"Used Swap: {memory['used_swap']} GiB")
    print(f"Swap Usage: {memory['swap_usage']}%")


    disk = get_disk_details()

    print("\n--- DISK INFORMATION ---")

    print(f"Total Disk: {disk['total_disk']} GiB")
    print(f"Used Disk: {disk['used_disk']} GiB")
    print(f"Free Disk: {disk['free_disk']} GiB")
    print(f"Disk Usage: {disk['disk_usage']}%")

    print(f"Read Operations: {disk['read_count']}")
    print(f"Write Operations: {disk['write_count']}")
    print(f"Total Read: {disk['read_gib']} GiB")
    print(f"Total Written: {disk['write_gib']} GiB")


    network = get_network_details()

    print("\n--- NETWORK INFORMATION ---")

    print(f"Total Sent: {network['total_sent']} GiB")
    print(f"Total Received: {network['total_received']} GiB")

    print(f"Upload Speed: {network['upload_speed']} KiB/s")
    print(f"Download Speed: {network['download_speed']} KiB/s")

    print(f"Packets Sent: {network['packets_sent']}")
    print(f"Packets Received: {network['packets_received']}")

    print(f"Incoming Errors: {network['incoming_errors']}")
    print(f"Outgoing Errors: {network['outgoing_errors']}")

    print(f"Incoming Drops: {network['incoming_drops']}")
    print(f"Outgoing Drops: {network['outgoing_drops']}")
    print("=" * 50)


if __name__ == "__main__":

    if "--gui" in sys.argv:

        from dashboard import run_dashboard

        run_dashboard()

    elif "--live" in sys.argv:

        run_live_monitor()

    else:

        main()
