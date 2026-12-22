1. Implement Linear Regression from scratch without using libraries and visualize it.

import matplotlib.pyplot as plt

print("Name:  ()")
print("-" * 40)

# Sample data
X = [1, 2, 3, 4, 5]
Y = [2, 4, 5, 4, 5]
n = len(X)

# Means
mean_x = sum(X) / n
mean_y = sum(Y) / n

# Slope and intercept using least squares
num = sum((X[i] - mean_x) * (Y[i] - mean_y) for i in range(n))
den = sum((X[i] - mean_x) ** 2 for i in range(n))
m = num / den
b = mean_y - m * mean_x

# Predictions
y_pred = [m * x + b for x in X]

print(f"Slope (m): {m:.2f}")
print(f"Intercept (b): {b:.2f}")
print("Predicted values:", [round(v, 2) for v in y_pred])

# Visualization
plt.scatter(X, Y, color='blue', label='Actual Data')
plt.plot(X, y_pred, color='red', label='Regression Line')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Linear Regression from Scratch')
plt.legend()
plt.grid(True)
plt.show()


========================================================================

2. Implement Naïve Bayes from scratch without using libraries.

# Naive Bayes from scratch using a categorical weather dataset
# Each row: [Outlook, Temperature, Play]
data = [
    ["Sunny", "Hot", "No"],
    ["Sunny", "Hot", "No"],
    ["Overcast", "Hot", "Yes"],
    ["Rainy", "Mild", "Yes"],
    ["Rainy", "Cool", "Yes"],
    ["Rainy", "Cool", "No"],
    ["Overcast", "Cool", "Yes"],
    ["Sunny", "Mild", "No"],
    ["Sunny", "Cool", "Yes"],
    ["Rainy", "Mild", "Yes"]
]

def train_naive_bayes(data):
    classes = sorted(set(row[-1] for row in data))
    priors = {}
    cond_prob = {}
    for c in classes:
        subset = [row for row in data if row[-1] == c]
        priors[c] = len(subset) / len(data)
        for i in range(len(data[0]) - 1):
            values = set(row[i] for row in data)
            for v in values:
                count = sum(1 for row in subset if row[i] == v)
                # Laplace smoothing
                cond_prob[(i, v, c)] = (count + 1) / (len(subset) + len(values))
    return classes, priors, cond_prob

def predict(row, classes, priors, cond_prob):
    scores = {}
    for c in classes:
        prob = priors[c]
        for i in range(len(row)):
            prob *= cond_prob.get((i, row[i], c), 1e-6)
        scores[c] = prob
    best_class = max(scores, key=scores.get)
    return best_class, scores

classes, priors, cond_prob = train_naive_bayes(data)
print("Name:  ()")
print("-" * 40)
print("Priors:", {c: round(p, 3) for c, p in priors.items()})
test = ['Sunny', 'Cool']
prediction, scores = predict(test, classes, priors, cond_prob)
print("Test sample:", test)
for c in classes:
    print(f"Score for class {c}: {scores[c]:.4f}")
print("Predicted class:", prediction)


========================================================================

3. Problem: Plotting a Histogram

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

marks = [
    45, 52, 67, 71, 55, 48, 62, 73, 81, 59,
    66, 74, 88, 91, 53, 69, 77, 84, 61, 58,
    72, 65, 49, 56, 63, 78, 86, 92, 70, 68
]

df = pd.DataFrame({'Marks': marks})
bins = [40, 50, 60, 70, 80, 90, 100]

plt.figure(figsize=(8, 5))
plt.hist(df['Marks'], bins=bins, edgecolor='black', color='skyblue')
plt.xlabel('Marks')
plt.ylabel('Number of Students')
plt.title("Distribution of Students' Examination Marks")
plt.xticks(bins)
plt.grid(axis='y', alpha=0.5)

