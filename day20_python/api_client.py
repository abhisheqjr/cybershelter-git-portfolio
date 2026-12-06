import requests

url = "https://api.github.com/users/octocat"

try:
    response = requests.get(url, timeout=5)

    if response.status_code == 200:
        data = response.json()
        print("--- GitHub User Report ---")
        print(f"Username     : {data['login']}")
        print(f"Name         : {data['name']}")
        print(f"Company      : {data['company']}")
        print(f"Public repos : {data['public_repos']}")
        print(f"Followers    : {data['followers']}")
    else:
        print(f"Request failed with status code: {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"An error occurred while contacting the API: {e}")

# Equivalent curl command for reference:
# curl -i https://api.github.com/users/octocat
