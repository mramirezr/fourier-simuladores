# -*- coding: utf-8 -*-
"""Figuras del Capítulo 12: Muestreo, aliasing y reconstrucción.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap12.py"""
from estilo_libro import *

Sa = lambda x: np.sinc(np.asarray(x) / np.pi)
tri = lambda w, B: np.maximum(1 - np.abs(w) / B, 0)
x_ej = lambda t: 0.85 + 0.5*np.cos(2*np.pi*0.35*t) + 0.25*np.sin(2*np.pi*0.8*t + 0.5)


def modelo():
    t = np.linspace(-0.5, 8.5, 3000); n = np.arange(0, 9)
    fig, axs = figura(3, 1, alto=4.6, ancho=ANCHO, sharex=True)
    axs[0].plot(t, x_ej(t), color=AZUL, lw=1.6)
    axs[0].set_title(r"(a) señal continua $x(t)$", fontsize=9.5)
    impulsos(axs[1], n, np.ones_like(n), color=GRIS)
    axs[1].set_title(r"(b) tren de impulsos $p(t)$, áreas unitarias", fontsize=9.5)
    axs[2].plot(t, x_ej(t), color=AZUL, lw=0.9, ls=":")
    impulsos(axs[2], n, x_ej(n), color=MAGENTA)
    axs[2].set_title(r"(c) señal muestreada $x_s(t)=x(t)\,p(t)$", fontsize=9.5)
    for a in axs:
        ejes_cero(a, y=False); a.set_ylim(0, 1.9)
    marcas(axs[2], "x", [0, 2, 4, 6, 8], ["0", "$2T_s$", "$4T_s$", "$6T_s$", "$8T_s$"])
    axs[2].set_xlim(-0.5, 8.5); axs[2].set_xlabel("$t$")
    fig.tight_layout(h_pad=0.3)
    guardar(fig, "cap12_modelo")


def replicas():
    fig, axs = figura(2, 1, alto=3.6, ancho=ANCHO)
    w = np.linspace(-3.5, 3.5, 3000)
    axs[0].plot(w, tri(w, 1), color=AZUL); axs[0].fill_between(w, 0, tri(w, 1), color=SOMBRA)
    marcas(axs[0], "x", [-1, 0, 1], [r"$-\omega_m$", "0", r"$\omega_m$"]); axs[0].set_ylim(0, 1.45)
    marcas(axs[0], "y", [0, 1], ["0", "$X(0)$"])
    axs[0].set_title(r"(a) espectro de la señal, $X(\omega)$", fontsize=9.5)
    S = sum(tri(w - k*2.5, 1) for k in range(-2, 3))
    axs[1].plot(w, S, color=MAGENTA); axs[1].fill_between(w, 0, S, color=SOMBRA2)
    marcas(axs[1], "x", [-2.5, 0, 2.5], [r"$-\omega_s$", "0", r"$\omega_s$"]); axs[1].set_ylim(0, 1.45)
    marcas(axs[1], "y", [0, 1], ["0", "$X(0)/T_s$"])
    axs[1].set_title(r"(b) espectro de la señal muestreada, $X_s(\omega)$", fontsize=9.5)
    cota(axs[1], 0, 2.5, 1.15, r"$\omega_s$")
    for a in axs:
        a.set_xlim(-3.5, 3.5); a.set_xlabel(r"$\omega$")
    fig.tight_layout(h_pad=0.6)
    guardar(fig, "cap12_replicas")


def casos():
    w = np.linspace(-5, 5, 4000)
    fig, axs = figura(3, 1, alto=5.0, ancho=ANCHO, sharex=True)
    for a, ws, tit in zip(axs, [3.0, 2.0, 1.5], [r"(a) $\omega_s>2\omega_m$: réplicas separadas",
                                               r"(b) $\omega_s=2\omega_m$: réplicas que se tocan",
                                               r"(c) $\omega_s<2\omega_m$: traslape (aliasing)"]):
        for k in range(-4, 5):
            c = tri(w - k*ws, 1)
            a.plot(w, c, color=AZUL if k == 0 else GRIS, lw=1.4 if k == 0 else 1.0)
        if ws < 2:
            a.plot(w, sum(tri(w - k*ws, 1) for k in range(-4, 5)), color=MAGENTA, lw=1.5, ls="--", label="suma de réplicas")
            leyenda(a)
        a.set_ylim(0, 1.75); a.set_title(tit, fontsize=9.5); ejes_cero(a, y=False)
    marcas(axs[2], "x", [-1, 0, 1], [r"$-\omega_m$", "0", r"$\omega_m$"]); axs[2].set_xlabel(r"$\omega$")
    axs[2].set_xlim(-5, 5)
    fig.tight_layout(h_pad=0.4)
    guardar(fig, "cap12_casos")


