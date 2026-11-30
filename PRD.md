# Prompt inicial · Editor Social da Fisarmonica

## Mandato do agente de desenvolvimento

Implemente o Editor Social, um app web privado para a equipe transformar vídeos brutos e materiais de campanha em vídeos, capas e posts por meio de comandos em português. Entregue um fluxo em que uma pessoa pede a edição, confere a prévia, solicita ajustes e aprova a entrega ao Google Drive. Use este documento como especificação de execução.

Comece pela inspeção do diretório de trabalho, do PRD e da configuração existente. Reaproveite o que estiver válido. Localize, no computador do responsável, o design system da Fisarmonica e a configuração funcional do Hermes com o Heditor. Se o caminho estiver indisponível, peça apenas a informação necessária para localizá-lo. Preserve alterações existentes e mantenha credenciais fora do código. Use o repositório privado indicado pelo responsável, pedrocorreakords-sketch/editor-social, quando a etapa exigir versionamento. Deixe o commit e o push sob controle do responsável.

Use as especificações e o PRD aprovados nas etapas 1 e 2 como entrada. Cumpra as etapas 3, 4 e 5 dentro das cinco sprints da seção “Sequência de execução e aceite”. Preserve o escopo completo de vídeo e imagem. Quando uma ambiguidade mudar o comportamento do produto, explique a consequência e faça uma pergunta por vez.

## Etapa 3 do workflow · Execute o setup na abertura da Sprint 1

Prepare a pasta do projeto e o ambiente virtual Python. Instale as dependências da base Django, registre suas versões e inicialize o projeto a partir do template adotado. Se já houver uma base, confira seu funcionamento e complete o que faltar. Coloque o PRD aprovado na raiz como PRD.md. Separe a configuração local das credenciais e mantenha o exemplo de variáveis de ambiente atualizado.

Localize os arquivos oficiais do design system da Fisarmonica no computador do responsável. Integre os estilos e assets ao template base e confira o carregamento no navegador. Valide a configuração do Django, as migrações e a inicialização local. Registre os comandos e os resultados para reprodução. Nas sprints seguintes, reutilize esse ambiente.

## Etapa 4 do workflow · Execute o escopo da sprint atual

No início de cada sprint, identifique no PRD a entrega e o critério de aceite correspondentes. Implemente as funcionalidades, os ajustes e as correções dessa sprint. Mantenha o responsável informado sobre decisões e impedimentos e permita que ele acompanhe o trabalho. Teste o fluxo pela interface usada pela equipe antes de submetê-lo à revisão.

## Etapa 5 do workflow · Revise, corrija e encerre cada sprint

1. Revise o código e o resultado em relação ao PRD. Apresente as alterações, os passos para reproduzir o teste, o resultado observado e as pendências.
2. Submeta a entrega ao responsável. Se um teste falhar ou a revisão pedir ajustes, permaneça na mesma sprint. Aplique as correções ou incorpore as alterações manuais do responsável, execute os testes afetados e submeta a entrega a nova revisão. Repita até a aprovação explícita.
3. Após a aprovação, prepare o resumo das alterações e a mensagem de commit. O responsável mantém o controle do commit e do push. Execute essas operações apenas se ele as delegar explicitamente. Confirme o registro da versão aprovada no repositório antes de iniciar a sprint seguinte.

## 1. Acesso, campanha e interface

