# ICE curves: what the average hides

**Question:** Do individual patients follow the average curve?

## Result

![result](figure.png)

| feature | average_change | spread_of_changes | go_the_other_way |
|---|---|---|---|
| bmi | 87.2232 | 22.5912 | 0.0 |
| s5 | 70.7081 | 20.229 | 0.0 |
| bp | 31.2312 | 19.4885 | 0.0068 |

bmi and s5 move every patient the same way, but by quite different amounts (spread of about 20 to 23).

## Run it

```bash
pip install -r requirements.txt
python -m unittest -v
python experiment.py
```

`notebook.ipynb` is the same thing as a self-contained Kaggle notebook. No downloads needed.

## Keep in mind

ICE curves force one feature while holding the rest, which can create unrealistic rows.

This is a small teaching study. The numbers describe this setup only, and an explanation of a
model is not evidence that a feature causes anything.
