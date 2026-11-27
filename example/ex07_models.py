from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    username: str
    phone: str
    id: Optional[int] = None