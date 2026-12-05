#!/usr/bin/env python3
"""Valida um marca.json: formato, hex, logo existente e contraste dos pares principais.

Uso:  python3 validar_marca.py [caminho/do/marca.json]
Sem argumento: usa MARCA_CONFIG ou $PROJETO_RAIZ/marca.json (padrão: diretório atual).
Sai com código 1 se houver erro (aviso não reprova).
"""
import json, os, re, sys
from pathlib import Path

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
OBRIG = ("primaria", "secundaria", "destaque", "fundo", "texto")


def lum(h):
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]


def contraste(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    if len(sys.argv) > 1:
        caminho = Path(sys.argv[1])
    else:
        raiz = Path(os.environ.get("PROJETO_RAIZ") or Path.cwd())
        caminho = Path(os.environ.get("MARCA_CONFIG") or raiz / "marca.json")
    erros, avisos = [], []
    if not caminho.is_file():
        print(f"erro: {caminho} não existe. Modelo: references/marca.exemplo.json")
        return 1
    try:
        m = json.loads(caminho.read_text(encoding="utf-8"))
    except ValueError as e:
        print(f"erro: JSON inválido ({e})")
        return 1

    for k in ("nome", "site"):
        if not m.get(k):
            avisos.append(f"campo '{k}' ausente")
    cores = m.get("cores") or {}
    for k in OBRIG:
        v = cores.get(k)
        if not v:
            erros.append(f"cores.{k} ausente")
        elif not HEX.match(v):
            erros.append(f"cores.{k} = {v!r} não é hex de 6 dígitos (#RRGGBB)")
    for i, v in enumerate(cores.get("apoio") or []):
        if not (isinstance(v, str) and HEX.match(v)):
            erros.append(f"cores.apoio[{i}] = {v!r} inválido")
    fontes = m.get("fontes") or {}
    for k in ("titulo", "texto"):
        if not fontes.get(k):
            avisos.append(f"fontes.{k} ausente (a skill usará Inter)")
    logo = m.get("logo") or {}
    for k in ("claro", "escuro"):
        if not logo.get(k):
            avisos.append(f"logo.{k} não declarado (as peças usarão o nome da marca em texto)")
        elif not (caminho.parent / logo[k]).is_file():
            avisos.append(f"logo.{k} = {logo[k]} não existe ao lado do marca.json (caminho relativo ao marca.json)")

    if not erros:
        pares = [("texto × fundo", cores["texto"], cores["fundo"], 4.5),
                 ("primária × fundo", cores["primaria"], cores["fundo"], 3.0),
                 ("branco × primária (botão)", "#FFFFFF", cores["primaria"], 4.5),
                 ("branco × secundária", "#FFFFFF", cores["secundaria"], 4.5),
                 ("primária × secundária (fundo escuro)", cores["primaria"], cores["secundaria"], 3.0)]
        print(f"{caminho}")
        for nome, a, b, minimo in pares:
            r = contraste(a, b)
            marca = "ok " if r >= minimo else "AVISO"
            if r < minimo:
                avisos.append(f"contraste {nome}: {r:.2f}:1 (mínimo {minimo}:1) — defina variante clara/escura")
            print(f"  {marca}  {nome:38} {r:5.2f}:1  (mín. {minimo}:1)")
    for a in avisos:
        print("aviso:", a)
    for e in erros:
        print("erro:", e)
    print(f"{len(erros)} erro(s), {len(avisos)} aviso(s)")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
