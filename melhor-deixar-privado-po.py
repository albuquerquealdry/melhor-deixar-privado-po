import requests

TOKEN = "SEU_TOKEN"
USUARIO = "SEU_USUARIO"
headers = {"Authorization": f"token {TOKEN}"}

url = f"https://api.github.com/users/{USUARIO}/repos?per_page=100"
repos = requests.get(url, headers=headers).json()

for repo in repos:
    nome = repo["name"]
    if not repo["private"]:
        r = requests.patch(
            f"https://api.github.com/repos/{USUARIO}/{nome}",
            headers=headers,
            json={"private": True}
        )
        print(f"{nome} -> {r.status_code}")
