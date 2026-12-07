# Carmo Meireles · site de escritora

Endereço: **https://carmo-meireles.github.io** (em português e inglês; o japonês entra mais tarde).

Cada alteração guardada no GitHub volta a gerar e a publicar o site sozinha (1 a 2 minutos), e o site atualiza-se todos os dias de manhã para mostrar as cartas novas do Substack. Não edites os ficheiros `.html`: são gerados a partir de `_source/`.

**Configuração (só uma vez):** Settings → Pages → *Source*: **GitHub Actions**.

## O que mudar, e onde

| Quero mudar… | Ficheiro |
| --- | --- |
| Menus, frases curtas, links (livro, Substack, Instagram, email) | `_source/data/site.yml` |
| Cores da estação | `_source/data/site.yml` → `season` |
| Uma publicação, prémio ou residência nova | `_source/data/publications.yml` |
| Haikus mostrados no site (só publicados!) | `_source/data/poems.yml` |
| O texto de uma página | `_source/content/pt/…`, `_source/content/en/…` |
| Aspeto (letras, espaços) | `assets/css/site.css` |

| Página | Português | Inglês |
| --- | --- | --- |
| Início | `pt/home.md` | `en/home.md` |
| Escrita | `pt/writing.md` | `en/writing.md` |
| Chá | `pt/tea.md` | `en/tea.md` |
| Sobre | `pt/about.md` | `en/about.md` |

**Para editar no github.com:** abre o ficheiro → lápis (✏️) → muda o texto → **Commit changes**. O site gera-se e publica-se sozinho.

**Cartas do Substack:** as 3 mais recentes aparecem no Início e no Chá. Vêm do feed do Substack sempre que o site é gerado; não há nada a fazer.

## Imagens (para depois)

Os sítios já estão marcados. Basta pôr o ficheiro com este nome e gerar o site:

| Imagem | Ficheiro |
| --- | --- |
| Capa do livro | `images/book.jpg` (já está) |
| Retrato | `images/portrait.jpg` |
| Haiga ou desenho de um poema | `images/haiga/<id do poema>.jpg` (o id está em `poems.yml`) |
| Imagem para partilhas (WhatsApp, redes) | `images/share.jpg`, 1200×630 |

## Ver no computador (opcional)

```
pip install markdown jinja2 pyyaml
python3 _source/build.py
python3 -m http.server 8000
```
Depois abre http://localhost:8000
