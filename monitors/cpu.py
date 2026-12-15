import psutil


def get_cpu_usage():
    return psutil.cpu_percent(interval=1)


def get_cpu_details():

    per_cpu = psutil.cpu_percent(
        interval=1,
        percpu=True
    )

    cpu_times = psutil.cpu_times_percent(interval=1)

    frequency = psutil.cpu_freq()

    load_average = psutil.getloadavg()

    stats = psutil.cpu_stats()

    cpu_info = {
        "usage_percent": round(
            sum(per_cpu) / len(per_cpu), 2
        ),

        "per_cpu_usage": per_cpu,

        "physical_cores": psutil.cpu_count(
            logical=False
        ),

        "logical_cores": psutil.cpu_count(
            logical=True
        ),

        "current_frequency": (
            frequency.current if frequency else None
        ),

        "min_frequency": (
            frequency.min if frequency else None
        ),

        "max_frequency": (
            frequency.max if frequency else None
        ),

        "user_time": cpu_times.user,

        "system_time": cpu_times.system,

        "idle_time": cpu_times.idle,

        "iowait": getattr(cpu_times, "iowait", None),

        "load_1min": load_average[0],

        "load_5min": load_average[1],

        "load_15min": load_average[2],

        "context_switches": stats.ctx_switches,

        "interrupts": stats.interrupts,

        "soft_interrupts": stats.soft_interrupts
    }

    return cpu_info
