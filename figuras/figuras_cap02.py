# -*- coding: utf-8 -*-
"""Figuras del Capítulo 2: Ortogonalidad y bases de señales.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap02.py"""
from estilo_libro import *


def vectores():
    """Fig. 2.1: vector y su descomposición en una base ortonormal."""
    ax_, ay_ = 2.2, 1.4
    fig, ax = figura(alto=2.8, ancho=4.2)
    flecha(ax, 0, 0, 1, 0, color=GRIS, lw=1.6, estilo="-|>", label=None)
    flecha(ax, 0, 0, 0, 1, color=GRIS, lw=1.6, estilo="-|>")
    flecha(ax, 0, 0, ax_, ay_, color=AZUL, lw=1.8, estilo="-|>", label=None)
    ax.plot([ax_, ax_], [0, ay_], color=MAGENTA, ls="--", lw=1)
    ax.plot([0, ax_], [ay_, ay_], color=MAGENTA, ls="--", lw=1)
    marcas(ax, "x", [0, 1, ax_], ["0", "1", "$a_x$"]); marcas(ax, "y", [0, 1, ay_], ["0", "1", "$a_y$"])
    rotulo(ax, 0.55, -0.11, r"$\hat{\mathbf{i}}$", fontsize=12); rotulo(ax, -0.12, 0.55, r"$\hat{\mathbf{j}}$", fontsize=12)
    rotulo(ax, 0.95, 0.95, r"$\mathbf{v}=a_x\hat{\mathbf{i}}+a_y\hat{\mathbf{j}}$", fontsize=11, color=AZUL)
    ax.set_xlim(-0.25, 2.6); ax.set_ylim(-0.25, 1.75); ax.set_aspect("equal")
    guardar(fig, "cap2_vectores")


def construccion_base():
    t = np.linspace(0, 2, 2000)
    c = [1.0, 0.8, -0.4]
    phi = [np.ones_like(t), np.cos(2*np.pi*t), np.cos(2*np.pi*3*t)]
    rot = [r"$c_1\phi_1=1$", r"$c_2\phi_2=0.8\cos(2\pi t)$", r"$c_3\phi_3=-0.4\cos(6\pi t)$"]
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    for ci, ph, r, co in zip(c, phi, rot, [NARANJA, VERDE, MAGENTA]):
        axs[0].plot(t, ci*ph, color=co, lw=1.3, label=r)
    axs[1].plot(t, sum(ci*ph for ci, ph in zip(c, phi)), color=AZUL, lw=1.9, label=r"$x(t)=\sum_k c_k\phi_k(t)$")
    axs[0].set_title("(a) funciones base ponderadas"); axs[1].set_title("(b) señal resultante")
    axs[0].set_ylim(-1.1, 1.2); axs[1].set_ylim(-0.4, 2.4)
    for a in axs:
        ejes_cero(a, y=False); a.set_xlabel("$t$ (s)")
        leyenda(a, ncol=1, fontsize=8.3)
    axs[0].set_ylabel("Amplitud")
    fig.tight_layout(w_pad=1.2)
    guardar(fig, "cap2_construccion_base")


def proyeccion():
    """Fig. 2.2 / Ejemplo 2.3: proyección de f(t)=t+1 sobre phi(t)=1 en [-1,1]."""
    t = np.linspace(-1, 1, 1000); f = t + 1
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, sharey=True)
    axs[0].plot(t, f, color=AZUL, label=r"$f(t)=t+1$")
    axs[0].plot(t, np.ones_like(t), color=NARANJA, ls="--", label=r"$\phi(t)=1$")
    axs[0].set_title("(a) señal y función base")
    axs[1].fill_between(t, f, color=SOMBRA, label=r"$\int f\phi\,dt=2$")
    axs[1].plot(t, f, color=AZUL, lw=1)
    axs[1].plot(t, np.ones_like(t), color=MAGENTA, lw=1.8, label=r"$c\,\phi(t)$ con $c=1$")
    axs[1].set_title("(b) producto $f\\phi$ y proyección")
    for a in axs:
        ejes_cero(a); a.set_xlabel("$t$"); a.set_ylim(-0.1, 2.15)
        leyenda(a, ncol=1, fontsize=8.5)
    axs[0].set_ylabel("Amplitud")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap2_proyeccion")


