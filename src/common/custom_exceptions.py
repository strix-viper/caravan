class DomainException(Exception):
    """Base exception for domain-related errors."""
    pass

class ReservationConflictException(DomainException):
    """Exception raised when a reservation conflicts with an existing one."""
    pass

class InsufficientBalanceException(DomainException):
    """Exception raised when a user has insufficient balance for an operation."""
    pass
