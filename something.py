# ==================== START: ASSIGNMENT 1 - Gradient Descent on Simple Functions ====================
import numpy as np
import matplotlib.pyplot as plt

print("\n===== ASSIGNMENT 1: Gradient Descent on Simple Functions =====")


def run_gd(f, g, x0, eta, n):
    x = x0
    vals = [f(x)]
    for _ in range(n):
        x = x - eta * g(x)
        vals.append(f(x))
    return x, vals


f = lambda x: 3 * x ** 2 - 6 * x + 8
g = lambda x: 6 * x - 6
print("True minimum: x = 1, f(x) = 5")

print("\nA1: 5 iterations from x0 = 0")
for eta in (0.1, 0.01):
    x, v = run_gd(f, g, 0, eta, 5)
    print("eta =", eta, "| x =", round(x, 5), "| f(x) =", round(v[-1], 5))

print("\nA2: iterations needed to reach minimum (tolerance 1e-6)")
for eta in (0.1, 0.01):
    x, v = run_gd(f, g, 0, eta, 5)
    if abs(v[-1] - 5) < 1e-6:
        print("eta =", eta, "reached minimum in 5 iterations")
    else:
        x, k = 0, 0
        while abs(f(x) - 5) >= 1e-6 and k < 100000:
            x = x - eta * g(x)
            k += 1
        print("eta =", eta, "not reached in 5 iterations, reaches in", k, "iterations")

print("\nA3-A5: eta = 0.01, 0.5, 1.0 for 150 iterations")
etas = [0.01, 0.5, 1.0]
conv = {}
plt.figure(figsize=(14, 4))
for i, eta in enumerate(etas):
    x, v = run_gd(f, g, 0, eta, 150)
    hit = [k for k, val in enumerate(v) if abs(val - 5) < 1e-6]
    conv[eta] = hit[0] if hit and abs(v[-1] - 5) < 1e-6 else None
    print("eta =", eta, "| final x =", x, "| final f(x) =", v[-1], "| converged at iteration:", conv[eta])
    plt.subplot(1, 3, i + 1)
    plt.plot(v)
    plt.yscale("log")
    plt.title("eta = " + str(eta))
    plt.xlabel("Iteration")
    plt.ylabel("f(x)")
plt.tight_layout()
plt.show()
ok = {k: v for k, v in conv.items() if v is not None}
if ok:
    print("Fastest converging learning rate:", min(ok, key=ok.get))
print("eta = 0.5 and 1.0 diverge because the step overshoots (stable only for eta < 1/3)")

print("\nB: f(x) = x^4 - 3x^3 + 2")
fb = lambda x: x ** 4 - 3 * x ** 3 + 2
gb = lambda x: 4 * x ** 3 - 9 * x ** 2
for x0 in (-1, 2.5):
    x, v = run_gd(fb, gb, x0, 0.01, 3000)
    print("x0 =", x0, "| final x =", round(x, 4), "| f(x) =", round(v[-1], 4))
print("x0 = 2.5 converges to the global minimum at x = 2.25")
print("x0 = -1 creeps towards x = 0, a stationary point (saddle), not a minimum; gradient vanishes there")
# ==================== END: ASSIGNMENT 1 - Gradient Descent on Simple Functions ====================


# ==================== START: ASSIGNMENT 2 - Multiple Linear Regression using Gradient Descent ====================
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler

print("\n===== ASSIGNMENT 2: Multiple Linear Regression using Gradient Descent =====")
np.random.seed(42)


def mse(y, p):
    return np.mean((y - p) ** 2)


def fit(X, y, eta=0.1, n=1000):
    Xb = np.c_[np.ones(len(X)), X]
    t = np.zeros(Xb.shape[1])
    for _ in range(n):
        t -= eta * Xb.T @ (Xb @ t - y) / len(y)
    return t


def pred(X, t):
    return np.c_[np.ones(len(X)), X] @ t


X, y = make_regression(n_samples=200, n_features=3, noise=10, random_state=42)

