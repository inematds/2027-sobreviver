#!/usr/bin/env python3
"""De usuário a gestor de IA: mapear, definir o pronto, conferir, registrar, trocar.

Só Python 3, sem rede e sem chave de API.
"""
import argparse
import csv
import datetime
import json
import re
import sys
from pathlib import Path


def numero(texto):
    """'1.234,56' -> 1234.56 (formato brasileiro)."""
    return float(texto.replace(".", "").replace(",", "."))


def classificar(linha):
    regra = linha["regra_clara"].strip().lower() == "s"
    confere = linha["da_para_conferir"].strip().lower() == "s"
    custo = linha["custo_do_erro"].strip().lower()
    if not regra:
        return "escreva a regra primeiro"
    if not confere:
        return "fica com você"
    if custo == "alto":
        return "IA faz, você aprova um por um"
    if custo == "medio":
        return "IA faz, você confere por amostra"
    return "IA faz, a conferência automática decide"


def mapa(caminho):
    with open(caminho, encoding="utf-8", newline="") as f:
        linhas = list(csv.DictReader(f))
    saida = []
    for linha in linhas:
        horas = int(linha["vezes_por_semana"]) * int(linha["minutos"]) / 60
        saida.append((horas, linha["processo"], classificar(linha)))
    return sorted(saida, reverse=True)


def conferir(criterios, texto):
    """Devolve a lista de falhas. Lista vazia = passou."""
    falhas = []
    baixo = texto.lower()
    for trecho in criterios.get("precisa_ter", []):
        if trecho.lower() not in baixo:
            falhas.append(f"faltou: {trecho}")
    for trecho in criterios.get("nao_pode_ter", []):
        if trecho.lower() in baixo:
            falhas.append(f"não podia ter: {trecho}")
    maximo = criterios.get("maximo_de_palavras")
    if maximo and len(texto.split()) > maximo:
        falhas.append(f"passou de {maximo} palavras ({len(texto.split())})")
    if criterios.get("conferir_soma"):
        itens = [numero(v) for v in re.findall(r"^\s*-.*?R\$\s*([\d.,]*\d)", texto, re.M)]
        totais = re.findall(r"^\s*total.*?R\$\s*([\d.,]*\d)", texto, re.M | re.I)
        if not itens or not totais:
            falhas.append("soma: não achei itens ('- ... R$') e a linha 'Total: R$'")
        elif abs(sum(itens) - numero(totais[-1])) > 0.005:
            falhas.append(f"soma errada: itens dão {sum(itens):.2f}, total diz {numero(totais[-1]):.2f}")
    return falhas


def ler_criterios(caminho):
    criterios = json.loads(Path(caminho).read_text(encoding="utf-8"))
    conhecidas = {"precisa_ter", "nao_pode_ter", "maximo_de_palavras", "conferir_soma"}
    estranhas = set(criterios) - conhecidas
    if estranhas:
        raise ValueError(f"critério desconhecido: {', '.join(sorted(estranhas))}")
    if not any(criterios.get(c) for c in conhecidas):
        raise ValueError("nenhum critério definido: sem critério nada é conferido")
    return criterios


def registrar(arquivo, o_que, correcao):
    arquivo = Path(arquivo)
    if not arquivo.exists():
        arquivo.write_text("# Falhas\n\n| data | o que falhou | correção |\n|---|---|---|\n", encoding="utf-8")
    limpo = [t.replace("|", "/").replace("\n", " ") for t in (o_que, correcao)]
    with arquivo.open("a", encoding="utf-8") as f:
        f.write(f"| {datetime.date.today().isoformat()} | {limpo[0]} | {limpo[1]} |\n")


def main(argv=None):
    p = argparse.ArgumentParser(description="De usuário a gestor de IA")
    sub = p.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("mapa", help="o que delegar primeiro")
    m.add_argument("csv")
    c = sub.add_parser("conferir", help="a entrega passou?")
    c.add_argument("criterios")
    c.add_argument("resposta")
    f = sub.add_parser("falha", help="anota um erro e a correção")
    f.add_argument("o_que")
    f.add_argument("--correcao", required=True)
    f.add_argument("--arquivo", default="falhas.md")
    t = sub.add_parser("troca", help="compara respostas de fornecedores diferentes")
    t.add_argument("criterios")
    t.add_argument("respostas", nargs="+")
    a = p.parse_args(argv)

    try:
        if a.cmd == "mapa":
            for horas, nome, destino in mapa(a.csv):
                print(f"{horas:5.1f} h/semana  {nome}: {destino}")
            return 0
        if a.cmd == "falha":
            registrar(a.arquivo, a.o_que, a.correcao)
            print(f"anotado em {a.arquivo}")
            return 0
        criterios = ler_criterios(a.criterios)
        caminhos = [a.resposta] if a.cmd == "conferir" else a.respostas
        passaram = 0
        for caminho in caminhos:
            falhas = conferir(criterios, Path(caminho).read_text(encoding="utf-8"))
            passaram += not falhas
            print(f"{'PASSOU ' if not falhas else 'REPROVOU'}  {caminho}")
            for item in falhas:
                print(f"    {item}")
        if a.cmd == "conferir":
            return 0 if passaram else 1
        print(f"{passaram} de {len(caminhos)} passaram nos mesmos critérios")
        return 0 if passaram else 1
    except (OSError, ValueError, KeyError) as erro:
        print(f"erro: {erro}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
