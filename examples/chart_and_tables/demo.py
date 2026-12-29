"""Run the offline gallery using synthetic data or an existing index."""

from pathlib import Path

from quantrig_viz.gallery import main


if __name__ == "__main__":
    main(output=Path(__file__).resolve().parent / "output")
