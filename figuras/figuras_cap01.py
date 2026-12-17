# -*- coding: utf-8 -*-
"""Figuras del Capítulo 1: Señales y representación en ingeniería.
Textos dentro de la gráfica permitidos, siempre en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap01.py"""
from estilo_libro import *


def senal_continua():
    t = np.linspace(-1.2, 1.2, 2000)
    fig, ax = figura()
    ax.plot(t, np.cos(2*np.pi*1.5*t), color=AZUL)
    ejes_cero(ax)
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$x(t)$"); ax.set_ylim(-1.2, 1.9)
    nota(ax, r"$x(t)=\cos(2\pi f_0 t)$, $f_0=1.5$ Hz: definida para todo $t$")
    guardar(fig, "cap1_senal_continua")


def senal_discreta():
    n = np.arange(-10, 11)
    fig, ax = figura()
    tallos(ax, n, np.cos(np.pi*n/5))
    ejes_cero(ax)
    ax.set_xlabel("$n$ (índice de muestra)"); ax.set_ylabel("$x[n]$")
    ax.set_xticks(np.arange(-10, 11, 2)); ax.set_ylim(-1.2, 1.9)
    nota(ax, r"$x[n]=\cos(\pi n/5)$: valores solo para $n$ entero")
    guardar(fig, "cap1_senal_discreta")


def analogica_digital():
    Ts = 0.05
    t = np.linspace(0, 1, 2000)
    x = lambda t: 0.6*np.sin(2*np.pi*1.3*t) + 0.3*np.sin(2*np.pi*3.1*t + 0.6)
    n = np.arange(0, 21); xn = x(n*Ts)
    niveles = np.linspace(-1, 1, 8)
    xq = niveles[np.abs(xn[:, None] - niveles[None, :]).argmin(axis=1)]
    fig, axs = figura(1, 3, alto=2.3, ancho=ANCHO_COMPLETO, sharey=True)
    axs[0].plot(t, x(t), color=AZUL); axs[0].set_title("(a) Analógica")
    axs[1].plot(t, x(t), color=GRIS_CLARO, lw=1, gid=REF); tallos(axs[1], n*Ts, xn, ms=3.5, lw=1.1)
    axs[1].set_title("(b) Discreta en el tiempo")
    for q in niveles:
        axs[2].axhline(q, color=GRIS_CLARO, lw=0.6, zorder=0, gid=REF)
    tallos(axs[2], n*Ts, xq, color=MAGENTA, ms=3.5, lw=1.1); axs[2].set_title("(c) Digital (8 niveles)")
    axs[0].set_xlabel("$t$ (s)"); axs[1].set_xlabel("$t=nT_s$ (s)"); axs[2].set_xlabel("$t=nT_s$ (s)")
    axs[0].set_ylabel("Amplitud")
    for a in axs:
        a.axhline(0, color=GRIS, lw=0.6, gid=REF); a.set_xlim(-0.02, 1.02); a.set_ylim(-1.1, 1.1)
    fig.tight_layout(w_pad=0.6)
    guardar(fig, "cap1_analogica_digital")


