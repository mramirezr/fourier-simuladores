# -*- coding: utf-8 -*-
"""Figuras del Capítulo 8: Propiedades de la transformada de Fourier.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap08.py"""
from estilo_libro import *

Sa = lambda x: np.sinc(np.asarray(x)/np.pi)
G = lambda t, T: np.where(np.abs(t) < T/2, 1.0, 0.0)
PI_TICKS = ([-4*np.pi, -2*np.pi, 0, 2*np.pi, 4*np.pi], [r"$-\frac{4\pi}{T}$", r"$-\frac{2\pi}{T}$", "0", r"$\frac{2\pi}{T}$", r"$\frac{4\pi}{T}$"])


def desplazamiento():
    fig, axs = figura(1, 3, alto=2.4, ancho=ANCHO_COMPLETO)
    t = np.linspace(-1.2, 2.2, 3000)
    axs[0].plot(t, G(t, 1), color=GRIS, lw=1.2, ls="--", label=r"$G_T(t)$")
    axs[0].plot(t, G(t - 0.5, 1), color=AZUL, lw=1.6, label=r"$G_T(t-T/2)$")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.15, 1.75); axs[0].set_xlabel("$t/T$"); axs[0].set_title("(a) pulsos")
    w = np.linspace(-5*np.pi, 5*np.pi, 4001)
    axs[1].plot(w, np.abs(Sa(w/2)), color=MAGENTA, lw=1.5); ejes_cero(axs[1])
    marcas(axs[1], "x", *PI_TICKS); axs[1].set_ylim(0, 1.2); axs[1].set_xlabel(r"$\omega$"); axs[1].set_title(r"(b) $|X(\omega)|/T$, ambos")
    X = np.exp(-1j*w/2)*Sa(w/2)
    ph = np.angle(X); ph[np.abs(Sa(w/2)) < 1e-3] = np.nan
    axs[2].plot(w, np.where(np.abs(Sa(w/2)) > 1e-3, np.angle(Sa(w/2) + 0j), np.nan), color=GRIS, lw=1.2, ls="--", label="centrado")
    axs[2].plot(w, ph, color=VERDE, lw=1.5, label="retrasado")
    ejes_cero(axs[2]); marcas(axs[2], "x", *PI_TICKS)
    marcas(axs[2], "y", [-np.pi, 0, np.pi], [r"$-\pi$", "0", r"$\pi$"])
    axs[2].set_ylim(-4.0, 9.5); axs[2].set_xlabel(r"$\omega$"); axs[2].set_title(r"(c) $\angle X(\omega)$")
    leyenda(axs[0]); leyenda(axs[2])
    fig.tight_layout(w_pad=0.6)
    guardar(fig, "cap8_desplazamiento")


def escalamiento():
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.5]))
    t = np.linspace(-1.2, 1.2, 3000)
    axs[0].plot(t, G(t, 1), color=AZUL, lw=1.6, label=r"$G_T(t)$")
    axs[0].plot(t, G(2*t, 1), color=MAGENTA, lw=1.6, ls="--", label=r"$G_T(2t)$")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.15, 1.75); axs[0].set_xlabel("$t/T$")
    w = np.linspace(-8*np.pi, 8*np.pi, 4001)
    axs[1].plot(w, Sa(w/2), color=AZUL, lw=1.5, label=r"$T\,Sa(\omega T/2)$")
    axs[1].plot(w, 0.5*Sa(w/4), color=MAGENTA, lw=1.5, ls="--", label=r"$\frac{T}{2}Sa(\omega T/4)$")
    ejes_cero(axs[1]); marcas(axs[1], "x", *PI_TICKS)
    axs[1].set_ylim(-0.35, 1.6); axs[1].set_xlabel(r"$\omega$"); axs[1].set_ylabel(r"$X(\omega)/T$")
    leyenda(axs[0]); leyenda(axs[1], ncol=2)
    axs[0].set_title("(a) tiempo"); axs[1].set_title("(b) frecuencia")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap8_escalamiento")


