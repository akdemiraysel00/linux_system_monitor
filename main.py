from monitors.system_info import get_system_info
from monitors.cpu import get_cpu_details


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

    print("=" * 50)


if __name__ == "__main__":
    main()
