# -*- coding: utf-8 -*-
"""Figuras del Capítulo 5: Espectro complejo de señales periódicas.
Textos dentro de la gráfica solo en zonas libres (verificado al guardar).
Ejecutar: python3 figuras_cap05.py"""
from estilo_libro import *

# Señal del Ejemplo 5.1: f(t)=1+6cos(w0t)+4sen(2w0t)+2cos(3w0t+pi/4)
C = {0: 1+0j, 1: 3+0j, -1: 3+0j, 2: -2j, -2: 2j, 3: np.exp(1j*np.pi/4), -3: np.exp(-1j*np.pi/4)}


def ej5_1():
    n = np.arange(-4, 5)
    c = np.array([C.get(k, 0) for k in n])
    fig, axs = figura(1, 3, alto=2.5, ancho=ANCHO_COMPLETO)
    tallos(axs[0], n, np.abs(c), color=MAGENTA); axs[0].set_title(r"(a) $|C_n|$ bilateral"); axs[0].set_ylim(0, 3.6)
    ph = np.where(np.abs(c) > 0, np.angle(c), 0)
    tallos(axs[1], n, ph, color=VERDE); axs[1].set_title(r"(b) $\angle C_n$ (rad)"); axs[1].set_ylim(-2.1, 2.1)
    axs[1].axhline(0, color=GRIS, lw=0.7, gid=REF)
    marcas(axs[1], "y", [-np.pi/2, -np.pi/4, 0, np.pi/4, np.pi/2], [r"$-\pi/2$", r"$-\pi/4$", "0", r"$\pi/4$", r"$\pi/2$"])
    m = np.arange(0, 5); A = np.array([1, 6, 4, 2, 0])
    tallos(axs[2], m, A, color=AZUL); axs[2].set_title(r"(c) unilateral: $A_0$ y $A_n$"); axs[2].set_ylim(0, 7)
    for a in axs[:2]:
        a.set_xticks(n); a.set_xlabel("$n$")
    axs[2].set_xticks(m); axs[2].set_xlabel("$n$ (solo $n\\geq0$)")
    fig.tight_layout(w_pad=0.8)
    guardar(fig, "cap5_ej5_1")


def db_cuadrada():
    n = np.arange(1, 22, 2)
    A = 4/(np.pi*n)
    fig, ax = figura()
    ax.vlines(n, -40, 20*np.log10(A/A[0]), color=MAGENTA, lw=2)
    ax.plot(n, 20*np.log10(A/A[0]), "o", color=MAGENTA, ms=4.5, label="armónicos impares de la onda cuadrada")
    nn = np.linspace(1, 21, 200)
    ax.plot(nn, -20*np.log10(nn), color=GRIS, ls="--", lw=0.9, label=r"pendiente $-20$ dB por década ($1/n$)")
    ax.set_xticks(n); ax.set_xlabel("armónico $n$ (frecuencia $nf_0$)"); ax.set_ylabel("nivel relativo (dB)")
    ax.set_ylim(-35, 8); ax.set_xlim(0, 22)
    leyenda(ax)
    guardar(fig, "cap5_db_cuadrada")


def fase_importa():
    t = np.linspace(0, 2, 3000); x = 2*np.pi*t
    f1 = np.cos(x) + np.cos(3*x)/3 + np.cos(5*x)/5
    f2 = np.sin(x) + np.sin(3*x)/3 + np.sin(5*x)/5
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.6, 1]))
    axs[0].plot(t, f1, color=AZUL, label="fases $0$ (cosenos)")
    axs[0].plot(t, f2, color=NARANJA, label=r"fases $-\pi/2$ (senos)")
    ejes_cero(axs[0], y=False); axs[0].set_ylim(-1.7, 2.6)
    marcas(axs[0], "x", [0, 0.5, 1, 1.5, 2], ["0", r"$T_0/2$", r"$T_0$", r"$3T_0/2$", r"$2T_0$"])
    axs[0].set_xlabel("$t$"); axs[0].set_title("(a) misma magnitud, distinta fase")
    leyenda(axs[0], ncol=2)
    n = np.array([-5, -3, -1, 1, 3, 5])
    tallos(axs[1], n, 0.5/np.abs(n), color=MAGENTA)
    axs[1].set_xticks(n); axs[1].set_xlabel("$n$"); axs[1].set_ylim(0, 0.62); axs[1].set_title(r"(b) $|C_n|$ de ambas")
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap5_fase")