def periodica():
    T0 = 1.0
    t = np.linspace(-2.5, 2.5, 5001)
    fig, ax = figura()
    ax.plot(t, np.where(np.mod(t, T0) < T0/2, 1.0, -1.0), color=AZUL)
    ejes_cero(ax, y=False)
    guia(ax, x=np.arange(-2, 3)*T0, color=GRIS, lw=0.7, referencia=True)
    cota(ax, 0, T0, 1.3, "$T_0$")
    cota(ax, T0, 2*T0, 1.3, "$T_0$")
    marcas(ax, "x", np.arange(-2, 3)*T0, [r"$-2T_0$", r"$-T_0$", "0", r"$T_0$", r"$2T_0$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$x(t)$"); ax.set_ylim(-1.3, 1.75); ax.set_yticks([-1, 0, 1])
    guardar(fig, "cap1_periodica")


def aperiodica():
    t = np.linspace(-3, 3, 3001)
    fig, ax = figura()
    ax.plot(t, np.where(np.abs(t) <= 0.8, 1.0, 0.0), color=AZUL)
    ejes_cero(ax)
    cota(ax, -0.8, 0.8, 1.12, "duración finita")
    rotulo(ax, 2.0, 0.55, "no existe $T>0$ tal que\n$x(t+T)=x(t)$ para todo $t$", fontsize=9.5, caja=True)
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$x(t)$"); ax.set_ylim(-0.15, 1.45)
    guardar(fig, "cap1_aperiodica")


def par_impar():
    t = np.linspace(-np.pi, np.pi, 1001); t0 = 1.0
    for nombre, f, rot, signo in [("cap1_par", np.cos, r"$x(t)=\cos(t)$", 1),
                                  ("cap1_impar", np.sin, r"$x(t)=\mathrm{sen}(t)$", -1)]:
        fig, ax = figura()
        ax.plot(t, f(t), color=AZUL, label=rot)
        ejes_cero(ax)
        ax.vlines([t0, -t0], 0, [f(t0), f(-t0)], color=MAGENTA, lw=0.9, ls="--")
        ax.plot([t0, -t0], [f(t0), f(-t0)], "o", color=MAGENTA, ms=6, zorder=5)
        marcas(ax, "x", [-np.pi, -t0, 0, t0, np.pi], [r"$-\pi$", r"$-t_0$", "0", r"$t_0$", r"$\pi$"])
        if signo > 0:
            rotulo(ax, t0 + 0.55, f(t0) + 0.32, "$x(t_0)$", color=MAGENTA)
            rotulo(ax, -t0 - 0.85, f(-t0) + 0.32, "$x(-t_0)=x(t_0)$", color=MAGENTA)
        else:
            rotulo(ax, t0 - 0.45, f(t0) + 0.3, "$x(t_0)$", color=MAGENTA)
            rotulo(ax, -t0 + 0.95, f(-t0) - 0.05, "$x(-t_0)=-x(t_0)$", color=MAGENTA)
        ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$x(t)$"); ax.set_ylim(-1.3, 1.6)
        leyenda(ax)
        guardar(fig, nombre)


def descomposicion():
    t = np.linspace(-3, 3, 3001)
    datos = [("(a) $x(t)=e^{-t}u(t)$", np.where(t >= 0, np.exp(-t), 0.0), AZUL),
             ("(b) parte par $x_p(t)$", 0.5*np.exp(-np.abs(t)), VERDE),
             ("(c) parte impar $x_i(t)$", 0.5*np.sign(t)*np.exp(-np.abs(t)), NARANJA)]
    fig, axs = figura(1, 3, alto=2.2, ancho=ANCHO_COMPLETO, sharey=True)
    for a, (tit, y, c) in zip(axs, datos):
        a.plot(t, y, color=c); ejes_cero(a); a.set_title(tit); a.set_xlabel("$t$ (s)"); a.set_ylim(-0.65, 1.1)
    axs[0].set_ylabel("Amplitud")
    fig.tight_layout(w_pad=0.6)
    guardar(fig, "cap1_descomposicion_par_impar")


def energia():
    t = np.linspace(-0.5, 5, 2000); x = np.where(t >= 0, np.exp(-t), 0.0)
    fig, ax = figura()
    ax.plot(t, x, color=AZUL, label="$x(t)=e^{-t}u(t)$")
    ax.fill_between(t, x**2, color=SOMBRA, label=r"$|x(t)|^2$: área $E=1/2$")
    ejes_cero(ax); leyenda(ax)
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("Amplitud"); ax.set_ylim(-0.06, 1.1)
    guardar(fig, "cap1_energia")


def potencia():
    t = np.linspace(-2, 2, 3000); x = np.cos(2*np.pi*1.25*t)
    fig, ax = figura(alto=2.7)
    ax.plot(t, x, color=AZUL, label=r"$x(t)=A\cos(\omega_0 t)$")
    ax.plot(t, x**2, color=NARANJA, lw=1.2, label=r"$|x(t)|^2$")
    guia(ax, y=0.5, label=r"valor medio $P=A^2/2$")
    ejes_cero(ax)
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("Amplitud ($A=1$)"); ax.set_ylim(-1.1, 1.1)
    leyenda(ax, ncol=3)
    guardar(fig, "cap1_potencia")


def elementales():
    t = np.linspace(-2, 2, 4001)
    datos = [("(a) escalón $u(t)$", np.where(t >= 0, 1.0, 0.0)),
             ("(b) rampa $r(t)=t\\,u(t)$", np.where(t >= 0, t, 0.0)),
             ("(c) signo $\\mathrm{sgn}(t)$", np.sign(t)),
             ("(d) pulso $G_T(t)$, $T=1$", np.where(np.abs(t) < 0.5, 1.0, 0.0)),
             ("(e) impulso $\\delta(t)$", None),
             ("(f) $e^{-at}u(t)$, $a=1.5$", np.where(t >= 0, np.exp(-1.5*t), 0.0))]
    fig, axs = figura(2, 3, alto=4.0, ancho=ANCHO_COMPLETO)
    for a, (tit, y) in zip(axs.ravel(), datos):
        ejes_cero(a)
        if y is None:
            impulsos(a, [0], [1]); a.set_xlim(-2, 2); rotulo(a, 0.55, 1.15, "área 1", fontsize=9)
        else:
            a.plot(t, y, color=AZUL)
        a.set_title(tit, fontsize=10); a.set_ylim(-1.2, 2.1); a.set_xticks([-2, -1, 0, 1, 2])
    for a in axs[1]:
        a.set_xlabel("$t$ (s)")
    fig.tight_layout(h_pad=0.9, w_pad=0.5)
    guardar(fig, "cap1_senales_elementales")


def tiempo_frecuencia():
    t = np.linspace(0, 0.02, 4000)
    x = np.cos(2*np.pi*100*t) + 0.5*np.cos(2*np.pi*300*t)
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.35, 1]))
    axs[0].plot(t*1e3, x, color=AZUL); ejes_cero(axs[0], y=False)
    axs[0].set_xlabel("$t$ (ms)"); axs[0].set_ylabel("$x(t)$"); axs[0].set_title("(a) Dominio del tiempo")
    axs[1].vlines([100, 300], 0, [1, 0.5], color=MAGENTA, lw=2.2); axs[1].plot([100, 300], [1, 0.5], "o", color=MAGENTA, ms=5)
    rotulo(axs[1], 100, 1.12, "1", fontsize=9.5); rotulo(axs[1], 300, 0.62, "0.5", fontsize=9.5)
    axs[1].set_xlim(0, 400); axs[1].set_ylim(0, 1.3); axs[1].axhline(0, color=GRIS, lw=0.7, gid=REF)
    axs[1].set_xticks([0, 100, 200, 300, 400])
    axs[1].set_xlabel("$f$ (Hz)"); axs[1].set_ylabel("Amplitud"); axs[1].set_title("(b) Dominio de la frecuencia")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap1_tiempo_frecuencia")