print("Name:  ()")
print("-" * 40)
counts, edges = np.histogram(df['Marks'], bins=bins)
print("Frequency Distribution:")
for i in range(len(counts)):
    print(f"{edges[i]}-{edges[i+1]-1} : {counts[i]} students")

max_idx = np.argmax(counts)
min_idx = np.argmin(counts)
print(f"\nMaximum students: {edges[max_idx]}-{edges[max_idx+1]-1} ({counts[max_idx]} students)")
print(f"Minimum students: {edges[min_idx]}-{edges[min_idx+1]-1} ({counts[min_idx]} students)")

mean_marks = np.mean(marks)
median_marks = np.median(marks)
std = np.std(marks)
skewness = np.mean(((np.array(marks) - mean_marks) / std) ** 3)

print(f"\nMean: {mean_marks:.2f}")
print(f"Median: {median_marks:.2f}")
print(f"Skewness: {skewness:.3f}")

if abs(skewness) < 0.5:
    print("Distribution appears approximately symmetric.")
elif skewness > 0:
    print("Distribution appears positively skewed.")
else:
    print("Distribution appears negatively skewed.")

plt.show()


========================================================================

4. Problem: Interpreting Shape and Skewness

import numpy as np
import matplotlib.pyplot as plt

scores = [
    32, 38, 41, 45, 47, 49, 51, 52, 53, 54,
    55, 56, 57, 58, 59, 60, 61, 62, 63, 64,
    65, 66, 67, 68, 69, 70, 71, 72, 73, 74,
    75, 76, 77, 78, 79, 81, 84, 88, 92, 97
]

bins = [30, 40, 50, 60, 70, 80, 90, 100]

plt.figure(figsize=(8, 5))
plt.hist(scores, bins=bins, edgecolor='black', color='lightgreen')
plt.xlabel('Examination Scores')
plt.ylabel('Number of Students')
plt.title('Distribution of Examination Scores')
plt.xticks(bins)
plt.grid(axis='y', alpha=0.5)

print("Name:  ()")
print("-" * 40)
counts, edges = np.histogram(scores, bins=bins)
print("Frequency Distribution:")
for i in range(len(counts)):
    print(f"{edges[i]}-{edges[i+1]-1} : {counts[i]} students")

mean = np.mean(scores)
median = np.median(scores)
std = np.std(scores)
skewness = sum(((x - mean) / std) ** 3 for x in scores) / len(scores)

print(f"\nMean: {mean:.2f}")
print(f"Median: {median:.2f}")
print(f"Skewness: {skewness:.3f}")

if skewness > 0.5:
    print("Distribution is positively skewed.")
elif skewness < -0.5:
    print("Distribution is negatively skewed.")
else:
    print("Distribution is approximately symmetric.")

# Gaps and unusual observations
q1, q3 = np.percentile(scores, [25, 75])
iqr = q3 - q1
outliers = [x for x in scores if x < q1 - 1.5 * iqr or x > q3 + 1.5 * iqr]
gaps = [
    (scores[i], scores[i + 1])
    for i in range(len(scores) - 1)
    if scores[i + 1] - scores[i] >= 4
]

print("\nIQR-based outliers:", outliers if outliers else "None")
print("Gaps (4+ marks apart):", gaps)
print("\nObservations:")
print("- Most scores lie between 50 and 80 (29 of 40 students).")
print("- Bars rise to a peak at 60-79 and taper on both sides: bell shaped.")
print("- Low (32, 38) and high (92, 97) scores are sparse but balanced.")
print("- Histogram shows concentration, spread, skewness, unusual values.")

plt.show()


========================================================================

5. Problem: Histogram vs. Bar Chart

import matplotlib.pyplot as plt

print("Name:  ()")
print("-" * 40)

# Dataset A: Age of 25 employees
ages = [
    21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
    31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
    41, 42, 43, 44, 45
]

# Dataset B: Number of students in different departments
departments = ['CSE', 'ECE', 'ME', 'CE', 'EE']
students = [120, 90, 75, 65, 80]