- Autentique pelo Google e valide o e-mail verificado contra a lista de autorizados. Aplique a autorização a projetos, comandos, arquivos e prévias. Permita que qualquer integrante autorizado edite, aprove, exporte e restaure qualquer projeto da equipe.
- Adote o design system oficial da Fisarmonica como padrão. Aplique seus componentes, cores, tipografia, ícones e estados. Use Pollo AI e ChatGPT como referências para a disposição das áreas. Consulte os materiais visuais no computador do responsável antes de definir a aparência.
- Coloque o chat no centro, o formulário inicial obrigatório junto ao chat, a lista expansível de campanhas e projetos à esquerda e o perfil circular no rodapé dessa barra. Mostre o mini-player de vídeo ou a prévia da imagem à direita.
- Solicite assunto, público e objetivo uma vez por campanha. Ao criar cada projeto, solicite tipo de peça, canais e proporções. Disponibilize Instagram, YouTube, site, TikTok e Threads e admita novos canais futuramente. Ofereça 9:16, 4:5, 1:1 e 16:9. Permita vários canais e várias proporções por projeto.
- Mantenha uma página de assets por campanha. Permita reutilizar logos, imagens, referências, efeitos, memes e outros elementos nos projetos dessa campanha.

## 2. Edição por comando

- Receba comandos em texto livre. Vincule cada pedido à revisão em uso, aos materiais indicados e às proporções afetadas. Aplique a edição e exiba a prévia diretamente. Reserve a confirmação da equipe para a exportação.
- Aceite um ou mais vídeos brutos no mesmo projeto. Permita indicar ordem, cortes, legendas, efeitos, inserção de assets por tempo e origens diferentes para imagem e áudio. Execute, por exemplo, “mantenha o áudio da fala e, aos 00:12, mostre o close das mãos do segundo arquivo”.
- Aceite referências internas, links de Reels, TikTok e YouTube e snapshots do próprio vídeo. Permita selecionar um frame pausando o mini-player e usando Usar este frame no chat, ou digitando o tempo no pedido. Vincule o instante à revisão e à proporção visualizadas. Se a mídia de um link estiver inacessível, identifique a referência no chat e permita nova tentativa.
- Para imagens, aceite um frame do vídeo ou materiais independentes. Permita compor com materiais fornecidos, gerar um elemento visual por IA ou combinar os dois, conforme o comando. Adapte as instruções do Heditor para composição, tipografia, enquadramento, logo e posição dos elementos.
- Permita revisar cada proporção pelo chat. Um ajuste solicitado para 9:16 deve preservar a edição das demais proporções. Atualize a tag Última edição por [nome] somente quando um ajuste for aplicado. Preserve a tag ao visualizar, aprovar ou exportar.

## 3. Aprovação, Drive e continuidade

- Exija confirmação de uma revisão de um projeto por vez. Deixe a pessoa escolher a proporção a enviar naquele momento. Preserve o estado das demais proporções. Permita que outra pessoa aprove a edição.
- Exporte vídeos em MP4 e imagens em PNG ou JPG. Envie a entrega aprovada à subpasta da campanha no Drive e reutilize essa subpasta nas exportações seguintes. Disponibilize o link para download. Encerre o fluxo na entrega ao Drive; a equipe fará a publicação nos canais.
- Preserve entregas anteriores. Para o mesmo projeto, proporção e formato, gere um arquivo e um link próprios para cada nova revisão aprovada, com versões sequenciais. Se houver nova tentativa de envio da mesma revisão, recupere a entrega existente.
- Guarde os brutos e os arquivos editáveis em uma pasta de trabalho do Drive separada das entregas. Conte 30 dias a partir do último ajuste aplicado. Ao vencer o prazo, arquive no Drive os materiais exclusivos do projeto. Preserve as entregas e os assets compartilhados da campanha.
- Ofereça restauração pelo app. Recupere materiais, comandos, composição e ajustes por proporção para que a equipe continue a editar o mesmo projeto.

## 4. Arquitetura e operação

