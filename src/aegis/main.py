
"""
PROJECT AEGIS
Multi-Agent AI Ecosystem

Main application entry point.
"""

# Import configuration settings
from src.aegis.config import (
    APP_NAME,
    APP_VERSION,
    DEBUG_MODE,
    ENVIRONMENT
)


def display_banner():
    """Display application information."""

    print("=" * 45)
    print(f"       {APP_NAME}")
    print(f"       Version: {APP_VERSION}")
    print("=" * 45)


def main():
    """Start the AEGIS application."""

    display_banner()

    print(f"System Status : INITIALIZING")
    print(f"Environment   : {ENVIRONMENT}")
    print(f"Debug Mode    : {DEBUG_MODE}")
    print(f"AI Ecosystem  : UNDER DEVELOPMENT")
    print(f"Developer     : Vedansh")
    print(f"Current Phase : Foundation")

    print("=" * 45)
    print("AEGIS application started successfully!")
    print("=" * 45)


if __name__ == "__main__":
    main()
