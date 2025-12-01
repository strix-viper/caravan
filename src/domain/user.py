from enum import Enum

class UserRole(Enum):
    GUEST = "GUEST"
    HOST = "HOST"

class User:
    def __init__(self, user_id: str, name: str, contact: str, role: UserRole, trust_score: int):
        self.user_id = user_id
        self.name = name
        self.contact = contact
        self.role = role
        self.trust_score = trust_score
