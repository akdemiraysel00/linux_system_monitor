import psutil
import time

from utils.converter import bytes_to_gib, bytes_to_kib


def get_network_details():

    first = psutil.net_io_counters()
    start_time = time.monotonic()

    time.sleep(1)

    second = psutil.net_io_counters()
    elapsed = time.monotonic() - start_time

    upload_speed = (
        second.bytes_sent - first.bytes_sent
    ) / elapsed

    download_speed = (
        second.bytes_recv - first.bytes_recv
    ) / elapsed

    return {
        "total_sent": bytes_to_gib(second.bytes_sent),
        "total_received": bytes_to_gib(second.bytes_recv),

        "upload_speed": bytes_to_kib(upload_speed),
        "download_speed": bytes_to_kib(download_speed),

        "packets_sent": second.packets_sent,
        "packets_received": second.packets_recv,

        "incoming_errors": second.errin,
        "outgoing_errors": second.errout,

        "incoming_drops": second.dropin,
        "outgoing_drops": second.dropout
    }
