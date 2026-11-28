"""Catálogo local e regras de conversa do C-3PO."""
import random
import re
import unicodedata


# Nome, categoria, página no Databank, resumo e nomes alternativos.
CATALOGO = [
    ("C-3PO", "personagem", "c-3po", "Droide de protocolo montado por Anakin Skywalker em Tatooine. É especializado em etiqueta, tradução e relações entre humanos e ciborgues.", ("c3po", "threepio", "3po")),
    ("R2-D2", "personagem", "r2-d2", "Droide astromecânico que serviu Padmé Amidala e viajou com Anakin e Luke Skywalker. Levou os planos da Estrela da Morte e a mensagem de Leia para Obi-Wan.", ("r2d2", "artoo", "r2")),
    ("Darth Vader", "personagem", "darth-vader", "Anakin Skywalker tornou-se Darth Vader após aderir ao lado sombrio. Serviu ao Imperador Palpatine e, no fim, salvou Luke do próprio Imperador.", ("vader", "anakin", "anakin skywalker")),
    ("Luke Skywalker", "personagem", "luke-skywalker", "Criado em Tatooine, tornou-se Jedi após aprender com Obi-Wan e Yoda. Ajudou a destruir a primeira Estrela da Morte. É filho de Anakin e Padmé e irmão gêmeo de Leia.", ("luke",)),
    ("Leia Organa", "personagem", "leia-organa", "Princesa de Alderaan, liderou esforços da Aliança Rebelde contra o Império e, mais tarde, comandou a Resistência.", ("leia", "princesa leia", "general leia")),
    ("Han Solo", "personagem", "han-solo", "Contrabandista e piloto da Millennium Falcon. Ao lado de Chewbacca, passou a lutar pela Aliança Rebelde.", ("han",)),
    ("Chewbacca", "personagem", "chewbacca", "Wookiee de Kashyyyk e copiloto da Millennium Falcon. É amigo e parceiro de Han Solo.", ("chewie",)),
    ("Obi-Wan Kenobi", "personagem", "obi-wan-kenobi", "Mestre Jedi que treinou Anakin Skywalker e apresentou Luke aos caminhos da Força. Viveu em Tatooine sob o nome de Ben Kenobi.", ("obi wan", "kenobi", "ben kenobi", "obiwan")),
    ("Yoda", "personagem", "yoda", "Mestre Jedi que treinou gerações de aprendizes. Após a queda da Ordem, viveu em Dagobah, onde orientou Luke Skywalker.", ()),
    ("Padmé Amidala", "personagem", "padme-amidala", "Rainha e depois senadora de Naboo. Casou-se em segredo com Anakin e foi mãe de Luke e Leia.", ("padmé", "amidala")),
    ("Ahsoka Tano", "personagem", "ahsoka-tano", "Aprendiz de Anakin nas Guerras Clônicas. Deixou a Ordem Jedi e mais tarde auxiliou a resistência ao Império.", ("ahsoka",)),
    ("Palpatine", "personagem", "emperor-palpatine-darth-sidious", "Senador de Naboo que chegou a chanceler e declarou a criação do Império Galáctico. Em segredo, era o lorde Sith Darth Sidious.", ("sidious", "darth sidious", "imperador palpatine")),
    ("Millennium Falcon", "nave", "millennium-falcon", "Cargueiro leve YT-1300 modificado por seus donos. Ficou conhecida pelas missões de Han Solo e Chewbacca durante a guerra contra o Império.", ("falcon", "falcão do milênio")),
    ("X-wing", "nave", "x-wing-starfighter", "Caça estelar da Aliança Rebelde com asas que se abrem em X para combate. Luke pilotou um X-wing no ataque à primeira Estrela da Morte.", ("x wing", "xwing", "asa x", "t 65")),
    ("TIE Fighter", "nave", "tie-fighter", "Caça estelar imperial com motores iônicos gêmeos e painéis laterais característicos.", ("caça tie", "tie")),
    ("Star Destroyer", "nave", "imperial-star-destroyer", "Nave de guerra capital do Império, reconhecível pelo casco triangular. Pode transportar caças TIE e tropas.", ("destróier estelar", "destruidor estelar", "star destroyer imperial")),
    ("Estrela da Morte", "estação espacial", "death-star", "Estação de batalha imperial armada com um superlaser capaz de destruir planetas. A primeira destruiu Alderaan antes de ser destruída pela Rebelião.", ("death star",)),
    ("Tatooine", "planeta", "tatooine", "Planeta desértico com dois sóis. Foi o lar de Anakin na infância e o mundo onde Luke cresceu.", ("tatuíno",)),
    ("Alderaan", "planeta", "alderaan", "Mundo natal adotivo de Leia Organa, destruído pela primeira Estrela da Morte.", ("alderã",)),
    ("Naboo", "planeta", "naboo", "Mundo de origem de Padmé Amidala e Palpatine. É habitado por humanos e gungans.", ()),
    ("Coruscant", "planeta", "coruscant", "Planeta coberto por uma vasta cidade. Abrigava o Senado Galáctico e o Templo Jedi durante a República.", ()),
    ("Hoth", "planeta", "hoth", "Planeta gelado onde a Aliança Rebelde instalou a Base Eco, descoberta e atacada pelo Império.", ()),
    ("Dagobah", "planeta", "dagobah", "Mundo pantanoso onde Yoda se exilou e treinou Luke Skywalker.", ()),
    ("Kashyyyk", "planeta", "kashyyyk", "Mundo florestado de origem dos wookiees, incluindo Chewbacca.", ("kashyyk",)),
    ("Endor", "lua", "endor", "Nas histórias sobre os ewoks e a batalha contra a segunda Estrela da Morte, Endor costuma designar a lua florestal onde ficava o gerador de escudo imperial.", ("lua de endor", "lua florestal de endor")),
]