# Histogram for Dataset A
plt.figure(figsize=(7, 4.5))
plt.hist(ages, bins=[20, 25, 30, 35, 40, 45, 50], edgecolor='black', color='skyblue')
plt.xlabel('Age')
plt.ylabel('Number of Employees')
plt.title('Age Distribution of Employees')
plt.grid(axis='y', alpha=0.5)
plt.show()

# Bar chart for Dataset B
plt.figure(figsize=(7, 4.5))
plt.bar(departments, students, edgecolor='black', color='orange')
plt.xlabel('Department')
plt.ylabel('Number of Students')
plt.title('Number of Students in Different Departments')
plt.grid(axis='y', alpha=0.5)
plt.show()

print("Explanation:")
print("1. Histogram suits Dataset A: age is a continuous numerical variable.")
print("2. Bar chart suits Dataset B: departments are separate categories.")
print("3. Bins/classes are continuous numeric intervals (e.g. 20-25), while")
print("   categories are discrete labels with no numeric order between them.")
print("4. Histogram bars touch because the intervals are continuous, with no")
print("   gaps between the end of one class and the start of the next.")


========================================================================

6. Salary Distribution using Histogram

import numpy as np
import matplotlib.pyplot as plt

salaries = [
    18, 20, 22, 23, 25, 26, 27, 28, 29, 30,
    31, 32, 33, 34, 35, 35, 36, 37, 38, 39,
    40, 41, 42, 43, 44, 45, 46, 47, 48, 49,
    50, 51, 52, 53, 54, 55, 56, 58, 60, 62,
    65, 68, 70, 72, 75, 80, 85, 95, 120, 150
]

bins = list(range(10, 170, 10))

plt.figure(figsize=(8, 5))
plt.hist(salaries, bins=bins, edgecolor='black', color='lightcoral')
plt.xlabel('Monthly Salary (Rs. thousands)')
plt.ylabel('Number of Employees')
plt.title('Distribution of Monthly Salaries')
plt.xticks(bins)
plt.grid(axis='y', alpha=0.5)

print("Name:  ()")
print("-" * 40)

mean_salary = np.mean(salaries)
median_salary = np.median(salaries)
q1, q3 = np.percentile(salaries, [25, 75])
iqr = q3 - q1
lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr
outliers = [x for x in salaries if x < lower_bound or x > upper_bound]

print(f"Mean salary: {mean_salary:.2f} thousand")
print(f"Median salary: {median_salary:.2f} thousand")
print(f"Q1: {q1}, Q3: {q3}, IQR: {iqr}")
print(f"Lower bound: {lower_bound}, Upper bound: {upper_bound}")
print(f"Possible outliers: {outliers}")

if mean_salary > median_salary:
    print("\nDistribution is positively skewed (mean > median).")
elif mean_salary < median_salary:
    print("\nDistribution is negatively skewed (mean < median).")
else:
    print("\nDistribution is approximately symmetric.")

print("\nInterpretation:")
print(f"The mean is pulled above the median by the high salaries {outliers}.")
print("The histogram has a long right tail, so it is positively skewed.")
print("The median is the better measure of a typical employee's salary.")

plt.show()


========================================================================

7. Implement Sequential Frequent Mining from scratch using SPADE (Sequential Pattern Discovery using Equivalent classes) algorithm.

