# -*- coding: utf-8 -*-
"""Figuras del Capítulo 3: Serie trigonométrica de Fourier.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap03.py"""
from estilo_libro import *

T0 = 1.0; w0 = 2*np.pi/T0


def cuadrada(t, A=1.0):
    return A*np.where(np.mod(t, T0) < T0/2, 1.0, -1.0)


def suma_cuadrada(t, K, A=1.0, fejer=False):
    """Suma parcial de la onda cuadrada impar con armónicos impares hasta K."""
    s = np.zeros_like(t)
    for n in range(1, K+1, 2):
        w = (1 - n/(K+1)) if fejer else 1.0
        s += w*4*A/(n*np.pi)*np.sin(n*w0*t)
    return s


def armonicos():
    t = np.linspace(0, 2*T0, 2000)
    fig, axs = figura(3, 1, alto=3.6, ancho=ANCHO, sharex=True)
    for a, n, c in zip(axs, (1, 2, 3), (AZUL, NARANJA, VERDE)):
        a.plot(t, np.cos(n*w0*t), color=c)
        ejes_cero(a, y=False); a.set_ylim(-1.25, 1.25); a.set_yticks([-1, 0, 1])
        a.set_ylabel(f"$n={n}$")
        rotulo(a, 2.08, 0, rf"$\cos({n if n > 1 else ''}\omega_0 t)$", ha="left", fontsize=10)
        a.set_xlim(0, 2.45)
    marcas(axs[-1], "x", [0, 0.5, 1, 1.5, 2], ["0", r"$T_0/2$", r"$T_0$", r"$3T_0/2$", r"$2T_0$"])
    axs[-1].set_xlabel("$t$")
    fig.tight_layout(h_pad=0.3)
    guardar(fig, "cap3_armonicos")


def suma_armonicos():
    t = np.linspace(-0.5, 1.5, 4000)
    fig, ax = figura(alto=2.7)
    ax.plot(t, cuadrada(t), color=GRIS_CLARO, lw=2.4, label="onda cuadrada")
    for K, c in [(1, NARANJA), (3, VERDE), (9, AZUL)]:
        ax.plot(t, suma_cuadrada(t, K), color=c, lw=1.3, label=f"armónicos hasta $n={K}$")
    ejes_cero(ax, y=False)
    ax.set_xlabel("$t/T_0$"); ax.set_ylabel("Amplitud ($A=1$)"); ax.set_ylim(-1.45, 1.45)
    leyenda(ax, ncol=2)
    guardar(fig, "cap3_suma_armonicos")


