"""Bot Discord C-3PO. Execute com python bot.py."""
import argparse
import asyncio
import os
import random
import re
import time
from pathlib import Path

import discord

from holocron import consultar, fala_contextual

AVATAR = Path(__file__).with_name("avatar.png")
INTERVALO_CANAL = 300
CHANCE_REACAO = 0.08


class C3PO(discord.Client):
    def __init__(self, canais: set[int], guilda_teste: int | None):
        intents = discord.Intents.default()
        intents.message_content = bool(canais)
        super().__init__(intents=intents, allowed_mentions=discord.AllowedMentions.none())
        self.tree = discord.app_commands.CommandTree(self)
        self.tree.command(name="holocron", description="Consulte os arquivos de Star Wars.")(
            self.holocron
        )
        self.canais = canais
        self.guilda_teste = guilda_teste
        self.ultima_reacao: dict[int, float] = {}

    async def setup_hook(self) -> None:
        if self.guilda_teste:
            guilda = discord.Object(id=self.guilda_teste)
            self.tree.copy_global_to(guild=guilda)
            await self.tree.sync(guild=guilda)
        else:
            await self.tree.sync()

    async def on_ready(self) -> None:
        print(f"{self.user} pronto para servir.", flush=True)

    @discord.app_commands.describe(pergunta="Nome ou pergunta, por exemplo: Quem é Ahsoka?")
    async def holocron(self, interaction: discord.Interaction, pergunta: str) -> None:
        await interaction.response.send_message(consultar(pergunta))

    async def on_message(self, mensagem: discord.Message) -> None:
        if mensagem.author.bot or mensagem.webhook_id is not None or self.user is None:
            return

        mencao = rf"<@!?{self.user.id}>"
        if re.search(mencao, mensagem.content):
            pergunta = re.sub(mencao, "", mensagem.content).strip()
            resposta = (
                consultar(pergunta) if pergunta
                else "C-3PO, relações humanas e ciborgues. Use /holocron ou pergunte por um nome, se desejar."
            )
            await mensagem.reply(resposta)
            return

        canal = mensagem.channel.id
        if mensagem.guild is None or canal not in self.canais:
            return
        agora = time.monotonic()
        if agora - self.ultima_reacao.get(canal, float("-inf")) < INTERVALO_CANAL:
            return
        if random.random() >= CHANCE_REACAO:
            return

        fala = fala_contextual(mensagem.content)
        if fala:
            self.ultima_reacao[canal] = agora
            await mensagem.reply(fala)


async def atualizar_avatar(token: str) -> None:
    async with discord.Client(intents=discord.Intents.none()) as cliente:
        await cliente.login(token)
        await cliente.user.edit(avatar=AVATAR.read_bytes())
        print("Avatar atualizado.")


def ler_id(valor: str) -> int:
    if not valor.isascii() or not valor.isdecimal() or not 0 < int(valor) < 2**64:
        raise ValueError("ID inválido")
    return int(valor)


def main() -> None:
    parser = argparse.ArgumentParser(description="Bot de protocolo C-3PO")
    parser.add_argument("--avatar", action="store_true", help="Atualiza o avatar e encerra.")
    args = parser.parse_args()
    token = os.getenv("DISCORD_TOKEN", "").strip()
    if not token:
        parser.error("Defina DISCORD_TOKEN no ambiente.")

    if args.avatar:
        asyncio.run(atualizar_avatar(token))
        return

    try:
        canais = {
            ler_id(valor.strip())
            for valor in os.getenv("C3PO_CHANNEL_IDS", "").split(",")
            if valor.strip()
        }
        id_guilda = os.getenv("DISCORD_GUILD_ID", "").strip()
        guilda_teste = ler_id(id_guilda) if id_guilda else None
    except ValueError:
        parser.error("Use IDs numéricos válidos em C3PO_CHANNEL_IDS e DISCORD_GUILD_ID.")

    C3PO(canais, guilda_teste).run(token)


if __name__ == "__main__":
    main()