def ej_1_1():
    t = np.linspace(-0.15, 0.25, 3000)
    fig, ax = figura()
    ax.plot(t, 5*np.cos(20*np.pi*t), color=AZUL, label=r"$x(t)=5\cos(20\pi t)$")
    ejes_cero(ax)
    guia(ax, x=[0, 0.1], color=GRIS, lw=0.7, referencia=True)
    cota(ax, 0, 0.1, 5.5, r"$T_0=0.1$ s")
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$x(t)$"); ax.set_ylim(-5.6, 7.0)
    leyenda(ax)
    guardar(fig, "cap1_ej1_1")


def ej_1_2():
    t = np.linspace(-0.02, 0.22, 4000)
    x1 = np.cos(2*np.pi*10*t); x2 = np.sin(2*np.pi*20*t)
    fig, ax = figura(alto=2.8)
    ax.plot(t, x1, color=NARANJA, lw=1.0, label=r"$\cos(2\pi\,10\,t)$")
    ax.plot(t, x2, color=VERDE, lw=1.0, label=r"$\mathrm{sen}(2\pi\,20\,t)$")
    ax.plot(t, x1 + x2, color=AZUL, lw=1.9, label="suma $x(t)$")
    ejes_cero(ax, y=False)
    guia(ax, x=[0, 0.1, 0.2], color=GRIS, lw=0.7, referencia=True)
    cota(ax, 0, 0.1, 2.05, r"$T_0=0.1$ s"); cota(ax, 0.1, 0.2, 2.05, r"$T_0$")
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("Amplitud"); ax.set_ylim(-2.1, 2.55)
    leyenda(ax, ncol=3)
    guardar(fig, "cap1_ej1_2")


