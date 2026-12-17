# -*- coding: utf-8 -*-
"""Figuras del Capítulo 6: De la serie de Fourier a la transformada de Fourier.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap06.py"""
from estilo_libro import *

Sa = lambda x: np.sinc(np.asarray(x)/np.pi)


def tren(t, T, T0):
    """Tren de pulsos rectangulares de ancho T y periodo T0 (T0=None: un solo pulso)."""
    if T0 is None:
        return np.where(np.abs(t) < T/2, 1.0, 0.0)
    return np.where(np.abs((t + T0/2) % T0 - T0/2) < T/2, 1.0, 0.0)


def copias():
    t = np.linspace(-9, 9, 6000)
    fig, axs = figura(3, 1, alto=3.6, ancho=ANCHO, sharex=True)
    for ax, T0, tit in zip(axs, [2, 4, None], [r"(a) $T_0=2T$", r"(b) $T_0=4T$", r"(c) $T_0\to\infty$: un solo pulso"]):
        ax.plot(t, tren(t, 1, T0), color=AZUL, lw=1.4)
        ax.set_ylim(-0.25, 1.45); ax.set_yticks([0, 1]); ax.set_title(tit, fontsize=9.5)
        ejes_cero(ax, y=False)
    axs[-1].set_xlabel("$t/T$")
    fig.tight_layout(h_pad=0.4)
    guardar(fig, "cap6_copias")


def convergencia():
    fig, axs = figura(3, 1, alto=4.2, ancho=ANCHO, sharex=True)
    w = np.linspace(-6*np.pi, 6*np.pi, 3000)
    for ax, k, tit in zip(axs, [2, 4, 8], [r"(a) $T_0=2T$, $\Delta\omega=\pi/T$", r"(b) $T_0=4T$, $\Delta\omega=\pi/(2T)$", r"(c) $T_0=8T$, $\Delta\omega=\pi/(4T)$"]):
        ax.plot(w, Sa(w/2), color=GRIS, lw=1.0, ls="--", label=r"$X(\omega)=T\,Sa(\omega T/2)$")
        n = np.arange(-3*k, 3*k + 1); wn = 2*np.pi*n/k
        tallos(ax, wn, Sa(wn/2), color=MAGENTA, ms=3.2, lw=1.1, label=r"$T_0C_n$")
        ax.axhline(0, color=GRIS, lw=0.6, gid=REF)
        ax.set_ylim(-0.4, 1.75); ax.set_title(tit, fontsize=9.5)
        leyenda(ax, ncol=2)
    marcas(axs[-1], "x", [-6*np.pi, -4*np.pi, -2*np.pi, 0, 2*np.pi, 4*np.pi, 6*np.pi],
           [r"$-6\pi$", r"$-4\pi$", r"$-2\pi$", "0", r"$2\pi$", r"$4\pi$", r"$6\pi$"])
    axs[-1].set_xlabel(r"$\omega T$")
    fig.tight_layout(h_pad=0.4)
    guardar(fig, "cap6_convergencia")


def pulso():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.5]))
    t = np.linspace(-1.2, 1.2, 2000)
    axs[0].plot(t, tren(t, 1, None), color=AZUL, lw=1.6); ejes_cero(axs[0])
    marcas(axs[0], "x", [-0.5, 0, 0.5], [r"$-T/2$", "0", r"$T/2$"]); marcas(axs[0], "y", [0, 1], ["0", "$A$"])
    axs[0].set_ylim(-0.2, 1.35); axs[0].set_xlabel("$t$"); axs[0].set_title(r"(a) $x(t)$")
    w = np.linspace(-6*np.pi, 6*np.pi, 3000)
    axs[1].plot(w, Sa(w/2), color=MAGENTA, lw=1.5); ejes_cero(axs[1])
    marcas(axs[1], "x", [-4*np.pi, -2*np.pi, 0, 2*np.pi, 4*np.pi], [r"$-\frac{4\pi}{T}$", r"$-\frac{2\pi}{T}$", "0", r"$\frac{2\pi}{T}$", r"$\frac{4\pi}{T}$"])
    marcas(axs[1], "y", [0, 1], ["0", "$AT$"])
    axs[1].set_ylim(-0.35, 1.3); axs[1].set_xlabel(r"$\omega$"); axs[1].set_title(r"(b) $X(\omega)=AT\,Sa(\omega T/2)$")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap6_pulso")