fig, ax = plt.subplots(2, 4, figsize=(16, 7))
for i in range(3):
    ax[0, i].scatter(X[:, i], y, s=10)
    ax[0, i].set_title("Feature " + str(i + 1) + " vs target")
    ax[1, i].hist(X[:, i], bins=20)
    ax[1, i].set_title("Feature " + str(i + 1))
ax[0, 3].axis("off")
ax[1, 3].hist(y, bins=20)
ax[1, 3].set_title("Target")
plt.tight_layout()
plt.show()

Xn = StandardScaler().fit_transform(X)
t = fit(Xn, y)
print("Coefficients (theta0..theta3):", np.round(t, 4))
print("MSE:", round(mse(y, pred(Xn, t)), 4))

print("\nDifferent eta values")
for eta in (0.001, 0.01, 0.1, 0.5):
    t_e = fit(Xn, y, eta)
    print("eta =", eta, "| theta =", np.round(t_e, 4), "| MSE =", round(mse(y, pred(Xn, t_e)), 4))

print("\nDifferent data sizes")
for n in (20, 50, 100, 500, 1000):
    Xs, ys = make_regression(n_samples=n, n_features=3, noise=10, random_state=42)
    Xs = StandardScaler().fit_transform(Xs)
    t_n = fit(Xs, ys)
    print("n =", n, "| theta =", np.round(t_n, 4), "| MSE =", round(mse(ys, pred(Xs, t_n)), 4))

lr = LinearRegression().fit(Xn, y)
print("\nsklearn intercept + coefficients:", np.round(np.r_[lr.intercept_, lr.coef_], 4))
print("Gradient descent coefficients   :", np.round(t, 4))
# ==================== END: ASSIGNMENT 2 - Multiple Linear Regression using Gradient Descent ====================


# ==================== START: ASSIGNMENT 3 - Logistic Regression using Gradient Descent ====================
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

print("\n===== ASSIGNMENT 3: Logistic Regression using Gradient Descent =====")


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def train(X, y, eta=0.1, n=2000):
    Xb = np.c_[np.ones(len(X)), X]
    t = np.zeros(Xb.shape[1])
    for _ in range(n):
        t -= eta * Xb.T @ (sigmoid(Xb @ t) - y) / len(y)
    return t


def predict(X, t):
    return (sigmoid(np.c_[np.ones(len(X)), X] @ t) >= 0.5).astype(int)


X, y = make_classification(n_samples=1000, n_features=3, n_informative=3, n_redundant=0, n_classes=2, random_state=42)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
sc = StandardScaler().fit(Xtr)
Xtr, Xte = sc.transform(Xtr), sc.transform(Xte)

t = train(Xtr, ytr)
print("Weights:", np.round(t, 4))
print("Train accuracy:", round(accuracy_score(ytr, predict(Xtr, t)), 4))
p = predict(Xte, t)
print("Test accuracy :", round(accuracy_score(yte, p), 4))
print("Test precision:", round(precision_score(yte, p), 4))
print("Test recall   :", round(recall_score(yte, p), 4))
print("Test F-score  :", round(f1_score(yte, p), 4))

n = len(Xtr)
sizes, scores = [], []
for i in range(1, 11):
    m = int(0.1 * i * n)
    tm = train(Xtr[:m], ytr[:m])
    sizes.append(m)
    scores.append(f1_score(yte, predict(Xte, tm)))
plt.plot(sizes, scores, marker="o")
plt.xlabel("Training size (n)")
plt.ylabel("F-score")
plt.title("n vs F-score")
plt.show()
# ==================== END: ASSIGNMENT 3 - Logistic Regression using Gradient Descent ====================


# ==================== START: ASSIGNMENT 4 - Polynomial Regression using Gradient Descent ====================
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split

print("\n===== ASSIGNMENT 4: Polynomial Regression using Gradient Descent =====")
np.random.seed(42)


def mse(y, p):
    return np.mean((y - p) ** 2)


