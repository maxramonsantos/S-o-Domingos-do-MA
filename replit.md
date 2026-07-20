# Blog São Domingos do Maranhão

Blog informativo sobre o município de São Domingos do Maranhão (MA), desenvolvido em Flask com boa separação de responsabilidades entre back-end e front-end.

## Como executar

```bash
python run.py
```

O servidor sobe na porta **5000** (`http://0.0.0.0:5000`).

## Estrutura do projeto

```
├── run.py                  # Ponto de entrada
├── config.py               # Configurações (Development / Production)
├── requirements.txt
├── app/
│   ├── __init__.py         # Application factory (create_app)
│   ├── routes/             # Blueprints Flask — uma rota por seção
│   │   ├── main.py         # / (home)
│   │   ├── historia.py     # /historia
│   │   ├── dados.py        # /dados
│   │   └── lojas.py        # /lojas
│   └── data/               # Dados estáticos (fonte: IBGE / PNUD)
│       ├── historia.py
│       ├── dados.py
│       └── lojas.py
├── templates/              # Jinja2 — herdam de base.html
│   ├── base.html
│   ├── index.html
│   ├── historia.html
│   ├── dados.html
│   └── lojas.html
└── static/
    ├── css/style.css       # Design system completo (variáveis CSS, responsivo)
    └── js/main.js          # Menu hamburger
```

## Seções do blog

| Rota        | Conteúdo                                                    |
|-------------|-------------------------------------------------------------|
| `/`         | Home com hero, cards de seção e fatos rápidos              |
| `/historia` | Capítulos históricos (1894–1952) e linha do tempo          |
| `/dados`    | Indicadores geográficos, demográficos, educacionais e econômicos (IBGE) |
| `/lojas`    | 12 estabelecimentos com filtro por categoria                |

## Stack

- **Back-end:** Python 3.11 + Flask 3.1 (blueprints, application factory)
- **Front-end:** Jinja2 + CSS puro com variáveis customizadas + JS vanilla
- **Dados:** Arquivos Python estáticos em `app/data/` (fácil migração para banco de dados)

## User preferences

- Idioma: Português (pt-BR)
- Separação clara entre back-end (blueprints + data) e front-end (templates + static)
- Sem frameworks JS externos — HTML/CSS/JS nativos