def fasor():
    """Fig. 2.3: e^{j w0 t} como fasor giratorio y sus partes real e imaginaria."""
    th = np.linspace(0, 2*np.pi, 400); a0 = np.pi/4
    fig, axs = figura(1, 2, alto=2.7, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.5]))
    ax = axs[0]
    ax.plot(np.cos(th), np.sin(th), color=GRIS_CLARO, lw=1.2)
    flecha(ax, 0, 0, np.cos(a0), np.sin(a0), color=AZUL, lw=1.8, estilo="-|>", label=r"$e^{j\omega_0 t}$")
    ax.plot([np.cos(a0)]*2, [0, np.sin(a0)], color=NARANJA, ls="--", lw=1, label=r"parte real $\cos(\omega_0 t)$")
    ax.plot([0, np.cos(a0)], [np.sin(a0)]*2, color=VERDE, ls="--", lw=1, label=r"parte imaginaria $\mathrm{sen}(\omega_0 t)$")
    ejes_cero(ax); ax.set_aspect("equal"); ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15)
    marcas(ax, "x", [-1, 0, 1], ["$-1$", "0", "1"]); marcas(ax, "y", [-1, 0, 1], ["$-1$", "0", "1"])
    ax.set_xlabel("parte real"); ax.set_ylabel("parte imaginaria"); ax.set_title("(a) plano complejo")
    t = np.linspace(0, 2, 1000)
    axs[1].plot(t, np.cos(2*np.pi*t), color=NARANJA)
    axs[1].plot(t, np.sin(2*np.pi*t), color=VERDE)
    ejes_cero(axs[1], y=False); axs[1].set_ylim(-1.15, 1.15)
    marcas(axs[1], "x", [0, 0.5, 1, 1.5, 2], ["0", r"$T_0/2$", r"$T_0$", r"$3T_0/2$", r"$2T_0$"])
    axs[1].set_xlabel("$t$"); axs[1].set_title("(b) partes real e imaginaria")
    leyenda_figura(fig, axs, ncol=3)
    fig.tight_layout(w_pad=1.5)
    guardar(fig, "cap2_fasor")


def producto(nombre, f1, f2, r1, r2, rp, a=-np.pi, b=np.pi, ticks_pi=True):
    t = np.linspace(a, b, 1500)
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, sharey=True)
    axs[0].plot(t, f1(t), color=AZUL, label=r1); axs[0].plot(t, f2(t), color=NARANJA, ls="--", label=r2)
    p = f1(t)*f2(t)
    axs[1].fill_between(t, p, where=p >= 0, color=SOMBRA, label="área positiva")
    axs[1].fill_between(t, p, where=p < 0, color=SOMBRA2, label="área negativa")
    axs[1].plot(t, p, color=MAGENTA, lw=1.4, label=rp)
    axs[0].set_title("(a) funciones"); axs[1].set_title("(b) producto: área neta $=0$")
    for k, ax in enumerate(axs):
        ejes_cero(ax); ax.set_ylim(-1.15, 1.15); ax.set_xlabel("$t$")
        if ticks_pi:
            marcas(ax, "x", [-np.pi, -np.pi/2, 0, np.pi/2, np.pi], [r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
        leyenda(ax, ncol=1, fontsize=8.5)
    axs[0].set_ylabel("Amplitud")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, nombre)


def exponencial_ej25():
    """Ejemplo 2.5: integrando e^{j(n-m)w0 t} con n=1, m=3, T0=1."""
    t = np.linspace(0, 1, 1000); w = -2*2*np.pi*t
    fig, ax = figura()
    ax.fill_between(t, np.cos(w), color=SOMBRA, alpha=0.8)
    ax.plot(t, np.cos(w), color=NARANJA, label=r"$\mathrm{Re}\{e^{-j4\pi t}\}=\cos(4\pi t)$")
    ax.plot(t, np.sin(w), color=VERDE, ls="--", label=r"$\mathrm{Im}\{e^{-j4\pi t}\}=-\mathrm{sen}(4\pi t)$")
    ejes_cero(ax, y=False); ax.set_ylim(-1.15, 1.15)
    marcas(ax, "x", [0, 0.25, 0.5, 0.75, 1], ["0", r"$T_0/4$", r"$T_0/2$", r"$3T_0/4$", r"$T_0$"])
    ax.set_xlabel("$t$ (con $T_0=1$)"); ax.set_ylabel("Amplitud")
    leyenda(ax, ncol=1)
    guardar(fig, "cap2_ej2_5")


def aproximacion_ej26():
    """Ejemplo 2.6: mejor aproximación de f(t)=t con sen(pi t) y con dos funciones."""
    t = np.linspace(-1, 1, 2000)
    c1 = 2/np.pi; c2 = -1/np.pi
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, sharey=True)
    axs[0].plot(t, t, color=AZUL, label="$f(t)=t$")
    axs[0].plot(t, c1*np.sin(np.pi*t), color=MAGENTA, label=r"$c_1\mathrm{sen}(\pi t)$, $c_1=2/\pi$")
    axs[0].fill_between(t, t, c1*np.sin(np.pi*t), color=SOMBRA2, label="error")
    axs[1].plot(t, t, color=AZUL, label="$f(t)=t$")
    axs[1].plot(t, c1*np.sin(np.pi*t) + c2*np.sin(2*np.pi*t), color=MAGENTA, label=r"con dos términos")
    axs[1].fill_between(t, t, c1*np.sin(np.pi*t) + c2*np.sin(2*np.pi*t), color=SOMBRA2, label="error")
    axs[0].set_title("(a) un término: error $0.261$"); axs[1].set_title("(b) dos términos: error $0.160$")
    for a in axs:
        ejes_cero(a); a.set_xlabel("$t$"); a.set_ylim(-1.1, 1.1)
        leyenda(a, ncol=1, fontsize=8.5)
    axs[0].set_ylabel("Amplitud")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap2_ej2_6")


