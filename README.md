# C-3PO · Bot de Discord

Bot de protocolo em Python com um catálogo local de Star Wars e respostas em português. É formal, cauteloso, dado a calcular probabilidades e ligeiramente preocupado sempre que R2 se envolve.

## Conversando com o bot

- `/holocron pergunta:Quem é Ahsoka Tano?`
- `/holocron pergunta:Qual é a nave do Han Solo?`
- `@C-3PO O que aconteceu com Alderaan?`

A versão inicial reconhece nomes e apelidos no texto e retorna os resumos correspondentes, junto de links ao Databank. As respostas são fichas por entidade. Perguntas muito específicas, comparações e nomes fora do catálogo podem exigir consulta ao link. O catálogo funciona sem serviço de IA ou API de pesquisa.

Nos canais habilitados, uma mensagem sobre R2, probabilidades, hiperespaço, o Império ou etiqueta pode receber uma fala original adequada ao assunto. A chance é de 8% por mensagem elegível, com intervalo mínimo de cinco minutos entre intervenções no mesmo canal. Menções e comandos funcionam separadamente.

## Instalação

1. Crie uma aplicação chamada **C-3PO** no [Discord Developer Portal](https://discord.com/developers/applications). Na aba **Bot**, obtenha o token. Em **Installation**, configure a instalação no servidor com os escopos `bot` e `applications.commands`. Conceda **View Channels**, **Send Messages** e **Read Message History** nos canais desejados. Se for usá-lo em threads, conceda também **Send Messages in Threads**.
2. Com Python 3.10 ou superior, instale a dependência na pasta do projeto.

   ```sh
   python -m pip install -r requirements.txt
   ```

3. Defina `DISCORD_TOKEN` na sessão local. No PowerShell, use `$env:DISCORD_TOKEN = 'seu-token'`. No Bash, use `read -rs DISCORD_TOKEN; export DISCORD_TOKEN` e digite o token em seguida. Mantenha o token fora do repositório.
4. Use a imagem fornecida em `avatar.png`. Para aplicá-la ao perfil do bot, execute o comando abaixo uma vez. Se preferir, envie a imagem na aba **Bot** do portal.

   ```sh
   python bot.py --avatar
   ```

5. Inicie o bot com `python bot.py`. Para testar o comando rapidamente em um servidor, defina `DISCORD_GUILD_ID` com o ID dele antes de iniciar. Sem essa variável, o registro do comando é global.

### Ativar falas espontâneas

Na aba **Bot** da aplicação, habilite **Message Content Intent**. Defina `C3PO_CHANNEL_IDS` com os IDs dos canais autorizados, separados por vírgulas, e reinicie o bot. Para copiar um ID, ative o **Modo desenvolvedor** nas configurações do Discord e clique com o botão direito no canal. Com a variável vazia, o bot funciona por comando e menção.

## Arquivos

| Arquivo | Função |
| --- | --- |
| `bot.py` | Integração Discord, comando, menções, avatar e frequência das intervenções |
| `holocron.py` | Catálogo, busca por nomes e falas contextuais |
| `avatar.png` | Imagem fornecida para o perfil |
| `requirements.txt` | Dependência Python |
| `README.md` | Instalação e uso |

Projeto de fã para Discord, sem vínculo oficial com Star Wars.
