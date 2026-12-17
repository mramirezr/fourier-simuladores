# -*- coding: utf-8 -*-
"""Estilo gráfico común del libro "Señales, series y transformada de Fourier
para ingeniería", de Mario Alberto Ramírez Reyna (UAM Lerma). Licencia MIT.

CRITERIO:
  Los textos PUEDEN ir dentro de la gráfica (rótulos de curvas, notas, cotas,
  leyendas), pero NUNCA deben encimarse con curvas, marcadores, flechas, áreas
  sombreadas ni con otros textos, para no interferir con la interpretación.

  * leyenda(ax) y nota(ax, texto) se colocan AUTOMÁTICAMENTE en la primera
    posición libre (esquinas y bordes); si no hay ninguna, se agrega margen
    vertical al eje y se vuelve a intentar.
  * rotulo(ax, x, y, texto) y cota(...) se colocan donde indica el programa.
  * guardar() verifica todos los textos y RECHAZA la figura si alguno se empalma.
    Las líneas de referencia (eje cero, guías tenues) no cuentan como curva.
"""
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.collections import PolyCollection

AZUL = "#1F5FA8"; MAGENTA = "#AD25A8"; NARANJA = "#D97706"; VERDE = "#2E8B57"
ROJO = "#B22222"; GRIS = "#6B6B6B"; GRIS_CLARO = "#D9D9D9"
SOMBRA = "#C9DCF2"; SOMBRA2 = "#F6D7C3"

ANCHO = 5.6; ANCHO_COMPLETO = 6.3; ALTO = 2.5

plt.rcParams.update({
    "font.family": "STIXGeneral", "mathtext.fontset": "stix",
    "font.size": 10, "axes.labelsize": 10.5, "axes.titlesize": 10.5,
    "legend.fontsize": 9, "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.linewidth": 0.8, "axes.edgecolor": "#333333",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": "#E9E9E9", "grid.linewidth": 0.6,
    "lines.linewidth": 1.7, "legend.frameon": True, "legend.framealpha": 1.0,
    "legend.edgecolor": GRIS_CLARO, "legend.fancybox": True,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.04,
    "axes.formatter.use_mathtext": True, "axes.unicode_minus": True,
})

SALIDA = pathlib.Path(__file__).resolve().parent / "salida"   # carpeta donde se guardan las figuras
REF = "referencia"   # gid de líneas que no cuentan como curva
_CAJA = dict(boxstyle="round,pad=0.25", fc="white", ec=GRIS_CLARO, lw=0.6)
_POSICIONES = ["upper right", "upper left", "lower right", "lower left",
               "upper center", "lower center", "center right", "center left"]


def figura(filas=1, columnas=1, alto=None, ancho=ANCHO, **kw):
    alto = alto if alto is not None else ALTO * filas
    return plt.subplots(filas, columnas, figsize=(ancho, alto), **kw)


def ejes_cero(ax, x=True, y=True):
    if x:
        ax.axhline(0, color=GRIS, lw=0.7, zorder=1, gid=REF)
    if y:
        ax.axvline(0, color=GRIS, lw=0.7, zorder=1, gid=REF)


def guia(ax, x=None, y=None, color=MAGENTA, label=None, ls="--", lw=0.9, referencia=False):
    """Línea guía vertical/horizontal. Con referencia=True los textos pueden cruzarla."""
    gid = REF if referencia else None
    for i, xi in enumerate(np.atleast_1d(x) if x is not None else []):
        ax.axvline(xi, color=color, ls=ls, lw=lw, zorder=2, gid=gid, label=label if i == 0 else None)
    for i, yi in enumerate(np.atleast_1d(y) if y is not None else []):
        ax.axhline(yi, color=color, ls=ls, lw=lw, zorder=2, gid=gid, label=label if i == 0 else None)


def marcas(ax, eje, valores, rotulos):
    if eje == "x":
        ax.set_xticks(valores); ax.set_xticklabels(rotulos)
    else:
        ax.set_yticks(valores); ax.set_yticklabels(rotulos)


