# -*- coding: utf-8 -*-
"""Figuras del Capítulo 10: Filtros ideales y no ideales.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap10.py"""
from estilo_libro import *

Sa = lambda x: np.sinc(np.asarray(x)/np.pi)


def ideales():
    w = np.linspace(-3, 3, 3001)
    H = {"(a) pasabajas": np.abs(w) < 1, "(b) pasaaltas": np.abs(w) > 1,
         "(c) pasabanda": (np.abs(w) > 1) & (np.abs(w) < 2), "(d) rechazabanda": ~((np.abs(w) > 1) & (np.abs(w) < 2))}
    fig, axs = figura(2, 2, alto=3.6, ancho=ANCHO_COMPLETO)
    for ax, (tit, h) in zip(axs.flat, H.items()):
        ax.plot(w, h.astype(float), color=MAGENTA, lw=1.6)
        ejes_cero(ax); ax.set_ylim(-0.15, 1.4); ax.set_title(tit, fontsize=9.5)
        if "banda" in tit:
            marcas(ax, "x", [-2, -1, 0, 1, 2], [r"$-\omega_2$", r"$-\omega_1$", "0", r"$\omega_1$", r"$\omega_2$"])
        else:
            marcas(ax, "x", [-1, 0, 1], [r"$-\omega_c$", "0", r"$\omega_c$"])
        marcas(ax, "y", [0, 1], ["0", "1"])
    for ax in axs[1]:
        ax.set_xlabel(r"$\omega$")
    fig.tight_layout(h_pad=0.6, w_pad=1.0)
    guardar(fig, "cap10_ideales")


def especificaciones():
    w = np.linspace(0, 3, 3000)
    n = 5
    H = 1/np.sqrt(1 + (w/1.1)**(2*n))
    fig, ax = figura(alto=2.7)
    ax.fill_between([0, 1], 0.8, 1.0, color=SOMBRA, label="región permitida en la banda de paso")
    ax.fill_between([1.8, 3], 0, 0.2, color=SOMBRA2, label="región permitida en la banda de rechazo")
    ax.plot(w, H, color=MAGENTA, lw=1.6, label=r"$|H(\omega)|$ de un filtro real")
    guia(ax, x=[1, 1.8], color=GRIS, lw=0.8, referencia=True)
    marcas(ax, "x", [0, 1, 1.8], ["0", r"$\omega_p$", r"$\omega_r$"])
    marcas(ax, "y", [0, 0.2, 0.8, 1], ["0", r"$\delta_r$", r"$1-\delta_p$", "1"])
    ax.set_xlim(0, 3); ax.set_ylim(0, 2.1); ax.set_xlabel(r"$\omega$")
    cota(ax, 1, 1.8, 1.12, "transición", color=GRIS)
    leyenda(ax)
    guardar(fig, "cap10_especificaciones")


def butterworth():
    w = np.logspace(-1, 1, 1000)
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO)
    for n, c in [(1, GRIS), (2, AZUL), (4, VERDE), (8, MAGENTA)]:
        axs[0].semilogx(w, -10*np.log10(1 + w**(2*n)), color=c, lw=1.4, label=f"$n={n}$")
    axs[0].semilogx(w, np.where(w < 1, 0, -200), color="k", lw=0.9, ls=":", label="ideal")
    axs[0].set_ylim(-80, 8); axs[0].set_xlabel(r"$\omega/\omega_c$"); axs[0].set_ylabel(r"$|H|$ (dB)"); axs[0].set_title("(a) magnitud")
    wl = np.linspace(0.01, 3, 1500)
    for n, c in [(1, GRIS), (2, AZUL), (4, VERDE), (8, MAGENTA)]:
        k = np.arange(n)
        p = np.exp(1j*np.pi*(2*k + n + 1)/(2*n))
        H = np.array([1/np.prod(1j*x - p) for x in wl])
        ph = np.unwrap(np.angle(H))
        tg = -np.gradient(ph, wl)
        axs[1].plot(wl, tg, color=c, lw=1.4, label=f"$n={n}$")
    axs[1].set_ylim(0, 15); axs[1].set_xlabel(r"$\omega/\omega_c$"); axs[1].set_ylabel(r"$\omega_c\tau_g$"); axs[1].set_title("(b) retardo de grupo")
    for a in axs:
        a.grid(True, which="both", color="#EFEFEF", lw=0.5)
    leyenda(axs[0]); leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap10_butterworth")


