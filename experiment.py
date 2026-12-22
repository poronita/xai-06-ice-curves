"""Individual conditional expectation curves and how far they stray from the mean."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.ensemble import RandomForestRegressor

SEED = 2


def ice(f, X, col, grid):
    curves = np.empty((len(X), len(grid)))
    for k, v in enumerate(grid):
        Z = X.copy()
        Z[:, col] = v
        curves[:, k] = f(Z)
    return curves


def run():
    data = load_diabetes(as_frame=True)
    X = data.data.values
    model = RandomForestRegressor(300, min_samples_leaf=3, random_state=SEED).fit(X, data.target)
    rows, fig = [], plt.figure(figsize=(10, 4))
    for n, name in enumerate(["bmi", "s5", "bp"], 1):
        col = list(data.data.columns).index(name)
        grid = np.linspace(X[:, col].min(), X[:, col].max(), 30)
        curves = ice(model.predict, X, col, grid)
        centred = curves - curves[:, [0]]  # start every curve at zero
        mean = centred.mean(0)
        against = np.mean(np.sign(centred[:, -1]) != np.sign(mean[-1]))
        rows.append({"feature": name, "average_change": mean[-1],
                     "spread_of_changes": centred[:, -1].std(), "go_the_other_way": against})
        ax = fig.add_subplot(1, 3, n)
        ax.plot(grid, centred[::8].T, color="#a9a49a", lw=0.6)
        ax.plot(grid, mean, color="#d9531e", lw=2.5)
        ax.set_title(name)
    return pd.DataFrame(rows), fig


if __name__ == "__main__":
    from report import save

    save(*run())