def desplazamiento():
    t = np.linspace(-1, 1, 4000)
    sq = lambda t: np.where(np.mod(t, 1) < 0.5, 1.0, -1.0)
    fig, axs = figura(1, 2, alto=2.5, ancho=ANCHO_COMPLETO, gridspec_kw=dict(width_ratios=[1.4, 1]))
    axs[0].plot(t, sq(t), color=GRIS, lw=1.2, ls="--", label="$f(t)$ (impar)")
    axs[0].plot(t, sq(t + 0.25), color=AZUL, lw=1.6, label=r"$f(t+T_0/4)$ (par)")
    ejes_cero(axs[0]); axs[0].set_ylim(-1.35, 2.3); axs[0].set_xlabel("$t/T_0$"); axs[0].set_title("(a) señal y señal desplazada")
    leyenda(axs[0], ncol=2)
    n = np.array([-7, -5, -3, -1, 1, 3, 5, 7])
    ph1 = np.where(n % 2 != 0, -np.pi/2*np.sign(n), 0)
    ph2 = np.where(n % 2 != 0, np.angle(-1j*np.sign(n)*np.exp(1j*n*np.pi/2)), 0)
    axs[1].plot(n, ph1, "s", color=GRIS, ms=4.5, label="$f(t)$")
    tallos(axs[1], n, ph2, color=AZUL, ms=4, label="desplazada")
    axs[1].axhline(0, color=GRIS, lw=0.7, gid=REF)
    marcas(axs[1], "y", [-np.pi, -np.pi/2, 0, np.pi/2, np.pi], [r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
    axs[1].set_ylim(-3.6, 5.6); axs[1].set_xticks([-7, -5, -3, -1, 1, 3, 5, 7]); axs[1].set_xlabel("$n$"); axs[1].set_title(r"(b) $\angle C_n$")
    leyenda(axs[1], ncol=1)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap5_desplazamiento")


def parseval_acumulada():
    n = np.arange(1, 22, 2)
    cuad = np.cumsum(8/np.pi**2/n**2)*100
    tri = np.cumsum(96/np.pi**4/n**4)*100      # triangular de media cero: P = A^2/3
    fig, ax = figura()
    ax.step(n, cuad, where="post", color=MAGENTA, label="onda cuadrada")
    ax.step(n, tri, where="post", color=AZUL, label="onda triangular")
    ax.plot(n, cuad, "o", color=MAGENTA, ms=3.5); ax.plot(n, tri, "o", color=AZUL, ms=3.5)
    guia(ax, y=90, color=GRIS, lw=0.8, label="90 %", referencia=True)
    guia(ax, y=99, color=GRIS, lw=0.8, ls=":", label="99 %", referencia=True)
    ax.set_xticks(n); ax.set_xlabel("armónico más alto incluido, $N$"); ax.set_ylabel("potencia acumulada (%)")
    ax.set_ylim(78, 101.5); ax.set_xlim(0, 22)
    leyenda(ax, ncol=2)
    guardar(fig, "cap5_parseval")


def decaimiento():
    n = np.arange(1, 60, 2)
    fig, ax = figura(alto=2.8)
    ax.loglog(n, 1/n, "o", color=MAGENTA, ms=3.5, label=r"salto: $1/n$")
    ax.loglog(n, 1/n**2, "s", color=AZUL, ms=3.5, label=r"esquina: $1/n^2$")
    ax.loglog(n, 1/n**3, "^", color=VERDE, ms=3.5, label=r"salto en $f^{\prime\prime}$: $1/n^3$")
    ax.set_xlabel("armónico $n$ (escala logarítmica)"); ax.set_ylabel(r"$|C_n|/|C_1|$")
    ax.set_xticks([1, 3, 5, 10, 20, 30, 59]); ax.set_xticklabels(["1", "3", "5", "10", "20", "30", "59"])
    ax.minorticks_off()
    ax.set_ylim(1e-7, 3); ax.grid(True, which="major", color="#EFEFEF", lw=0.5)
    leyenda(ax)
    guardar(fig, "cap5_decaimiento")


def reconstruccion():
    t = np.linspace(-0.25, 1.25, 4000); x = 2*np.pi*t
    sq = np.where(np.mod(t, 1) < 0.5, 1.0, -1.0)
    tri = 1 - 4*np.abs(np.mod(t + 0.25, 1) - 0.5)          # triangular de amplitud 1, en fase con la cuadrada
    s_sq = sum(4/(np.pi*k)*np.sin(k*x) for k in (1, 3, 5))
    s_tri = sum(8/(np.pi**2*k**2)*(-1)**((k-1)//2)*np.sin(k*x) for k in (1, 3, 5))
    fig, axs = figura(1, 2, alto=2.4, ancho=ANCHO_COMPLETO, sharey=True)
    axs[0].plot(t, sq, color=GRIS_CLARO, lw=2.4); axs[0].plot(t, s_sq, color=MAGENTA, lw=1.3)
    axs[1].plot(t, tri, color=GRIS_CLARO, lw=2.4); axs[1].plot(t, s_tri, color=AZUL, lw=1.3)
    axs[0].set_title("(a) cuadrada: 93.3 % de la potencia"); axs[1].set_title("(b) triangular: 99.9 % de la potencia")
    for a in axs:
        ejes_cero(a, y=False); a.set_xlabel("$t/T_0$"); a.set_ylim(-1.35, 1.35)
    fig.tight_layout(w_pad=1.0)
    guardar(fig, "cap5_reconstruccion")


def pulsos_potencia():
    D = 0.25; n = np.arange(-12, 13); c2 = (D*np.sinc(n*D))**2
    fig, ax = figura()
    principal = np.abs(n) < 4
    ax.vlines(n[principal], 0, c2[principal], color=MAGENTA, lw=3, label="lóbulo principal (90.3 %)")
    ax.vlines(n[~principal], 0, c2[~principal], color=GRIS, lw=3, label="resto (9.7 %)")
    ax.set_xticks(np.arange(-12, 13, 4)); ax.set_xlabel("$n$"); ax.set_ylabel(r"$|C_n|^2$ ($A=1$, $D=1/4$)")
    ax.set_ylim(0, 0.085)
    leyenda(ax)
    guardar(fig, "cap5_pulsos_potencia")


def reloj():
    n = np.arange(1, 12, 2); A = 2*3.3*0.5*np.abs(np.sinc(n*0.5))
    fig, ax = figura(alto=2.4)
    ax.vlines(n*10, -30, 20*np.log10(A), color=AZUL, lw=2)
    ax.plot(n*10, 20*np.log10(A), "o", color=AZUL, ms=4.5)
    ax.set_xticks(n*10); ax.set_xlabel("frecuencia (MHz)"); ax.set_ylabel("amplitud (dBV)")
    ax.set_ylim(-18, 10); ax.set_xlim(0, 120)
    guardar(fig, "cap5_p5_5")


if __name__ == "__main__":
    import sys
    fallas = 0
    for fn in [ej5_1, db_cuadrada, fase_importa, desplazamiento, parseval_acumulada, decaimiento,
               reconstruccion, pulsos_potencia, reloj]:
        try:
            fn()
        except RuntimeError as e:
            fallas += 1; print(e)
    sys.exit(fallas)
