# Carmo Meireles · site de escritora

Endereço: **https://carmo-meireles.github.io** (em português, inglês e japonês).

Cada alteração guardada no GitHub volta a publicar o site sozinha (1 a 2 minutos). Não edites os ficheiros `.html`: são gerados a partir de `_source/`.

## O que mudar, e onde

| Quero mudar… | Ficheiro |
| --- | --- |
| Menus, frases curtas, links (livro, Substack, Instagram, email) | `_source/data/site.yml` |
| Cores da estação | `_source/data/site.yml` → `season` |
| Uma publicação, prémio ou residência nova | `_source/data/publications.yml` |
| Haikus mostrados no site (só publicados!) | `_source/data/poems.yml` |
| O texto de uma página | `_source/content/pt/…`, `_source/content/en/…`, `_source/content/ja/…` |
| Aspeto (letras, espaços) | `assets/css/site.css` |

| Página | Português | Inglês | Japonês |
| --- | --- | --- | --- |
| Início | `pt/home.md` | `en/home.md` | `ja/home.md` |
| Escrita | `pt/writing.md` | `en/writing.md` | `ja/writing.md` |
| Chá | `pt/tea.md` | `en/tea.md` | `ja/tea.md` |
| Sobre | `pt/about.md` | `en/about.md` | `ja/about.md` |

**Para editar no github.com:** abre o ficheiro → lápis (✏️) → muda o texto → **Commit changes**. Depois de mudar um ficheiro em `_source/`, é preciso gerar o site outra vez (`python3 _source/build.py`); se for o Claude a mudar, ele trata disso.

## Imagens (para depois)

Os sítios já estão marcados. Basta pôr o ficheiro com este nome e gerar o site:

| Imagem | Ficheiro |
| --- | --- |
| Capa do livro | `images/book.jpg` (já está) |
| Retrato | `images/portrait.jpg` |
| Haiga de um poema | `images/haiga/<id do poema>.jpg` (o id está em `poems.yml`) |
| Imagem para partilhas (WhatsApp, redes) | `images/share.jpg`, 1200×630 |

## Ver no computador (opcional)

```
pip install markdown jinja2 pyyaml
python3 _source/build.py
python3 -m http.server 8000
```
Depois abre http://localhost:8000