def no_periodica():
    t = np.linspace(0, 60, 6000)
    fig, ax = figura()
    ax.plot(t, np.cos(t) + np.cos(np.sqrt(2)*t), color=AZUL, lw=1.2)
    ax.plot(0, 2, "o", color=MAGENTA, ms=5)
    guia(ax, y=2, color=GRIS, lw=0.7, referencia=True)
    ejes_cero(ax, y=False)
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$x(t)$"); ax.set_ylim(-2.2, 2.2)
    nota(ax, r"$x(t)=\cos(t)+\cos(\sqrt{2}\,t)$: el máximo $x(0)=2$ no se repite")
    guardar(fig, "cap1_no_periodica")


def ej_1_3():
    t = np.linspace(-2, 2, 1001)
    fig, ax = figura()
    ax.plot(t, t**2 + 1, color=AZUL, label="$x(t)=t^2+1$")
    ejes_cero(ax)
    for t0 in (1.0, 1.5):
        ax.hlines(t0**2+1, -t0, t0, color=MAGENTA, lw=0.8, ls="--")
        ax.plot([t0, -t0], [t0**2+1]*2, "o", color=MAGENTA, ms=5, zorder=5)
    rotulo(ax, 0, 2.3, r"$x(-1)=x(1)$", color=MAGENTA, fontsize=9.5)
    rotulo(ax, 0, 3.55, r"$x(-1.5)=x(1.5)$", color=MAGENTA, fontsize=9.5)
    ax.set_xlabel("$t$ (s)"); ax.set_ylabel("$x(t)$"); ax.set_ylim(-0.2, 5.3)
    leyenda(ax)
    guardar(fig, "cap1_ej1_3")


def ej_1_4():
    A, T = 2.0, 1.0
    t = np.linspace(-1.5, 1.5, 3001); x = np.where(np.abs(t) <= T/2, A, 0.0)
    fig, axs = figura(1, 2, alto=2.3, ancho=ANCHO_COMPLETO, sharex=True)
    axs[0].plot(t, x, color=AZUL); ejes_cero(axs[0]); axs[0].set_title("(a) $x(t)$")
    cota(axs[0], -0.5, 0.5, 2.35, "$T=1$ s"); rotulo(axs[0], 0.95, 1.6, "$A=2$", fontsize=10)
    axs[1].fill_between(t, x**2, color=SOMBRA); axs[1].plot(t, x**2, color=AZUL); ejes_cero(axs[1])
    axs[1].set_title("(b) $|x(t)|^2$"); rotulo(axs[1], 1.05, 3.0, "área\n$E=A^2T=4$", fontsize=9.5)
    axs[0].set_ylim(-0.2, 3.0); axs[1].set_ylim(-0.2, 4.7)
    for a in axs:
        a.set_xlabel("$t$ (s)")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap1_ej1_4")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [senal_continua, senal_discreta, analogica_digital, periodica, aperiodica, par_impar,
               descomposicion, energia, potencia, elementales, tiempo_frecuencia,
               ej_1_1, ej_1_2, no_periodica, ej_1_3, ej_1_4]:
        try:
            fn()
        except RuntimeError as e:
            fallas += 1; print(e)
    sys.exit(fallas)