def flecha(ax, x1, y1, x2, y2, color=MAGENTA, lw=1.2, estilo="<->", label=None):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=estilo, mutation_scale=10, color=color, lw=lw, zorder=5)
    ax.add_patch(a)
    if label:
        ax.plot([], [], color=color, lw=lw, label=label)
    return a


def cota(ax, x1, x2, y, texto, color=MAGENTA, arriba=True):
    """Flecha de doble punta con su rótulo encima (o debajo) de la flecha."""
    flecha(ax, x1, y, x2, y, color=color)
    return ax.annotate(texto, xy=((x1 + x2) / 2, y), xytext=(0, 3 if arriba else -3),
                       textcoords="offset points", ha="center", va="bottom" if arriba else "top",
                       color=color, fontsize=10, zorder=7)


def tallos(ax, n, x, color=AZUL, ms=4.5, lw=1.4, label=None):
    ml, sl, bl = ax.stem(n, x, basefmt=" ", label=label)
    plt.setp(sl, color=color, lw=lw); plt.setp(ml, color=color, ms=ms)
    return ml, sl


def impulsos(ax, posiciones, alturas, color=AZUL, lw=1.6, label=None):
    for p, h in zip(posiciones, alturas):
        ax.add_patch(FancyArrowPatch((p, 0), (p, h), arrowstyle="-|>", mutation_scale=11, color=color, lw=lw, zorder=4))
    if label:
        ax.plot([], [], color=color, lw=lw, label=label)


def rotulo(ax, x, y, texto, caja=False, **kw):
    """Texto en coordenadas de datos, colocado en el punto indicado (se verifica al guardar)."""
    kw.setdefault("fontsize", 10); kw.setdefault("ha", "center"); kw.setdefault("va", "center")
    if caja:
        kw["bbox"] = _CAJA
    return ax.text(x, y, texto, zorder=7, **kw)


def leyenda(ax, ncol=1, fuera=False, **kw):
    """Leyenda dentro de la gráfica en la primera posición libre (se resuelve al guardar).
    Con fuera=True se coloca arriba de los ejes."""
    kw.setdefault("fontsize", 9)
    if fuera:
        return ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=ncol, frameon=False, **kw)
    ax._leyenda_auto = dict(ncol=ncol, **kw)
    return ax.legend(loc="upper right", ncol=ncol, **kw)


def nota(ax, texto, **kw):
    """Nota en recuadro dentro de la gráfica, colocada automáticamente en zona libre."""
    kw.setdefault("fontsize", 9.5)
    t = ax.text(0.98, 0.95, texto, transform=ax.transAxes, ha="right", va="top", bbox=_CAJA, zorder=7, **kw)
    ax.__dict__.setdefault("_notas_auto", []).append(t)
    return t


def leyenda_figura(fig, axs, ncol=3, **kw):
    hs, ls = [], []
    for a in np.ravel(axs):
        for h, l in zip(*a.get_legend_handles_labels()):
            if l not in ls:
                hs.append(h); ls.append(l)
    fig.legend(hs, ls, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=ncol, fontsize=9, frameon=False, **kw)


# ------------------------------------------------------------- geometría y verificación
def _render(fig):
    fig.canvas.draw()
    return fig.canvas.get_renderer()


