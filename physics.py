"""Propagation-delay calculations for simplified satellite links.

Distances are expressed in kilometres; time results are in milliseconds.
"""

from dataclasses import dataclass
from math import cos, isfinite, radians, sin, sqrt

SPEED_OF_LIGHT_KM_S = 299_792.458
EARTH_RADIUS_KM = 6_371.0
MIN_ELEVATION_DEG = 0.0
MAX_ELEVATION_DEG = 90.0


@dataclass(frozen=True)
class Orbit:
    name: str
    altitude_km: float
    note: str


ORBITS = (
    Orbit("GEO · Geoestacionaria", 35_786.0, "Órbita geoestacionaria"),
    Orbit("LEO · Polar", 850.0, "Órbita baja de referencia"),
    Orbit("LEO · Comercial", 550.0, "Órbita baja de referencia"),
)


@dataclass(frozen=True)
class DelayResult:
    altitude_km: float
    elevation_deg: float
    slant_distance_km: float
    one_way_ms: float
    round_trip_ms: float


def calculate_delay(altitude_km: float, elevation_deg: float = 90.0) -> DelayResult:
    """Compute delays for a symmetric, two-ground-terminal satellite relay.

    Each terminal is assumed to see the satellite at the same elevation.
    One-way path = ground → satellite → ground (two equal slant legs).
    RTT = two traversals of that path. No processing/queuing delays.
    """
    values = (altitude_km, elevation_deg)
    if not all(isfinite(v) for v in values):
        raise ValueError("Los parámetros deben ser números finitos.")
    if altitude_km <= 0 or altitude_km > 100_000:
        raise ValueError("La altura debe estar entre 0 y 100 000 km (sin incluir 0).")
    if not MIN_ELEVATION_DEG <= elevation_deg <= MAX_ELEVATION_DEG:
        raise ValueError("La elevación debe estar entre 0° y 90°.")

    elev = radians(elevation_deg)
    r = EARTH_RADIUS_KM
    # Exact spherical-Earth geometry, ignoring refraction and topography.
    slant = sqrt((r + altitude_km) ** 2 - (r * cos(elev)) ** 2) - r * sin(elev)
    one_way_ms = 2 * slant / SPEED_OF_LIGHT_KM_S * 1_000
    return DelayResult(
        altitude_km=altitude_km,
        elevation_deg=elevation_deg,
        slant_distance_km=slant,
        one_way_ms=one_way_ms,
        round_trip_ms=2 * one_way_ms,
    )


def compare_orbits(elevation_deg: float = 90.0, custom_altitude: float | None = None):
    """Return named orbit results, optionally adding a user-defined orbit."""
    items = [(orbit.name, calculate_delay(orbit.altitude_km, elevation_deg)) for orbit in ORBITS]
    if custom_altitude is not None:
        items.append(("Personalizada", calculate_delay(custom_altitude, elevation_deg)))
    return items