def ofdm_problema():
    """Problema 2.3: subportadoras ortogonales y no ortogonales en T=1 ms."""
    t = np.linspace(0, 1, 2000)  # ms
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, sharey=True)
    for a, f2, tit in [(axs[0], 2, "(a) 1 kHz y 2 kHz"), (axs[1], 1.25, "(b) 1 kHz y 1.25 kHz")]:
        p = np.cos(2*np.pi*1*t)*np.cos(2*np.pi*f2*t)
        a.fill_between(t, p, where=p >= 0, color=SOMBRA); a.fill_between(t, p, where=p < 0, color=SOMBRA2)
        a.plot(t, p, color=MAGENTA, lw=1.4)
        ejes_cero(a, y=False); a.set_title(tit); a.set_xlabel("$t$ (ms)"); a.set_ylim(-1.1, 1.1)
    axs[0].set_ylabel("producto de portadoras")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap2_p2_3")


def armonicos_problema():
    """Problema 2.5: corriente con armónicos de 60 Hz."""
    w0 = 2*np.pi*60; t = np.linspace(0, 2/60, 3000)
    i1 = 10*np.cos(w0*t); i3 = 3*np.cos(3*w0*t); i5 = 1.5*np.sin(5*w0*t)
    fig, ax = figura(alto=2.6)
    ax.plot(t*1e3, i1 + i3 + i5, color=AZUL, lw=1.9, label="$i(t)$")
    ax.plot(t*1e3, i1, color=GRIS, ls="--", lw=1.1, label="fundamental (60 Hz)")
    ax.plot(t*1e3, i3 + i5, color=NARANJA, lw=1.1, label="armónicos 3 y 5")
    ejes_cero(ax, y=False)
    ax.set_xlabel("$t$ (ms)"); ax.set_ylabel("$i(t)$ (A)"); ax.set_ylim(-15.5, 15.5)
    leyenda(ax, ncol=3)
    guardar(fig, "cap2_p2_5")


if __name__ == "__main__":
    vectores(); construccion_base(); proyeccion(); fasor()
    producto("cap2_senos", np.sin, lambda t: np.sin(2*t), r"$\mathrm{sen}(t)$", r"$\mathrm{sen}(2t)$",
             r"$\mathrm{sen}(t)\,\mathrm{sen}(2t)$")
    producto("cap2_seno_coseno", np.cos, np.sin, r"$\cos(t)$", r"$\mathrm{sen}(t)$",
             r"$\cos(t)\,\mathrm{sen}(t)$")
    producto("cap2_ej2_1", lambda t: np.ones_like(t), lambda t: t, "$f(t)=1$", "$g(t)=t$", "$f(t)g(t)=t$",
             a=-1, b=1, ticks_pi=False)
    exponencial_ej25(); aproximacion_ej26(); ofdm_problema(); armonicos_problema()
