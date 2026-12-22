#!/usr/bin/env python3
"""
Gera as figuras de Collatz da seção "Curiosidades matemáticas" (rascunho).

Origem e limite de autoria (22/12/2026):
- Rafael lembrava de um trabalho sobre Collatz, mas o que foi localizado
  foi apenas `Data_Science/Turtle/3n1_turtle.py`, contando iterações de
  3n+1 para n de 1 a 49, sem gráfico salvo e fora do repo Matematica.
- Estas figuras são NOVAS, geradas a partir da regra clássica, para ele
  aprovar, ajustar ou descartar. Não são reprodução de notebook dele.
- Regra: par -> n/2; ímpar -> 3n+1; parar ao chegar a 1.
  "Passos" = número de aplicações da regra até chegar a 1.
  Exemplo de conferência: n=27 leva 111 passos e atinge máximo 9.232.

Uso: python3 gerar_collatz.py
Saída: img/collatz_trajetorias.png e img/collatz_tempo_parada.png,
além de imprimir os recordistas de passos até o limite declarado.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PASTA_IMG = Path(__file__).resolve().parent / "img"
LIMITE = 100_000  # limite declarado do teste finito; não prova a conjectura


def trajetoria(n: int) -> list[int]:
    """Trajetória completa de n até 1, incluindo os dois extremos."""
    valores = [n]
    while valores[-1] != 1:
        atual = valores[-1]
        valores.append(atual // 2 if atual % 2 == 0 else 3 * atual + 1)
    return valores


def passos_e_maximo(limite: int) -> tuple[np.ndarray, np.ndarray]:
    """Passos até 1 e valor máximo da trajetória, para n = 1..limite.

    Força bruta declarada, sem memoização: com limite de 100 mil o custo
    é de poucos segundos e o código fica auditável linha a linha.
    """
    passos = np.zeros(limite + 1, dtype=int)
    maximos = np.zeros(limite + 1, dtype=np.int64)
    for n in range(1, limite + 1):
        traj = trajetoria(n)
        passos[n] = len(traj) - 1
        maximos[n] = max(traj)
    return passos, maximos


def gerar_trajetorias() -> None:
    """Trajetórias escolhidas em escala logarítmica: sobem antes de cair."""
    escolhidos = [27, 97, 871, 6_171, 77_031]
    fig, ax = plt.subplots(figsize=(10, 5.6))
    for n in escolhidos:
        traj = trajetoria(n)
        ax.plot(traj, lw=1.4, label=f"n = {n} ({len(traj) - 1} passos, máx. {max(traj):,})".replace(",", "."))
    ax.set_yscale("log")
    ax.set_xlabel("passo")
    ax.set_ylabel("valor (escala logarítmica)")
    ax.set_title("Collatz: trajetórias que sobem muito antes de cair a 1")
    ax.grid(True, which="major", alpha=0.25)
    ax.legend(fontsize=9)
    fig.tight_layout()
    fig.savefig(PASTA_IMG / "collatz_trajetorias.png", dpi=150)
    plt.close(fig)
    print("img/collatz_trajetorias.png")


def gerar_tempo_parada() -> None:
    """Dispersão n x passos até 100 mil, cor pela altura máxima."""
    passos, maximos = passos_e_maximo(LIMITE)
    n = np.arange(1, LIMITE + 1)

    # Recordistas: n cujo número de passos supera todos os anteriores.
    recordistas: list[int] = []
    recorde = -1
    for valor in n:
        if passos[valor] > recorde:
            recorde = int(passos[valor])
            recordistas.append(int(valor))
    print(f"limite={LIMITE}; maior passos={passos.max()} em n={int(passos.argmax())}")
    print("recordistas (n: passos):", ", ".join(f"{r}: {passos[r]}" for r in recordistas[-6:]))
    assert passos[27] == 111 and maximos[27] == 9_232  # conferência conhecida

    fig, ax = plt.subplots(figsize=(10, 5.6))
    dispersao = ax.scatter(
        n, passos[1:], s=2, c=np.log10(maximos[1:]), cmap="twilight_shifted",
        alpha=0.55, linewidths=0,
    )
    for r in (27, 871, 77_031):
        ax.annotate(
            f"n = {r}\n{passos[r]} passos",
            (r, passos[r]), textcoords="offset points", xytext=(8, -28) if r == 77_031 else (8, 8),
            fontsize=9, arrowprops={"arrowstyle": "-", "lw": 0.8},
        )
    ax.set_xlabel("valor inicial n")
    ax.set_ylabel("passos até chegar a 1")
    ax.set_title(f"Tempo de parada de Collatz para n de 1 a {LIMITE:,}".replace(",", "."))
    ax.set_ylim(-15, 375)
    ax.grid(True, alpha=0.25)
    barra = fig.colorbar(dispersao, ax=ax)
    barra.set_label("log10 do valor máximo da trajetória")
    fig.tight_layout()
    fig.savefig(PASTA_IMG / "collatz_tempo_parada.png", dpi=150)
    plt.close(fig)
    print("img/collatz_tempo_parada.png")


if __name__ == "__main__":
    PASTA_IMG.mkdir(parents=True, exist_ok=True)
    gerar_trajetorias()
    gerar_tempo_parada()
