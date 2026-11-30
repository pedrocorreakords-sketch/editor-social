# Sprint 1 — Setup, acesso e campanhas

## Revisão

Entrega local aprovada explicitamente pelo responsável, com as pendências abaixo. A aprovação não autoriza commit ou push, nem dispensa a confirmação de registro no repositório privado antes da Sprint 2.

## Alterações

- Base Django 5.2 LTS em Python 3.12, dependências fixadas, PRD na raiz e configuração local separada de credenciais.
- Login com Google e lista de e-mails autorizados, com verificação de acesso inclusive na rota de prévia.
- Interface baseada no design system da Fisarmonica, briefing obrigatório, campanhas e projetos de vídeo ou imagem com seleção de múltiplos canais e proporções.

## Evidências e pendências

- `manage.py check`, aplicação das migrações SQLite, verificação de migrações e quatro testes automatizados passaram. Os passos de reprodução estão no README.
- O navegador carregou o CSS, a logo e a fonte Lato. Uma conta autorizada entrou com Google e criou um projeto de vídeo e um de imagem em campanhas diferentes. O vínculo Google verificado e os dois tipos de projeto foram confirmados no banco local.
- Acesso por uma segunda conta autorizada e bloqueio de contas fora da lista passaram em testes automatizados com identidades simuladas. Testes com outras contas reais foram adiados a pedido do responsável.
- PostgreSQL e a publicação da versão no repositório privado ainda não foram verificados. Nenhum commit, push ou deploy foi feito.

## Mensagem de commit sugerida

`feat: iniciar Editor Social com login Google e campanhas`
