from src.train import DATA_PATH


def test_demo_dataset_has_expected_columns_and_classes():
    import pandas as pd

    data = pd.read_csv(DATA_PATH)
    assert {"text", "label"}.issubset(data.columns)
    assert set(data["label"]) == {"positif", "negatif", "neutre"}
    assert data["text"].str.strip().ne("").all()

