# -*- coding: utf-8 -*-
"""Figuras del Apéndice A: Repaso de números complejos.
Ejecutar: python3 figuras_apA.py"""
from estilo_libro import *


def plano(ax, lim=4.6):
    ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim); ax.set_aspect("equal")
    ejes_cero(ax); ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("eje real"); ax.set_ylabel("eje imaginario")


def rectangular_polar():
    fig, axs = figura(1, 2, alto=3.0, ancho=ANCHO_COMPLETO)
    a, b = 3.0, 2.2
    ax = axs[0]; plano(ax)
    ax.plot([a, a], [0, b], color=GRIS, ls="--", lw=0.9); ax.plot([0, a], [b, b], color=GRIS, ls="--", lw=0.9)
    ax.plot([a], [b], "o", color=MAGENTA, ms=6, zorder=6)
    rotulo(ax, a + 0.15, b + 0.55, r"$z=a+jb$", color=MAGENTA, ha="left")
    rotulo(ax, a, -0.45, "$a$"); rotulo(ax, -0.4, b, "$b$")
    ax.set_title("(a) forma rectangular", fontsize=9.5)
    ax = axs[1]; plano(ax)
    flecha(ax, 0, 0, a, b, color=AZUL, estilo="-|>")
    th = np.linspace(0, np.arctan2(b, a), 50)
    ax.plot(1.1*np.cos(th), 1.1*np.sin(th), color=MAGENTA, lw=1.2)
    rotulo(ax, 1.65, 0.38, r"$\theta$", color=MAGENTA)
    rotulo(ax, 0.9, 1.75, r"$r=|z|$", color=AZUL)
    ax.plot([a], [b], "o", color=MAGENTA, ms=6, zorder=6)
    rotulo(ax, a, b + 0.95, r"$z=re^{j\theta}$", color=MAGENTA)
    ax.set_title("(b) magnitud y argumento", fontsize=9.5)
    fig.tight_layout(w_pad=1.5)
    guardar(fig, "apA_rect_polar")


def conjugado():
    fig, ax = figura(alto=3.0, ancho=3.4)
    plano(ax)
    a, b = 3.0, 2.2
    flecha(ax, 0, 0, a, b, color=AZUL, estilo="-|>"); flecha(ax, 0, 0, a, -b, color=MAGENTA, estilo="-|>")
    ax.plot([a, a], [-b, b], color=GRIS, ls=":", lw=0.9)
    rotulo(ax, a - 0.1, b + 0.6, r"$z=a+jb$", color=AZUL)
    rotulo(ax, a - 0.1, -b - 0.6, r"$z^*=a-jb$", color=MAGENTA)
    rotulo(ax, 1.3, 0.25, r"$\theta$", color=AZUL); rotulo(ax, 1.3, -0.3, r"$-\theta$", color=MAGENTA)
    guardar(fig, "apA_conjugado")


def euler():
    fig, ax = figura(alto=3.2, ancho=3.6)
    plano(ax, lim=1.55)
    t = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=GRIS_CLARO, lw=1.0, gid=REF)
    th = 0.9
    flecha(ax, 0, 0, np.cos(th), np.sin(th), color=AZUL, estilo="-|>")
    ax.plot([np.cos(th)]*2, [0, np.sin(th)], color=MAGENTA, lw=1.4)
    ax.plot([0, np.cos(th)], [0, 0], color=VERDE, lw=2.2)
    rotulo(ax, np.cos(th)/2, -0.15, r"$\cos\theta$", color=VERDE, fontsize=9.5)
    rotulo(ax, np.cos(th) + 0.33, np.sin(th)/2, r"$\mathrm{sen}\,\theta$", color=MAGENTA, fontsize=9.5)
    rotulo(ax, np.cos(th) + 0.28, np.sin(th) + 0.2, r"$e^{j\theta}$", color=AZUL)
    rotulo(ax, 0.32, 0.12, r"$\theta$", fontsize=9.5)
    rotulo(ax, -1.05, -1.3, r"$|e^{j\theta}|=1$", fontsize=9.5)
    guardar(fig, "apA_euler")


def raices():
    fig, ax = figura(alto=3.2, ancho=3.6)
    plano(ax, lim=1.6)
    t = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(t), np.sin(t), color=GRIS_CLARO, lw=1.0, gid=REF)
    n = 6
    for k in range(n):
        ang = (np.pi/2 + 2*np.pi*k)/n
        ax.plot([0, np.cos(ang)], [0, np.sin(ang)], color=AZUL, lw=0.9)
        ax.plot([np.cos(ang)], [np.sin(ang)], "o", color=MAGENTA, ms=6, zorder=6)
        rotulo(ax, 1.3*np.cos(ang), 1.3*np.sin(ang), f"$w_{k}$", fontsize=9.5)
    guardar(fig, "apA_raices")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [rectangular_polar, conjugado, euler, raices]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