def funcion_sa():
    x = np.linspace(-5*np.pi, 5*np.pi, 3000)
    fig, ax = figura()
    ax.plot(x, Sa(x), color=AZUL, lw=1.5, label=r"$Sa(x)=\mathrm{sen}\,x/x$")
    for s_ in (-1, 1):
        xe = s_*np.linspace(np.pi/2, 5*np.pi, 800)
        ax.plot(xe, 1/np.abs(xe), color=GRIS, lw=0.9, ls=":", label=r"envolvente $\pm1/|x|$" if s_ == 1 else None)
        ax.plot(xe, -1/np.abs(xe), color=GRIS, lw=0.9, ls=":")
    ejes_cero(ax)
    marcas(ax, "x", [k*np.pi for k in range(-5, 6)], [rf"${k}\pi$" if abs(k) > 1 else ("0" if k == 0 else (r"$\pi$" if k == 1 else r"$-\pi$")) for k in range(-5, 6)])
    ax.set_ylim(-0.45, 1.45); ax.set_xlabel("$x$")
    leyenda(ax)
    guardar(fig, "cap6_sa")


def duracion():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.5]))
    t = np.linspace(-1.5, 1.5, 3000)
    w = np.linspace(-8*np.pi, 8*np.pi, 4000)
    for Tk, c, lab in [(2, AZUL, "$2T$"), (1, MAGENTA, "$T$"), (0.5, NARANJA, "$T/2$")]:
        axs[0].plot(t, tren(t, Tk, None), color=c, lw=1.4, label=f"duración {lab}")
        axs[1].plot(w, Tk*Sa(w*Tk/2), color=c, lw=1.4, label=f"duración {lab}")
    ejes_cero(axs[0]); ejes_cero(axs[1])
    axs[0].set_ylim(-0.2, 1.9); axs[0].set_xlabel("$t/T$"); axs[0].set_title("(a) pulsos de amplitud $A$")
    marcas(axs[1], "x", [-4*np.pi, -2*np.pi, 0, 2*np.pi, 4*np.pi], [r"$-\frac{4\pi}{T}$", r"$-\frac{2\pi}{T}$", "0", r"$\frac{2\pi}{T}$", r"$\frac{4\pi}{T}$"])
    axs[1].set_ylim(-0.6, 3.1); axs[1].set_xlabel(r"$\omega$"); axs[1].set_ylabel(r"$X(\omega)/(AT)$"); axs[1].set_title("(b) espectros")
    leyenda(axs[0]); leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap6_duracion")


def generalizado():
    w = np.linspace(-3*np.pi, 3*np.pi, 6000)
    fig, ax = figura()
    for T, c in [(1, GRIS), (4, AZUL), (16, MAGENTA)]:
        ax.plot(w, T*Sa(w*T/2), color=c, lw=1.2, label=f"$T={T}$")
    ejes_cero(ax)
    marcas(ax, "x", [-2*np.pi, -np.pi, 0, np.pi, 2*np.pi], [r"$-2\pi$", r"$-\pi$", "0", r"$\pi$", r"$2\pi$"])
    ax.set_xlabel(r"$\omega$ (rad/s)"); ax.set_ylabel(r"$T\,Sa(\omega T/2)$"); ax.set_ylim(-4, 21)
    leyenda(ax, title=r"área $=2\pi$ en los tres casos")
    guardar(fig, "cap6_generalizado")


