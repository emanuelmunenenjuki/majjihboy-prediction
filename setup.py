#!/usr/bin/env python
"""
Setup script for Football Predictions Pro
This script helps with initial setup and management tasks
"""

import os
import sys
import django
from pathlib import Path

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.core.management import call_command
from users.models import PremiumCode


def main():
    """Main menu"""
    print("\n" + "="*50)
    print("Football Predictions Pro - Setup Script")
    print("="*50)
    print("\nAvailable Commands:")
    print("1. Create superuser")
    print("2. Generate premium codes")
    print("3. Add sample data")
    print("4. Run migrations")
    print("5. Collect static files")
    print("6. Run development server")
    print("0. Exit")

    choice = input("\nEnter your choice (0-6): ").strip()

    if choice == "1":
        create_superuser()
    elif choice == "2":
        generate_premium_codes()
    elif choice == "3":
        add_sample_data()
    elif choice == "4":
        run_migrations()
    elif choice == "5":
        collect_static()
    elif choice == "6":
        run_server()
    elif choice == "0":
        print("\nGoodbye!")
        sys.exit(0)
    else:
        print("\nInvalid choice. Please try again.")

    main()


def create_superuser():
    """Create a superuser"""
    print("\n--- Create Superuser ---")
    username = input("Enter username: ").strip()
    email = input("Enter email: ").strip()
    password = input("Enter password: ").strip()

    try:
        from django.contrib.auth import get_user_model
        User = get_user_model()
        User.objects.create_superuser(username=username, email=email, password=password)
        print("✓ Superuser created successfully!")
    except Exception as e:
        print(f"✗ Error: {e}")


def generate_premium_codes():
    """Generate premium codes"""
    print("\n--- Generate Premium Codes ---")
    count = int(input("How many codes to generate? ").strip() or "5")
    duration = int(input("Code duration (days) [default: 30]: ").strip() or "30")

    try:
        codes = []
        for _ in range(count):
            code = PremiumCode.generate_code()
            premium_code = PremiumCode.objects.create(
                code=code,
                duration_days=duration,
                status='active'
            )
            codes.append(code)

        print(f"\n✓ Generated {count} premium codes:")
        for code in codes:
            print(f"  - {code}")

        # Save to file
        with open("premium_codes.txt", "w") as f:
            for code in codes:
                f.write(code + "\n")
        print(f"\n✓ Codes saved to premium_codes.txt")
    except Exception as e:
        print(f"✗ Error: {e}")


def add_sample_data():
    """Add sample data for testing"""
    print("\n--- Add Sample Data ---")
    try:
        from teams.models import League, Team

        # Create leagues
        leagues = [
            {"name": "English Premier League", "country": "England"},
            {"name": "La Liga", "country": "Spain"},
            {"name": "Serie A", "country": "Italy"},
        ]

        for league_data in leagues:
            league, created = League.objects.get_or_create(**league_data)
            if created:
                print(f"✓ Created league: {league.name}")

        # Create teams
        epl = League.objects.get(name="English Premier League")
        teams = [
            {"name": "Manchester City", "league": epl, "city": "Manchester", "stadium": "Etihad Stadium"},
            {"name": "Liverpool", "league": epl, "city": "Liverpool", "stadium": "Anfield"},
            {"name": "Arsenal", "league": epl, "city": "London", "stadium": "Emirates Stadium"},
            {"name": "Manchester United", "league": epl, "city": "Manchester", "stadium": "Old Trafford"},
        ]

        for team_data in teams:
            team, created = Team.objects.get_or_create(**team_data)
            if created:
                print(f"✓ Created team: {team.name}")

        print("\n✓ Sample data added successfully!")
    except Exception as e:
        print(f"✗ Error: {e}")


def run_migrations():
    """Run Django migrations"""
    print("\n--- Running Migrations ---")
    try:
        call_command('makemigrations')
        call_command('migrate')
        print("✓ Migrations completed successfully!")
    except Exception as e:
        print(f"✗ Error: {e}")


def collect_static():
    """Collect static files"""
    print("\n--- Collecting Static Files ---")
    try:
        call_command('collectstatic', '--noinput')
        print("✓ Static files collected successfully!")
    except Exception as e:
        print(f"✗ Error: {e}")


def run_server():
    """Run development server"""
    print("\n--- Running Development Server ---")
    print("Starting server at http://localhost:8000")
    print("Admin at http://localhost:8000/admin")
    print("Press Ctrl+C to stop\n")
    try:
        call_command('runserver')
    except KeyboardInterrupt:
        print("\n✓ Server stopped")


if __name__ == "__main__":
    main()

