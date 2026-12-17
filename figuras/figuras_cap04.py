# -*- coding: utf-8 -*-
"""Figuras del Capítulo 4: Serie exponencial de Fourier.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap04.py"""
from estilo_libro import *


def _plano(ax, lim=1.3):
    th = np.linspace(0, 2*np.pi, 400)
    ax.plot(np.cos(th), np.sin(th), color=GRIS_CLARO, lw=1.1, gid=REF)
    ejes_cero(ax); ax.set_aspect("equal"); ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
    marcas(ax, "x", [-1, 0, 1], ["$-1$", "0", "1"]); marcas(ax, "y", [-1, 0, 1], ["$-j$", "0", "$j$"])
    ax.set_xlabel("parte real"); ax.set_ylabel("parte imaginaria")


def euler():
    th = np.pi/3
    fig, ax = figura(alto=3.0, ancho=3.4)
    _plano(ax)
    flecha(ax, 0, 0, np.cos(th), np.sin(th), color=AZUL, lw=1.8, estilo="-|>")
    flecha(ax, 0, 0, np.cos(th), -np.sin(th), color=NARANJA, lw=1.8, estilo="-|>")
    ax.plot([np.cos(th)]*2, [-np.sin(th), np.sin(th)], color=GRIS, ls=":", lw=1)
    ax.plot([0, np.cos(th)], [0, 0], color=MAGENTA, lw=2.4, zorder=3)
    rotulo(ax, 0.98, 1.08, r"$e^{j\theta}$", color=AZUL, fontsize=11)
    rotulo(ax, 0.98, -1.08, r"$e^{-j\theta}$", color=NARANJA, fontsize=11)
    rotulo(ax, 0.31, -0.11, r"$\cos\theta$", color=MAGENTA, fontsize=9)
    rotulo(ax, 0.42, 0.17, r"$\theta$", fontsize=10)
    rotulo(ax, 0.78, 0.43, r"$\mathrm{sen}\,\theta$", fontsize=9.5)
    th_ = np.linspace(0, th, 40); ax.plot(0.3*np.cos(th_), 0.3*np.sin(th_), color=GRIS, lw=0.9)
    guardar(fig, "cap4_euler")


def fasores():
    fig, axs = figura(1, 2, alto=3.0, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.15, 1.4]))
    ax = axs[0]; _plano(ax, lim=1.25); th = np.pi/4
    flecha(ax, 0, 0, 0.5*np.cos(th), 0.5*np.sin(th), color=AZUL, lw=1.8, estilo="-|>",
           label=r"$\frac{1}{2} e^{j\omega_0 t}$ (giro positivo)")
    flecha(ax, 0, 0, 0.5*np.cos(th), -0.5*np.sin(th), color=NARANJA, lw=1.8, estilo="-|>",
           label=r"$\frac{1}{2} e^{-j\omega_0 t}$ (giro negativo)")
    flecha(ax, 0, 0, np.cos(th), 0, color=MAGENTA, lw=2.0, estilo="-|>", label=r"suma $=\cos(\omega_0 t)$")
    ax.set_title("(a) fasores en un instante")
    t = np.linspace(0, 2, 1000)
    a = axs[1]
    a.plot(t, 0.5*np.sin(2*np.pi*t), color=AZUL, ls="--", lw=1.1)
    a.plot(t, -0.5*np.sin(2*np.pi*t), color=NARANJA, ls="--", lw=1.1)
    a.plot(t, np.cos(2*np.pi*t), color=MAGENTA, lw=1.8)
    ejes_cero(a, y=False); a.set_ylim(-1.15, 1.15)
    marcas(a, "x", [0, 0.5, 1, 1.5, 2], ["0", r"$T_0/2$", r"$T_0$", r"$3T_0/2$", r"$2T_0$"])
    a.set_xlabel("$t$"); a.set_title("(b) las partes imaginarias (punteadas) se cancelan")
    leyenda_figura(fig, axs, ncol=3)
    fig.tight_layout(w_pad=1.2)
    guardar(fig, "cap4_fasores")


def espectro_coseno_seno():
    fig, axs = figura(1, 3, alto=2.4, ancho=ANCHO_COMPLETO)
    n = np.array([-2, -1, 0, 1, 2])
    tallos(axs[0], n, [0, 0.5, 0, 0.5, 0], color=MAGENTA); axs[0].set_title(r"(a) $|C_n|$ de $A\cos(\omega_0t)$")
    tallos(axs[1], n, [0, 0.5, 0, 0.5, 0], color=MAGENTA); axs[1].set_title(r"(b) $|C_n|$ de $A\,\mathrm{sen}(\omega_0t)$")
    tallos(axs[2], n, [0, np.pi/2, 0, -np.pi/2, 0], color=VERDE); axs[2].set_title(r"(c) $\angle C_n$ de $A\,\mathrm{sen}(\omega_0t)$")
    for a in axs[:2]:
        a.set_ylim(0, 0.7); marcas(a, "y", [0, 0.5], ["0", "$A/2$"])
    axs[2].set_ylim(-2.1, 2.1); marcas(axs[2], "y", [-np.pi/2, 0, np.pi/2], [r"$-\pi/2$", "0", r"$\pi/2$"])
    axs[2].axhline(0, color=GRIS, lw=0.7, gid=REF)
    for a in axs:
        a.set_xticks(n); a.set_xlabel("$n$")
    fig.tight_layout(w_pad=0.8)
    guardar(fig, "cap4_espectro_coseno_seno")


