class LibraryException(Exception): pass
class AccessDeniedError(LibraryException): pass
class ItemNotFoundError(LibraryException): pass
class ItemNotAvailableError(LibraryException): pass
class LimitReachedError(LibraryException): pass