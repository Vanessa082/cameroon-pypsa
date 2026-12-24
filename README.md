# Cameroon's two power grids: an open-data model with PyPSA

Cameroon runs two separate electricity grids: the **Southern Interconnected Grid** (Douala, Yaoundé,
the Sanaga dams) and the **Northern Interconnected Grid** (Lagdo, Garoua, Ngaoundéré, Maroua). A 225 kV
line to join them is being financed under the World Bank's
[Cameroon–Chad Power Interconnection Project (P168185)](https://projects.worldbank.org/en/projects-operations/project-detail/P168185).

This project asks one question with open data and open tools: **what changes for the North if the two
grids are connected?**

![What a North–South link changes for the North](figures/link_size_effect.png)

## What is in the notebook

1. **Data check** of the World Bank's open Cameroon power plant and transmission data. It finds:
   - a plant (Cape Limboh, 85.5 MW) whose coordinates are in **Malawi**;
   - two plants (Kribi, Sanaga Sud) at the same coordinates;
   - the country's two largest new hydro plants, **Nachtigal (420 MW)** and **Memve'ele (211 MW)**, missing;
   - no line joining North and South (which matches reality).
2. **A two-region model** in [PyPSA](https://pypsa.org), solved with the free HiGHS solver.
3. **A check against reality:** without Nachtigal, the model reproduces Cameroon's 2024 hydro output
   (5.22 vs 5.23 TWh) and gas output (1.50 vs 1.60 TWh) from Our World in Data.
4. **Scenarios:** North–South links of 0 to 150 MW, and a sensitivity test on the North's share of demand.

## Results (learning model, not a planning study)

| Link size | North unserved energy | North oil generation |
|---|---|---|
| 0 MW (today) | 365 GWh / yr | 128 GWh / yr |
| 50 MW | 80 GWh / yr | 64 GWh / yr |
| 100 MW | ≈ 1 GWh / yr | 9 GWh / yr |

With these assumptions the separate Northern grid cannot meet its demand, especially in the dry
season, and a link of about 100 MW lets the South's hydro plants cover it. **All assumptions are listed
in one table in the notebook**, so anyone can replace them with better data. The North's share of
national demand is the biggest unknown; the notebook tests 8%, 12% and 16%.

## Run it

You need Python 3.11 or newer. The model runs on a laptop in under a minute and needs no paid
software: PyPSA comes with the free HiGHS solver.

Open a terminal in this folder and run these steps one at a time.

1. Create a private Python environment for the project, so its packages don't mix with others on
   your computer:
   ```bash
   python3 -m venv .venv
   ```
2. Switch the terminal to use that environment (on Windows: `.venv\Scripts\activate`):
   ```bash
   source .venv/bin/activate
   ```
3. Install PyPSA, the HiGHS solver and the map and chart libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Download the three open datasets into `data/raw/` (about 9 MB):
   ```bash
   python download_data.py
   ```
5. Open the notebook:
   ```bash
   jupyter notebook cameroon_two_grids.ipynb
   ```
   It opens in your browser. Click **Run → Run All Cells**.

   You can also open `cameroon_two_grids.ipynb` in VS Code, choose the `.venv` environment as the
   kernel, and click **Run All**.

### Try changing an assumption

In the assumptions cell, change `NORTH_SHARE = 0.12` to `0.16` and run all cells again. The North's
shortage grows, and a bigger link is needed. Every assumption in that cell can be changed the same way.

## Next steps

- Replace the assumptions with real regional demand and hydrology data, if published.
- Report the data errors to the dataset owner, and compare with how
  [PyPSA-Earth](https://github.com/pypsa-meets-earth/pypsa-earth) represents Cameroon.
- Add solar in the North and let PyPSA decide how much to build (capacity expansion).

## Data and licences

- Code: MIT licence (see `LICENSE`).
- World Bank, *Cameroon Power Plants* and *Cameroon Electricity Transmission Network*,
  [energydata.info](https://energydata.info), CC-BY-4.0.
- Our World in Data, [energy dataset](https://github.com/owid/energy-data), CC-BY-4.0.
- Plant additions: [EDF Cameroun (Nachtigal)](https://cameroun.edf.com/en/our-activities/hydropower/nachtigal-hydroelectric-power-plant),
  [Wikipedia (Memve'ele)](https://en.wikipedia.org/wiki/Memve%27ele_Hydroelectric_Power_Station).

Data files are not stored in this repository; `download_data.py` fetches them from the sources above.

*Author: Wah Vanessa, December 2026.*
