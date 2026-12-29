"""Constants for Vimar View Door."""
DOMAIN = "vimar_viewdoor"
CONF_FINGERPRINT = "certificate_fingerprint"
CONF_CHANNEL = "channel"
CONF_STREAM = "stream"
CONF_SECOND_CHANNEL = "second_channel"  # 0 disables the second camera.
DEFAULT_SECOND_CHANNEL = 2
MAX_SECOND_CHANNEL = 16
# Whether the monitor keeps two live views at once (the tested one does not).
CONF_SIMULTANEOUS = "simultaneous_video"
# How often to close idle or dead relays (and drop HA streams bound to them).
RELAY_CHECK_SECONDS = 10
