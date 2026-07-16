import pytest
from unittest.mock import patch

from src.routers.ws import manager, mt5_manager


def test_ws_subscribe_status(client, monkeypatch):
    # Ensure candle_watcher loop just sleeps without a real terminal.
    monkeypatch.setattr(mt5_manager, "_initialized", False)

    sub = [
        {
            "symbol": "EURUSD",
            "live": True,
            "timeframes": [["M1", 1, True]],
        }
    ]

    with client.websocket_connect("/ws") as ws_conn:
        ws_conn.send_json(sub)
        data = ws_conn.receive_json()
        assert data == {"status": "subscribed"}


def test_ws_invalid_subscription(client, monkeypatch):
    monkeypatch.setattr(mt5_manager, "_initialized", False)

    with client.websocket_connect("/ws") as ws_conn:
        ws_conn.send_json([{"live": True}])  # missing required 'symbol'
        data = ws_conn.receive_json()
        assert "error" in data