def spade(sequences, min_sup):
    # Build vertical id-list: item -> set of (sequence_id, event_id)
    vertical = {}
    for sid, seq in enumerate(sequences):
        for eid, itemset in enumerate(seq):
            for item in itemset:
                vertical.setdefault(item, set()).add((sid, eid))

    def support(idlist):
        return len({sid for sid, eid in idlist})

    frequent = {}

    def dfs(prefix, idlist):
        last_event = prefix[-1]
        last_item = max(last_event)

        # 1. Itemset extension: add item to the same event
        for item, item_idlist in vertical.items():
            if item <= last_item:
                continue
            new_idlist = set()
            for sid, eid in idlist:
                if (sid, eid) in item_idlist:
                    new_idlist.add((sid, eid))
            s = support(new_idlist)
            if s >= min_sup:
                new_prefix = prefix[:-1] + (last_event + (item,),)
                frequent[new_prefix] = s
                dfs(new_prefix, new_idlist)

        # 2. Sequence extension: add item as a new event
        for item, item_idlist in vertical.items():
            by_sid = {}
            for sid, eid in item_idlist:
                by_sid.setdefault(sid, []).append(eid)
            new_idlist = set()
            for sid, eid in idlist:
                if sid in by_sid:
                    for eid2 in by_sid[sid]:
                        if eid2 > eid:
                            new_idlist.add((sid, eid2))
            s = support(new_idlist)
            if s >= min_sup:
                new_prefix = prefix + ((item,),)
                frequent[new_prefix] = s
                dfs(new_prefix, new_idlist)

    # Initial frequent 1-sequences
    for item, idlist in vertical.items():
        s = support(idlist)
        if s >= min_sup:
            prefix = ((item,),)
            frequent[prefix] = s
            dfs(prefix, idlist)

    return frequent

# Example sequences: each sequence is a list of itemsets
sequences = [
    [{'a'}, {'b'}, {'c'}, {'d'}],
    [{'a'}, {'c'}],
    [{'a', 'b'}, {'c'}],
    [{'b'}, {'c'}, {'d'}],
]
min_sup = 2

patterns = spade(sequences, min_sup)
print("Name:  ()")
print("-" * 40)
print(f"Minimum support = {min_sup}")
print("Frequent Sequential Patterns:")
for pattern, sup in sorted(patterns.items(), key=lambda x: (len(x[0]), x[0])):
    shown = " -> ".join("{" + ",".join(sorted(ev)) + "}" for ev in pattern)
    print(f"{shown:<18} Support: {sup}")
print(f"Total frequent patterns: {len(patterns)}")


========================================================================

8. Implement K-Means from scratch and visualize it.

import numpy as np
import matplotlib.pyplot as plt

# Generate sample data
np.random.seed(0)
X = np.vstack([
    np.random.randn(100, 2) + [2, 2],
    np.random.randn(100, 2) + [-2, -2],
    np.random.randn(100, 2) + [2, -2]
])

K = 3
max_iters = 100

def kmeans(X, K, max_iters=100):
    # Random initialization
    idx = np.random.choice(len(X), K, replace=False)
    centroids = X[idx]
    for it in range(max_iters):
        # Assign clusters
        distances = np.linalg.norm(X[:, None] - centroids[None, :], axis=2)
        labels = np.argmin(distances, axis=1)
        # Update centroids
        new_centroids = np.array([
            X[labels == k].mean(axis=0) if np.any(labels == k) else centroids[k]
            for k in range(K)
        ])
        # Check convergence
        if np.allclose(centroids, new_centroids):
            break
        centroids = new_centroids
    return labels, centroids, it + 1

labels, centroids, iterations = kmeans(X, K, max_iters)
print("Name:  ()")
print("-" * 40)
print(f"Converged in {iterations} iterations")
print("Final Centroids:")
for k in range(K):
    print(f"  Cluster {k + 1}: ({centroids[k, 0]:.3f}, {centroids[k, 1]:.3f}) "
          f"points = {np.sum(labels == k)}")

# Visualization
plt.figure(figsize=(8, 6))
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis', alpha=0.7)
plt.scatter(centroids[:, 0], centroids[:, 1], c='red', marker='x', s=200, linewidths=3)
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.title('K-Means Clustering from Scratch')
plt.grid(True)
plt.show()


========================================================================

9. Implement Principal Component Analysis (PCA) without using libraries on iris dataset and visualize it.

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris  # used only to load the dataset

