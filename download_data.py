"""Download the open datasets used by the notebook into data/raw/.

Sources (all CC-BY-4.0):
- World Bank, Cameroon Power Plants (energydata.info)
- World Bank, Cameroon Electricity Transmission Network (energydata.info)
- Our World in Data, energy dataset (github.com/owid/energy-data)
"""
from pathlib import Path
from urllib.request import Request, urlopen
import zipfile

RAW = Path("data/raw")
FILES = {
    "cmr_powerplants.zip": "https://datacatalogfiles.worldbank.org/ddh-published/0041066/DR0051213/cmr_powerplants.zip",
    "cmr_transmission.zip": "https://datacatalogfiles.worldbank.org/ddh-published/0042271/DR0052871/cameroon-electricity-transmission-network.zip",
    "owid-energy-data.csv": "https://raw.githubusercontent.com/owid/energy-data/master/owid-energy-data.csv",
}
# Some servers refuse requests without a client name, so we send a generic one.
HEADERS = {"User-Agent": "cameroon-pypsa-data-download/1.0"}
UNZIP_TO = {"cmr_powerplants.zip": "powerplants", "cmr_transmission.zip": "transmission"}


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    for name, url in FILES.items():
        target = RAW / name
        if not target.exists():
            print(f"Downloading {name} ...")
            with urlopen(Request(url, headers=HEADERS), timeout=120) as response:
                target.write_bytes(response.read())
        if name in UNZIP_TO:
            with zipfile.ZipFile(target) as archive:
                archive.extractall(RAW / UNZIP_TO[name])
    print("Data ready in", RAW)


if __name__ == "__main__":
    main()