def alias_tiempo():
    fs = 8.0; t = np.linspace(0, 1.0, 3000); n = np.arange(0, 9)
    fig, ax = figura(alto=2.6)
    ax.plot(t, np.cos(2*np.pi*6*t), color=GRIS, lw=1.0, label="6 kHz")
    ax.plot(t, np.cos(2*np.pi*2*t), color=AZUL, lw=1.6, label="2 kHz (alias)")
    ax.plot(n/fs, np.cos(2*np.pi*6*n/fs), "o", color=MAGENTA, ms=6, label=r"muestras, $f_s=8$ kHz", zorder=6)
    ax.set_xlabel("$t$ (ms)"); ax.set_ylim(-1.3, 2.6); ejes_cero(ax, y=False)
    leyenda(ax, ncol=3)
    guardar(fig, "cap12_alias_tiempo")


def plegado():
    f = np.linspace(0, 2.5, 3000)
    fa = np.abs(f - np.round(f))
    fig, ax = figura(alto=2.6)
    ax.plot(f, fa, color=AZUL, lw=1.6)
    guia(ax, x=[0.5, 1.0, 1.5, 2.0], color=GRIS, lw=0.7, referencia=True)
    marcas(ax, "x", [0, 0.5, 1, 1.5, 2, 2.5], ["0", r"$f_s/2$", r"$f_s$", r"$3f_s/2$", r"$2f_s$", r"$5f_s/2$"])
    marcas(ax, "y", [0, 0.25, 0.5], ["0", r"$f_s/4$", r"$f_s/2$"])
    pts = [(0.75, 0.25, "6 kHz"), (1.125, 0.125, "9 kHz")]
    for x, y, txt in pts:
        ax.plot([x], [y], "o", color=MAGENTA, ms=5.5, zorder=6)
    rotulo(ax, 0.72, 0.62, "6 kHz → 2 kHz", color=MAGENTA, fontsize=9)
    rotulo(ax, 1.36, 0.62, "9 kHz → 1 kHz", color=MAGENTA, fontsize=9)
    ax.set_xlim(0, 2.5); ax.set_ylim(0, 0.72)
    ax.set_xlabel("frecuencia de la señal, $f$"); ax.set_ylabel("frecuencia aparente, $f_a$")
    guardar(fig, "cap12_plegado")


def antialiasing():
    f = np.linspace(0, 2.6, 4000)
    X = 0.75/(1 + (f/0.55)**6) + 0.25/(1 + (f/1.2)**2)
    H = 1/np.sqrt(1 + (f/0.62)**12)
    Y = X*H
    Yr = np.interp(np.abs(f - 2.0), f, Y)
    fig, ax = figura(alto=2.7)
    ax.plot(f, X, color=GRIS, lw=1.1, ls=":", label="señal antes del filtro")
    ax.plot(f, H, color=AZUL, lw=1.3, ls="--", label=r"filtro antialiasing $|H(f)|$")
    ax.plot(f, Y, color=MAGENTA, lw=1.6, label="señal filtrada")
    ax.fill_between(f, 0, Y, color=SOMBRA2)
    ax.plot(f, Yr, color=VERDE, lw=1.3, label=r"réplica centrada en $f_s$")
    guia(ax, x=[1.0], color=GRIS, lw=0.8, referencia=True)
    marcas(ax, "x", [0, 0.5, 1.0, 1.5, 2.0], ["0", "$B$", r"$f_s/2$", r"$f_s-B$", "$f_s$"])
    ax.set_xlim(0, 2.6); ax.set_ylim(0, 1.6); ax.set_xlabel("$f$")
    leyenda(ax, ncol=2)
    guardar(fig, "cap12_antialiasing")


def reconstruccion():
    w = np.linspace(-6, 6, 4000)
    fig, ax = figura(alto=2.5)
    S = sum(tri(w - k*3, 1) for k in range(-3, 4))
    ax.plot(w, S, color=MAGENTA, lw=1.5, label=r"$X_s(\omega)$ (escala $1/T_s$)")
    ax.plot(w, np.where(np.abs(w) < 1.5, 1.3, 0), color=AZUL, lw=1.3, ls="--", label=r"$H_R(\omega)$, ganancia $T_s$")
    ax.fill_between(w, 0, tri(w, 1), color=SOMBRA)
    marcas(ax, "x", [-3, -1.5, -1, 0, 1, 1.5, 3], [r"$-\omega_s$", "", r"$-\omega_m$", "0", r"$\omega_m$", "", r"$\omega_s$"])
    rotulo(ax, 1.5, -0.2, r"$\omega_c$", fontsize=10, va="top")
    ax.set_ylim(0, 1.9); ax.set_xlabel(r"$\omega$", labelpad=10); ax.set_xlim(-6, 6)
    leyenda(ax, ncol=2)
    guardar(fig, "cap12_reconstruccion")


