"""Small, data-only plotting primitives; caller controls styling and semantics."""
import numpy as np


def _vector(values, name, *, allow_nan=False):
    a = np.asarray(values, dtype=float)
    if a.ndim != 1 or len(a) == 0:
        raise ValueError(f"{name} must be a nonempty vector")
    if np.any(np.isinf(a)) or (not allow_nan and np.any(np.isnan(a))):
        raise ValueError(f"{name} contains invalid values")
    return a


def interval_band(ax, x, center, lower, upper, *, color, label, alpha=.16, **line_kw):
    """Draw supplied ordered intervals. Shared missing values create gaps."""
    x = _vector(x, "x")
    ys = [_vector(v, n, allow_nan=True) for v, n in
          [(center, "center"), (lower, "lower"), (upper, "upper")]]
    if any(y.shape != x.shape for y in ys) or np.any(np.diff(x) <= 0):
        raise ValueError("aligned vectors and strictly increasing x required")
    mid, lo, hi = ys
    ok = np.isfinite(mid) & np.isfinite(lo) & np.isfinite(hi)
    if np.any((np.isfinite(mid) | np.isfinite(lo) | np.isfinite(hi)) != ok):
        raise ValueError("missing rows must be missing in all three vectors")
    if not ok.any() or np.any(lo[ok] > hi[ok]):
        raise ValueError("at least one finite, ordered interval required")
    band = ax.fill_between(x, lo, hi, where=ok, color=color,
                           alpha=alpha, linewidth=0, label=label)
    line, = ax.plot(x, mid, color=color, **line_kw)
    return line, band


def forest_intervals(ax, labels, estimate, lower, upper, *, reference, color,
                     marker="s", linewidth=.85, markersize=3.5):
    """Draw individual finite bounds and estimates without assuming symmetry."""
    est, lo, hi = [_vector(x, n) for x, n in
                   [(estimate, "estimate"), (lower, "lower"), (upper, "upper")]]
    labels = list(labels)
    if not (len(labels) == len(est) == len(lo) == len(hi)):
        raise ValueError("one label and pair of bounds per estimate")
    if len(set(labels)) != len(labels) or np.any(lo > hi):
        raise ValueError("unique labels and ordered intervals required")
    if reference is not None and not np.isfinite(reference):
        raise ValueError("finite reference or None required")
    y = np.arange(len(est))[::-1]
    intervals = ax.hlines(y, lo, hi, color=color, linewidth=linewidth)
    points, = ax.plot(est, y, linestyle="none", marker=marker, color=color,
                      markersize=markersize)
    if reference is not None:
        ax.axvline(reference, color=".55", linewidth=.65, linestyle="--", zorder=0)
    ax.set_yticks(y, labels)
    return points, intervals


def marginal_hexbin(main, top, right, x, y, *, xbins, ybins, gridsize, cmap, color):
    """Count paired finite observations; marginal axes use explicit bin edges."""
    x, y = _vector(x, "x"), _vector(y, "y")
    xb, yb = _vector(xbins, "xbins"), _vector(ybins, "ybins")
    if x.shape != y.shape or len(xb) < 2 or len(yb) < 2:
        raise ValueError("paired observations and bin edges required")
    if np.any(np.diff(xb) <= 0) or np.any(np.diff(yb) <= 0):
        raise ValueError("bin edges must increase")
    if x.min() < xb[0] or x.max() > xb[-1] or y.min() < yb[0] or y.max() > yb[-1]:
        raise ValueError("marginal bin edges must cover all observations")
    extent = (xb[0], xb[-1], yb[0], yb[-1])
    collection = main.hexbin(x, y, gridsize=gridsize, extent=extent,
                             cmap=cmap, mincnt=1, linewidths=0)
    top.hist(x, bins=xb, color=color)
    right.hist(y, bins=yb, color=color, orientation="horizontal")
    main.set_xlim(extent[:2]); main.set_ylim(extent[2:])
    top.set_xlim(extent[:2]); right.set_ylim(extent[2:])
    top.tick_params(labelbottom=False); right.tick_params(labelleft=False)
    return collection