def componente_dc():
    t = np.linspace(0, 2*T0, 3000)
    f = 0.6 + 0.8*np.cos(w0*t) + 0.35*np.sin(2*w0*t)
    fig, ax = figura()
    ax.fill_between(t, f, 0.6, where=f >= 0.6, color=SOMBRA, interpolate=True)
    ax.fill_between(t, f, 0.6, where=f < 0.6, color=SOMBRA2, interpolate=True)
    ax.plot(t, f, color=AZUL, label="$f(t)$")
    guia(ax, y=0.6, label=r"valor promedio $a_0/2$")
    ejes_cero(ax, y=False)
    marcas(ax, "x", [0, 0.5, 1, 1.5, 2], ["0", r"$T_0/2$", r"$T_0$", r"$3T_0/2$", r"$2T_0$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("Amplitud"); ax.set_ylim(-0.8, 2.3)
    leyenda(ax, ncol=2)
    guardar(fig, "cap3_componente_dc")


def espectro_cuadrada():
    n = np.arange(1, 16)
    b = np.where(n % 2 == 1, 4/(n*np.pi), 0.0)
    fig, ax = figura()
    tallos(ax, n, b, color=MAGENTA, label=r"$b_n=4A/(n\pi)$, $n$ impar")
    nn = np.linspace(1, 15, 200)
    ax.plot(nn, 4/(nn*np.pi), color=GRIS, ls="--", lw=0.9, label=r"envolvente $\propto 1/n$")
    ax.set_xticks(n); ax.set_xlabel("armónico $n$"); ax.set_ylabel(r"$b_n$ (con $A=1$)")
    ax.set_ylim(0, 1.6); ax.set_xlim(0.3, 15.7)
    leyenda(ax)
    guardar(fig, "cap3_espectro_cuadrada")


def simetrias():
    t = np.linspace(-1.5, 1.5, 3000)
    par = 1 - 4*np.abs(np.mod(t + 0.5, 1) - 0.5)           # triangular par
    impar = 2*(np.mod(t + 0.5, 1) - 0.5)                    # diente de sierra impar
    mo = np.sin(w0*t) + 0.4*np.sin(3*w0*t + 0.7)            # simetría de media onda
    fig, axs = figura(1, 3, alto=2.3, ancho=ANCHO_COMPLETO, sharey=True)
    for a, y, tit in zip(axs, (par, impar, mo), ("(a) par", "(b) impar", "(c) media onda")):
        a.plot(t, y, color=AZUL); ejes_cero(a); a.set_title(tit); a.set_ylim(-1.5, 1.5)
        a.set_xlabel("$t/T_0$")
    axs[0].set_ylabel("$f(t)$")
    fig.tight_layout(w_pad=0.6)
    guardar(fig, "cap3_simetrias")


def discontinuidad():
    t = np.linspace(-0.25, 0.25, 4000)
    fig, ax = figura()
    ax.plot(t, cuadrada(t), color=GRIS_CLARO, lw=2.4, label="$f(t)$")
    ax.plot(t, suma_cuadrada(t, 15), color=AZUL, lw=1.4, label="suma parcial, $n\\leq15$")
    ax.plot([0], [0], "o", color=MAGENTA, ms=7, zorder=6, label=r"valor medio $\frac{f(0^-)+f(0^+)}{2}=0$")
    ejes_cero(ax)
    ax.set_xlabel("$t/T_0$"); ax.set_ylabel("Amplitud ($A=1$)"); ax.set_ylim(-1.35, 2.2)
    leyenda(ax)
    guardar(fig, "cap3_discontinuidad")


def gibbs():
    t = np.linspace(-0.12, 0.62, 6000)
    tz = np.linspace(0, 0.06, 4000)
    fig, axs = figura(1, 2, alto=2.7, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.4, 1]))
    axs[0].plot(t, cuadrada(t), color=GRIS_CLARO, lw=2.4)
    for K, c in [(5, NARANJA), (25, VERDE), (101, AZUL)]:
        axs[0].plot(t, suma_cuadrada(t, K), color=c, lw=1.1, label=f"$n\\leq{K}$")
        axs[1].plot(tz, suma_cuadrada(tz, K), color=c, lw=1.3)
    guia(axs[1], y=[1, 1.179], color=GRIS, lw=0.8, referencia=True)
    marcas(axs[1], "y", [0, 0.5, 1, 1.179], ["0", "0.5", "1", "1.179"])
    axs[0].set_title("(a) sumas parciales"); axs[1].set_title("(b) detalle junto al salto")
    axs[0].set_ylim(-1.35, 1.75); axs[1].set_ylim(0, 1.3)
    axs[0].set_xlabel("$t/T_0$"); axs[1].set_xlabel("$t/T_0$"); axs[0].set_ylabel("Amplitud ($A=1$)")
    ejes_cero(axs[0], y=False)
    leyenda(axs[0], ncol=3)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap3_gibbs")


def gibbs_fejer():
    t = np.linspace(-0.12, 0.62, 6000)
    fig, ax = figura(alto=2.6)
    ax.plot(t, cuadrada(t), color=GRIS_CLARO, lw=2.4, label="onda cuadrada")
    ax.plot(t, suma_cuadrada(t, 25), color=AZUL, lw=1.2, label="suma parcial ($n\\leq25$)")
    ax.plot(t, suma_cuadrada(t, 25, fejer=True), color=MAGENTA, lw=1.4, label="suma de Fejér ($n\\leq25$)")
    ejes_cero(ax, y=False)
    ax.set_xlabel("$t/T_0$"); ax.set_ylabel("Amplitud ($A=1$)"); ax.set_ylim(-1.35, 1.9)
    leyenda(ax, ncol=3)
    guardar(fig, "cap3_gibbs_fejer")