# Load Iris dataset
iris = load_iris()
X = iris.data
y = iris.target

# 1. Standardize the data
mean = np.mean(X, axis=0)
std = np.std(X, axis=0)
X_std = (X - mean) / std

# 2. Compute covariance matrix
cov_matrix = np.cov(X_std, rowvar=False)

# 3. Eigen decomposition
eigen_values, eigen_vectors = np.linalg.eigh(cov_matrix)

# 4. Sort eigenvalues and eigenvectors in descending order
idx = np.argsort(eigen_values)[::-1]
eigen_values = eigen_values[idx]
eigen_vectors = eigen_vectors[:, idx]

# 5. Project data onto first two principal components
W = eigen_vectors[:, :2]
X_pca = X_std @ W

# Explained variance ratio
explained_variance = eigen_values / np.sum(eigen_values)

print("Name:  ()")
print("-" * 40)
np.set_printoptions(precision=4, suppress=True)
print("Covariance Matrix:")
print(cov_matrix)
print("\nEigenvalues:", eigen_values)
print("\nPrincipal Components (columns = PC1, PC2):")
print(W)
print("\nFirst 5 PCA transformed values:")
print(X_pca[:5])
print("\nExplained variance ratio (all PCs):", explained_variance)
print("Explained variance of first 2 PCs:", round(explained_variance[:2].sum(), 4))

# 6. Visualize
plt.figure(figsize=(8, 6))
for label in np.unique(y):
    plt.scatter(
        X_pca[y == label, 0],
        X_pca[y == label, 1],
        label=iris.target_names[label],
        alpha=0.7
    )
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('PCA on Iris Dataset (Implemented from Scratch)')
plt.legend()
plt.grid(True)
plt.show()


========================================================================

10. Implement Non-Linear SVM from scratch for various datasets and visualize it.

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.RandomState(1)

# Datasets generated from scratch
def make_moons(n=200, noise=0.15):
    n1 = n // 2
    t1, t2 = np.pi * rng.rand(n1), np.pi * rng.rand(n - n1)
    A = np.c_[np.cos(t1), np.sin(t1)]
    B = np.c_[1 - np.cos(t2), 0.5 - np.sin(t2)]
    X = np.vstack([A, B]) + noise * rng.randn(n, 2)
    return X, np.r_[-np.ones(n1), np.ones(n - n1)]

def make_circles(n=200, noise=0.07, factor=0.4):
    n1 = n // 2
    t1, t2 = 2 * np.pi * rng.rand(n1), 2 * np.pi * rng.rand(n - n1)
    A = np.c_[np.cos(t1), np.sin(t1)]
    B = factor * np.c_[np.cos(t2), np.sin(t2)]
    X = np.vstack([A, B]) + noise * rng.randn(n, 2)
    return X, np.r_[-np.ones(n1), np.ones(n - n1)]

def make_xor(n=200):
    X = rng.uniform(-1, 1, (n, 2))
    return X, np.where(X[:, 0] * X[:, 1] > 0, 1.0, -1.0)

# Kernels
def rbf_kernel(A, B, gamma=1.0):
    sq = (A ** 2).sum(1)[:, None] + (B ** 2).sum(1)[None, :] - 2 * A @ B.T
    return np.exp(-gamma * sq)

def poly_kernel(A, B, degree=2, c=1.0):
    return (A @ B.T + c) ** degree

