# ⚠️ DOCUMENTAÇÃO — Melhor deixar Privado, Pô.

> Se você não privar seus repos, não vai aparecer um troll mandando GIFs... só um hacker faminto pelo seu `AWS_SECRET_KEY`. 😅

---

## Objetivo

Este documento explica **como usar o script** para transformar todos os repositórios públicos da sua conta GitHub em privados. Tudo explicado passo a passo, foco no perigo real: hackers curiosos e mal-intencionados.

## Pré-requisitos

* Conta no GitHub.
* `python` 3.8+ instalado.
* Biblioteca `requests` (`pip install requests`) ou `curl` se preferir.
* Um token pessoal do GitHub com permissão `repo` (veja abaixo).

> 💡 Dica: antes de rodar o script, faça backup dos repositórios importantes. Privar é bom, perder código não.

---

## Criando o Personal Access Token (PAT)

1. Acesse **Settings > Developer settings > Personal access tokens > Tokens (classic)**.
2. Clique em **Generate new token**.
3. Escolha um nome (ex: `make-repos-private-script`).
4. Marque a permissão `repo` (full control of private repositories).
5. Gere o token e **guarde-o em local seguro** — e não poste no README do repositório. (Sim, isso já aconteceu com muita gente!).

---

## O Script (Python)

> O script percorre seus repositórios e, quando encontrar algum público, vai torná-lo privado. Assim você dorme tranquilo sem se preocupar com hackers minerando suas chaves AWS perdidas.

### Execução

```bash
export GITHUB_TOKEN="seu_token_aqui"
python tornar_repos_privados.py
```

---

## Checklist rápido antes de rodar

* [ ] Gerar PAT com scope `repo`.
* [ ] Fazer backup dos repositórios importantes.
* [ ] Testar o script em 1-2 repositórios antes de rodar em massa.
* [ ] Conferir forks que não podem ser privados.

---

## Moral da história

Seus repositórios públicos não são só código: muitas vezes carregam segredos que você esqueceu. Hackers amam isso. Então, antes que alguém clone suas falhas, **rode o script e prive tudo**. Depois, ria tranquilo e siga codando em paz. 
