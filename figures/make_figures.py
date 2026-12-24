"""Figures for the website, made with matplotlib.

Run from the repo root:  python figures/make_figures.py path/to/stellar-accretion-analysis
Outputs go to static/img/ (WebP figures) and layouts/_partials/hero-art.html (inline SVG).
"""
import io, re, sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "static" / "img"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Latin Modern Roman", "DejaVu Serif"],
    "mathtext.fontset": "cm", "font.size": 10, "axes.labelsize": 10.5,
    "axes.linewidth": 0.8, "xtick.direction": "in", "ytick.direction": "in",
    "xtick.top": True, "ytick.right": True, "xtick.minor.visible": True,
    "ytick.minor.visible": True, "xtick.major.size": 4, "ytick.major.size": 4,
    "xtick.minor.size": 2, "ytick.minor.size": 2, "legend.frameon": False,
    "savefig.dpi": 200, "savefig.bbox": "tight", "savefig.pad_inches": 0.03,
})

def save_webp(fig, name):
    fig.savefig(OUT / f"{name}.webp", format="webp", pil_kwargs={"quality": 88, "method": 6})
    plt.close(fig)

# ---------------------------------------------------------------- capstone figure
def accretion_figure(repo):
    df = pd.read_csv(Path(repo) / "stellar_accretion_data.csv")
    df = df[(df.Mstar <= 2) & df.logMacc.notna() & df.logAge.notna()]
    a, b, c = -0.411, 1.137, -5.623          # published fit (capstone, 2025)
    model = a * df.logAge + b * np.log10(df.Mstar) + c
    resid = df.logMacc - model

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw={"width_ratios": [1.6, 1]})
    sc = ax1.scatter(df.logAge, df.logMacc, c=df.Mstar, s=7, cmap="viridis", vmin=0.1, vmax=2,
                     lw=0, alpha=0.85, rasterized=True)
    t = np.linspace(df.logAge.min(), df.logAge.max(), 50)
    for m, ls in [(0.3, "--"), (1.0, "-")]:
        ax1.plot(t, a * t + b * np.log10(m) + c, "k", ls=ls, lw=1.1,
                 label=rf"model, $M_\star={m:g}\,M_\odot$")
    ax1.set_xlabel(r"$\log_{10}\,(t\,/\,\mathrm{yr})$")
    ax1.set_ylabel(r"$\log_{10}\,(\dot M\,/\,M_\odot\,\mathrm{yr}^{-1})$")
    ax1.legend(loc="lower left", fontsize=8.5)
    cb = fig.colorbar(sc, ax=ax1, pad=0.02)
    cb.set_label(r"$M_\star\;(M_\odot)$")
    cb.ax.tick_params(direction="in", which="both")
    ax1.text(0.97, 0.95, "(a)", transform=ax1.transAxes, ha="right", va="top")

    bins = np.linspace(-2.2, 2.2, 31)
    ax2.hist(resid, bins=bins, density=True, histtype="stepfilled", color="0.82", ec="0.25", lw=0.8)
    x = np.linspace(-2.2, 2.2, 200); s = 0.541
    ax2.plot(x, np.exp(-x**2 / (2 * s**2)) / (s * np.sqrt(2 * np.pi)), "k", lw=1.1,
             label=r"Gaussian, $\sigma=0.541$ dex")
    ax2.set_xlabel(r"residual (dex)")
    ax2.set_ylabel("density")
    ax2.set_ylim(0, 1.05)
    ax2.legend(loc="upper left", fontsize=8.5)
    ax2.text(0.97, 0.95, "(b)", transform=ax2.transAxes, ha="right", va="top")
    fig.tight_layout(w_pad=1.2)
    save_webp(fig, "accretion_fit")
    return len(df)

# ---------------------------------------------------------------- toy detector events
def toy_event(seed=3, n_tracks=14, n_noise=60, B=4.0):
    """Helical tracks from the origin in a solenoid field, seen in the transverse plane."""
    rng = np.random.default_rng(seed)
    layers = np.array([30, 50, 72, 96, 122, 150, 180])          # mm, illustrative
    tracks, hits = [], []
    for _ in range(n_tracks):
        pt = rng.uniform(0.2, 1.2)                               # GeV
        q = rng.choice([-1, 1]); phi0 = rng.uniform(0, 2 * np.pi)
        R = pt / (0.3 * B) * 1000                                 # mm
        s = np.linspace(0, min(np.pi * R, 400), 400)
        ang = phi0 + q * s / R
        x = R * q * (np.sin(ang) - np.sin(phi0)); y = -R * q * (np.cos(ang) - np.cos(phi0))
        r = np.hypot(x, y); keep = r <= layers[-1] + 2
        if np.any(~keep): k = np.argmax(~keep); x, y, r = x[:k], y[:k], r[:k]
        # stop at the turning point for loopers
        turn = np.argmax(np.diff(r) < 0) if np.any(np.diff(r) < 0) else len(r)
        x, y, r = x[:turn + 1], y[:turn + 1], r[:turn + 1]
        tracks.append((x, y))
        for L in layers:
            i = np.searchsorted(r, L)
            if 0 < i < len(r): hits.append((x[i], y[i], len(tracks) - 1))
    noise = []
    for _ in range(n_noise):
        L = rng.choice(layers); a = rng.uniform(0, 2 * np.pi)
        noise.append((L * np.cos(a), L * np.sin(a)))
    return layers, tracks, np.array(hits), np.array(noise)