def modulacion():
    s, fc = 1e-6, 2e6
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.4]))
    t = np.linspace(-4e-6, 4e-6, 6000); m = np.exp(-t**2/(2*s**2))
    axs[0].plot(t*1e6, m*np.cos(2*np.pi*fc*t), color=AZUL, lw=0.9)
    axs[0].plot(t*1e6, m, color=GRIS, lw=1.0, ls="--"); axs[0].plot(t*1e6, -m, color=GRIS, lw=1.0, ls="--")
    ejes_cero(axs[0], y=False); axs[0].set_ylim(-1.25, 1.25); axs[0].set_xlabel(r"$t$ ($\mu$s)"); axs[0].set_title(r"(a) $s(t)=m(t)\cos(\omega_ct)$")
    f = np.linspace(-3e6, 3e6, 4000)
    M = lambda f: np.exp(-(2*np.pi*f*s)**2/2)
    axs[1].plot(f/1e6, M(f), color=GRIS, lw=1.2, ls="--", label=r"$|M(f)|$")
    axs[1].plot(f/1e6, 0.5*M(f - fc) + 0.5*M(f + fc), color=MAGENTA, lw=1.5, label=r"$|S(f)|$")
    ejes_cero(axs[1]); axs[1].set_ylim(0, 1.45); axs[1].set_xlabel("$f$ (MHz)"); axs[1].set_ylabel(r"normalizado a $M(0)$")
    axs[1].set_title("(b) espectros")
    leyenda(axs[1], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap8_modulacion")


def derivada():
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.4]))
    t = np.linspace(-1.6, 1.6, 4000)
    tri = np.maximum(1 - np.abs(t), 0)
    dtri = np.where((t > -1) & (t < 0), 1.0, 0) - np.where((t > 0) & (t < 1), 1.0, 0)
    axs[0].plot(t, tri, color=AZUL, lw=1.6, label=r"$x(t)$")
    axs[0].plot(t, dtri, color=MAGENTA, lw=1.4, ls="--", label=r"$dx/dt$")
    ejes_cero(axs[0]); axs[0].set_ylim(-1.35, 1.9); axs[0].set_xlabel(r"$t/\tau$"); axs[0].set_title("(a) triángulo y su derivada")
    wt = np.linspace(-6*np.pi, 6*np.pi, 4001)
    axs[1].plot(wt, Sa(wt/2)**2, color=AZUL, lw=1.5, label=r"$|X|/(A\tau)$")
    axs[1].plot(wt, np.abs(wt)*Sa(wt/2)**2, color=MAGENTA, lw=1.4, ls="--", label=r"$|\omega X|/A$")
    ejes_cero(axs[1])
    marcas(axs[1], "x", [-4*np.pi, -2*np.pi, 0, 2*np.pi, 4*np.pi], [r"$-4\pi$", r"$-2\pi$", "0", r"$2\pi$", r"$4\pi$"])
    axs[1].set_ylim(0, 1.75); axs[1].set_xlabel(r"$\omega\tau$"); axs[1].set_title("(b) magnitud de los espectros")
    leyenda(axs[0]); leyenda(axs[1], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap8_derivada")


def integracion():
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.4]))
    t = np.linspace(-1.5, 1.8, 3000)
    y = np.clip(t + 0.5, 0, 1)
    axs[0].plot(t, G(t, 1), color=GRIS, lw=1.3, ls="--", label=r"$x(t)=G_T(t)$")
    axs[0].plot(t, y, color=AZUL, lw=1.6, label=r"$y(t)=\int_{-\infty}^t x$")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.15, 1.75); axs[0].set_xlabel("$t/T$"); axs[0].set_title("(a) pulso y su integral")
    w = np.linspace(-6*np.pi, 6*np.pi, 4001); w = w[np.abs(w) > 0.7]
    Y = np.abs(Sa(w/2)/w)
    axs[1].plot(w[w < 0], Y[w < 0], color=MAGENTA, lw=1.4); axs[1].plot(w[w > 0], Y[w > 0], color=MAGENTA, lw=1.4, label=r"$|X(\omega)/(j\omega)|$")
    impulsos(axs[1], [0], [2.6], color=AZUL, label=r"$\pi X(0)\,\delta(\omega)$")
    ejes_cero(axs[1], y=False); marcas(axs[1], "x", *PI_TICKS)
    axs[1].set_ylim(0, 3.6); axs[1].set_xlabel(r"$\omega$"); axs[1].set_title(r"(b) $|Y(\omega)|/T$")
    leyenda(axs[0]); leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap8_integracion")


def convolucion():
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1, 1.4]))
    t = np.linspace(-1.6, 1.6, 4000)
    axs[0].plot(t, G(t, 1), color=GRIS, lw=1.3, ls="--", label=r"$G_T(t)$")
    axs[0].plot(t, np.maximum(1 - np.abs(t), 0), color=AZUL, lw=1.6, label=r"$(G_T*G_T)/T$")
    ejes_cero(axs[0]); axs[0].set_ylim(-0.15, 1.75); axs[0].set_xlabel("$t/T$")
    axs[0].set_title("(a) tiempo")
    w = np.linspace(-6*np.pi, 6*np.pi, 4001)
    axs[1].plot(w, Sa(w/2), color=GRIS, lw=1.3, ls="--", label=r"$T\,Sa(\omega T/2)$")
    axs[1].plot(w, Sa(w/2)**2, color=AZUL, lw=1.5, label=r"$T^2Sa^2(\omega T/2)$")
    ejes_cero(axs[1]); marcas(axs[1], "x", *PI_TICKS)
    axs[1].set_ylim(-0.35, 1.6); axs[1].set_xlabel(r"$\omega$"); axs[1].set_title("(b) frecuencia (normalizada)")
    leyenda(axs[0]); leyenda(axs[1], ncol=2)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap8_convolucion")


