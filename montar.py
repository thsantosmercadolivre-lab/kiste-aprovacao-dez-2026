# -*- coding: utf-8 -*-
"""Monta a vitrine de aprovação (dez/2026): copia as peças em JPG, gera dados.js. Rodar da raiz do projeto: python vitrine-dez-2026/montar.py"""
import json, re, shutil, subprocess
from pathlib import Path
from PIL import Image

R = Path(__file__).resolve().parents[1]
V = R / "vitrine-dez-2026"
P = V / "pecas"
shutil.rmtree(P, ignore_errors=True); P.mkdir(); shutil.copy(R / "marca/kiste-branco.png", P / "logo.png")

def legenda_md(f):
    t = f.read_text(encoding="utf-8")
    return t.split("## Legenda", 1)[1].strip() if "## Legenda" in t else ""

def jpg(src, dst):
    Image.open(src).convert("RGB").save(dst, quality=86, optimize=True)

pecas = []
CARR = [
    ("K-contemplado-daniel", "Depoimento · Daniel: 15 cartas, 2 contempladas", "Depoimento"),
    ("L-contemplado-bruno", "Depoimento · Bruno: carta de imóvel com 38%", "Depoimento"),
    ("O-rafael-guardar-dinheiro", "O Rafael ia guardar dinheiro", "Carrossel"),
    ("P-mesma-casa-duas-contas", "Mesma casa. Duas contas.", "Carrossel"),
    ("Q-cinco-jeitos-contemplado", "Cinco jeitos de ser contemplado", "Carrossel"),
    ("R-foi-contemplado-e-agora", "Foi contemplado. E agora?", "Carrossel"),
    ("S-parcela-aumentou", "Sua parcela aumentou? Calma.", "Carrossel"),
    ("T-mes-certo-lance", "Existe mês certo pra dar lance?", "Carrossel"),
    ("U-antes-de-assinar", "Antes de assinar, lê isso aqui", "Carrossel"),
    ("V-tres-sinais", "Três sinais de que é hora", "Carrossel"),
]
for pasta, titulo, tipo in CARR:
    src = R / "carrosseis" / pasta; dst = P / pasta; dst.mkdir()
    slides = []
    for png in sorted(src.glob("slide-*.png")):
        n = png.stem; mp4 = src / f"{n}.mp4"
        jpg(png, dst / f"{n}.jpg")
        if mp4.exists():
            shutil.copy(mp4, dst / f"{n}.mp4"); slides.append({"img": f"pecas/{pasta}/{n}.jpg", "video": f"pecas/{pasta}/{n}.mp4"})
        else:
            slides.append({"img": f"pecas/{pasta}/{n}.jpg"})
    pecas.append({"id": pasta, "codigo": pasta[0], "titulo": titulo, "tipo": tipo, "slides": slides, "legenda": legenda_md(src / "LEGENDA.md")})

est = R / "estaticos" / "dez-2026"; (P / "estaticos").mkdir()
leg = est.joinpath("LEGENDAS.md").read_text(encoding="utf-8")
for i, png in enumerate(sorted(est.glob("e*.png")), 1):
    jpg(png, P / "estaticos" / f"{png.stem}.jpg")
    m = re.search(rf"### {png.stem}\.png\n\*\*Arte:\*\* (.+?)\n\n```\n(.+?)```", leg, re.S)
    pecas.append({"id": png.stem, "codigo": f"E{i}", "titulo": m.group(1), "tipo": "Estático",
                  "slides": [{"img": f"pecas/estaticos/{png.stem}.jpg"}], "legenda": m.group(2).strip()})

(V / "dados.js").write_text("window.PECAS = " + json.dumps(pecas, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print(len(pecas), "peças")