def ej3_2():
    """Diente de sierra f(t)=t en (-pi,pi): sumas parciales y coeficientes."""
    t = np.linspace(-3*np.pi, 3*np.pi, 6000)
    saw = np.mod(t + np.pi, 2*np.pi) - np.pi
    fig, axs = figura(1, 2, alto=2.6, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.6, 1]))
    axs[0].plot(t, saw, color=GRIS_CLARO, lw=2.4, label="$f(t)$")
    for N, c in [(3, NARANJA), (20, AZUL)]:
        s = sum(2*(-1)**(n+1)/n*np.sin(n*t) for n in range(1, N+1))
        axs[0].plot(t, s, color=c, lw=1.2, label=f"$n\\leq{N}$")
    marcas(axs[0], "x", [-3*np.pi, -np.pi, np.pi, 3*np.pi], [r"$-3\pi$", r"$-\pi$", r"$\pi$", r"$3\pi$"])
    ejes_cero(axs[0]); axs[0].set_ylim(-4.2, 5.6); axs[0].set_xlabel("$t$"); axs[0].set_title("(a) señal y sumas parciales")
    leyenda(axs[0], ncol=3)
    n = np.arange(1, 11)
    tallos(axs[1], n, 2*(-1.0)**(n+1)/n, color=MAGENTA)
    axs[1].axhline(0, color=GRIS, lw=0.7, gid=REF)
    axs[1].set_xticks(n); axs[1].set_ylim(-1.3, 2.3); axs[1].set_xlabel("$n$"); axs[1].set_title("(b) coeficientes $b_n$")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap3_ej3_2")


def ej3_4():
    """Rectificada de onda completa: señal, aproximación y coeficientes."""
    A = 1.0; t = np.linspace(-1, 1, 4000)            # t en unidades de 2*pi/w0
    f = np.abs(A*np.sin(2*np.pi*t))
    aprox = 2*A/np.pi - 4*A/np.pi*sum(np.cos(2*k*2*np.pi*t)/(4*k*k-1) for k in range(1, 3))
    fig, axs = figura(1, 2, alto=2.6, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.6, 1]))
    axs[0].plot(t, f, color=GRIS_CLARO, lw=2.4, label=r"$|A\,\mathrm{sen}(\omega_0 t)|$")
    axs[0].plot(t, aprox, color=AZUL, lw=1.3, label="DC + 2 armónicos")
    guia(axs[0], y=2/np.pi, label=r"DC $=2A/\pi$")
    ejes_cero(axs[0], y=False); axs[0].set_ylim(-0.1, 1.95)
    marcas(axs[0], "x", [-1, -0.5, 0, 0.5, 1], [r"$-2T$", r"$-T$", "0", r"$T$", r"$2T$"])
    axs[0].set_xlabel("$t$ ($T=\\pi/\\omega_0$)"); axs[0].set_title("(a) señal y aproximación")
    leyenda(axs[0], ncol=1, fontsize=8.5)
    k = np.arange(0, 6)
    c = np.where(k == 0, 2/np.pi, 4/(np.pi*(4*k**2-1)))
    tallos(axs[1], 2*k, c, color=MAGENTA)
    axs[1].set_xticks(2*k); axs[1].set_xticklabels(["0"] + [f"${2*kk}$" for kk in k[1:]])
    axs[1].set_ylim(0, 0.85); axs[1].set_xlabel(r"armónico de $\omega_0$"); axs[1].set_title("(b) amplitudes ($A=1$)")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap3_ej3_4")