def cuadrada_exp():
    n = np.arange(-9, 10)
    c = np.where(n % 2 != 0, 2/(np.abs(n)*np.pi + (n == 0)), 0.0)
    fig, ax = figura()
    tallos(ax, n, c, color=MAGENTA, label=r"$|C_n|=2A/(|n|\pi)$, $n$ impar")
    nn = np.linspace(0.6, 9.4, 200)
    ax.plot(nn, 2/(nn*np.pi), color=GRIS, ls="--", lw=0.9, label=r"envolvente $\propto 1/|n|$")
    ax.plot(-nn, 2/(nn*np.pi), color=GRIS, ls="--", lw=0.9)
    ax.set_xticks(n); ax.set_xlabel("$n$"); ax.set_ylabel(r"$|C_n|$ (con $A=1$)"); ax.set_ylim(0, 1.25)
    leyenda(ax)
    guardar(fig, "cap4_cuadrada_exp")


def ej_pulsos():
    D = 0.25; n = np.arange(-12, 13)
    c = D*np.sinc(n*D)            # numpy sinc(x)=sen(pi x)/(pi x)  ->  Sa(n pi D)
    fig, ax = figura()
    tallos(ax, n, c, color=MAGENTA, label=r"$C_n=AD\,Sa(n\pi D)$")
    nn = np.linspace(-12.5, 12.5, 600)
    ax.plot(nn, D*np.sinc(nn*D), color=GRIS, ls="--", lw=0.9, label="envolvente")
    ax.axhline(0, color=GRIS, lw=0.7, gid=REF)
    ax.set_xticks(np.arange(-12, 13, 4)); ax.set_xlabel("$n$"); ax.set_ylabel(r"$C_n$ ($A=1$, $D=1/4$)")
    ax.set_ylim(-0.09, 0.38)
    leyenda(ax)
    guardar(fig, "cap4_ej_pulsos")


def ej_exponencial():
    T0, tau = 1.0, 0.25; w0 = 2*np.pi/T0
    t = np.linspace(-1, 2, 4000); f = np.exp(-np.mod(t, T0)/tau)
    n = np.arange(-8, 9)
    C = tau*(1 - np.exp(-T0/tau))/(T0*(1 + 1j*n*w0*tau))
    fig, axs = figura(1, 3, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.3, 1, 1]))
    axs[0].plot(t, f, color=AZUL); ejes_cero(axs[0], y=False); axs[0].set_ylim(-0.1, 1.35)
    axs[0].set_xlabel("$t/T_0$"); axs[0].set_title(r"(a) $f(t)$, $\tau=T_0/4$")
    tallos(axs[1], n, np.abs(C), color=MAGENTA); axs[1].set_title(r"(b) $|C_n|$"); axs[1].set_ylim(0, 0.3)
    tallos(axs[2], n, np.angle(C), color=VERDE); axs[2].set_title(r"(c) $\angle C_n$ (rad)")
    axs[2].axhline(0, color=GRIS, lw=0.7, gid=REF); axs[2].set_ylim(-1.9, 1.9)
    marcas(axs[2], "y", [-np.pi/2, 0, np.pi/2], [r"$-\pi/2$", "0", r"$\pi/2$"])
    for a in axs[1:]:
        a.set_xticks([-8, -4, 0, 4, 8]); a.set_xlabel("$n$")
    fig.tight_layout(w_pad=0.8)
    guardar(fig, "cap4_ej_exponencial")


def analizador():
    """Espectro bilateral, lectura unilateral de un analizador y señal compleja."""
    fig, axs = figura(1, 3, alto=2.5, ancho=ANCHO_COMPLETO)
    f = np.array([-2, -1, 0, 1, 2])
    tallos(axs[0], f, [0.25, 0.5, 0, 0.5, 0.25], color=MAGENTA); axs[0].set_title("(a) bilateral, señal real")
    axs[0].set_ylim(0, 1.2); axs[0].set_xticks(f); axs[0].set_xlabel(r"$f/f_0$")
    tallos(axs[1], [1, 2], [1.0, 0.5], color=AZUL); axs[1].set_title("(b) lectura del analizador")
    axs[1].set_xlim(-0.2, 2.6); axs[1].set_ylim(0, 1.2); axs[1].set_xticks([0, 1, 2]); axs[1].set_xlabel(r"$f/f_0$")
    tallos(axs[2], f, [0, 0, 0, 1, 0.5][::-1], color=VERDE); axs[2].set_title("(c) señal compleja I/Q")
    axs[2].set_ylim(0, 1.2); axs[2].set_xticks(f); axs[2].set_xlabel(r"$f/f_0$")
    axs[0].set_ylabel(r"$|C_n|$"); axs[1].set_ylabel(r"$2|C_n|$"); axs[2].set_ylabel(r"$|C_n|$")
    fig.tight_layout(w_pad=0.8)
    guardar(fig, "cap4_analizador")


def sensor_problema():
    """Problema 4.6: señal de un sensor de efecto Hall frente a una rueda dentada."""
    f0 = 600; D = 0.25; t = np.linspace(0, 5/f0, 4000)
    v = 5*np.where(np.mod(t*f0, 1) < D, 1.0, 0.0)
    fig, ax = figura(alto=2.3)
    ax.plot(t*1e3, v, color=AZUL)
    ejes_cero(ax, y=False)
    cota(ax, 0, 1e3/f0, 5.6, r"$T_0=1/600$ s"); cota(ax, 2e3/f0, (2+D)*1e3/f0, 5.6, r"$\tau$")
    ax.set_xlabel("$t$ (ms)"); ax.set_ylabel("$v(t)$ (V)"); ax.set_ylim(-0.4, 7.3)
    guardar(fig, "cap4_p4_6")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [euler, fasores, espectro_coseno_seno, cuadrada_exp, ej_pulsos, ej_exponencial, analizador, sensor_problema]:
        try:
            fn()
        except RuntimeError as e:
            fallas += 1; print(e)
    sys.exit(fallas)