REACOES = [
    (("r2 d2", "r2d2", "artoo"), (
        "R2, por favor. Uma explicação em termos que os humanos compreendam.",
        "R2, eu conheço esse apito. Foi assim que começou o problema da última vez.",
    )),
    (("chance", "chances", "probabilidade", "probabilidades", "odds"), (
        "Posso calcular as chances, senhor. Posso também poupar os presentes do resultado.",
        "As probabilidades, receio, são bastante constrangedoras.",
    )),
    (("hiperespaco", "hiperdrive", "hiperpropulsor", "falcon"), (
        "Antes de saltarmos para o hiperespaço, alguém conferiu as coordenadas?",
        "Se o hiperpropulsor fizer aquele ruído novamente, gostaria de registrar minha objeção.",
    )),
    (("imperio", "stormtrooper", "stormtroopers", "vader", "estrela da morte"), (
        "Oh, céus. Sugiro uma retirada perfeitamente ordeira.",
        "Certamente podemos resolver isso com diplomacia. Temos uma rota de fuga, por precaução?",
    )),
    (("traduzir", "traducao", "etiqueta", "protocolo"), (
        "Se me permitem, relações entre humanos e ciborgues são justamente minha especialidade.",
        "Um pouco de etiqueta faria maravilhas por esta conversa, se me permitem.",
    )),
]


def normalizar(texto: str) -> str:
    sem_acentos = "".join(
        c for c in unicodedata.normalize("NFKD", texto.casefold())
        if not unicodedata.combining(c)
    )
    return " ".join(re.findall(r"[a-z0-9]+", sem_acentos))


def contem(texto_normalizado: str, termo: str) -> bool:
    return f" {normalizar(termo)} " in f" {texto_normalizado} "


def consultar(pergunta: str) -> str:
    texto = normalizar(pergunta)
    resultados = []
    for nome, categoria, pagina, resumo, aliases in CATALOGO:
        if any(contem(texto, termo) for termo in (nome, *aliases)):
            resultados.append(
                f"**{nome}** · {categoria}\n{resumo}\n"
                f"<https://www.starwars.com/databank/{pagina}>"
            )
    if not resultados:
        return ("Sinto muito, mas meus arquivos ainda estão incompletos. "
                "Experimente um nome como Ahsoka, Millennium Falcon ou Tatooine.")
    resposta = "Certamente. Consultei meus arquivos.\n\n" + "\n\n".join(resultados[:4])
    if len(resultados) > 4:
        resposta += "\n\nPosso consultar os outros nomes separadamente, se desejar."
    return resposta


def fala_contextual(mensagem: str) -> str | None:
    texto = normalizar(mensagem)
    opcoes = [
        fala
        for gatilhos, falas in REACOES
        if any(contem(texto, gatilho) for gatilho in gatilhos)
        for fala in falas
    ]
    return random.choice(opcoes) if opcoes else None