def parseval():
    fig, ax = figura()
    w = np.linspace(-6, 6, 3000)
    E = 1/(2*np.pi*(1 + w**2))
    ax.plot(w, E, color=MAGENTA, lw=1.5, label=r"$|X(\omega)|^2/2\pi$")
    sel = np.abs(w) <= 1
    ax.fill_between(w[sel], 0, E[sel], color=SOMBRA, label=r"$|\omega|<a$: 50 % de la energía")
    ejes_cero(ax); marcas(ax, "x", [-4, -1, 0, 1, 4], ["$-4a$", "$-a$", "0", "$a$", "$4a$"])
    ax.set_ylim(0, 0.27); ax.set_xlabel(r"$\omega$"); ax.set_ylabel(r"densidad de energía ($a=1$)")
    leyenda(ax)
    guardar(fig, "cap8_parseval")


def retardo_grupo():
    RC = 1e-3
    f = np.logspace(0, 4, 1000); w = 2*np.pi*f
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO)
    axs[0].semilogx(f, -np.degrees(np.arctan(w*RC)), color=VERDE, lw=1.5)
    guia(axs[0], x=1/(2*np.pi*RC), color=GRIS, lw=0.8, referencia=True)
    axs[0].set_yticks([-90, -45, 0]); axs[0].set_ylim(-100, 10); axs[0].set_xlabel("$f$ (Hz)"); axs[0].set_ylabel("grados"); axs[0].set_title(r"(a) fase $\theta(\omega)$")
    axs[1].semilogx(f, 1e3*RC/(1 + (w*RC)**2), color=MAGENTA, lw=1.5, label=r"retardo de grupo $\tau_g$")
    axs[1].semilogx(f, 1e3*np.arctan(w*RC)/w, color=AZUL, lw=1.3, ls="--", label=r"retardo de fase $\tau_p$")
    guia(axs[1], x=1/(2*np.pi*RC), color=GRIS, lw=0.8, referencia=True)
    axs[1].set_ylim(0, 1.5); axs[1].set_xlabel("$f$ (Hz)"); axs[1].set_ylabel("ms"); axs[1].set_title("(b) retardos")
    for a in axs:
        a.grid(True, which="both", color="#EFEFEF", lw=0.5)
    leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap8_retardo_grupo")


def dualidad():
    fig, axs = figura(2, 2, alto=3.8, ancho=ANCHO_COMPLETO)
    t = np.linspace(-2, 2, 3000); w = np.linspace(-6*np.pi, 6*np.pi, 4001)
    axs[0, 0].plot(t, G(t, 1), color=AZUL, lw=1.6); axs[0, 0].set_title(r"(a) $G_T(t)$"); axs[0, 0].set_xlabel("$t/T$")
    axs[0, 1].plot(w, Sa(w/2), color=MAGENTA, lw=1.5); axs[0, 1].set_title(r"(b) $T\,Sa(\omega T/2)$"); axs[0, 1].set_xlabel(r"$\omega$")
    marcas(axs[0, 1], "x", *PI_TICKS)
    tt = np.linspace(-6*np.pi, 6*np.pi, 4001)
    axs[1, 0].plot(tt, Sa(tt/2), color=AZUL, lw=1.5); axs[1, 0].set_title(r"(c) $T\,Sa(tT/2)$"); axs[1, 0].set_xlabel("$t$")
    marcas(axs[1, 0], "x", *PI_TICKS)
    ww = np.linspace(-2, 2, 3000)
    axs[1, 1].plot(ww, G(ww, 1), color=MAGENTA, lw=1.6); axs[1, 1].set_title(r"(d) $2\pi\,G_T(\omega)$"); axs[1, 1].set_xlabel(r"$\omega/T$")
    for a in axs.flat:
        ejes_cero(a); a.set_ylim(-0.35, 1.4)
    fig.tight_layout(h_pad=0.6, w_pad=1.0)
    guardar(fig, "cap8_dualidad")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [desplazamiento, escalamiento, modulacion, derivada, integracion, convolucion, parseval, retardo_grupo, dualidad]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
