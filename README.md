# Editor Social · Fisarmonica

App privado da equipe. A especificação e os critérios de aceite estão em [PRD.md](PRD.md).

## Ambiente local (Windows / Git Bash)

```bash
uv python install 3.12
uv venv --python 3.12
uv pip sync --python .venv/Scripts/python.exe requirements.lock
cp .env.example .env
```

Defina `DJANGO_SECRET_KEY` em `.env` com um valor aleatório privado. Para gerar um valor local: `.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_urlsafe(64))'`. Não versione `.env` nem compartilhe chaves no chat. SQLite é o padrão apenas com `DJANGO_DEBUG=1` sem configuração PostgreSQL. Preencha as variáveis `POSTGRES_*` para usar PostgreSQL; com debug desligado ele é obrigatório.

```bash
.venv/Scripts/python.exe manage.py check
.venv/Scripts/python.exe manage.py migrate --noinput
.venv/Scripts/python.exe manage.py makemigrations --check --dry-run
.venv/Scripts/python.exe manage.py test
.venv/Scripts/python.exe manage.py runserver 127.0.0.1:8765 --noreload
```

Abra http://127.0.0.1:8765/. O servidor de desenvolvimento deve ficar restrito ao loopback. Os testes validam as regras de acesso com identidades de teste sem contatar o Google. A logo local e as cores vêm do material de design da Fisarmonica; a regra de uso do guia reserva `#25D366` para ações primárias. As fontes de referência são Lato e Oswald (fallback no CSS).

## Login Google para o aceite da Sprint 1

Use um cliente OAuth do tipo aplicativo Web, com o URI de redirecionamento exato `http://127.0.0.1:8765/contas/google/login/callback/`. Se o cliente estiver em modo de teste, adicione no Google as três contas de teste, inclusive a conta que será bloqueada pelo app. Preencha `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET` e `EDITOR_ALLOWED_EMAILS` em `.env`. A lista do Editor Social deve conter apenas as duas contas autorizadas. Reinicie o servidor após editar a configuração. As credenciais do Drive não são necessárias nesta sprint.

Checklist: conta autorizada A cria campanha e projetos de vídeo e imagem; conta autorizada B abre ambos; conta C recebe bloqueio no login e não acessa projetos por link direto. A rota de prévia já exige autorização, mas arquivos de prévia só serão produzidos nas etapas de edição.

## Verificações executadas

- Python 3.12.13 e Django 5.2.19; dependências fixadas em `requirements.lock`.
- `check`, `migrate` e `makemigrations --check --dry-run` passaram com SQLite local.
- Quatro testes passaram: briefing obrigatório; criação e acesso compartilhado aos dois tipos de projeto; bloqueio da URL de prévia; validação Google simulada de e-mail verificado e lista de autorizados.
- O navegador abriu a página de entrada por HTTP local, carregou a logo e aplicou a cor de fundo do design system. Uma conta autorizada concluiu o login real e criou um projeto de vídeo e um de imagem; as gravações foram verificadas no banco local. Testes com outras contas reais e validação do PostgreSQL ficam em aberto.
- Nenhuma alteração feita na VPS. Nenhum commit ou push.
