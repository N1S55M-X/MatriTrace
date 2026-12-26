
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from catboost import CatBoostClassifier
from sklearn.model_selection import train_test_split, GroupKFold
from sklearn.metrics import accuracy_score, f1_score

# ==========================================
# 1. LOAD ORIGINAL DATASET
# ==========================================

ZIP = Path(__file__).resolve().parent / "DKD_kidney.zip"

frames = []

with ZipFile(ZIP) as archive:

    for file in sorted(archive.namelist()):

        if not file.endswith(".expression.csv"):
            continue

        if "__MACOSX" in file:
            continue

        prefix = file.removesuffix(".expression.csv")

        with archive.open(file) as f:
            expression = pd.read_csv(f)

        with archive.open(
            prefix + ".scgp_annotations.csv"
        ) as f:
            annotations = pd.read_csv(f)

        merged = expression.merge(
            annotations[["CELL_ID", "SCGP"]],
            on="CELL_ID",
            validate="one_to_one"
        )

        assert len(merged) == len(expression)
        assert len(merged) == len(annotations)

        merged["region"] = Path(prefix).name

        frames.append(merged)

df = pd.concat(frames, ignore_index=True)

# ==========================================
# 2. ORIGINAL INPUTS AND TARGET
# ==========================================

features = [
    c for c in df.columns
    if c not in ["CELL_ID", "SCGP", "region"]
]

X = df[features].to_numpy(dtype=np.float32)
y = df["SCGP"].astype(str).to_numpy()
groups = df["region"].to_numpy()

assert len(features) == 21
assert not df.isna().any().any()
assert np.isfinite(X).all()

print("\nMATRITRACE")
print("=" * 50)
print("Observations:", len(X))
print("Proteins:", len(features))
print("Regions:", len(np.unique(groups)))
print("Classes:", np.unique(y))
print("Feature engineering: None")

# ==========================================
# 3. SEPARATE UNSEEN REGIONS
# ==========================================

test_regions = [
    "DKD_kidney_000",
    "DKD_kidney_001",
    "DKD_kidney_005",
    "DKD_kidney_015"
]

assert set(test_regions).issubset(set(groups))

development = np.flatnonzero(
    ~np.isin(groups, test_regions)
)

test = np.flatnonzero(
    np.isin(groups, test_regions)
)

print("\nDevelopment observations:", len(development))
print("Unseen observations:", len(test))

print(
    "Classes absent from training:",
    np.setdiff1d(y[test], y[development])
)

# ==========================================
# 4. CATBOOST
# ==========================================

def train(indices):

    model = CatBoostClassifier(
        iterations=400,
        depth=7,
        learning_rate=0.05,
        l2_leaf_reg=3.0,
        random_seed=42,
        thread_count=4,
        verbose=False,
        allow_writing_files=False
    )

    model.fit(X[indices], y[indices])

    return model


def predict(model, indices):

    return model.predict(
        X[indices]
    ).reshape(-1).astype(str)


def evaluate(actual, predicted):

    accuracy = accuracy_score(
        actual, predicted
    )

    macro_f1 = f1_score(
        actual,
        predicted,
        labels=np.unique(actual),
        average="macro",
        zero_division=0
    )

    return accuracy, macro_f1

# ==========================================
# 5. NORMAL RANDOM SPLIT
# ==========================================

print("\nTraining random split...")

tr, va = train_test_split(
    development,
    test_size=0.20,
    random_state=42,
    stratify=y[development]
)

model = train(tr)

random_acc, random_f1 = evaluate(
    y[va],
    predict(model, va)
)

print(f"Random accuracy: {random_acc:.2%}")
print(f"Random macro F1: {random_f1:.2%}")

# ==========================================
# 6. GROUPED CROSS-VALIDATION
# ==========================================

print("\nTesting generalization...")

cv = GroupKFold(n_splits=3)

cv_accuracy = []
cv_f1 = []

for fold, (tr, va) in enumerate(

    cv.split(
        X[development],
        y[development],
        groups=groups[development]
    ),

    start=1
):

    train_idx = development[tr]
    val_idx = development[va]

    assert set(groups[train_idx]).isdisjoint(
        set(groups[val_idx])
    )

    model = train(train_idx)

    accuracy, macro_f1 = evaluate(
        y[val_idx],
        predict(model, val_idx)
    )

    cv_accuracy.append(accuracy)
    cv_f1.append(macro_f1)

    print(
        f"Fold {fold}: "
        f"Accuracy={accuracy:.2%} | "
        f"Macro F1={macro_f1:.2%}"
    )

mean_cv = np.mean(cv_accuracy)
std_cv = np.std(cv_accuracy, ddof=1)
mean_cv_f1 = np.mean(cv_f1)

# ==========================================
# 7. FINAL UNSEEN-REGION TEST
# ==========================================

print("\nTraining final model...")

model = train(development)

predicted = predict(model, test)
actual = y[test]

test_acc, test_f1 = evaluate(
    actual,
    predicted
)

gap = random_acc - test_acc

print("\nFINAL RESULTS")
print("=" * 50)

print(f"Random accuracy:       {random_acc:.2%}")
print(f"Grouped CV accuracy:   {mean_cv:.2%}")
print(f"Unseen-region accuracy:{test_acc:.2%}")

print(f"\nRandom macro F1:       {random_f1:.2%}")
print(f"Grouped CV macro F1:   {mean_cv_f1:.2%}")
print(f"Unseen macro F1:       {test_f1:.2%}")

print(f"\nCV variability: {std_cv * 100:.2f} pp")
print(f"Generalization gap: {gap * 100:.2f} pp")

print(
    "Correct predictions:",
    (actual == predicted).sum(),
    "/",
    len(test)
)

print("\nREGION-WISE ACCURACY")

for region in test_regions:

    mask = groups[test] == region

    accuracy = accuracy_score(
        actual[mask],
        predicted[mask]
    )

    print(f"{region}: {accuracy:.2%}")

# ==========================================
# 8. FINAL GRAPH
# ==========================================

labels = [
    "Random split",
    "Grouped CV",
    "Unseen regions"
]

accuracy_values = np.array([
    random_acc,
    mean_cv,
    test_acc
]) * 100

f1_values = np.array([
    random_f1,
    mean_cv_f1,
    test_f1
]) * 100

x = np.arange(len(labels))
width = 0.32

plt.figure(figsize=(10, 6))

bars1 = plt.bar(
    x - width / 2,
    accuracy_values,
    width,
    label="Accuracy",
    color="#2563EB"
)

bars2 = plt.bar(
    x + width / 2,
    f1_values,
    width,
    label="Macro F1",
    color="#14B8A6"
)

plt.bar_label(bars1, fmt="%.2f%%", padding=4)
plt.bar_label(bars2, fmt="%.2f%%", padding=4)

plt.xticks(x, labels)
plt.ylim(0, 105)
plt.ylabel("Performance (%)")

plt.title(
    "MatriTrace — CatBoost\n"
    "Protein-Based Tissue Compartment Prediction"
)

plt.legend()
plt.grid(axis="y", alpha=0.15)
plt.tight_layout()

plt.show()
