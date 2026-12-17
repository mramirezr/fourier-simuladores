# -*- coding: utf-8 -*-
"""Figuras del Capítulo 9: Convolución, sistemas LTI y respuesta en frecuencia.
El diagrama de bloques del sistema se dibuja con TikZ en el propio capítulo.
Ejecutar: python3 figuras_cap09.py"""
from estilo_libro import *

T, RC = 1.0, 0.2


def x_pulso(t):
    return np.where((t >= 0) & (t < T), 1.0, 0.0)


def h_rc(t):
    return np.where(t >= 0, np.exp(-np.clip(t, 0, None)/RC)/RC, 0.0)


def y_rc(t):
    y = np.where((t >= 0) & (t < T), 1 - np.exp(-np.clip(t, 0, None)/RC), 0.0)
    return np.where(t >= T, (1 - np.exp(-T/RC))*np.exp(-(t - T)/RC), y)


def conv_intervalos():
    fig, axs = figura(2, 2, alto=4.0, ancho=ANCHO_COMPLETO)
    tau = np.linspace(-1.0, 2.2, 4000)
    for ax, t0, tit in zip(axs.flat[:3], [-0.4, 0.5, 1.5],
                           [r"(a) $t<0$: sin traslape", r"(b) $0\leq t<T$: traslape parcial", r"(c) $t\geq T$: traslape completo"]):
        ax.fill_between(tau, 0, np.minimum(x_pulso(tau), h_rc(t0 - tau)/5), color=SOMBRA)
        ax.plot(tau, x_pulso(tau), color=AZUL, lw=1.5, label=r"$x(\tau)$")
        ax.plot(tau, h_rc(t0 - tau)/5, color=MAGENTA, lw=1.4, label=r"$h(t-\tau)$, escalada")
        guia(ax, x=t0, color=GRIS, lw=0.8, referencia=True)
        ejes_cero(ax); ax.set_ylim(-0.1, 1.9); ax.set_xlabel(r"$\tau/T$"); ax.set_title(tit, fontsize=9.5)
        leyenda(ax, ncol=2)
    t = np.linspace(-0.5, 2.5, 3000)
    axs[1, 1].plot(t, y_rc(t), color=VERDE, lw=1.6)
    guia(axs[1, 1], x=[0, T], color=GRIS, lw=0.8, referencia=True)
    ejes_cero(axs[1, 1]); axs[1, 1].set_ylim(-0.1, 1.35); axs[1, 1].set_xlabel("$t/T$"); axs[1, 1].set_title(r"(d) salida $y(t)$", fontsize=9.5)
    fig.tight_layout(h_pad=0.6, w_pad=1.0)
    guardar(fig, "cap9_conv_intervalos")


def trapecio():
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO)
    tau = np.linspace(-1, 4, 4000); t0 = 1.5
    xx = np.where((tau >= 0) & (tau < 2), 1.0, 0.0)
    hh = np.where((tau > t0 - 1) & (tau <= t0), 0.5, 0.0)
    axs[0].fill_between(tau, 0, np.minimum(xx, hh), color=SOMBRA)
    axs[0].plot(tau, xx, color=AZUL, lw=1.6, label=r"$x(\tau)$")
    axs[0].plot(tau, hh, color=MAGENTA, lw=1.4, ls="--", label=r"$h(t-\tau)$")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.1, 1.9); axs[0].set_xlabel(r"$\tau$ (s)"); axs[0].set_title(r"(a) traslape para $t=1.5$ s")
    t = tau
    y = 0.5*np.clip(np.minimum(np.minimum(t, 1), 3 - t), 0, None)
    axs[1].plot(t, y, color=VERDE, lw=1.6)
    guia(axs[1], x=[0, 1, 2, 3], color=GRIS, lw=0.8, referencia=True)
    marcas(axs[1], "x", [0, 1, 2, 3], ["0", "1", "2", "3"])
    ejes_cero(axs[1]); axs[1].set_ylim(-0.05, 0.75); axs[1].set_xlabel("$t$ (s)"); axs[1].set_title(r"(b) $y=x*h$: cinco intervalos")
    leyenda(axs[0], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap9_trapecio")


def senoidal_rc():
    RCs = 1e-3; f0 = 500; w0 = 2*np.pi*f0
    H = 1/(1 + 1j*w0*RCs)
    t = np.linspace(0, 4e-3, 3000)
    fig, ax = figura()
    ax.plot(t*1e3, np.cos(w0*t), color=GRIS, lw=1.2, ls="--", label=r"entrada $\cos(\omega_0t)$")
    ax.plot(t*1e3, np.abs(H)*np.cos(w0*t + np.angle(H)), color=MAGENTA, lw=1.6, label=r"salida $|H|\cos(\omega_0t+\angle H)$")
    ejes_cero(ax, y=False); ax.set_ylim(-1.3, 2.0); ax.set_xlabel("$t$ (ms)")
    leyenda(ax, ncol=2)
    guardar(fig, "cap9_senoidal_rc")


def distorsion():
    t = np.linspace(-np.pi, 3*np.pi, 3000)
    k = np.array([1, 3, 5]); a = np.array([1, -1/3, 1/5])
    x = sum(ai*np.cos(ki*t) for ai, ki in zip(a, k))
    ya = sum(ai*g*np.cos(ki*t) for ai, ki, g in zip(a, k, [1, 0.5, 0.2]))
    yf = sum(ai*np.cos(ki*t - np.pi/2) for ai, ki in zip(a, k))
    fig, axs = figura(1, 3, alto=2.3, ancho=ANCHO_COMPLETO, sharey=True)
    for ax, y, c, tit in zip(axs, [x, ya, yf], [AZUL, MAGENTA, VERDE], ["(a) entrada", "(b) distorsión de amplitud", "(c) distorsión de fase"]):
        ax.plot(t, x, color=GRIS_CLARO, lw=2.2); ax.plot(t, y, color=c, lw=1.4)
        ejes_cero(ax, y=False); ax.set_title(tit, fontsize=9.5); ax.set_xlabel(r"$\omega_0t$")
        marcas(ax, "x", [0, np.pi, 2*np.pi], ["0", r"$\pi$", r"$2\pi$"])
    axs[0].set_ylim(-1.6, 1.6)
    fig.tight_layout(w_pad=0.6)
    guardar(fig, "cap9_distorsion")


def eco():
    tau = 1e-6
    f = np.linspace(0, 3e6, 3000)
    H = 1 + 0.5*np.exp(-1j*2*np.pi*f*tau)
    fig, ax = figura()
    ax.plot(f/1e6, 20*np.log10(np.abs(H)), color=MAGENTA, lw=1.5)
    guia(ax, y=0, color=GRIS, lw=0.8, referencia=True)
    ax.set_xlim(0, 3); ax.set_ylim(-9, 6.5); ax.set_xlabel("$f$ (MHz)"); ax.set_ylabel(r"$|H(f)|$ (dB)")
    ax.set_xticks([0, 0.5, 1, 1.5, 2, 2.5, 3])
    guardar(fig, "cap9_eco")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [conv_intervalos, trapecio, senoidal_rc, distorsion, eco]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