# Kernel SVM trained with simplified SMO
class KernelSVM:
    def __init__(self, kernel, C=1.0, tol=1e-3, max_passes=10, max_iter=300):
        self.kernel, self.C, self.tol = kernel, C, tol
        self.max_passes, self.max_iter = max_passes, max_iter

    def fit(self, X, y):
        n = len(X)
        K = self.kernel(X, X)
        alpha, b, passes, it = np.zeros(n), 0.0, 0, 0
        while passes < self.max_passes and it < self.max_iter:
            changed = 0
            for i in range(n):
                Ei = (alpha * y) @ K[:, i] + b - y[i]
                if (y[i] * Ei < -self.tol and alpha[i] < self.C) or \
                   (y[i] * Ei > self.tol and alpha[i] > 0):
                    j = rng.choice([k for k in range(n) if k != i])
                    Ej = (alpha * y) @ K[:, j] + b - y[j]
                    ai, aj = alpha[i], alpha[j]
                    if y[i] != y[j]:
                        L, H = max(0, aj - ai), min(self.C, self.C + aj - ai)
                    else:
                        L, H = max(0, ai + aj - self.C), min(self.C, ai + aj)
                    eta = 2 * K[i, j] - K[i, i] - K[j, j]
                    if L == H or eta >= 0:
                        continue
                    alpha[j] = np.clip(aj - y[j] * (Ei - Ej) / eta, L, H)
                    if abs(alpha[j] - aj) < 1e-5:
                        continue
                    alpha[i] = ai + y[i] * y[j] * (aj - alpha[j])
                    di, dj = y[i] * (alpha[i] - ai), y[j] * (alpha[j] - aj)
                    b1 = b - Ei - di * K[i, i] - dj * K[i, j]
                    b2 = b - Ej - di * K[i, j] - dj * K[j, j]
                    if 0 < alpha[i] < self.C:
                        b = b1
                    elif 0 < alpha[j] < self.C:
                        b = b2
                    else:
                        b = (b1 + b2) / 2
                    changed += 1
            passes = passes + 1 if changed == 0 else 0
            it += 1
        sv = alpha > 1e-6
        self.alpha, self.b = alpha[sv], b
        self.sv_X, self.sv_y = X[sv], y[sv]
        return self

    def decision_function(self, X):
        return (self.alpha * self.sv_y) @ self.kernel(self.sv_X, X) + self.b

    def predict(self, X):
        return np.where(self.decision_function(X) >= 0, 1.0, -1.0)

# Run on various datasets with different kernels
print("Name:  ()")
print("-" * 40)
experiments = [
    ("Moons - RBF kernel", make_moons(), lambda A, B: rbf_kernel(A, B, 1.0), 1.0),
    ("Circles - RBF kernel", make_circles(), lambda A, B: rbf_kernel(A, B, 2.0), 1.0),
    ("XOR - Polynomial (deg 2)", make_xor(), lambda A, B: poly_kernel(A, B, 2, 1.0), 10.0),
]

fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
for ax, (title, (X, y), kern, C) in zip(axes, experiments):
    order = rng.permutation(len(X))
    X, y = X[order], y[order]
    split = int(0.7 * len(X))
    Xtr, ytr, Xte, yte = X[:split], y[:split], X[split:], y[split:]
    svm = KernelSVM(kern, C=C).fit(Xtr, ytr)
    tr_acc = np.mean(svm.predict(Xtr) == ytr) * 100
    te_acc = np.mean(svm.predict(Xte) == yte) * 100
    print(f"{title:<26} SVs: {len(svm.alpha):>3} Train: {tr_acc:5.1f}% Test: {te_acc:5.1f}%")

    gx, gy = np.meshgrid(
        np.linspace(X[:, 0].min() - 0.3, X[:, 0].max() + 0.3, 200),
        np.linspace(X[:, 1].min() - 0.3, X[:, 1].max() + 0.3, 200)
    )
    Z = svm.decision_function(np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape)
    ax.contourf(gx, gy, Z, levels=[-100, 0, 100], colors=['#ffd6d6', '#d6e4ff'])
    ax.contour(gx, gy, Z, levels=[-1, 0, 1], colors='k', linestyles=['--', '-', '--'], linewidths=1)
    ax.scatter(X[y == -1, 0], X[y == -1, 1], c='red', s=18, label='Class -1')
    ax.scatter(X[y == 1, 0], X[y == 1, 1], c='blue', s=18, label='Class +1')
    ax.scatter(
        svm.sv_X[:, 0], svm.sv_X[:, 1], s=90,
        facecolors='none', edgecolors='green', linewidths=1.2, label='Support vectors'
    )
    ax.set_title(f"{title}\nTest accuracy: {te_acc:.1f}%")
    ax.set_xlabel('Feature 1')
    ax.set_ylabel('Feature 2')
    ax.legend(loc='upper right', fontsize=7)

