#!/usr/bin/env python3
"""
Gera as superfícies 3D da página "Um segmento aleatório no quadrado".

Origem: notebook Seg_lin_proba.ipynb, de Rafael de Jesus Silva Monteiro
(repositório Matematica). Lá, depois de reduzir a integral quádrupla à
integral dupla

    I = ∫_{-1}^{1} ∫_{-1}^{1} (1 - |x|)(1 - |y|) √(x² + y²) dx dy,

o notebook embute duas imagens da superfície do integrando para mostrar
que a função é simétrica em relação à origem (e, no primeiro quadrante,
em relação à bissetriz y = x). É essa simetria que autoriza integrar só
na cunha 0 ≤ θ ≤ π/4 e multiplicar por 8.

O que foi refeito nesta versão (22/12/2026), sem mudar a matemática:
1. As duas imagens embutidas no notebook foram regeradas a partir da
   fórmula do integrando, porque no notebook elas são PNGs colados no
   markdown, sem o código que as gerou. Os ângulos de vista são novos.
2. Paleta "twilight_shifted", a mesma dos fractais da seção
   Curiosidades matemáticas (gerar_graficos.py).
3. Figura 1: superfície completa em [-1, 1] × [-1, 1], para ver a
   simetria em relação à origem: f(-x, -y) = f(x, y).
4. Figura 2: só o primeiro quadrante [0, 1] × [0, 1], com a bissetriz
   y = x destacada no plano da base e a cunha θ ∈ [0, π/4] sombreada,
   que é o domínio efetivamente integrado antes de multiplicar por 8.

Uso: python3 gerar_segmento_3d.py
Saída: arquivos PNG em img/, ao lado deste script.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

PASTA_IMG = Path(__file__).resolve().parent / "img"
CMAP = "twilight_shifted"  # mesma paleta dos fractais da seção


def integrando(x: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Integrando da integral dupla do notebook: (1-|x|)(1-|y|)√(x²+y²)."""
    return (1 - np.abs(x)) * (1 - np.abs(y)) * np.sqrt(x**2 + y**2)


def grade(inicio: float, fim: float, n: int = 220):
    """Grade regular quadrada em [inicio, fim] × [inicio, fim]."""
    eixo = np.linspace(inicio, fim, n)
    return np.meshgrid(eixo, eixo)


def superficie_completa() -> None:
    """Figura 1: integrando em [-1, 1]², simetria em relação à origem."""
    x, y = grade(-1.0, 1.0)
    z = integrando(x, y)

    fig = plt.figure(figsize=(9, 6.5))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(x, y, z, cmap=CMAP, linewidth=0, antialiased=True)
    # Eixos do plano da base, para marcar a origem da simetria.
    ax.plot([-1, 1], [0, 0], [0, 0], color="black", lw=0.8)
    ax.plot([0, 0], [-1, 1], [0, 0], color="black", lw=0.8)
    ax.set_xlabel("x = ΔX")
    ax.set_ylabel("y = ΔY")
    ax.set_zlabel("(1−|x|)(1−|y|)√(x²+y²)")
    ax.set_title("O integrando em [−1, 1] × [−1, 1]: simétrico em relação à origem")
    ax.view_init(elev=32, azim=-52)
    fig.tight_layout()
    fig.savefig(PASTA_IMG / "segmento_quadrado_superficie_3d.png", dpi=150)
    plt.close(fig)
    print("img/segmento_quadrado_superficie_3d.png")


def superficie_primeiro_quadrante() -> None:
    """Figura 2: primeiro quadrante, bissetriz y = x e cunha θ ≤ π/4."""
    x, y = grade(0.0, 1.0)
    z = integrando(x, y)

    fig = plt.figure(figsize=(9, 6.5))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot_surface(x, y, z, cmap=CMAP, linewidth=0, antialiased=True)

    # Cunha 0 ≤ θ ≤ π/4 no plano da base: triângulo (0,0)-(1,0)-(1,1).
    # É o domínio integrado em coordenadas polares; o fator 8 repõe o resto.
    cunha = Poly3DCollection(
        [[(0, 0, 0), (1, 0, 0), (1, 1, 0)]],
        facecolor="#14532d",  # verde de destaque do site
        alpha=0.28,
        edgecolor="none",
    )
    ax.add_collection3d(cunha)
    # Bissetriz y = x na base e sobre a superfície.
    t = np.linspace(0, 1, 200)
    ax.plot(t, t, np.zeros_like(t), color="black", lw=1.4, label="bissetriz y = x")
    ax.plot(t, t, integrando(t, t), color="black", lw=1.2, ls="--")

    ax.set_xlabel("x = ΔX")
    ax.set_ylabel("y = ΔY")
    ax.set_zlabel("(1−x)(1−y)√(x²+y²)")
    ax.set_title("Primeiro quadrante: simetria na bissetriz e a cunha 0 ≤ θ ≤ π/4")
    ax.view_init(elev=30, azim=-58)
    ax.legend(loc="upper left", fontsize=9)
    fig.tight_layout()
    fig.savefig(PASTA_IMG / "segmento_quadrado_cunha_3d.png", dpi=150)
    plt.close(fig)
    print("img/segmento_quadrado_cunha_3d.png")


if __name__ == "__main__":
    PASTA_IMG.mkdir(parents=True, exist_ok=True)
    superficie_completa()
    superficie_primeiro_quadrante()