def interpolacion():
    Ts = 1.0; n = np.arange(-2, 9); t = np.linspace(-1, 8, 3000)
    xn = x_ej(n*0.9)
    fig, ax = figura(alto=2.7)
    for k, v in zip(n, xn):
        if 0 <= k <= 6:
            ax.plot(t, v*Sa(np.pi*(t - k*Ts)/Ts), color=GRIS, lw=0.7)
    xr = sum(v*Sa(np.pi*(t - k*Ts)/Ts) for k, v in zip(n, xn))
    ax.plot(t, xr, color=AZUL, lw=1.7, label="suma (señal reconstruida)")
    ax.plot([], [], color=GRIS, lw=0.7, label=r"$x(nT_s)\,Sa(\pi(t-nT_s)/T_s)$")
    ax.plot(n, xn, "o", color=MAGENTA, ms=5, zorder=6, label="muestras")
    ejes_cero(ax, y=False); ax.set_xlim(-0.5, 7.5); ax.set_ylim(-0.6, 2.4)
    marcas(ax, "x", range(0, 8), ["0", "$T_s$", "$2T_s$", "$3T_s$", "$4T_s$", "$5T_s$", "$6T_s$", "$7T_s$"])
    ax.set_xlabel("$t$")
    leyenda(ax, ncol=2)
    guardar(fig, "cap12_interpolacion")


def practico():
    Ts, tau = 1.0, 0.6
    t = np.linspace(0, 6, 4000); n = np.arange(0, 6)
    fig, axs = figura(2, 2, alto=4.4, ancho=ANCHO_COMPLETO)
    pulso = ((t % Ts) < tau)
    axs[0, 0].plot(t, x_ej(t), color=GRIS, lw=0.9, ls=":")
    axs[0, 0].plot(t, np.where(pulso, x_ej(t), 0), color=AZUL, lw=1.4)
    axs[0, 0].set_title("(a) muestreo natural", fontsize=9.5)
    hold = x_ej(np.floor(t/Ts)*Ts)
    axs[0, 1].plot(t, x_ej(t), color=GRIS, lw=0.9, ls=":")
    axs[0, 1].plot(t, np.where(pulso, hold, 0), color=MAGENTA, lw=1.4)
    axs[0, 1].set_title("(b) cresta plana", fontsize=9.5)
    for a in axs[0]:
        ejes_cero(a, y=False); a.set_ylim(0, 1.9); a.set_xlabel("$t/T_s$")
    w = np.linspace(-9.5, 9.5, 5000); ws = 2*np.pi/Ts
    Xn = sum(tau/Ts*Sa(k*ws*tau/2)*tri(w - k*ws, 2.2) for k in range(-3, 4))
    axs[1, 0].plot(w, Xn, color=AZUL, lw=1.4)
    axs[1, 0].plot(w, tau/Ts*np.abs(Sa(w*tau/2)), color=GRIS, lw=0.9, ls="--")
    axs[1, 0].set_title("(c) natural: réplicas sin deformar", fontsize=9.5)
    Xf = sum(tri(w - k*ws, 2.2) for k in range(-3, 4))*tau/Ts*np.abs(Sa(w*tau/2))
    axs[1, 1].plot(w, Xf, color=MAGENTA, lw=1.4)
    axs[1, 1].plot(w, tau/Ts*np.abs(Sa(w*tau/2)), color=GRIS, lw=0.9, ls="--")
    axs[1, 1].set_title("(d) cresta plana: réplicas deformadas", fontsize=9.5)
    for a in axs[1]:
        marcas(a, "x", [-ws, 0, ws], [r"$-\omega_s$", "0", r"$\omega_s$"]); a.set_xlabel(r"$\omega$")
        a.set_ylim(0, 0.75); a.set_yticks([])
    fig.tight_layout(h_pad=0.8, w_pad=0.8)
    guardar(fig, "cap12_practico")


def adquisicion():
    fig, ax = figura(alto=1.3, ancho=ANCHO_COMPLETO)
    ax.set_xlim(0, 10.6); ax.set_ylim(0, 1); ax.axis("off")
    bloques = ["sensor", "acondicio-\nnamiento", "filtro anti-\naliasing", "muestreo y\nretención", "cuanti-\nzación", "procesa-\nmiento"]
    xs = np.linspace(0.75, 9.85, len(bloques))
    for i, (x, b) in enumerate(zip(xs, bloques)):
        rotulo(ax, x, 0.5, b, caja=True, fontsize=8.5, color=MAGENTA if i == 2 else "black")
        if i < len(bloques) - 1:
            flecha(ax, x + 0.68, 0.5, xs[i+1] - 0.68, 0.5, color=GRIS, estilo="-|>")
    guardar(fig, "cap12_adquisicion")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [modelo, replicas, casos, alias_tiempo, plegado, antialiasing, reconstruccion, interpolacion, practico, adquisicion]:
        try:
            fn()
        except Exception as e:
            fallas += 1; print(fn.__name__, "->", e)
    sys.exit(fallas)
