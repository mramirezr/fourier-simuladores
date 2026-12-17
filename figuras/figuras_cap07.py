# -*- coding: utf-8 -*-
"""Figuras del Capítulo 7: Pares fundamentales de la transformada de Fourier.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap07.py"""
from estilo_libro import *

Sa = lambda x: np.sinc(np.asarray(x)/np.pi)


def impulso_limite():
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO)
    t = np.linspace(-2, 2, 4000)
    for e, c in [(1, GRIS), (0.5, AZUL), (0.25, MAGENTA)]:
        axs[0].plot(t, np.where(np.abs(t) < e/2, 1/e, 0), color=c, lw=1.4, label=rf"$\varepsilon={e:g}$")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.3, 6.2); axs[0].set_xlabel("$t$"); axs[0].set_title(r"(a) $\frac{1}{\varepsilon}G_\varepsilon(t)$")
    t = np.linspace(-3, 3, 4000)
    for a, c in [(2, GRIS), (5, AZUL), (10, MAGENTA)]:
        axs[1].plot(t, a/np.pi*Sa(a*t), color=c, lw=1.3, label=rf"$\alpha={a}$")
    ejes_cero(axs[1]); axs[1].set_ylim(-1.2, 5.0); axs[1].set_xlabel("$t$"); axs[1].set_title(r"(b) $\frac{\alpha}{\pi}Sa(\alpha t)$")
    leyenda(axs[0]); leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_impulso_limite")


def impulso_constante():
    fig, axs = figura(2, 2, alto=3.6, ancho=ANCHO_COMPLETO)
    # delta(t) <-> 1
    impulsos(axs[0, 0], [0], [1], color=AZUL); axs[0, 0].set_xlim(-2, 2); axs[0, 0].set_ylim(-0.15, 1.45)
    axs[0, 0].set_title(r"(a) $\delta(t)$"); axs[0, 0].set_xlabel("$t$")
    w = np.linspace(-5, 5, 10)
    axs[0, 1].plot(w, np.ones_like(w), color=MAGENTA, lw=1.6); axs[0, 1].set_ylim(-0.15, 1.45)
    axs[0, 1].set_title(r"(b) $X(\omega)=1$"); axs[0, 1].set_xlabel(r"$\omega$")
    # 1 <-> 2 pi delta(w)
    t = np.linspace(-5, 5, 10)
    axs[1, 0].plot(t, np.ones_like(t), color=AZUL, lw=1.6); axs[1, 0].set_ylim(-0.15, 1.45)
    axs[1, 0].set_title(r"(c) $x(t)=1$"); axs[1, 0].set_xlabel("$t$")
    impulsos(axs[1, 1], [0], [1], color=MAGENTA); axs[1, 1].set_xlim(-5, 5); axs[1, 1].set_ylim(-0.15, 1.45)
    axs[1, 1].set_title(r"(d) $2\pi\,\delta(\omega)$"); axs[1, 1].set_xlabel(r"$\omega$")
    marcas(axs[1, 1], "y", [0, 1], ["0", r"$2\pi$"])
    for a in axs.flat:
        ejes_cero(a)
    fig.tight_layout(h_pad=0.6, w_pad=1.0)
    guardar(fig, "cap7_impulso_constante")


def senoidales():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    impulsos(axs[0], [-1, 1], [1, 1], color=AZUL)
    impulsos(axs[1], [-1, 1], [1, -1], color=MAGENTA)
    for a, tit in zip(axs, [r"(a) $\cos(\omega_0t)$: $X(\omega)/\pi$ (real)", r"(b) $\mathrm{sen}(\omega_0t)$: $\mathrm{Im}\{X(\omega)\}/\pi$"]):
        a.set_xlim(-2, 2); a.set_ylim(-1.45, 1.45); ejes_cero(a)
        marcas(a, "x", [-1, 0, 1], [r"$-\omega_0$", "0", r"$\omega_0$"]); a.set_xlabel(r"$\omega$"); a.set_title(tit)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_senoidales")


