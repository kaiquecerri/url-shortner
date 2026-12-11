🇧🇷 Português · [🇺🇸 English](README.md)

# 🔗 Encurtador de URLs

Um encurtador de links feito com **Python** e **Django**. O usuário se cadastra e depois cria, edita, exclui e compartilha links curtos com slugs personalizados. A interface usa **Tailwind CSS** e **DaisyUI**.

**Demo no ar:** https://url-shortner-rm9t.onrender.com/
> Roda numa instância gratuita do Render, então a primeira requisição depois de um tempo parado pode demorar. A interface está em português.

![Painel com os links do usuário](docs/screenshots/03-dashboard.png)

## Funcionalidades

- **Contas de usuário:** cadastro (`/user/register`), login (`/user/login`) e logout (`/user/logout`).
- **Gerenciamento de links:** cada usuário vê e gerencia só os próprios links. Dá para criar um link com nome, URL original e slug personalizado, editar ou excluir (a exclusão exige POST com token CSRF).
- **Redirecionamento:** `/acess_url/<slug>/` leva direto para a URL original.
- **Painel administrativo:** o admin do Django em `/admin`.

| Login | Novo link |
|---|---|
| ![Login](docs/screenshots/01-login.png) | ![Criar link](docs/screenshots/04-create.png) |

## Tecnologias

- **Backend:** Python 3.10+ e Django
- **Banco de dados:** SQLite localmente e PostgreSQL em produção (via `DATABASE_URL` e `dj-database-url`)
- **Frontend:** templates Django, Tailwind CSS v4, DaisyUI v5 (Node.js/npm só para compilar o CSS)
- **Produção:** Gunicorn + WhiteNoise, com deploy no Render

## Rodando localmente

Requisitos: Python 3.10+ e Node.js 18+.

```powershell
# 1) Ambiente virtual e dependências Python
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 2) Banco de dados
python manage.py migrate

# 3) (opcional) usuário admin para o /admin
python manage.py createsuperuser

# 4) Dependências do frontend e CSS
npm install
npm run build:css

# 5) Iniciar o servidor
python manage.py runserver
```

No Linux/macOS, ative o ambiente com `source venv/bin/activate`.

Abra http://127.0.0.1:8000/. Enquanto mexe nos estilos, `npm run dev:css` recompila o CSS a cada alteração.

Rode os testes com `python manage.py test`.

## Variáveis de ambiente

Modelo em [`.env.example`](.env.example).

| Variável | Para quê |
|---|---|
| `SECRET_KEY` | chave secreta do Django. **Sempre defina em produção** |
| `DEBUG` | `True` só em desenvolvimento local (padrão `False`) |
| `DATABASE_URL` | conexão com o banco. Se vazia, usa SQLite local |
| `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, `DJANGO_SUPERUSER_PASSWORD` | usuário admin criado no deploy quando há senha definida |

## Deploy (Render)

O `build.sh` instala as dependências, coleta os arquivos estáticos, roda as migrações e cria o admin se não existir nenhum. Aponte o comando de build do Render para ele, inicie o app com Gunicorn e defina as variáveis acima. O `static/css/output.css` compilado fica commitado de propósito, porque o build não roda o Tailwind.

## Estrutura do projeto

```text
url-shortner/
├── shortner/        # app de links: modelo, views (CRUD e redirecionamento), forms, templates, testes
├── users/           # app de contas: cadastro, login, logout, templates, testes
├── url_shortner/    # configurações e URLs do projeto Django
├── theme/input.css  # origem do Tailwind e DaisyUI
├── static/css/      # CSS compilado (output.css)
├── build.sh         # script de build usado no Render
└── manage.py
```

## Scripts (`package.json`)

| Comando | Descrição |
|---|---|
| `npm run dev` | inicia o servidor Django |
| `npm run dev:css` | compila o Tailwind em modo de observação |
| `npm run build:css` | compila e minifica o CSS para produção |