def manchester():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.5]))
    t = np.linspace(-1, 1, 3000)
    x = np.where((t > -0.5) & (t < 0), 1.0, 0.0) - np.where((t >= 0) & (t < 0.5), 1.0, 0.0)
    axs[0].plot(t, x, color=AZUL, lw=1.6); ejes_cero(axs[0])
    marcas(axs[0], "x", [-0.5, 0, 0.5], [r"$-T/2$", "0", r"$T/2$"]); marcas(axs[0], "y", [-1, 0, 1], ["$-A$", "0", "$A$"])
    axs[0].set_ylim(-1.35, 1.35); axs[0].set_xlabel("$t$"); axs[0].set_title("(a) bit Manchester")
    fT = np.linspace(-4, 4, 3000); w = 2*np.pi*fT
    axs[1].plot(fT, np.abs(Sa(w/2)), color=GRIS, lw=1.2, ls="--", label="pulso rectangular")
    axs[1].plot(fT, np.abs(w/4*Sa(w/4)**2), color=MAGENTA, lw=1.5, label="Manchester")
    axs[1].axhline(0, color=GRIS, lw=0.6, gid=REF)
    axs[1].set_ylim(0, 1.45); axs[1].set_xlabel("$fT$"); axs[1].set_ylabel(r"$|X|/(AT)$"); axs[1].set_title("(b) magnitud de los espectros")
    leyenda(axs[1], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap6_manchester")


def inversa_rect():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.5]))
    w = np.linspace(-2, 2, 2000)
    axs[0].plot(w, np.where(np.abs(w) < 1, 1.0, 0.0), color=MAGENTA, lw=1.6); ejes_cero(axs[0])
    marcas(axs[0], "x", [-1, 0, 1], [r"$-W$", "0", r"$W$"]); marcas(axs[0], "y", [0, 1], ["0", "1"])
    axs[0].set_ylim(-0.2, 1.35); axs[0].set_xlabel(r"$\omega$"); axs[0].set_title(r"(a) $X(\omega)$")
    t = np.linspace(-4*np.pi, 4*np.pi, 3000)
    axs[1].plot(t, Sa(t), color=AZUL, lw=1.5); ejes_cero(axs[1])
    marcas(axs[1], "x", [-3*np.pi, -2*np.pi, -np.pi, 0, np.pi, 2*np.pi, 3*np.pi],
           [r"$-\frac{3\pi}{W}$", r"$-\frac{2\pi}{W}$", r"$-\frac{\pi}{W}$", "0", r"$\frac{\pi}{W}$", r"$\frac{2\pi}{W}$", r"$\frac{3\pi}{W}$"])
    marcas(axs[1], "y", [0, 1], ["0", r"$W/\pi$"])
    axs[1].set_ylim(-0.35, 1.3); axs[1].set_xlabel("$t$"); axs[1].set_title(r"(b) $x(t)=\frac{W}{\pi}Sa(Wt)$")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap6_inversa_rect")


def inversa_exp():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    w = np.linspace(-5, 5, 2000)
    for a, c in [(1, AZUL), (0.5, MAGENTA)]:
        axs[0].plot(w, np.exp(-a*np.abs(w)), color=c, lw=1.5, label=f"$a={a:g}$")
    t = np.linspace(-5, 5, 2000)
    for a, c in [(1, AZUL), (0.5, MAGENTA)]:
        axs[1].plot(t, a/(np.pi*(a**2 + t**2)), color=c, lw=1.5, label=f"$a={a:g}$")
    ejes_cero(axs[0]); ejes_cero(axs[1])
    axs[0].set_ylim(-0.1, 1.5); axs[0].set_xlabel(r"$\omega$ (rad/s)"); axs[0].set_title(r"(a) $X(\omega)=e^{-a|\omega|}$")
    axs[1].set_ylim(-0.05, 0.9); axs[1].set_xlabel("$t$ (s)"); axs[1].set_title(r"(b) $x(t)=\frac{a}{\pi(a^2+t^2)}$")
    leyenda(axs[0]); leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap6_inversa_exp")


def martillo():
    f = np.linspace(0, 8000, 3000)
    fig, ax = figura()
    for tau, c, lab in [(0.2e-3, MAGENTA, r"punta dura, $\tau=0.2$ ms"), (2e-3, AZUL, r"punta blanda, $\tau=2$ ms")]:
        ax.plot(f/1000, 20*np.log10(np.maximum(np.abs(Sa(np.pi*f*tau)), 1e-4)), color=c, lw=1.4, label=lab)
    guia(ax, y=-10, color=GRIS, lw=0.8, label=r"$-10$ dB", referencia=True)
    ax.set_ylim(-40, 8); ax.set_xlim(0, 8); ax.set_xlabel("frecuencia (kHz)"); ax.set_ylabel(r"$|X(f)/X(0)|$ (dB)")
    leyenda(ax)
    guardar(fig, "cap6_p6_6")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [copias, convergencia, pulso, funcion_sa, duracion, generalizado, manchester, inversa_rect, inversa_exp, martillo]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