def exp_unilateral():
    a = 1.0
    fig, axs = figura(1, 3, alto=2.4, ancho=ANCHO_COMPLETO)
    t = np.linspace(-1, 5, 2000)
    axs[0].plot(t, np.where(t >= 0, np.exp(-a*t), 0), color=AZUL, lw=1.5); ejes_cero(axs[0])
    axs[0].set_ylim(-0.1, 1.3); axs[0].set_xlabel("$at$"); axs[0].set_title(r"(a) $e^{-at}u(t)$")
    w = np.linspace(-5, 5, 2000)
    axs[1].plot(w, 1/np.sqrt(a**2 + w**2), color=MAGENTA, lw=1.5); ejes_cero(axs[1])
    guia(axs[1], y=1/np.sqrt(2), color=GRIS, lw=0.8, referencia=True)
    marcas(axs[1], "y", [0, 1/np.sqrt(2), 1], ["0", "0.71", "1"])
    marcas(axs[1], "x", [-4, -1, 1, 4], ["$-4a$", "$-a$", "$a$", "$4a$"])
    axs[1].set_ylim(0, 1.25); axs[1].set_xlabel(r"$\omega$"); axs[1].set_ylabel(r"$a\,|X(\omega)|$"); axs[1].set_title(r"(b) magnitud")
    axs[2].plot(w, -np.degrees(np.arctan(w/a)), color=VERDE, lw=1.5); ejes_cero(axs[2])
    axs[2].set_yticks([-90, -45, 0, 45, 90])
    marcas(axs[2], "x", [-4, -1, 1, 4], ["$-4a$", "$-a$", "$a$", "$4a$"])
    axs[2].set_ylim(-105, 105); axs[2].set_xlabel(r"$\omega$"); axs[2].set_ylabel("grados"); axs[2].set_title(r"(c) fase")
    fig.tight_layout(w_pad=0.8)
    guardar(fig, "cap7_exp_unilateral")


def exp_bilateral():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    t = np.linspace(-4, 4, 2000); w = np.linspace(-8, 8, 2000)
    for a, c in [(1, AZUL), (2, MAGENTA)]:
        axs[0].plot(t, np.exp(-a*np.abs(t)), color=c, lw=1.5, label=f"$a={a}$")
        axs[1].plot(w, 2*a/(a**2 + w**2), color=c, lw=1.5, label=f"$a={a}$")
    ejes_cero(axs[0]); ejes_cero(axs[1])
    axs[0].set_ylim(-0.05, 1.5); axs[0].set_xlabel("$t$"); axs[0].set_title(r"(a) $e^{-a|t|}$")
    axs[1].set_ylim(-0.1, 2.9); axs[1].set_xlabel(r"$\omega$"); axs[1].set_title(r"(b) $\frac{2a}{a^2+\omega^2}$")
    leyenda(axs[0]); leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_exp_bilateral")