def escalon_ideal():
    wt = np.linspace(-20, 20, 40001)
    Sa_ = Sa(wt); dx = wt[1] - wt[0]
    Si = np.cumsum(Sa_)*dx; Si -= Si[len(wt)//2]
    y = 0.5 + Si/np.pi
    fig, ax = figura()
    ax.plot(wt, np.where(wt >= 0, 1, 0), color=GRIS, lw=1.2, ls="--", label=r"entrada $u(t)$")
    ax.plot(wt, y, color=AZUL, lw=1.6, label=r"salida $\frac{1}{2}+\frac{1}{\pi}\mathrm{Si}(\omega_ct)$")
    guia(ax, y=1.0895, color=GRIS_CLARO, lw=0.8, label="8.95 % de sobretiro", referencia=True)
    ejes_cero(ax); ax.set_ylim(-0.2, 1.75); ax.set_xlabel(r"$\omega_ct$")
    leyenda(ax)
    guardar(fig, "cap10_escalon")


def ventanas():
    T = 20*np.pi
    t = np.linspace(-T, T, 100001); dt = t[1] - t[0]
    h = Sa(t)/np.pi
    w = np.linspace(0, 2, 1201)
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.4]))
    tt = t[np.abs(t) < 25]
    axs[0].plot(tt, Sa(tt)/np.pi, color=AZUL, lw=1.2, label="rectangular")
    axs[0].plot(tt, Sa(tt)/np.pi*0.5*(1 + np.cos(np.pi*tt/T)), color=MAGENTA, lw=1.2, ls="--", label="Hann")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.1, 0.5); axs[0].set_xlabel(r"$\omega_ct$"); axs[0].set_title("(a) respuesta al impulso truncada")
    for win, c, lab, ls in [(np.ones_like(t), AZUL, "rectangular", "-"), (0.5*(1 + np.cos(np.pi*t/T)), MAGENTA, "Hann", "--")]:
        Hw = np.array([np.sum(h*win*np.cos(wi*t))*dt for wi in w])
        axs[1].plot(w, 20*np.log10(np.abs(Hw) + 1e-6), color=c, lw=1.3, ls=ls, label=lab)
        print(lab, "max", np.abs(Hw).max(), "stop", 20*np.log10(np.abs(Hw[w > 1.05]).max()))
    axs[1].set_ylim(-90, 12); axs[1].set_xlabel(r"$\omega/\omega_c$"); axs[1].set_ylabel(r"$|H_T|$ (dB)"); axs[1].set_title("(b) respuesta en frecuencia")
    leyenda(axs[0]); leyenda(axs[1], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap10_ventanas")


def ej10_1():
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO)
    wk = np.array([300, 800, 1500]); A = np.array([1, 0.5, 0.8])
    Hb = 1/np.sqrt(1 + (wk/1000)**4)
    w = np.linspace(0, 2000, 1000)
    axs[0].plot(w, np.where(w < 1000, 1, 0), color=GRIS, lw=1.2, ls="--", label="ideal")
    axs[0].plot(w, 1/np.sqrt(1 + (w/1000)**4), color=VERDE, lw=1.3, label="Butterworth, $n=2$")
    tallos(axs[0], wk, A, color=AZUL, ms=4, label="entrada")
    axs[0].set_ylim(0, 1.55); axs[0].set_xlabel(r"$\omega$ (rad/s)"); axs[0].set_title("(a) componentes y filtros")
    t = np.linspace(0, 0.03, 4000)
    x = sum(a*np.cos(k*t) for a, k in zip(A, wk))
    yi = sum(a*np.cos(k*t) for a, k in zip(A[:2], wk[:2]))
    axs[1].plot(t*1e3, x, color=GRIS_CLARO, lw=1.6, label="entrada")
    axs[1].plot(t*1e3, yi, color=AZUL, lw=1.4, label="salida, filtro ideal")
    ejes_cero(axs[1], y=False); axs[1].set_ylim(-2.6, 3.8); axs[1].set_xlabel("$t$ (ms)"); axs[1].set_title("(b) señales")
    leyenda(axs[0]); leyenda(axs[1], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap10_ej10_1")


def ej_orden():
    w = np.logspace(2.3, 4, 800)
    fig, ax = figura()
    ax.fill_between([200, 1000], -1, 0, color=SOMBRA)
    ax.fill_between([3000, 10000], -100, -40, color=SOMBRA2)
    for n, c in [(4, GRIS), (5, MAGENTA)]:
        wc = 1000*(10**0.1 - 1)**(-1/(2*n))
        ax.semilogx(w, -10*np.log10(1 + (w/wc)**(2*n)), color=c, lw=1.5, label=f"$n={n}$")
    guia(ax, x=[1000, 3000], color=GRIS, lw=0.8, referencia=True)
    ax.set_xlim(200, 10000); ax.set_ylim(-75, 8); ax.set_xlabel(r"$\omega$ (rad/s)"); ax.set_ylabel(r"$|H|$ (dB)")
    ax.grid(True, which="both", color="#EFEFEF", lw=0.5)
    leyenda(ax)
    guardar(fig, "cap10_orden")


def notch():
    f = np.linspace(30, 90, 3000); f0, Q = 60, 10
    w, w0 = 2*np.pi*f, 2*np.pi*f0
    H = (w0**2 - w**2)/(w0**2 - w**2 + 1j*w*w0/Q)
    fig, ax = figura()
    ax.plot(f, 20*np.log10(np.abs(H) + 1e-6), color=MAGENTA, lw=1.5)
    guia(ax, y=-3, color=GRIS, lw=0.8, label=r"$-3$ dB", referencia=True)
    guia(ax, x=[57, 63], color=GRIS_CLARO, lw=0.8, referencia=True)
    ax.set_ylim(-45, 6); ax.set_xlabel("$f$ (Hz)"); ax.set_ylabel(r"$|H(f)|$ (dB)")
    leyenda(ax)
    guardar(fig, "cap10_notch")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [ideales, especificaciones, butterworth, escalon_ideal, ventanas, ej10_1, ej_orden, notch]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
