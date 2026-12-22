#!/usr/bin/env python3
"""
Gera os gráficos PNG da seção "Curiosidades matemáticas" do site nichado.

Origem (trabalho original de Rafael de Jesus Silva Monteiro):
- fract_julia.ipynb  (conjuntos de Julia e de Mandelbrot z^2 + c e z^3 + c)
- Seg_lin_proba.ipynb (comprimento médio de segmento aleatório no quadrado
  de lado 1; constante de Robbins)
Repositório: https://github.com/rafaeldjsm/Matematica

O que foi refeito nesta versão (22/12/2026), sem mudar a matemática:
1. As recorrências são exatamente as dos notebooks:
   - Julia: z <- z*z + c, contando iterações enquanto |z| <= 4, até 200.
     (No notebook, o parâmetro mxint é ignorado pela função Julia, que usa
     200 fixo no while; aqui o teto de 200 é explícito e igual ao efetivo.)
   - Mandelbrot: z0 = 0, z <- z**2 + c (e a variante z**3 + c), contando
     enquanto |z| <= 2, até 200 iterações.
   - Segmento: dois pontos uniformes independentes no quadrado [0,1]x[0,1],
     n = 100000, como no notebook.
2. A contagem de escape foi vetorizada com numpy (o notebook usa
   np.vectorize sobre grade 1000x1000); o resultado numérico é o mesmo.
3. Resolução maior e origin="lower" no imshow: no notebook o imshow padrão
   (origin="upper") inverte visualmente o eixo imaginário. Aqui o eixo
   imaginário cresce para cima, como manda a convenção do plano complexo.
4. Mapa de cores mantido: "twilight_shifted", como no notebook. A cor,
   porém, é mapeada pela raiz quadrada da contagem de escape (no notebook
   é linear): sem isso, quase todo o exterior do Mandelbrot escapa em
   menos de 10 iterações e a figura fica quase toda escura, escondendo a
   fronteira. A contagem em si não muda; muda só a escala de cor.
5. Na simulação do segmento foi fixada uma semente (20261222) para
   reprodutibilidade; o notebook original não fixa semente. A média
   simulada, portanto, difere na terceira casa da saída registrada lá
   (0,5217411197895963), sem mudar a conclusão.
6. O histograma da diferença usa ΔX = x1 - x0 (diferença entre as abscissas
   dos dois pontos). No notebook o histograma é de abs(x0 - y0); como são
   duas uniformes independentes, a distribuição é a mesma triangular.

Uso: python3 gerar_graficos.py
Saída: arquivos PNG em img/, ao lado deste script.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PASTA_IMG = Path(__file__).resolve().parent / "img"
CMAP = "twilight_shifted"  # mesmo mapa de cores dos notebooks originais


def contagem_escape_julia(z0: np.ndarray, c: complex, teto: int = 200) -> np.ndarray:
    """Replica Julia(z, c) do notebook: conta enquanto |z| <= 4, até o teto."""
    z = z0.astype(complex).copy()
    contagem = np.zeros(z.shape, dtype=int)
    ativos = np.ones(z.shape, dtype=bool)
    for _ in range(teto):
        # Mesma ordem do while original: testa |z|, incrementa, atualiza z.
        ativos &= np.abs(z) <= 4
        if not ativos.any():
            break
        contagem[ativos] += 1
        z[ativos] = z[ativos] * z[ativos] + c
    return contagem


def contagem_escape_mandelbrot(c_grade: np.ndarray, expoente: int, teto: int = 200) -> np.ndarray:
    """Replica is_stable/is_stable3: z0 = 0, conta enquanto |z| <= 2."""
    z = np.zeros_like(c_grade, dtype=complex)
    contagem = np.zeros(c_grade.shape, dtype=int)
    ativos = np.ones(c_grade.shape, dtype=bool)
    for _ in range(teto):
        ativos &= np.abs(z) <= 2
        if not ativos.any():
            break
        contagem[ativos] += 1
        z[ativos] = z[ativos] ** expoente + c_grade[ativos]
    return contagem


def grade_complexa(x0: float, xf: float, y0: float, yf: float, nx: int, ny: int) -> np.ndarray:
    """Grade complexa com linhas = parte imaginária, colunas = parte real."""
    x = np.linspace(x0, xf, nx)
    y = np.linspace(y0, yf, ny)
    return x[np.newaxis, :] + 1j * y[:, np.newaxis]


def salvar_fractal(contagem: np.ndarray, extensao: tuple, titulo: str, arquivo: str) -> None:
    """Salva o mapa de contagem de escape como PNG com eixos Re/Im."""
    largura = 10
    altura = largura * (extensao[3] - extensao[2]) / (extensao[1] - extensao[0])
    fig, ax = plt.subplots(figsize=(largura, max(altura, 2.6)))
    ax.imshow(
        np.sqrt(contagem),  # escala de cor; ver docstring, item 4
        extent=extensao,
        cmap=CMAP,
        origin="lower",  # notebook usa o padrão "upper"; ver docstring, item 3
        interpolation="nearest",
        aspect="equal",
    )
    ax.set_xlabel("Re")
    ax.set_ylabel("Im")
    ax.set_title(titulo)
    fig.tight_layout()
    fig.savefig(PASTA_IMG / arquivo, dpi=150)
    plt.close(fig)
    print(f"img/{arquivo}")


def gerar_julia() -> None:
    """Conjuntos de Julia com os mesmos valores de c do notebook."""
    casos = [
        # (c, x0, xf, y0, yf, título, arquivo) — c e janelas do notebook.
        (-0.06 + 0.67j, -1.5, 1.5, -1.0, 1.0,
         "Conjunto de Julia, c = -0,06 + 0,67i", "julia_c_menos_0_06_mais_0_67j.png"),
        (-1 + 0j, -2.0, 2.0, -1.5, 1.5,
         "Conjunto de Julia, c = -1", "julia_c_menos_1.png"),
        (-1.755 + 0j, -2.0, 2.0, -0.5, 0.5,
         "Conjunto de Julia (avião), c = -1,755", "julia_aviao_c_menos_1_755.png"),
        (-0.4 + 0.6j, -2.0, 2.0, -1.5, 1.5,
         "Conjunto de Julia, c = -0,4 + 0,6i", "julia_c_menos_0_4_mais_0_6j.png"),
        (-0.8 + 0.156j, -2.0, 2.0, -1.5, 1.5,
         "Conjunto de Julia, c = -0,8 + 0,156i", "julia_c_menos_0_8_mais_0_156j.png"),
        (0.285 + 0.01j, -2.0, 2.0, -1.5, 1.5,
         "Conjunto de Julia, c = 0,285 + 0,01i", "julia_c_0_285_mais_0_01j.png"),
    ]
    for c, x0, xf, y0, yf, titulo, arquivo in casos:
        nx = 1400
        ny = max(int(nx * (yf - y0) / (xf - x0)), 200)
        contagem = contagem_escape_julia(grade_complexa(x0, xf, y0, yf, nx, ny), c)
        salvar_fractal(contagem, (x0, xf, y0, yf), titulo, arquivo)


def gerar_mandelbrot() -> None:
    """Mandelbrot z^2 + c e a variante z^3 + c, janela do notebook."""
    x0, xf, y0, yf = -2.0, 2.0, -1.5, 1.5
    grade = grade_complexa(x0, xf, y0, yf, 1600, 1200)
    salvar_fractal(
        contagem_escape_mandelbrot(grade, expoente=2),
        (x0, xf, y0, yf),
        "Conjunto de Mandelbrot, z ← z² + c",
        "mandelbrot_z2.png",
    )
    salvar_fractal(
        contagem_escape_mandelbrot(grade, expoente=3),
        (x0, xf, y0, yf),
        "Variante cúbica, z ← z³ + c",
        "mandelbrot_z3.png",
    )


def gerar_segmento() -> None:
    """Segmento aleatório no quadrado de lado 1 (Seg_lin_proba.ipynb)."""
    rng = np.random.default_rng(20261222)  # semente nova; ver docstring, item 5
    n = 100_000  # mesmo n do notebook
    x0, y0, x1, y1 = (rng.random(n) for _ in range(4))
    comprimentos = np.sqrt((x0 - x1) ** 2 + (y0 - y1) ** 2)
    media_simulada = comprimentos.mean()
    # Solução analítica do notebook: (2 + √2 + 5·ln(√2 + 1)) / 15.
    media_analitica = (2 + np.sqrt(2) + 5 * np.log(np.sqrt(2) + 1)) / 15
    print(f"segmento: média simulada = {media_simulada:.15f}")
    print(f"segmento: média analítica = {media_analitica:.15f}")

    # Figura 1: amostra de segmentos dentro do quadrado (ilustração nova,
    # a partir do mesmo sorteio da simulação).
    fig, ax = plt.subplots(figsize=(7, 7))
    amostra = 300
    for i in range(amostra):
        ax.plot([x0[i], x1[i]], [y0[i], y1[i]], lw=0.6, alpha=0.45)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_aspect("equal")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title(f"{amostra} segmentos aleatórios no quadrado de lado 1")
    fig.tight_layout()
    fig.savefig(PASTA_IMG / "segmento_quadrado_segmentos.png", dpi=150)
    plt.close(fig)
    print("img/segmento_quadrado_segmentos.png")

    # Figura 2: distribuição dos comprimentos e a distribuição triangular
    # da diferença ΔX (o "pulo do gato" do notebook).
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    axs[0].hist(comprimentos, bins=60, density=True, alpha=0.75)
    axs[0].axvline(media_simulada, color="tab:red", lw=1.6,
                   label=f"média simulada = {media_simulada:.6f}")
    axs[0].axvline(media_analitica, color="black", lw=1.6, ls="--",
                   label=f"média analítica = {media_analitica:.6f}")
    axs[0].set_xlabel("comprimento do segmento")
    axs[0].set_ylabel("densidade")
    axs[0].set_title(f"Distribuição do comprimento (n = {n})")
    axs[0].legend(fontsize=8)

    delta_x = x1 - x0
    axs[1].hist(delta_x, bins=60, density=True, alpha=0.75, label="ΔX simulado")
    t = np.linspace(-1, 1, 400)
    axs[1].plot(t, 1 - np.abs(t), color="black", lw=1.8,
                label="densidade triangular 1 − |t|")
    axs[1].set_xlabel("ΔX = x₁ − x₀")
    axs[1].set_ylabel("densidade")
    axs[1].set_title("Diferença de duas uniformes: triangular")
    axs[1].legend(fontsize=8)

    fig.tight_layout()
    fig.savefig(PASTA_IMG / "segmento_quadrado_distribuicoes.png", dpi=150)
    plt.close(fig)
    print("img/segmento_quadrado_distribuicoes.png")


if __name__ == "__main__":
    PASTA_IMG.mkdir(parents=True, exist_ok=True)
    gerar_julia()
    gerar_mandelbrot()
    gerar_segmento()
