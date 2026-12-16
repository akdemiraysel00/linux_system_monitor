import sqlite3
import json
import pytest

from utils.converter import (
    bytes_to_gib,
    bytes_to_mib,
    bytes_to_kib
)

from utils.alerts import check_alerts

from storage import (
    initialize_database,
    save_sample
)


def test_byte_conversions():

    assert bytes_to_kib(1024) == 1

    assert bytes_to_mib(1024 ** 2) == 1

    assert bytes_to_gib(1024 ** 3) == 1


@pytest.mark.parametrize(
    "cpu, ram, disk, expected",
    [
        (20, 30, 40, 0),
        (85, 85, 90, 3),
        (95, 50, 40, 1)
    ]
)
def test_alerts(cpu, ram, disk, expected):

    alerts = check_alerts(cpu, ram, disk)

    assert len(alerts) == expected


def test_database(tmp_path):

    database = tmp_path / "test.db"

    initialize_database(database)

    sample = {
        "timestamp": "2026-12-16T12:00:00+00:00",
        "cpu": 25.0,
        "ram": 40.0,
        "disk": 50.0,
        "upload": 10.0,
        "download": 20.0,
        "alerts": []
    }

    save_sample(sample, database)

    connection = sqlite3.connect(database)

    try:

        result = connection.execute("""
            SELECT cpu, ram, alerts
            FROM samples
        """).fetchone()

        assert result[0] == 25.0
        assert result[1] == 40.0
        assert json.loads(result[2]) == []

    finally:

        connection.close()