def draw_layers(ax, layers, color):
    th = np.linspace(0, 2 * np.pi, 361)
    for L in layers:
        ax.plot(L * np.cos(th), L * np.sin(th), color=color, lw=0.6)
    ax.set_aspect("equal"); ax.set_xlim(-190, 190); ax.set_ylim(-190, 190)

def tracking_figure():
    layers, tracks, hits, noise = toy_event(seed=11, n_noise=220)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.4, 3.25))
    for ax in (ax1, ax2):
        draw_layers(ax, layers, "0.8")
        ax.set_xlabel(r"$x$ (mm)")
    ax1.set_ylabel(r"$y$ (mm)")
    allx = np.r_[hits[:, 0], noise[:, 0]]; ally = np.r_[hits[:, 1], noise[:, 1]]
    ax1.scatter(allx, ally, s=9, c="k", marker="o", edgecolors="none", zorder=3)
    ax1.set_title("detector hits, noise included", fontsize=10)
    cmap = plt.get_cmap("tab20")
    for i, (x, y) in enumerate(tracks):
        ax2.plot(x, y, color=cmap(i % 20), lw=1.0)
        h = hits[hits[:, 2] == i]
        ax2.scatter(h[:, 0], h[:, 1], s=8, color=cmap(i % 20), lw=0, zorder=3)
    ax2.scatter(noise[:, 0], noise[:, 1], s=3, c="0.6", lw=0, zorder=3)
    ax2.set_title("hits grouped into tracks", fontsize=10)
    ax2.set_yticklabels([])
    fig.tight_layout(w_pad=0.8)
    save_webp(fig, "tracking_toy")


def compact_svg(svg):
    """Shrink matplotlib SVG: bezier dots become <circle>, numbers rounded, ids and clips dropped."""
    def dot(m):
        nums = [float(v) for v in re.findall(r"-?\d+\.?\d*", m.group(1))]
        xs, ys = nums[0::2], nums[1::2]
        cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
        r = (max(xs) - min(xs)) / 2
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}"{m.group(2)}/>'
    svg = re.sub(r'<path d="(M [^"]*? C [^"]*? z)"( [^>]*?)?/>', lambda m: dot(m) if m.group(1).count("C") == 8 else m.group(0), svg)
    svg = re.sub(r'\s(clip-path)="[^"]*"', "", svg)
    svg = re.sub(r"(\d+\.\d)\d+", r"\1", svg)
    svg = re.sub(r"<clipPath.*?</clipPath>", "", svg)
    svg = re.sub(r"<g>(<g>)*", lambda m: m.group(0), svg)
    return svg

def hero_svg():
    layers, tracks, hits, noise = toy_event(seed=3)
    fig, ax = plt.subplots(figsize=(4, 4))
    fig.patch.set_alpha(0); ax.axis("off")
    rng = np.random.default_rng(1)
    sx, sy = rng.uniform(-200, 200, 140), rng.uniform(-200, 200, 140)
    far = np.hypot(sx, sy) > 186
    ax.scatter(sx[far], sy[far], s=rng.uniform(0.3, 1.6, far.sum()), c="#aaaaa1", lw=0)
    draw_layers(ax, layers, "#bbbbb2")
    ax.set_xlim(-200, 200); ax.set_ylim(-200, 200)
    ax.scatter(noise[:, 0], noise[:, 1], s=2.5, c="#ccccc3", lw=0, zorder=3)
    for x, y in tracks:
        ax.plot(np.r_[x[::10], x[-1]], np.r_[y[::10], y[-1]], color="#5fd0e6", lw=1.3)
    ax.scatter(hits[:, 0], hits[:, 1], s=7, c="#f5b942", lw=0, zorder=3)
    ax.scatter([0], [0], s=14, c="#ddddd4", lw=0, zorder=4)
    plt.rcParams["svg.fonttype"] = "none"
    buf = io.StringIO(); fig.savefig(buf, format="svg", transparent=True); plt.close(fig)
    svg = buf.getvalue()
    svg = svg[svg.index("<svg"):]
    svg = re.sub(r"<metadata>.*?</metadata>", "", svg, flags=re.S)
    svg = re.sub(r'\s+width="[^"]+"\s+height="[^"]+"', "", svg, count=1)
    svg = svg.replace("<svg ", '<svg class="hero-art" role="img" aria-label="Simulated particle tracks curving through detector layers in a magnetic field" ', 1)
    # theme-aware colours
    for hexc, var in [("#5fd0e6", "var(--accent2)"), ("#f5b942", "var(--accent)"), ("#aaaaa1", "var(--muted)"),
                      ("#bbbbb2", "var(--line)"), ("#ccccc3", "var(--muted)"), ("#ddddd4", "var(--fg)")]:
        svg = svg.replace(hexc, var)
    svg = re.sub(r"\n\s*", "", svg)
    svg = compact_svg(svg)
    (ROOT / "layouts" / "_partials" / "hero-art.html").write_text(svg)
    return len(svg)

if __name__ == "__main__":
    n = accretion_figure(sys.argv[1])
    tracking_figure()
    print("stars plotted:", n, "hero svg bytes:", hero_svg())
