# Data analysis with Python: the course folder

These files belong to the course "Data analysis with Python" by pherwerz. Kora Foods and all its customers, orders and deliveries are invented.

| File or folder | What it is for |
| --- | --- |
| `compose.yaml` | starts the notebook: `docker compose up -d`, then `docker compose logs notebook` for the address, and `docker compose down` to stop |
| `Dockerfile`, `requirements.txt` | the recipe for the image: Python 3.13, JupyterLab, NumPy, pandas, Matplotlib and scikit-learn, all with exact versions |
| `data/` | the data of the lessons and practices. The notebook can read them, and cannot change them |
| `data/final/` | the files of the final exercise |
| `data/project/` | the file of the project |
| `project/` | the template for your project, and a small program that looks it over before you hand it in |
| `SHA256SUMS.txt` | the fingerprints of the data files. `sha256sum -c SHA256SUMS.txt` shows whether one was changed |

Keep your own notebooks in this folder, beside `compose.yaml`. The lesson "Setting up: the course notebook" explains each step.

## Where the data come from

- `data/project/online_retail.csv`: Online Retail, D. Chen, UCI Machine Learning Repository, https://doi.org/10.24432/C5BW33, licence [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Only the rows from June to August 2011, saved as CSV. No value was changed.
- `data/four_sets.csv`: F. J. Anscombe, "Graphs in Statistical Analysis", The American Statistician 27 (1), 1973.
- All other files are made up for the course. The rainfall is not a measurement.

## Licence

The code and the invented data in this repository are under the MIT licence: see `LICENSE`. You may copy, change and publish them, as long as the notice stays. Material that comes from others keeps its own licence, as named above.