x = np.random.uniform(0, 2 * np.pi, 100)
y = np.sin(x) + np.random.normal(0, 0.1, 100)
xtr, xte, ytr, yte = train_test_split(x, y, test_size=0.2, random_state=42)

plt.scatter(x, y, s=12)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Feature vs target")
plt.show()

lo, hi = xtr.min(), xtr.max()


def norm(v):
    return 2 * (v - lo) / (hi - lo) - 1


def design(v, M):
    return np.vander(norm(v), M + 1, increasing=True)


def fit(v, y, M, eta=0.1, n=20000):
    A = design(v, M)
    t = np.zeros(M + 1)
    for _ in range(n):
        t -= eta * A.T @ (A @ t - y) / len(y)
    return t


models, tr_err, te_err = [], [], []
for M in range(10):
    t = fit(xtr, ytr, M)
    models.append(t)
    tr_err.append(mse(ytr, design(xtr, M) @ t))
    te_err.append(mse(yte, design(xte, M) @ t))
    print("M =", M, "| coefficients =", np.round(t, 4))

xs = np.linspace(0, 2 * np.pi, 200)
plt.figure(figsize=(16, 6))
for M in range(10):
    plt.subplot(2, 5, M + 1)
    plt.scatter(x, y, s=6)
    plt.plot(xs, design(xs, M) @ models[M], color="red")
    plt.title("M = " + str(M))
plt.tight_layout()
plt.show()

plt.plot(range(10), tr_err, marker="o", label="Train")
plt.plot(range(10), te_err, marker="o", label="Test")
plt.xlabel("Degree M")
plt.ylabel("MSE")
plt.legend()
plt.show()

print("\nM  | Train MSE | Test MSE")
for M in range(10):
    print(M, "|", round(tr_err[M], 5), "|", round(te_err[M], 5))
print("Best model (lowest test MSE): M =", int(np.argmin(te_err)))
print("Worst model (highest test MSE): M =", int(np.argmax(te_err)))
# ==================== END: ASSIGNMENT 4 - Polynomial Regression using Gradient Descent ====================


# ==================== START: ASSIGNMENT 5 - Simple Naive Bayes Classification (Categorical) ====================
import pandas as pd

print("\n===== ASSIGNMENT 5: Simple Naive Bayes Classification (Categorical) =====")

df = pd.DataFrame({
    "Attendance": ["Low", "Low", "Medium", "High", "High", "Medium", "Low", "Low"],
    "Internal Marks": ["Low", "High", "Low", "Low", "High", "Low", "High", "Low"],
    "Risk": ["Yes", "Yes", "Yes", "Yes", "No", "No", "No", "No"],
})
test = {"Attendance": "Medium", "Internal Marks": "High"}

target = df.columns[-1]
features = list(df.columns[:-1])
classes = list(df[target].unique())
print("Variables:", features)
for f in features:
    print(f, "values:", list(df[f].unique()))
print("Class variable:", target, "| labels:", classes)

priors = df[target].value_counts(normalize=True)
scores = {}
for c in classes:
    print("\nClass:", c)
    print("P(" + c + ") =", priors[c])
    sub = df[df[target] == c]
    score = priors[c]
    for f in features:
        probs = sub[f].value_counts(normalize=True)
        for v in df[f].unique():
            print("P(" + f + "=" + v + " | " + c + ") =", probs.get(v, 0))
        score *= probs.get(test[f], 0)
    scores[c] = score
    print("Score for", c, "=", score)

print("\nTest instance:", test)
print("Predicted class:", max(scores, key=scores.get))
# ==================== END: ASSIGNMENT 5 - Simple Naive Bayes Classification (Categorical) ====================


# ==================== START: ASSIGNMENT 6 - Gaussian Naive Bayes Classification ====================
import math
import pandas as pd

print("\n===== ASSIGNMENT 6: Gaussian Naive Bayes Classification =====")

