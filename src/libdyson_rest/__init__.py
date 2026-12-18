"""
libdyson-rest: Python library for interacting with the Dyson REST API.

This library provides a clean interface for communicating with Dyson devices
through their official REST API endpoints as documented in the OpenAPI specification.

Key Features:
- Full OpenAPI specification compliance
- Two-step authentication with OTP codes
- Complete device management and IoT credentials
- Type-safe data models
- Comprehensive error handling
- Context manager support
- Both synchronous and asynchronous client support

Basic Usage (Synchronous):
    from libdyson_rest import DysonClient

    client = DysonClient(email="your@email.com", password="password")

    # Two-step authentication
    challenge = client.begin_login()
    # Check email for OTP code
    login_info = client.complete_login(str(challenge.challenge_id), "123456")

    # Get devices
    devices = client.get_devices()
    for device in devices:
        print(f"Device: {device.name} ({device.serial_number})")

Basic Usage (Asynchronous):
    from libdyson_rest import AsyncDysonClient

    async def main():
        async with AsyncDysonClient(
            email="your@email.com", password="password"
        ) as client:
            # Two-step authentication
            challenge = await client.begin_login()
            # Check email for OTP code
            login_info = await client.complete_login(
                str(challenge.challenge_id), "123456"
            )

            # Get devices
            devices = await client.get_devices()
            for device in devices:
                print(f"Device: {device.name} ({device.serial_number})")
"""

__version__ = "0.18.0b2"
__author__ = "Christopher Gray"
__email__ = "79777799+cmgrayb@users.noreply.github.com"

from contextlib import suppress

from .client import DysonClient

# Conditionally import async client (requires httpx)
with suppress(ImportError):
    from .async_client import AsyncDysonClient
from .exceptions import (
    DysonAPIError,
    DysonAuthError,
    DysonConnectionError,
    DysonDeviceError,
    DysonMapError,
    DysonValidationError,
)
from .models import (
    UNSUPPORTED_DEVICE_CATEGORIES,
    CleanedFootprint,
    CleanFault,
    CleaningProgramme,
    CleaningStrategy,
    CleanMapPosition,
    CleanRecord,
    CleanTimelineEvent,
    CleanZone,
    CleanZoneSettings,
    CleanZoneStatus,
    ConnectionCategory,
    DailyAirQualityData,
    Device,
    DeviceCategory,
    DustMapData,
    IoTData,
    LoginChallenge,
    LoginInformation,
    OutdoorAirQualityData,
    PendingRelease,
    PersistentMap,
    PersistentMapMeta,
    ProtobufMapData,
    RecommendedCleanMap,
    ScheduledEvent,
    ScheduledEventsData,
    UserStatus,
    ZoneDustBreakdown,
    ZoneMeta,
    ZonePrediction,
    decode_dust_map,
    find_current_map,
)

__all__ = [
    # Core clients
    "DysonClient",
    "AsyncDysonClient",
    # Exceptions
    "DysonAPIError",
    "DysonAuthError",
    "DysonConnectionError",
    "DysonDeviceError",
    "DysonMapError",
    "DysonValidationError",
    # Core device models
    "Device",
    "DeviceCategory",
    "ConnectionCategory",
    "IoTData",
    "LoginChallenge",
    "LoginInformation",
    "PendingRelease",
    "UNSUPPORTED_DEVICE_CATEGORIES",
    "UserStatus",
    # Vis Nav robot models
    "CleanedFootprint",
    "CleanFault",
    "CleaningProgramme",
    "CleaningStrategy",
    "CleanMapPosition",
    "CleanRecord",
    "CleanTimelineEvent",
    "CleanZone",
    "CleanZoneSettings",
    "CleanZoneStatus",
    "DustMapData",
    "PersistentMap",
    "PersistentMapMeta",
    "ProtobufMapData",
    "RecommendedCleanMap",
    "ZoneDustBreakdown",
    "ZoneMeta",
    "ZonePrediction",
    "decode_dust_map",
    "find_current_map",
    # EC air purifier models
    "DailyAirQualityData",
    "OutdoorAirQualityData",
    "ScheduledEvent",
    "ScheduledEventsData",
]