def signo_escalon():
    fig, axs = figura(2, 2, alto=3.8, ancho=ANCHO_COMPLETO)
    t = np.linspace(-3, 3, 2000)
    axs[0, 0].plot(t[t < 0], -np.ones((t < 0).sum()), color=AZUL, lw=1.6)
    axs[0, 0].plot(t[t > 0], np.ones((t > 0).sum()), color=AZUL, lw=1.6)
    for a_, c in [(1, GRIS_CLARO), (0.3, GRIS)]:
        axs[0, 0].plot(t, np.sign(t)*np.exp(-a_*np.abs(t)), color=c, lw=1.0, ls="--")
    axs[0, 0].set_ylim(-1.4, 1.4); axs[0, 0].set_title(r"(a) $\mathrm{sgn}(t)$ y aproximaciones $e^{-a|t|}\mathrm{sgn}(t)$")
    w = np.linspace(-6, 6, 4000); w = w[np.abs(w) > 0.12]
    axs[0, 1].plot(w[w < 0], 2/np.abs(w[w < 0]), color=MAGENTA, lw=1.5)
    axs[0, 1].plot(w[w > 0], 2/np.abs(w[w > 0]), color=MAGENTA, lw=1.5)
    axs[0, 1].set_ylim(0, 8); axs[0, 1].set_title(r"(b) $|2/(j\omega)|=2/|\omega|$")
    axs[1, 0].plot(t[t < 0], np.zeros((t < 0).sum()), color=AZUL, lw=1.6)
    axs[1, 0].plot(t[t > 0], np.ones((t > 0).sum()), color=AZUL, lw=1.6)
    guia(axs[1, 0], y=0.5, color=GRIS, lw=0.8, referencia=True)
    axs[1, 0].set_ylim(-0.3, 1.4); axs[1, 0].set_title(r"(c) $u(t)=\frac{1}{2}+\frac{1}{2}\mathrm{sgn}(t)$")
    axs[1, 1].plot(w[w < 0], 1/np.abs(w[w < 0]), color=MAGENTA, lw=1.5)
    axs[1, 1].plot(w[w > 0], 1/np.abs(w[w > 0]), color=MAGENTA, lw=1.5)
    impulsos(axs[1, 1], [0], [6], color=AZUL)
    marcas(axs[1, 1], "y", [0, 6], ["0", r"$\pi\delta(\omega)$"])
    axs[1, 1].set_ylim(0, 8); axs[1, 1].set_title(r"(d) $\pi\delta(\omega)+1/(j\omega)$, magnitud")
    for a in axs[:, 0]:
        ejes_cero(a); a.set_xlabel("$t$")
    for a in axs[:, 1]:
        ejes_cero(a, y=False); a.set_xlabel(r"$\omega$")
    fig.tight_layout(h_pad=0.6, w_pad=1.0)
    guardar(fig, "cap7_signo_escalon")