| Componente | Instrução ao agente |
| --- | --- |
| Python e Django | Use Python e Django para sessões, acesso, interface, campanhas, projetos, revisões e entregas. Adote como base técnica Python 3.12, Django 5.2 LTS, django-allauth, Django Templates, HTMX e JavaScript para o player. |
| LangChain e LangGraph | Use LangChain para interpretar briefing, pedido e referências em um plano de edição. Use LangGraph para coordenar análise, planejamento, execução com Hermes e validação da prévia. |
| Hermes e Heditor | Integre o Hermes ao backend e dedique sua configuração exclusivamente à edição de vídeos e imagens. Restrinja suas ferramentas e arquivos ao trabalho em curso. Para vídeo, use as instruções do Heditor e valide a integração com HyperFrames e FFmpeg. Para imagem, use as instruções adaptadas, composição com Pillow e o provedor de geração validado. |
| Fila | Use Celery para processamento fora da requisição web. Adote Redis como broker de referência. Processe um vídeo por vez. Permita fechar o navegador e recuperar o estado do trabalho ao reabrir o projeto. |
| Dados | Use PostgreSQL como base de referência. Persista autoria, comando, revisão de origem, proporções, estado do trabalho, erros, tentativas e identificadores de arquivos do Drive. Use armazenamento temporário por trabalho durante a edição. |
| VPS | Planeje a implantação na Hostinger com 2 vCPUs e 8 GB de RAM, compartilhada com CRM FISA, Papermark e Hermes. Use Docker Compose como referência de isolamento. Identifique o processo que efetivamente renderiza e aplique os limites de CPU e memória a ele. Meça disco, pico de RAM e tempo até a prévia usando materiais representativos. |

Valide no ambiente a versão do Hermes, o modelo e sua autenticação, o provedor de imagens, a leitura de links por plataforma e as permissões das pastas do Drive. Diferencie o login Google da equipe da credencial usada pelo app para armazenar arquivos. Confirme acessos com operações reais e identifique dependências ainda indisponíveis.

Grave o pedido e o trabalho no banco antes de enfileirar. Ao concluir, valide o arquivo produzido, sua legibilidade, seu tipo e suas dimensões. Só então publique a prévia e atualize a revisão e a autoria. Preserve a revisão anterior em caso de falha. Detecte conflitos de edição sobre a mesma revisão e permita reaplicar o pedido sobre a versão atual. Antes de repetir uma exportação interrompida, confira se o arquivo já foi criado no Drive.

## 5. Sequência de execução e aceite

| Sprint | Critério para apresentar a entrega ao responsável |
| --- | --- |
| 1. Setup, acesso e campanhas | Apresente a validação da Etapa 3, com o PRD na raiz, o Django em execução e o design system oficial carregado. Entre com uma conta autorizada, preencha um briefing e crie um projeto de vídeo e outro de imagem. Abra ambos com uma segunda conta autorizada. Verifique o bloqueio de uma conta fora da lista, inclusive por link direto de prévia. Confira a interface com o design system oficial. |
| 2. Edição de vídeo | Use dois vídeos brutos. Preserve o áudio do primeiro e troque a imagem aos 00:12 pelo close do segundo. Peça uma legenda, confira o arquivo no mini-player e recupere a prévia após fechar e reabrir a tela. Verifique a tag de autoria. |
| 3. Referências e proporções | Aplique um asset interno e uma referência por link. Teste a resposta a um link inacessível. Use um snapshot do player e um tempo digitado. Ajuste a proporção 9:16 e confira que 16:9 mantém a composição anterior. |
| 4. Capas e posts | Crie uma capa de um frame e um post com materiais independentes. Insira o logo da campanha, gere um elemento visual quando solicitado e confira a prévia. Valide a saída em PNG e JPG. |
| 5. Entrega e restauração | Aprove com uma conta diferente da que editou. Envie apenas a proporção escolhida. Verifique v1 e v2 por links próprios e teste o reenvio da mesma revisão. Simule 30 dias sem ajustes, restaure o projeto pelo app e aplique outro comando. |

Considere o fluxo completo validado quando uma pessoa conseguir montar um Reel de dois brutos e criar uma capa, outra conseguir revisar e entregar ambos pelo Drive, e um projeto arquivado puder ser restaurado com as edições preservadas. Informe o que foi efetivamente testado e quais integrações ainda dependem de validação. Trate o horário de teste informado no planejamento (30/11/2026 às 16h, horário de Brasília) como meta sujeita à confirmação de viabilidade.
