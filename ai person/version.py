"""
Version management for the project.
Follows semantic versioning: MAJOR.MINOR.PATCH
"""

__version__ = "0.1.0"
__author__ = "John Arriaga"
__description__ = "Project description"

VERSION_INFO = {
    "major": 0,
    "minor": 1,
    "patch": 0,
}

def get_version():
    """Return the current version string."""
    return __version__

def get_version_info():
    """Return version information as a dictionary."""
    return VERSION_INFO

if __name__ == "__main__":
    print(f"Version: {get_version()}")