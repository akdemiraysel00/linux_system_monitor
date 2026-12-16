import time
import logging

from datetime import datetime, timezone
from logging.handlers import RotatingFileHandler

from monitors.cpu import get_cpu_usage
from monitors.memory import get_memory_details
from monitors.disk import get_disk_details
from monitors.network import get_network_details
from monitors.processes import get_top_processes

from utils.alerts import check_alerts

from storage import (
    DATA_DIR,
    initialize_database,
    save_sample
)


REFRESH_INTERVAL = 3


def configure_logger():

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("system_monitor")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if not logger.handlers:

        handler = RotatingFileHandler(
            DATA_DIR / "monitor.log",
            maxBytes=1024 * 1024,
            backupCount=3,
            encoding="utf-8"
        )

        handler.setFormatter(
            logging.Formatter(
                "%(asctime)s %(levelname)s %(message)s"
            )
        )

        logger.addHandler(handler)

    return logger


def collect_sample():

    cpu = get_cpu_usage()
    memory = get_memory_details()
    disk = get_disk_details()
    network = get_network_details()

    alerts = check_alerts(
        cpu,
        memory["ram_usage"],
        disk["disk_usage"]
    )

    return {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(timespec="seconds"),

        "cpu": cpu,
        "ram": memory["ram_usage"],
        "disk": disk["disk_usage"],

        "upload": network["upload_speed"],
        "download": network["download_speed"],

        "processes": get_top_processes(),
        "alerts": alerts
    }


def monitor_worker(output_queue, stop_event):

    logger = logging.getLogger("system_monitor")

    try:

        logger = configure_logger()
        initialize_database()

        logger.info("Monitoring started")

        # Initialize process CPU measurements
        get_top_processes()

        while not stop_event.is_set():

            start = time.monotonic()

            sample = collect_sample()

            save_sample(sample)

            for alert in sample["alerts"]:
                logger.warning(alert)

            output_queue.put(("sample", sample))

            elapsed = time.monotonic() - start

            stop_event.wait(
                max(0, REFRESH_INTERVAL - elapsed)
            )

    except Exception as error:

        logger.exception("Monitoring failed")

        output_queue.put(("error", str(error)))

    finally:

        logger.info("Monitoring stopped")