df = pd.DataFrame({
    "Study Hours": [2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 5.5, 6.0, 6.5, 7.0],
    "Attendance (%)": [60, 65, 68, 70, 72, 75, 80, 82, 85, 88],
    "Assignment Score": [45, 50, 52, 55, 58, 65, 70, 75, 78, 82],
    "Result": ["Fail"] * 4 + ["Pass"] * 6,
})
test = {"Study Hours": 4.5, "Attendance (%)": 74, "Assignment Score": 62}

target = df.columns[-1]
features = list(df.columns[:-1])
classes = list(df[target].unique())

print("Identified Features:")
for i, f in enumerate(features, 1):
    print(str(i) + ".", f)
print("Class Labels:", classes)


def gauss(x, m, v):
    return 1 / math.sqrt(2 * math.pi * v) * math.exp(-((x - m) ** 2) / (2 * v))


params, priors = {}, {}
print("-" * 50 + "\nGaussian Parameters\n" + "-" * 50)
for c in classes:
    sub = df[df[target] == c]
    priors[c] = len(sub) / len(df)
    print("Class:", c)
    for f in features:
        m, v = sub[f].mean(), sub[f].var(ddof=0)
        params[(c, f)] = (m, v)
        print(" ", f + ":", "Mean =", round(m, 4), "| Variance =", round(v, 4))

print("-" * 50 + "\nPrior Probabilities\n" + "-" * 50)
for c in classes:
    print("P(" + c + ") =", priors[c])

print("-" * 50 + "\nTest Instance\n" + "-" * 50)
for f in features:
    print(f, "=", test[f])

print("-" * 50 + "\nLikelihoods and Class Scores\n" + "-" * 50)
scores = {}
for c in classes:
    print("Class:", c)
    s = priors[c]
    for f in features:
        p = gauss(test[f], *params[(c, f)])
        s *= p
        print("  P(" + f + " | " + c + ") =", p)
    scores[c] = s
    print("  Naive Bayes Score =", s)
print("-" * 50)
print("Predicted Class:", max(scores, key=scores.get))
# ==================== END: ASSIGNMENT 6 - Gaussian Naive Bayes Classification ====================


# ==================== START: ASSIGNMENT 7 - Multinomial Naive Bayes for Text Classification ====================
import re
import pandas as pd
from collections import Counter

print("\n===== ASSIGNMENT 7: Multinomial Naive Bayes for Text Classification =====")

data = [
    ("team wins match", "Sports"),
    ("team plays match", "Sports"),
    ("player wins game", "Sports"),
    ("government wins election", "Politics"),
    ("government passes law", "Politics"),
    ("election law policy", "Politics"),
]
test_text = "team wins game"
stop = {"a", "an", "the", "is", "are", "of", "and", "to", "in", "on", "for"}


def tokens(t):
    return [w for w in re.findall(r"[a-z]+", t.lower()) if w not in stop]


classes = sorted(set(c for _, c in data))
vocab = sorted(set(w for t, _ in data for w in tokens(t)))
print("Class labels:", classes)
print("Vocabulary:", vocab)

priors, counts = {}, {}
for c in classes:
    docs = [t for t, k in data if k == c]
    priors[c] = len(docs) / len(data)
    counts[c] = Counter(w for t in docs for w in tokens(t))
    print("P(" + c + ") =", priors[c])

print("\nWord counts per class:")
print(pd.DataFrame({c: [counts[c][w] for w in vocab] for c in classes}, index=vocab))

cond = {}
for c in classes:
    total = sum(counts[c].values())
    for w in vocab:
        cond[(c, w)] = (counts[c][w] + 1) / (total + len(vocab))
print("\nConditional probabilities (Laplace alpha = 1):")
print(pd.DataFrame({c: [round(cond[(c, w)], 4) for w in vocab] for c in classes}, index=vocab))

tc = Counter(w for w in tokens(test_text) if w in vocab)
print("\nTest document:", test_text)
print("Word-frequency vector:", {w: tc[w] for w in vocab})

scores = {}
for c in classes:
    s = priors[c]
    for w, n in tc.items():
        s *= cond[(c, w)] ** n
    scores[c] = s
    print("Posterior score for", c, "=", s)
