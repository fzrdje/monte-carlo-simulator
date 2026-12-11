import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from mc import birthday, monty_hall, pi, plots
from mc.utils import running_mean


def main():
    parser = argparse.ArgumentParser(description="Monte Carlo experiments")
    parser.add_argument("-n", type=int, default=100_000, help="samples for pi and monty hall")
    parser.add_argument("--trials", type=int, default=5_000, help="trials per group size for the birthday problem")
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--show", action="store_true", help="open the plots")
    args = parser.parse_args()

    rng = np.random.default_rng(args.seed)
    out = Path("figures")
    out.mkdir(exist_ok=True)

    x, y, inside = pi.throw_darts(args.n, rng)
    estimates = 4 * running_mean(inside)
    print(f"pi ~ {estimates[-1]:.5f} (off by {abs(estimates[-1] - np.pi):.5f})")
    plots.pi_scatter(x, y, inside, out / "pi_scatter.png")
    plots.pi_convergence(estimates, out / "pi_convergence.png")

    stay = running_mean(monty_hall.play(args.n, False, rng))
    switch = running_mean(monty_hall.play(args.n, True, rng))
    print(f"monty hall: stay wins {stay[-1]:.3f}, switch wins {switch[-1]:.3f}")
    plots.monty_hall(stay, switch, out / "monty_hall.png")

    sizes = np.arange(1, 81)
    simulated = [birthday.simulate(k, args.trials, rng) for k in sizes]
    exact = [birthday.exact(k) for k in sizes]
    k50 = birthday.smallest_group(0.5)
    print(f"birthday: {k50} people for a >50% chance "
          f"(simulated {simulated[k50 - 1]:.3f}, exact {exact[k50 - 1]:.3f})")
    plots.birthday(sizes, simulated, exact, k50, out / "birthday.png")

    print(f"plots saved to {out}/")
    if args.show:
        plt.show()


if __name__ == "__main__":
    main()