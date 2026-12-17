# -*- coding: utf-8 -*-
"""Figuras del Capítulo 11: Aplicaciones de Fourier en comunicaciones.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap11.py"""
from estilo_libro import *

Sa = lambda x: np.sinc(np.asarray(x)/np.pi)
tri = lambda f, B: np.maximum(1 - np.abs(f)/B, 0)


def traslacion():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 2]))
    f = np.linspace(-2, 2, 2000)
    axs[0].plot(f, tri(f, 1), color=AZUL, lw=1.6); axs[0].fill_between(f, 0, tri(f, 1), color=SOMBRA)
    marcas(axs[0], "x", [-1, 0, 1], ["$-B$", "0", "$B$"]); axs[0].set_ylim(0, 1.4); axs[0].set_title(r"(a) mensaje $|M(f)|$"); axs[0].set_xlabel("$f$")
    f = np.linspace(-14, 14, 4000)
    S = 0.5*tri(f - 10, 1) + 0.5*tri(f + 10, 1)
    axs[1].plot(f, S, color=MAGENTA, lw=1.6); axs[1].fill_between(f, 0, S, color=SOMBRA2)
    marcas(axs[1], "x", [-10, 0, 10], ["$-f_c$", "0", "$f_c$"]); axs[1].set_ylim(0, 1.4); axs[1].set_xlabel("$f$")
    axs[1].set_title(r"(b) señal modulada $|S(f)|$")
    cota(axs[1], 9, 11, 0.75, "$2B$")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap11_traslacion")


def am_tono():
    fc, fm = 20, 1
    t = np.linspace(0, 2, 6000)
    fig, axs = figura(1, 3, alto=2.4, ancho=ANCHO_COMPLETO)
    for ax, mu, tit in zip(axs[:2], [0.5, 1.5], [r"(a) $\mu=0.5$", r"(b) $\mu=1.5$: sobremodulación"]):
        env = 1 + mu*np.cos(2*np.pi*fm*t)
        ax.plot(t, env*np.cos(2*np.pi*fc*t), color=AZUL, lw=0.7)
        ax.plot(t, env, color=MAGENTA, lw=1.3, ls="--")
        ejes_cero(ax, y=False); ax.set_ylim(-2.8, 3.6); ax.set_xlabel(r"$t/T_m$"); ax.set_title(tit, fontsize=9.5)
    impulsos(axs[2], [-1, 0, 1], [0.25, 1, 0.25], color=MAGENTA)
    axs[2].set_xlim(-2, 2); axs[2].set_ylim(0, 1.4); axs[2].axhline(0, color=GRIS, lw=0.7, gid=REF)
    marcas(axs[2], "x", [-1, 0, 1], [r"$f_c-f_m$", r"$f_c$", r"$f_c+f_m$"])
    marcas(axs[2], "y", [0, 0.25, 1], ["0", r"$\mu A_c/4$", r"$A_c/2$"])
    axs[2].set_title(r"(c) espectro ($f>0$), $\mu=0.5$", fontsize=9.5)
    fig.tight_layout(w_pad=0.6)
    guardar(fig, "cap11_am_tono")


def demodulacion():
    fig, axs = figura(3, 1, alto=4.4, ancho=ANCHO, sharex=True)
    f = np.linspace(-24, 24, 6000)
    axs[0].plot(f, 0.5*tri(f - 10, 1) + 0.5*tri(f + 10, 1), color=MAGENTA, lw=1.5)
    axs[0].set_title(r"(a) señal recibida $S(f)$", fontsize=9.5)
    prod = tri(f, 1) + 0.5*tri(f - 20, 1) + 0.5*tri(f + 20, 1)
    axs[1].plot(f, prod, color=AZUL, lw=1.5)
    axs[1].plot(f, np.where(np.abs(f) < 5, 1.25, 0), color=GRIS, lw=1.1, ls="--", label="filtro pasabajas")
    axs[1].set_title(r"(b) producto $2s(t)\cos(\omega_ct)$", fontsize=9.5)
    axs[2].plot(f, tri(f, 1), color=VERDE, lw=1.5)
    axs[2].set_title(r"(c) salida: $M(f)$ recuperado", fontsize=9.5)
    for a in axs:
        ejes_cero(a); a.set_ylim(0, 1.7)
    marcas(axs[2], "x", [-20, -10, 0, 10, 20], [r"$-2f_c$", r"$-f_c$", "0", r"$f_c$", r"$2f_c$"]); axs[2].set_xlabel("$f$")
    leyenda(axs[1])
    fig.tight_layout(h_pad=0.4)
    guardar(fig, "cap11_demodulacion")


def fdm():
    f = np.linspace(0, 28, 5000)
    fig, ax = figura(alto=2.5)
    for k, c in zip([0, 1, 2], [AZUL, MAGENTA, VERDE]):
        fc = 8 + 8*k
        S = 0.5*tri(f - fc, 3)
        ax.plot(f, S, color=c, lw=1.5, label=f"canal {k+1}")
        ax.fill_between(f, 0, S, color=c, alpha=0.15)
    ax.plot(f, np.where((f > 12.6) & (f < 19.4), 0.75, 0), color=GRIS, lw=1.1, ls="--", label="filtro del receptor (canal 2)")
    ax.set_xticks([8, 16, 24]); ax.set_xticklabels(["$f_1$", "$f_2$", "$f_3$"]); ax.set_xlabel("$f$ (kHz)")
    ax.set_ylim(0, 1.25); ax.set_xlim(0, 28)
    leyenda(ax, ncol=2)
    guardar(fig, "cap11_fdm")


def bpsk():
    f = np.linspace(-6, 6, 4000)
    fig, ax = figura()
    ax.plot(f, 20*np.log10(np.abs(Sa(np.pi*f)) + 1e-6), color=MAGENTA, lw=1.4)
    guia(ax, x=[-1, 1], color=GRIS, lw=0.8, referencia=True)
    ax.set_ylim(-45, 6); ax.set_xlabel(r"$(f-f_c)\,T$"); ax.set_ylabel("dB")
    cota(ax, -1, 1, 3, "$2/T$", color=GRIS)
    ax.set_ylim(-45, 12)
    guardar(fig, "cap11_bpsk")


def ruido():
    f = np.linspace(-5, 5, 3000)
    fig, ax = figura()
    ax.fill_between(f, 0, 0.12, color=SOMBRA2, label=r"ruido blanco, $N_0/2$")
    ax.plot(f, 0.12 + 0.8*tri(f, 1.2), color=MAGENTA, lw=1.5, label="señal + ruido")
    ax.plot(f, np.where(np.abs(f) < 1.3, 1.1, 0), color=GRIS, lw=1.1, ls="--", label="filtro del receptor")
    marcas(ax, "x", [-1.3, 0, 1.3], ["$-B$", "0", "$B$"])
    ax.set_ylim(0, 1.75); ax.set_xlabel("$f$"); ax.set_ylabel("densidad espectral de potencia")
    leyenda(ax)
    guardar(fig, "cap11_ruido")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [traslacion, am_tono, demodulacion, fdm, bpsk, ruido]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
