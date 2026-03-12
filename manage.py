"""
Makefile-style commands for LibraryTech
Usage: python manage.py [command]
"""
import os
import sys
import subprocess

# Detect Docker Compose command
def get_docker_compose_cmd():
    """Detect if using docker-compose or docker compose"""
    try:
        subprocess.run(['docker-compose', '--version'], capture_output=True, check=True)
        return 'docker-compose'
    except (subprocess.CalledProcessError, FileNotFoundError):
        return 'docker compose'

DOCKER_COMPOSE = get_docker_compose_cmd()

def setup():
    """Run complete setup"""
    os.system("bash scripts/setup.sh")


def start():
    """Start all services"""
    os.system(f"{DOCKER_COMPOSE} up -d")


def stop():
    """Stop all services"""
    os.system(f"{DOCKER_COMPOSE} stop")


def restart():
    """Restart all services"""
    os.system(f"{DOCKER_COMPOSE} restart")


def logs(service=""):
    """View logs"""
    if service:
        os.system(f"{DOCKER_COMPOSE} logs -f {service}")
    else:
        os.system(f"{DOCKER_COMPOSE} logs -f")


def health():
    """Check health of all services"""
    os.system("bash scripts/health-check.sh")


def backup():
    """Backup system"""
    os.system("bash scripts/backup.sh")


def test():
    """Run tests"""
    os.system("pytest tests/ -v --cov=app")


def clean():
    """Clean up everything"""
    response = input("This will remove all containers, volumes, and data. Continue? (yes/no): ")
    if response.lower() == 'yes':
        os.system(f"{DOCKER_COMPOSE} down -v")
        os.system("rm -rf backups/ ssl_certs/")
        print("Cleanup complete!")


def help_text():
    """Show help"""
    print("""
LibraryTech Management Commands

Available commands:
  setup     - Run complete system setup
  start     - Start all services
  stop      - Stop all services
  restart   - Restart all services
  logs      - View logs (add service name for specific service)
  health    - Check health of all services
  backup    - Backup system
  test      - Run tests
  clean     - Clean up everything (WARNING: destroys data)
  help      - Show this help message

Usage:
  python manage.py [command]

Examples:
  python manage.py setup
  python manage.py logs app
  python manage.py health
    """)


if __name__ == "__main__":
    commands = {
        'setup': setup,
        'start': start,
        'stop': stop,
        'restart': restart,
        'logs': logs,
        'health': health,
        'backup': backup,
        'test': test,
        'clean': clean,
        'help': help_text,
    }
    
    if len(sys.argv) < 2:
        help_text()
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command not in commands:
        print(f"Unknown command: {command}")
        help_text()
        sys.exit(1)
    
    # Handle logs with optional service parameter
    if command == 'logs' and len(sys.argv) > 2:
        logs(sys.argv[2])
    else:
        commands[command]()
