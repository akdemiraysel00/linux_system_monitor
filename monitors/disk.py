import psutil

from utils.converter import bytes_to_gib


def get_disk_details():

    disk = psutil.disk_usage("/")

    io = psutil.disk_io_counters()

    return {
        "total_disk": bytes_to_gib(disk.total),
        "used_disk": bytes_to_gib(disk.used),
        "free_disk": bytes_to_gib(disk.free),

        "disk_usage": disk.percent,

        "read_count": io.read_count if io else None,
        "write_count": io.write_count if io else None,

        "read_gib": bytes_to_gib(io.read_bytes) if io else None,
        "write_gib": bytes_to_gib(io.write_bytes) if io else None
    }
