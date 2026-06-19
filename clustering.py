import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv('Covid19InIndonesia.csv')

# melihat 5 data pertama
print(df.head())

# melihat informasi dataset
print(df.info())

# mengecek missing value
print(df.isnull().sum())

# =========================
# DATA CLEANING
# =========================

# menghapus data kosong
df = df.dropna()

# cek ulang missing value
print(df.isnull().sum())

# =========================
# FEATURE SELECTION
# =========================

X = df[[
    'jumlah_meninggal',
    'jumlah_sembuh',
    'jumlah_positif',
    'jumlah_dirawat',
    'jumlah_positif_kum',
    'jumlah_sembuh_kum',
    'jumlah_meninggal_kum',
    'jumlah_dirawat_kum'
]]

# =========================
# NORMALISASI DATA
# =========================

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# =========================
# ELBOW METHOD
# =========================

wcss = []

for i in range(1, 11):

    kmeans = KMeans(
        n_clusters=i,
        init='k-means++',
        random_state=42
    )

    kmeans.fit(X_scaled)

    wcss.append(kmeans.inertia_)

# visualisasi elbow method

plt.figure(figsize=(10,6))

plt.plot(
    range(1,11),
    wcss,
    marker='o',
    linewidth=3
)

plt.title(
    'Elbow Method untuk Menentukan Jumlah Cluster',
    fontsize=16
)

plt.xlabel('Jumlah Cluster (K)', fontsize=12)
plt.ylabel('WCSS', fontsize=12)

plt.grid(True)

plt.show()

# =========================
# INPUT JUMLAH CLUSTER
# BERDASARKAN ELBOW METHOD
# =========================

k = int(input("Masukkan jumlah cluster terbaik berdasarkan elbow method: "))

# =========================
# PENERAPAN K-MEANS
# =========================

kmeans = KMeans(
    n_clusters=k,
    init='k-means++',
    random_state=42
)

# membuat cluster
cluster = kmeans.fit_predict(X_scaled)

# menambahkan hasil cluster ke dataset
df['Cluster'] = cluster

# melihat hasil cluster
print(df.head())

# =========================
# EVALUASI MODEL
# =========================

score = silhouette_score(X_scaled, cluster)

print(f'Silhouette Score: {score}')

# =========================
# VISUALISASI PCA
# =========================

pca = PCA(n_components=2)

pca_result = pca.fit_transform(X_scaled)

# dataframe PCA

pca_df = pd.DataFrame(
    data=pca_result,
    columns=['PCA1', 'PCA2']
)

# menambahkan cluster

pca_df['Cluster'] = cluster

# visualisasi scatter plot

plt.figure(figsize=(12,7))

scatter = plt.scatter(
    pca_df['PCA1'],
    pca_df['PCA2'],
    c=pca_df['Cluster'],
    s=80
)

plt.title(
    'Visualisasi K-Means Clustering COVID-19 Indonesia',
    fontsize=16
)

plt.xlabel('PCA 1', fontsize=12)
plt.ylabel('PCA 2', fontsize=12)

plt.grid(True)

# legend cluster

plt.legend(
    *scatter.legend_elements(),
    title='Cluster'
)

plt.show()

# =========================
# JUMLAH DATA TIAP CLUSTER
# =========================

cluster_counts = df['Cluster'].value_counts()

plt.figure(figsize=(8,5))

cluster_counts.plot(
    kind='bar'
)

plt.title(
    'Jumlah Data pada Setiap Cluster',
    fontsize=16
)

plt.xlabel('Cluster')
plt.ylabel('Jumlah Data')

plt.grid(True)

plt.show()

# =========================
# SIMPAN HASIL CLUSTER
# =========================

df.to_csv(
    'Datacovid-final.csv',
    index=False
)

print("Hasil clustering berhasil disimpan!")