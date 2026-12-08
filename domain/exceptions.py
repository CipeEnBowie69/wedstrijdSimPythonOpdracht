class DuplicateTeamError(Exception):
    """Raised when a team with the same name already exists."""
    
class InvalidMatchError(Exception):
    """Raised when a match breaks a rule, such as a team playing itself."""