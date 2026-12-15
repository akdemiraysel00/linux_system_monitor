from monitors.cpu import get_cpu_usage
from monitors.system_info import get_system_info


def main():

    print("=" * 45)
    print("        LINUX SYSTEM MONITOR")
    print("=" * 45)

    system_info = get_system_info()

    print("\n--- SYSTEM INFORMATION ---")

    for key, value in system_info.items():
        label = key.replace("_", " ").title()
        print(f"{label:<20}: {value}")

    print("\n--- CPU MONITORING ---")

    cpu_usage = get_cpu_usage()

    print(f"CPU Usage: {cpu_usage}%")

    print("=" * 45)


if __name__ == "__main__":
    main()
