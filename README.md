# Monte Carlo simulator

Estimating things by throwing random numbers at them. My first probability project.s  

Three experiments:

- **π**: throw random points into a square and count how many land inside the circle. That fraction is π/4.
- **Monty Hall**: play the game 100k times with each strategy. Switching wins about 2/3 of the time.
- **Birthday paradox**: how many people do you need before two of them probably share a birthday? Simulation vs the exact formula.

## Run it

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py --seed 42
```

Options: `-n` number of samples, `--trials` trials per group size for the birthday problem, `--seed` for reproducible runs, `--show` to open the plots.

## Results

![pi scatter](figures/pi_scatter.png)

![pi convergence](figures/pi_convergence.png)

The error shrinks like 1/√n (dashed line). Getting one more correct digit of π takes about 100 times more darts, which is why Monte Carlo is great for rough answers and slow for precise ones.

![monty hall](figures/monty_hall.png)

![birthday paradox](figures/birthday.png)

With 23 people the chance of a shared birthday is already over 50%.