def _obstaculos(ax, r):
    """Puntos (píxeles) de curvas, marcadores, flechas; y polígonos sombreados."""
    pts, polis = [], []
    for ln in ax.lines:
        if not ln.get_visible() or ln.get_gid() == REF or len(ln.get_xydata()) == 0:
            continue
        xy = np.asarray(ln.get_xydata(), float)
        P = ln.get_transform().transform(xy)
        if ln.get_linestyle() not in ("None", "", " ") and len(P) > 1:
            seg = np.hypot(*np.diff(P, axis=0).T)
            seg = np.nan_to_num(seg, nan=0.0, posinf=0.0)   # los huecos (NaN) de la curva no se densifican
            k = np.maximum(1, np.ceil(seg / 1.5)).astype(int)
            dens = [P[:1]]
            for i in range(len(P) - 1):
                s = np.linspace(0, 1, k[i] + 1)[1:, None]
                dens.append(P[i] + s * (P[i + 1] - P[i]))
            P = np.vstack(dens)
        if ln.get_marker() not in (None, "None", "", " "):
            m = ln.get_markersize() * fig_dpi(ax) / 72 / 2
            M = np.asarray(ln.get_transform().transform(xy))
            off = np.array([[dx, dy] for dx in (-m, 0, m) for dy in (-m, 0, m)])
            P = np.vstack([P] + [M + o for o in off])
        pts.append(P)
    for c in ax.collections:
        if isinstance(c, PolyCollection):
            for p in c.get_paths():
                polis.append(c.get_transform().transform_path(p))
                v = c.get_transform().transform(p.vertices); pts.append(v)
        else:
            for p in c.get_paths():
                v = p.interpolated(40).vertices if len(p.vertices) < 400 else p.vertices
                pts.append(c.get_transform().transform(v))
    for p in ax.patches:
        if isinstance(p, FancyArrowPatch):
            pts.append(p.get_transform().transform(p.get_path().interpolated(40).vertices))
    P = np.vstack(pts) if pts else np.zeros((0, 2))
    return P, polis


def fig_dpi(ax):
    return ax.figure.dpi


def _choca(bb, P, polis, margen=2.0):
    bb = bb.expanded(1, 1).padded(margen)
    if len(P) and np.any((P[:, 0] > bb.x0) & (P[:, 0] < bb.x1) & (P[:, 1] > bb.y0) & (P[:, 1] < bb.y1)):
        return True
    muestra = np.array([[x, y] for x in np.linspace(bb.x0, bb.x1, 7) for y in np.linspace(bb.y0, bb.y1, 4)])
    return any(p.contains_points(muestra).any() for p in polis)


def _cajas_texto(fig, r):
    cajas = []
    for ax in fig.axes:
        for eje in (ax.xaxis, ax.yaxis):
            v0, v1 = sorted(eje.get_view_interval()); tol = 1e-9 * max(1.0, abs(v1 - v0))
            for tk in eje.get_major_ticks():
                t = tk.label1
                if t.get_visible() and t.get_text() and v0 - tol <= tk.get_loc() <= v1 + tol:
                    cajas.append(("marca", t, t.get_window_extent(r), ax))
        for t in [ax.xaxis.label, ax.yaxis.label, ax.title]:
            if t.get_visible() and t.get_text():
                cajas.append(("rótulo", t, t.get_window_extent(r), ax))
        for t in ax.texts:
            if t.get_visible() and t.get_text():
                bb = t.get_bbox_patch().get_window_extent(r) if t.get_bbox_patch() else t.get_window_extent(r)
                cajas.append(("texto", t, bb, ax))
        if ax.get_legend():
            cajas.append(("leyenda", ax.get_legend(), ax.get_legend().get_window_extent(r), ax))
    for lg in fig.legends:
        cajas.append(("leyenda", lg, lg.get_window_extent(r), None))
    return cajas


def _libre(item, bb, ax, r):
    P, polis = _obstaculos(ax, r)
    if _choca(bb, P, polis):
        return False
    area = ax.get_window_extent(r)
    if bb.x0 < area.x0 - 1 or bb.x1 > area.x1 + 1 or bb.y0 < area.y0 - 1 or bb.y1 > area.y1 + 1:
        return False
    for tipo, t, B, a in _cajas_texto(ax.figure, r):
        if t is item:
            continue
        ix = min(bb.x1, B.x1) - max(bb.x0, B.x0); iy = min(bb.y1, B.y1) - max(bb.y0, B.y0)
        if ix > 0.5 and iy > 0.5:
            return False
    return True


_ANCLAS = {"upper right": (0.98, 0.96, "right", "top"), "upper left": (0.02, 0.96, "left", "top"),
           "lower right": (0.98, 0.04, "right", "bottom"), "lower left": (0.02, 0.04, "left", "bottom"),
           "upper center": (0.5, 0.96, "center", "top"), "lower center": (0.5, 0.04, "center", "bottom"),
           "center right": (0.98, 0.5, "right", "center"), "center left": (0.02, 0.5, "left", "center")}