plt.tight_layout()
plt.show()


========================================================================

11. Implement DBSCAN algorithm from scratch.

import numpy as np
import matplotlib.pyplot as plt

rng = np.random.RandomState(0)

def dbscan(X, eps, min_pts):
    n = len(X)
    # Pairwise Euclidean distance matrix
    D = np.sqrt(((X[:, None, :] - X[None, :, :]) ** 2).sum(axis=2))
    labels = np.full(n, -1)  # -1 = noise
    visited = np.zeros(n, dtype=bool)
    cluster = 0

    def region_query(i):
        return list(np.where(D[i] <= eps)[0])

    for i in range(n):
        if visited[i]:
            continue
        visited[i] = True
        neighbors = region_query(i)
        if len(neighbors) < min_pts:
            continue  # not a core point (noise for now)
        # i is a core point: start a new cluster and expand it
        labels[i] = cluster
        queue = list(neighbors)
        while queue:
            j = queue.pop()
            if not visited[j]:
                visited[j] = True
                j_neighbors = region_query(j)
                if len(j_neighbors) >= min_pts:
                    queue.extend(j_neighbors)  # j is core: keep expanding
            if labels[j] == -1:
                labels[j] = cluster  # border/core point joins cluster
        cluster += 1

    return labels

# Datasets generated from scratch
def make_moons(n=300, noise=0.07):
    n1 = n // 2
    t1, t2 = np.pi * rng.rand(n1), np.pi * rng.rand(n - n1)
    A = np.c_[np.cos(t1), np.sin(t1)]
    B = np.c_[1 - np.cos(t2), 0.5 - np.sin(t2)]
    return np.vstack([A, B]) + noise * rng.randn(n, 2)

moons = np.vstack([make_moons(), rng.uniform(-1.5, 2.5, (15, 2))])  # + random noise
blobs = np.vstack([
    rng.randn(80, 2) * 0.5 + [0, 0],
    rng.randn(80, 2) * 0.5 + [4, 4],
    rng.randn(80, 2) * 0.5 + [0, 5],
    rng.uniform(-2, 7, (15, 2))
])

print("Name:  ()")
print("-" * 40)
runs = [("Two Moons", moons, 0.15, 5), ("Gaussian Blobs", blobs, 0.5, 5)]
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

for ax, (title, X, eps, min_pts) in zip(axes, runs):
    labels = dbscan(X, eps, min_pts)
    n_clusters = len(set(labels)) - (1 if -1 in labels else 0)
    n_noise = int(np.sum(labels == -1))
    print(f"{title:<15} eps={eps}, minPts={min_pts} -> "
          f"clusters: {n_clusters}, noise points: {n_noise}")
    colors = plt.cm.tab10(np.arange(max(n_clusters, 1)) % 10)
    for c in range(n_clusters):
        ax.scatter(
            X[labels == c, 0], X[labels == c, 1],
            color=colors[c], s=22, label=f'Cluster {c + 1}'
        )
    ax.scatter(
        X[labels == -1, 0], X[labels == -1, 1],
        c='black', marker='x', s=30, label='Noise'
    )
    ax.set_title(f"DBSCAN on {title} (eps={eps}, minPts={min_pts})")
    ax.set_xlabel('Feature 1')
    ax.set_ylabel('Feature 2')
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.4)

plt.tight_layout()
plt.show()


========================================================================

12. Implement KNN without using any Libraries on a dataset.

