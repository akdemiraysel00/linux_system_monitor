CPU_THRESHOLD = 85
RAM_THRESHOLD = 85
DISK_THRESHOLD = 90


def check_alerts(cpu_usage, ram_usage, disk_usage):

    alerts = []

    if cpu_usage >= CPU_THRESHOLD:
        alerts.append(
            f"WARNING: High CPU usage ({cpu_usage}%)"
        )

    if ram_usage >= RAM_THRESHOLD:
        alerts.append(
            f"WARNING: High RAM usage ({ram_usage}%)"
        )

    if disk_usage >= DISK_THRESHOLD:
        alerts.append(
            f"WARNING: High disk usage ({disk_usage}%)"
        )

    return alerts