def ej3_5():
    """Tren de pulsos con ciclo de trabajo tau/T0 = 1/4."""
    d = 0.25; t = np.linspace(-1.5, 1.5, 6000)
    f = np.where(np.abs(np.mod(t + 0.5, 1) - 0.5) < d/2, 1.0, 0.0)
    fig, axs = figura(1, 2, alto=2.6, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.3, 1]))
    axs[0].plot(t, f, color=AZUL); ejes_cero(axs[0])
    cota(axs[0], -d/2, d/2, 1.12, r"$\tau$"); cota(axs[0], 0, 1, 1.45, r"$T_0$")
    axs[0].set_ylim(-0.15, 1.85); axs[0].set_xlabel("$t/T_0$"); axs[0].set_title(r"(a) tren de pulsos, $\tau/T_0=1/4$")
    n = np.arange(1, 17)
    an = 2/(n*np.pi)*np.sin(n*np.pi*d)
    tallos(axs[1], n, an, color=MAGENTA, label="$a_n$")
    nn = np.linspace(0.01, 16.5, 400)
    axs[1].plot(nn, 2/(nn*np.pi)*np.sin(nn*np.pi*d), color=GRIS, ls="--", lw=0.9, label="envolvente")
    axs[1].axhline(0, color=GRIS, lw=0.7, gid=REF)
    axs[1].set_xticks([0, 4, 8, 12, 16]); axs[1].set_ylim(-0.2, 0.75); axs[1].set_xlabel("$n$")
    axs[1].set_title("(b) coeficientes ($A=1$)")
    leyenda(axs[1])
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap3_ej3_5")


def ej3_6():
    """Diente de sierra unipolar f(t)=t en (0, 2pi)."""
    t = np.linspace(-2*np.pi, 4*np.pi, 6000)
    f = np.mod(t, 2*np.pi)
    s = np.pi - sum(2/n*np.sin(n*t) for n in range(1, 16))
    fig, ax = figura(alto=2.6)
    ax.plot(t, f, color=GRIS_CLARO, lw=2.4, label="$f(t)$")
    ax.plot(t, s, color=AZUL, lw=1.2, label="suma parcial, $n\\leq15$")
    guia(ax, y=np.pi, label=r"DC $=\pi$")
    ejes_cero(ax)
    marcas(ax, "x", [-2*np.pi, 0, 2*np.pi, 4*np.pi], [r"$-2\pi$", "0", r"$2\pi$", r"$4\pi$"])
    marcas(ax, "y", [0, np.pi, 2*np.pi], ["0", r"$\pi$", r"$2\pi$"])
    ax.set_xlabel("$t$"); ax.set_ylabel("$f(t)$"); ax.set_ylim(-0.6, 9.4)
    leyenda(ax, ncol=3)
    guardar(fig, "cap3_ej3_6")


def inversor():
    """Problema 3.5: salida de un inversor de onda cuadrada de 48 V y 60 Hz."""
    V = 48; f0 = 60; t = np.linspace(0, 2/f0, 4000)
    v = V*np.where(np.mod(t*f0, 1) < 0.5, 1.0, -1.0)
    fig, ax = figura(alto=2.6)
    ax.plot(t*1e3, v, color=GRIS, lw=1.6, label="$v(t)$ del inversor")
    ax.plot(t*1e3, 4*V/np.pi*np.sin(2*np.pi*f0*t), color=AZUL, lw=1.6, label="fundamental (60 Hz)")
    ax.plot(t*1e3, v - 4*V/np.pi*np.sin(2*np.pi*f0*t), color=NARANJA, lw=1.0, label="armónicos restantes")
    ejes_cero(ax, y=False)
    ax.set_xlabel("$t$ (ms)"); ax.set_ylabel("$v(t)$ (V)"); ax.set_ylim(-70, 95)
    leyenda(ax, ncol=3)
    guardar(fig, "cap3_p3_5")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [armonicos, suma_armonicos, componente_dc, espectro_cuadrada, simetrias, discontinuidad,
               gibbs, gibbs_fejer, ej3_2, ej3_4, ej3_5, ej3_6, inversor]:
        try:
            fn()
        except RuntimeError as e:
            fallas += 1; print(e)
    sys.exit(fallas)
