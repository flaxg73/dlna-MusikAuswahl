"""The user's own radio station list ("Meine Sender"), stored in Home Assistant."""

from __future__ import annotations

import uuid
from typing import Any
from urllib.parse import parse_qsl, urlparse

from homeassistant.core import HomeAssistant
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .const import DOMAIN

STORAGE_VERSION = 1

# query parameters that mark a stream address as short-lived (session tokens)
VOLATILE_PARAMS = (
    "listenerid", "sid", "session", "token", "key", "auth", "exp", "expires",
    "signature", "sig", "aw_0_1st.playerid", "aw_0_1st.listenerid", "playerid",
)
VOLATILE_HOSTS = ("tunein.com", "radiotime.com")


def is_volatile(url: str) -> bool:
    """True if a stream address probably stops working after a while."""
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if any(host == h or host.endswith(f".{h}") for h in VOLATILE_HOSTS):
        return True
    for key, _value in parse_qsl(parsed.query, keep_blank_values=True):
        key = key.lower()
        if key in VOLATILE_PARAMS or "token" in key or "session" in key:
            return True
    return False


class MyStations:
    """Ordered list of stations: name, stream url, logo, optional TuneIn id."""

    def __init__(self, hass: HomeAssistant, entry_id: str) -> None:
        """Create the store; call async_load before use."""
        self._store: Store[dict[str, Any]] = Store(
            hass, STORAGE_VERSION, f"{DOMAIN}.stations.{entry_id}"
        )
        self._stations: list[dict[str, Any]] = []
        self.version = 0  # changes with every edit (cards reload the list)

    async def async_load(self) -> None:
        """Read the stored stations."""
        data = await self._store.async_load() or {}
        self._stations = list(data.get("stations", []))

    async def async_remove(self) -> None:
        """Delete the storage file (integration removed)."""
        await self._store.async_remove()

    async def _async_save(self) -> None:
        self.version += 1
        await self._store.async_save({"stations": self._stations})

    def __len__(self) -> int:
        """Number of stations."""
        return len(self._stations)

    def all(self) -> list[dict[str, Any]]:
        """All stations in their order (copies)."""
        return [dict(st) for st in self._stations]

    def get(self, station_id: str) -> dict[str, Any] | None:
        """One station."""
        return next((dict(st) for st in self._stations if st["id"] == station_id), None)

    def has_guide_id(self, guide_id: str) -> bool:
        """True if a station with this TuneIn id is in the list."""
        return any(st.get("guide_id") == guide_id for st in self._stations)

    def has_url(self, url: str) -> bool:
        """True if a station with this stream address is in the list."""
        return any(st["url"] == url for st in self._stations)

    async def async_add(
        self,
        name: str,
        url: str,
        logo: str | None = None,
        guide_id: str | None = None,
        save: bool = True,
    ) -> dict[str, Any]:
        """Append a station."""
        station = {
            "id": uuid.uuid4().hex[:12],
            "name": name.strip() or url,
            "url": url.strip(),
            "logo": (logo or "").strip() or None,
            "guide_id": guide_id or None,
            "added_at": dt_util.utcnow().isoformat(),
        }
        self._stations.append(station)
        if save:
            await self._async_save()
        return dict(station)

    async def async_update(self, station_id: str, **fields: Any) -> dict[str, Any] | None:
        """Change name, url and/or logo of a station."""
        for station in self._stations:
            if station["id"] == station_id:
                for key in ("name", "url", "logo"):
                    if key in fields and fields[key] is not None:
                        value = str(fields[key]).strip()
                        station[key] = value or (None if key == "logo" else station[key])
                await self._async_save()
                return dict(station)
        return None

    async def async_set_url(self, station_id: str, url: str) -> None:
        """Store a freshly resolved stream address."""
        for station in self._stations:
            if station["id"] == station_id and station["url"] != url:
                station["url"] = url
                await self._async_save()
                return

    async def async_delete(self, station_id: str) -> bool:
        """Remove a station; False if it did not exist."""
        before = len(self._stations)
        self._stations = [st for st in self._stations if st["id"] != station_id]
        if len(self._stations) == before:
            return False
        await self._async_save()
        return True

    async def async_move(self, station_id: str, position: int) -> bool:
        """Move a station to a position (1 = top)."""
        index = next((i for i, st in enumerate(self._stations) if st["id"] == station_id), None)
        if index is None:
            return False
        station = self._stations.pop(index)
        position = max(1, min(position, len(self._stations) + 1))
        self._stations.insert(position - 1, station)
        await self._async_save()
        return True

    async def async_save(self) -> None:
        """Persist after several async_add(save=False) calls."""
        await self._async_save()