def triangular():
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.5]))
    t = np.linspace(-1.5, 1.5, 3000)
    axs[0].plot(t, np.where(np.abs(t) < 0.5, 1, 0), color=GRIS, lw=1.3, ls="--", label="rectangular")
    axs[0].plot(t, np.maximum(1 - np.abs(t), 0), color=AZUL, lw=1.6, label="triangular")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.1, 1.55); axs[0].set_xlabel(r"$t/\tau$")
    marcas(axs[0], "x", [-1, -0.5, 0, 0.5, 1], [r"$-\tau$", r"$-\frac{\tau}{2}$", "0", r"$\frac{\tau}{2}$", r"$\tau$"])
    axs[0].set_title(r"(a) misma área $A\tau$")
    wt = np.linspace(0.01, 12*np.pi, 6000)
    axs[1].plot(wt, 20*np.log10(np.maximum(np.abs(Sa(wt/2)), 1e-5)), color=GRIS, lw=1.1, ls="--", label="rectangular")
    axs[1].plot(wt, 20*np.log10(np.maximum(Sa(wt/2)**2, 1e-5)), color=AZUL, lw=1.4, label="triangular")
    marcas(axs[1], "x", [0, 2*np.pi, 4*np.pi, 6*np.pi, 8*np.pi, 10*np.pi, 12*np.pi], ["0", r"$2\pi$", r"$4\pi$", r"$6\pi$", r"$8\pi$", r"$10\pi$", r"$12\pi$"])
    axs[1].set_ylim(-70, 12); axs[1].set_xlabel(r"$\omega\tau$"); axs[1].set_ylabel(r"$|X|/(A\tau)$ (dB)"); axs[1].set_title("(b) espectros en decibeles")
    leyenda(axs[0]); leyenda(axs[1], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_triangular")


def gaussiana():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    t = np.linspace(-4, 4, 2000); w = np.linspace(-4, 4, 2000)
    for s, c in [(1, AZUL), (0.5, MAGENTA)]:
        axs[0].plot(t, np.exp(-t**2/(2*s**2)), color=c, lw=1.5, label=rf"$\sigma={s:g}$")
        axs[1].plot(w, s*np.sqrt(2*np.pi)*np.exp(-s**2*w**2/2), color=c, lw=1.5, label=rf"$\sigma={s:g}$")
    ejes_cero(axs[0]); ejes_cero(axs[1])
    axs[0].set_ylim(-0.05, 1.5); axs[0].set_xlabel("$t$"); axs[0].set_title(r"(a) $e^{-t^2/(2\sigma^2)}$")
    axs[1].set_ylim(-0.1, 3.7); axs[1].set_xlabel(r"$\omega$"); axs[1].set_title(r"(b) $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$")
    leyenda(axs[0]); leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_gaussiana")


def tren():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    k = np.arange(-3, 4)
    impulsos(axs[0], k, np.ones_like(k), color=AZUL)
    axs[0].set_xlim(-3.6, 3.6); axs[0].set_ylim(-0.15, 1.45); ejes_cero(axs[0])
    marcas(axs[0], "x", [-2, -1, 0, 1, 2], [r"$-2T_0$", r"$-T_0$", "0", r"$T_0$", r"$2T_0$"]); axs[0].set_xlabel("$t$")
    axs[0].set_title(r"(a) $\sum_k\delta(t-kT_0)$")
    impulsos(axs[1], k, np.ones_like(k), color=MAGENTA)
    axs[1].set_xlim(-3.6, 3.6); axs[1].set_ylim(-0.15, 1.45); ejes_cero(axs[1])
    marcas(axs[1], "x", [-2, -1, 0, 1, 2], [r"$-2\omega_0$", r"$-\omega_0$", "0", r"$\omega_0$", r"$2\omega_0$"]); axs[1].set_xlabel(r"$\omega$")
    marcas(axs[1], "y", [0, 1], ["0", r"$\omega_0$"])
    axs[1].set_title(r"(b) $\omega_0\sum_n\delta(\omega-n\omega_0)$")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_tren")


def ej7_1():
    fig, ax = figura()
    impulsos(ax, [0], [6], color=AZUL, label="componente DC")
    impulsos(ax, [-100, 100], [4, 4], color=MAGENTA, label=r"$4\cos(100t)$: real")
    impulsos(ax, [-300, 300], [2, 2], color=VERDE, label=r"$2\,\mathrm{sen}(300t)$: imaginaria")
    ax.set_xlim(-380, 380); ax.set_ylim(0, 8.4); ax.axhline(0, color=GRIS, lw=0.7, gid=REF)
    ax.set_xticks([-300, -100, 0, 100, 300]); ax.set_xlabel(r"$\omega$ (rad/s)"); ax.set_ylabel(r"área $/\pi$")
    leyenda(ax)
    guardar(fig, "cap7_ej7_1")


def ej7_2():
    RC = 1e-3
    f = np.logspace(0, 5, 1000); w = 2*np.pi*f
    H = 1/(1 + 1j*w*RC)
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    axs[0].semilogx(f, 20*np.log10(np.abs(H)), color=MAGENTA, lw=1.5)
    guia(axs[0], x=1/(2*np.pi*RC), color=GRIS, lw=0.8, referencia=True)
    axs[0].set_ylim(-45, 6); axs[0].set_xlabel("$f$ (Hz)"); axs[0].set_ylabel(r"$|H|$ (dB)"); axs[0].set_title("(a) magnitud")
    axs[1].semilogx(f, np.degrees(np.angle(H)), color=VERDE, lw=1.5)
    guia(axs[1], x=1/(2*np.pi*RC), color=GRIS, lw=0.8, referencia=True)
    axs[1].set_ylim(-100, 10); axs[1].set_yticks([-90, -45, 0]); axs[1].set_xlabel("$f$ (Hz)"); axs[1].set_ylabel(r"$\angle H$ (grados)"); axs[1].set_title("(b) fase")
    for a in axs:
        a.grid(True, which="both", color="#EFEFEF", lw=0.5)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_ej7_2")


def ej7_3():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    s = 1e-6; t = np.linspace(-4e-6, 4e-6, 2000)
    axs[0].plot(t*1e6, np.exp(-t**2/(2*s**2)), color=AZUL, lw=1.5); ejes_cero(axs[0])
    axs[0].set_ylim(-0.05, 1.3); axs[0].set_xlabel(r"$t$ ($\mu$s)"); axs[0].set_title(r"(a) pulso, $\sigma=1\ \mu$s")
    f = np.linspace(0, 600e3, 2000)
    axs[1].plot(f/1e3, 20*np.log10(np.exp(-(2*np.pi*f*s)**2/2)), color=MAGENTA, lw=1.5)
    guia(axs[1], y=-3, color=GRIS, lw=0.8, label=r"$-3$ dB", referencia=True)
    guia(axs[1], x=132.5, color=GRIS, lw=0.8, ls=":", referencia=True)
    axs[1].set_ylim(-60, 6); axs[1].set_xlabel("$f$ (kHz)"); axs[1].set_ylabel(r"$|X(f)/X(0)|$ (dB)"); axs[1].set_title("(b) espectro")
    leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap7_ej7_3")


def ej7_4():
    fig, axs = figura(1, 3, alto=2.3, ancho=ANCHO_COMPLETO)
    t = np.linspace(-3, 3, 3000)
    axs[0].plot(t, np.exp(-2*np.abs(t)), color=AZUL, lw=1.5); axs[0].set_ylim(-0.1, 1.3); axs[0].set_title(r"(a) $e^{-2|t|}$")
    axs[1].plot(t[t < 0], 0*t[t < 0], color=AZUL, lw=1.5); axs[1].plot(t[t > 0], 2 + 0*t[t > 0], color=AZUL, lw=1.5)
    axs[1].set_ylim(-0.3, 2.6); axs[1].set_title(r"(b) $2u(t)$")
    tt = np.linspace(0, 0.3, 3000)
    axs[2].plot(tt*1e3, 10*np.cos(50*tt), color=AZUL, lw=1.3); axs[2].set_ylim(-12, 12); axs[2].set_title(r"(c) $10\cos(50t)$")
    for a in axs[:2]:
        ejes_cero(a); a.set_xlabel("$t$ (s)")
    ejes_cero(axs[2], y=False); axs[2].set_xlabel("$t$ (ms)")
    fig.tight_layout(w_pad=0.8)
    guardar(fig, "cap7_ej7_4")


def ej7_5():
    fig, ax = figura()
    n = np.array([-7, -5, -3, -1, 1, 3, 5, 7])
    impulsos(ax, n, 4/np.abs(n), color=MAGENTA)
    w = np.linspace(-8, 8, 2000); w = w[np.abs(w) > 0.45]
    ax.plot(w[w < 0], 4/np.abs(w[w < 0]), color=GRIS, lw=0.9, ls="--", label=r"envolvente $4/|n|$")
    ax.plot(w[w > 0], 4/np.abs(w[w > 0]), color=GRIS, lw=0.9, ls="--")
    ax.set_xlim(-8, 8); ax.set_ylim(0, 6.5); ax.axhline(0, color=GRIS, lw=0.7, gid=REF)
    ax.set_xticks(n); ax.set_xlabel(r"$\omega/\omega_0$"); ax.set_ylabel("magnitud del área")
    leyenda(ax)
    guardar(fig, "cap7_ej7_5")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [impulso_limite, impulso_constante, senoidales, exp_unilateral, exp_bilateral, signo_escalon,
               triangular, gaussiana, tren, ej7_1, ej7_2, ej7_3, ej7_4, ej7_5]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
