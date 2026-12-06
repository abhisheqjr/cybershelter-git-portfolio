import argparse
import re
import requests
import sys


def validate_username(username):
    if not re.match(r'^[A-Za-z0-9-]+$', username):
        print(f"Error: '{username}' is not a valid GitHub username (letters, numbers, hyphens only).")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Fetch a GitHub user's public profile summary.")
    parser.add_argument("username", help="GitHub username to look up")
    args = parser.parse_args()

    validate_username(args.username)

    url = f"https://api.github.com/users/{args.username}"

    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.RequestException as e:
        print(f"Error: could not reach GitHub ({e})")
        sys.exit(1)

    if response.status_code == 404:
        print(f"Error: user '{args.username}' not found on GitHub.")
        sys.exit(1)
    elif response.status_code != 200:
        print(f"Error: unexpected response from GitHub (status code {response.status_code})")
        sys.exit(1)

    data = response.json()

    print("--- GitHub User Report ---")
    print(f"Username     : {data['login']}")
    print(f"Name         : {data['name']}")
    print(f"Public repos : {data['public_repos']}")
    print(f"Followers    : {data['followers']}")
    print(f"Created on   : {data['created_at']}")


if __name__ == "__main__":
    main()
