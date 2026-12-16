import psutil

from utils.converter import bytes_to_gib


def get_memory_details():

    memory = psutil.virtual_memory()
    swap = psutil.swap_memory()

    return {
        "total_ram": bytes_to_gib(memory.total),
        "used_ram": bytes_to_gib(memory.used),
        "available_ram": bytes_to_gib(memory.available),
        "free_ram": bytes_to_gib(memory.free),

        "ram_usage": memory.percent,

        "cached_ram": bytes_to_gib(memory.cached),
        "buffer_ram": bytes_to_gib(memory.buffers),

        "total_swap": bytes_to_gib(swap.total),
        "used_swap": bytes_to_gib(swap.used),
        "free_swap": bytes_to_gib(swap.free),

        "swap_usage": swap.percent
    }