print("Predicted class:", max(scores, key=scores.get))
# ==================== END: ASSIGNMENT 7 - Multinomial Naive Bayes for Text Classification ====================


# ==================== START: ASSIGNMENT 8 - Glass Type Classification using KNN ====================
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

print("\n===== ASSIGNMENT 8: Glass Type Classification using KNN =====")

url = "https://archive.ics.uci.edu/ml/machine-learning-databases/glass/glass.data"
cols = ["Id", "RI", "Na", "Mg", "Al", "Si", "K", "Ca", "Ba", "Fe", "Type"]
try:
    df = pd.read_csv(url, header=None, names=cols)
except Exception:
    df = pd.read_csv("glass.data", header=None, names=cols)
df = df.drop(columns="Id")
features = [c for c in df.columns if c != "Type"]

print("--- Task 1 ---")
print("Samples:", len(df), "| Features:", len(features), "| Classes:", df["Type"].nunique())
print(df.head())
print(df[features].describe())
print(df["Type"].value_counts().sort_index())
for c in features:
    print(c, "| max at index", df[c].idxmax(), "=", df[c].max(), "| min at index", df[c].idxmin(), "=", df[c].min())
corr = df[features].corr()["RI"].drop("RI")
print("Elements positively correlated with RI:")
print(corr[corr > 0])

print("\n--- Task 2 ---")
print("Missing values:", df.isnull().sum().sum())
print("Duplicate records:", df.duplicated().sum())
df = df.drop_duplicates()
print("Negative values:", (df[features] < 0).sum().sum())
X, y = df[features], df["Type"]
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.1, random_state=42, stratify=y)
sc = StandardScaler().fit(Xtr)
Xtr_s, Xte_s = sc.transform(Xtr), sc.transform(Xte)

print("\n--- Task 3 ---")
knn = KNeighborsClassifier(n_neighbors=5).fit(Xtr_s, ytr)
pred = knn.predict(Xte_s)
print(pd.DataFrame({"Actual": yte.values, "Predicted": pred}))
correct = int((pred == yte.values).sum())
print("Correct:", correct, "| Incorrect:", len(yte) - correct)

print("\n--- Task 4 ---")
configs = [
    ("1: k=5 standardized", 5, True),
    ("2: k=5 unstandardized", 5, False),
    ("3: k=1 standardized", 1, True),
    ("4: k=3 standardized", 3, True),
    ("5: k=9 standardized", 9, True),
]
rows = []
for name, k, scaled in configs:
    a, b = (Xtr_s, Xte_s) if scaled else (Xtr.values, Xte.values)
    p = KNeighborsClassifier(n_neighbors=k).fit(a, ytr).predict(b)
    rows.append([
        name,
        accuracy_score(yte, p),
        precision_score(yte, p, average="macro", zero_division=0),
        recall_score(yte, p, average="macro", zero_division=0),
        f1_score(yte, p, average="macro", zero_division=0),
    ])
print(pd.DataFrame(rows, columns=["Experiment", "Accuracy", "Precision", "Recall", "F1"]).round(4).to_string(index=False))

print("\n--- Task 5 ---")
labels = sorted(y.unique())
cm = pd.DataFrame(confusion_matrix(yte, pred, labels=labels), index=labels, columns=labels)
print("Confusion matrix (rows = actual, columns = predicted):")
print(cm)
off = cm.values.copy()
np.fill_diagonal(off, 0)
i, j = np.unravel_index(off.argmax(), off.shape)
if off.max() > 0:
    print("Most confused pair: actual", labels[i], "predicted as", labels[j], "(", off.max(), "times )")
wrong = Xte.copy()
wrong["Actual"], wrong["Predicted"] = yte.values, pred
print("Misclassified samples:")
print(wrong[wrong["Actual"] != wrong["Predicted"]])
# ==================== END: ASSIGNMENT 8 - Glass Type Classification using KNN ====================
