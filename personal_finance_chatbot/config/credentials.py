import os
from dataclasses import dataclass

@dataclass
class IBMConfig:
    API_KEY: str = os.getenv("IBM_API_KEY", "YOUR_IBM_API_KEY")
    SERVICE_URL: str = os.getenv("IBM_SERVICE_URL", "YOUR_IBM_SERVICE_URL")
    ASSISTANT_ID: str = os.getenv("ASSISTANT_ID", "YOUR_ASSISTANT_ID")

def has_ibm() -> bool:
    cfg = IBMConfig()
    return all([cfg.API_KEY and cfg.API_KEY != "YOUR_IBM_API_KEY",
                cfg.SERVICE_URL and cfg.SERVICE_URL != "YOUR_IBM_SERVICE_URL",
                cfg.ASSISTANT_ID and cfg.ASSISTANT_ID != "YOUR_ASSISTANT_ID"])
