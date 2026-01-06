DOMAIN = "thessla_green"

CONF_HOST = "host"
CONF_PORT = "port"
CONF_SLAVE = "slave"
CONF_SCAN_INTERVAL = "scan_interval"

DEFAULT_PORT = 8899
DEFAULT_SLAVE = 10
DEFAULT_SCAN_INTERVAL = 30

# Firmware version registers (INPUT registers)
REGISTER_FIRMWARE_MAJOR = 0x0000  # Register 0 - Major version
REGISTER_FIRMWARE_MINOR = 0x0001  # Register 1 - Minor version
REGISTER_FIRMWARE_PATCH = 0x0004  # Register 4 - Patch version