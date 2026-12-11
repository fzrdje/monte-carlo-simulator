import matplotlib.pyplot as plt
import numpy as np


def pi_scatter(x, y, inside, path, limit=5000):
    x, y, inside = x[:limit], y[:limit], inside[:limit]

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.scatter(x[inside], y[inside], s=2, c="tab:blue")
    ax.scatter(x[~inside], y[~inside], s=2, c="tab:orange")
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, lw=1.5))
    ax.set_aspect("equal")
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1, 1)
    ax.set_title(f"{limit:,} darts, {inside.sum():,} inside the circle")
    fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig


def pi_convergence(estimates, path):
    n = np.arange(1, len(estimates) + 1)
    error = np.abs(estimates - np.pi)
    sigma = 4 * np.sqrt(np.pi / 4 * (1 - np.pi / 4))

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)

    top.plot(n, estimates, lw=1)
    top.axhline(np.pi, color="k", ls="--", lw=1, label="π")
    top.set_xscale("log")
    top.set_ylim(2.8, 3.5)
    top.set_ylabel("estimate")
    top.legend()

    bottom.loglog(n, error, lw=0.8, alpha=0.7, label="|estimate - π|")
    bottom.loglog(n, sigma / np.sqrt(n), "k--", lw=1, label=f"{sigma:.2f} / √n")
    bottom.set_xlabel("darts thrown")
    bottom.set_ylabel("error")
    bottom.legend()

    fig.suptitle("Estimating π")
    fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig


def monty_hall(stay, switch, path):
    n = np.arange(1, len(stay) + 1)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(n, stay, label="stay")
    ax.plot(n, switch, label="switch")
    ax.axhline(1 / 3, color="gray", ls="--", lw=1)
    ax.axhline(2 / 3, color="gray", ls="--", lw=1)
    ax.set_xscale("log")
    ax.set_ylim(0, 1)
    ax.set_xlabel("games played")
    ax.set_ylabel("win rate")
    ax.set_title("Monty Hall: stay vs switch")
    ax.legend()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig


def birthday(sizes, simulated, exact, k50, path):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(sizes, exact, "k-", lw=1, label="exact")
    ax.plot(sizes, simulated, "o", ms=3, label="simulated")
    ax.axhline(0.5, color="gray", ls="--", lw=1)
    ax.axvline(k50, color="gray", ls="--", lw=1)
    ax.annotate(f"{k50} people", (k50, 0.5), xytext=(k50 + 3, 0.35))
    ax.set_xlabel("group size")
    ax.set_ylabel("P(at least one shared birthday)")
    ax.set_title("Birthday paradox")
    ax.legend()
    fig.savefig(path, dpi=150, bbox_inches="tight")
    return fig