def _colocar(fig):
    """Coloca leyendas y notas automáticas en zonas libres."""
    for ax in fig.axes:
        pendientes = []
        if getattr(ax, "_leyenda_auto", None) is not None:
            pendientes.append("leyenda")
        pendientes += getattr(ax, "_notas_auto", [])
        ax._ylim_original = ax.get_ylim()
        for item in pendientes:
            for intento in range(3):
                ok = False
                for pos in _POSICIONES:
                    if item == "leyenda":
                        lg = ax.legend(loc=pos, **ax._leyenda_auto)
                        r = _render(fig)
                        if _libre(lg, lg.get_window_extent(r), ax, r):
                            ok = True; break
                    else:
                        x, y, ha, va = _ANCLAS[pos]
                        item.set_position((x, y)); item.set_ha(ha); item.set_va(va)
                        r = _render(fig)
                        if _libre(item, item.get_bbox_patch().get_window_extent(r), ax, r):
                            ok = True; break
                if ok:
                    break
                if intento < 2:
                    y0, y1 = ax.get_ylim()      # sin espacio libre: agregar margen arriba
                    ax.set_ylim(y0, y1 + 0.18 * (y1 - y0))
                elif item == "leyenda":         # último recurso: leyenda arriba de la gráfica
                    ax.set_ylim(*ax._ylim_original)
                    kw = dict(ax._leyenda_auto); kw.pop("ncol", None)
                    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), frameon=False,
                              ncol=max(1, min(3, len(ax.get_legend_handles_labels()[1]))), **kw)
                    if ax.get_title():
                        r = _render(fig)
                        h = (ax.get_legend().get_window_extent(r).y1 - ax.get_window_extent(r).y1) * 72 / fig.dpi
                        ax.set_title(ax.get_title(), pad=h + 3)
                    break


def verificar(fig, nombre):
    r = _render(fig)
    cajas = _cajas_texto(fig, r)
    problemas = []
    for tipo, t, bb, ax in cajas:
        if tipo in ("texto", "leyenda") and ax is not None:
            P, polis = _obstaculos(ax, r)
            if _choca(bb, P, polis, margen=1.0):
                problemas.append(f"{tipo} '{_txt(t)}' se encima con una curva o área")
        if tipo in ("rótulo", "texto", "leyenda"):          # no invadir gráficas vecinas
            for a in fig.axes:
                if a is ax:
                    continue
                A = a.get_window_extent(r)
                ix = min(bb.x1, A.x1) - max(bb.x0, A.x0); iy = min(bb.y1, A.y1) - max(bb.y0, A.y0)
                if ix > 2 and iy > 2:
                    problemas.append(f"{tipo} '{_txt(t)}' invade otra gráfica")
    for i in range(len(cajas)):
        for j in range(i + 1, len(cajas)):
            _, a, A, _ = cajas[i]; _, b, B, _ = cajas[j]
            ix = min(A.x1, B.x1) - max(A.x0, B.x0); iy = min(A.y1, B.y1) - max(A.y0, B.y0)
            if ix > 0.5 and iy > 0.5:
                problemas.append(f"'{_txt(a)}' se empalma con '{_txt(b)}'")
    if problemas:
        raise RuntimeError(f"[{nombre}] figura rechazada:\n  - " + "\n  - ".join(dict.fromkeys(problemas)))


def _txt(t):
    if hasattr(t, "get_texts"):
        return "leyenda: " + ", ".join(x.get_text() for x in t.get_texts())[:40]
    return t.get_text()[:40] if hasattr(t, "get_text") else str(t)[:40]


def guardar(fig, nombre):
    """Coloca leyendas/notas, verifica que ningún texto se encime y guarda PDF + PNG."""
    _colocar(fig)
    verificar(fig, nombre)
    SALIDA.mkdir(parents=True, exist_ok=True)
    fig.savefig(SALIDA / f"{nombre}.pdf")
    fig.savefig(SALIDA / f"{nombre}.png", dpi=200)
    plt.close(fig)
    print("  ok ->", nombre)