import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris  # used only to load the dataset

# Load Iris dataset
iris = load_iris()
X, y = iris.data, iris.target

# Shuffle and split into 80% train / 20% test
rng = np.random.RandomState(42)
order = rng.permutation(len(X))
X, y = X[order], y[order]
split = int(0.8 * len(X))
X_train, y_train = X[:split], y[:split]
X_test, y_test = X[split:], y[split:]

# Standardize using training statistics
mu, sigma = X_train.mean(axis=0), X_train.std(axis=0)
X_train_s = (X_train - mu) / sigma
X_test_s = (X_test - mu) / sigma

def euclidean(a, b):
    return np.sqrt(np.sum((a - b) ** 2))

def knn_predict(X_train, y_train, x, k):
    # indices of k nearest points
    distances = [euclidean(x, xt) for xt in X_train]
    nearest = np.argsort(distances)[:k]
    votes = np.bincount(y_train[nearest], minlength=3)
    return np.argmax(votes)

def accuracy(k):
    # majority vote
    preds = np.array([knn_predict(X_train_s, y_train, x, k) for x in X_test_s])
    return np.mean(preds == y_test), preds

print("Name:  ()")
print("-" * 40)
print(f"Train size: {len(X_train)}, Test size: {len(X_test)}")

ks = list(range(1, 16))
accs = []
for k in ks:
    acc, _ = accuracy(k)
    accs.append(acc * 100)
    print(f"k = {k:>2} -> accuracy = {acc * 100:.2f}%")

# Choose an odd k > 1 (avoids tied votes); highest accuracy, smallest k on ties
odd_ks = [k for k in ks if k % 2 == 1 and k > 1]
best_k = max(odd_ks, key=lambda k: (accs[k - 1], -k))
acc, preds = accuracy(best_k)
print(f"\nBest k = {best_k} with accuracy {acc * 100:.2f}%")

# Confusion matrix (rows = actual, columns = predicted)
cm = np.zeros((3, 3), dtype=int)
for a, p in zip(y_test, preds):
    cm[a, p] += 1

print("\nConfusion matrix (rows = actual, cols = predicted):")
print("             " + " ".join(f"{n[:6]:>6}" for n in iris.target_names))
for i, row in enumerate(cm):
    print(f"{iris.target_names[i]:<12} " + " ".join(f"{v:>6}" for v in row))

# Predict a new sample
sample = np.array([5.9, 3.0, 5.1, 1.8])
pred = knn_predict(X_train_s, y_train, (sample - mu) / sigma, best_k)
print(f"\nNew sample {sample.tolist()} -> {iris.target_names[pred]}")

# Visualization
fig, ax = plt.subplots(1, 2, figsize=(12, 4.8))
ax[0].plot(ks, accs, marker='o')
ax[0].axvline(best_k, color='red', linestyle='--', label=f'Best k = {best_k}')
ax[0].set_xlabel('k')
ax[0].set_ylabel('Test accuracy (%)')
ax[0].set_title('KNN accuracy vs k')
ax[0].legend()
ax[0].grid(True)

for c in range(3):
    ax[1].scatter(
        X_train[y_train == c, 2], X_train[y_train == c, 3],
        alpha=0.4, label=f'{iris.target_names[c]} (train)'
    )
wrong = preds != y_test
ax[1].scatter(
    X_test[~wrong, 2], X_test[~wrong, 3],
    c='green', marker='*', s=130, label='Test: correct'
)
ax[1].scatter(
    X_test[wrong, 2], X_test[wrong, 3],
    c='red', marker='x', s=130, label='Test: wrong'
)
ax[1].set_xlabel('Petal length (cm)')
ax[1].set_ylabel('Petal width (cm)')
ax[1].set_title(f'KNN predictions on Iris test set (k = {best_k})')
ax[1].legend(fontsize=8)
ax[1].grid(True)

plt.tight_layout()
plt.show()
