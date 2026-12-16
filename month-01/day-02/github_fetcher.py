import json
import requests


def fetch_top_repos(username: str, limit: int = 5) -> None:
    url = f"https://api.github.com/users/{username}/repos"
    headers = {"Accept": "application/vnd.github.v3+json"}

    try:
        response = requests.get(url, headers=headers, params={"per_page": 100}, timeout=10)
    except requests.RequestException as err:
        print(f"\n[Error] Network issue while connecting to GitHub: {err}")
        return

    if response.status_code != 200:
        print(f"\n[Error] Could not fetch repos for '{username}'. Status code: {response.status_code}")
        return

    repos = response.json()
    if not repos:
        print(f"\nUser '{username}' has no public repositories.")
        return

    # Sort by stars descending, then by most recently pushed
    sorted_repos = sorted(
        repos,
        key=lambda r: (r.get("stargazers_count", 0), r.get("pushed_at", "")),
        reverse=True,
    )

    top_repos = []
    for repo in sorted_repos[:limit]:
        top_repos.append({
            "name": repo.get("name"),
            "language": repo.get("language") or "Not specified",
            "stars": repo.get("stargazers_count", 0),
        })

    print(f"\nTop {len(top_repos)} Public Repositories for '{username}':")
    print("-" * 55)
    for idx, repo in enumerate(top_repos, start=1):
        print(f"{idx}. {repo['name']} | Language: {repo['language']} | Stars: {repo['stars']}")
    print("-" * 55)

    with open("repos.json", "w", encoding="utf-8") as file:
        json.dump(top_repos, file, indent=4)

    print("\nSaved top 5 repositories to repos.json")


if __name__ == "__main__":
    user_input = input("Enter a GitHub username: ").strip()
    if user_input:
        fetch_top_repos(user_input)
    else:
        print("[Error] Username cannot be empty.")
