from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# =====================================
# LOAD DATA
# =====================================

df = pd.read_csv("Datacovid-final.csv")

df["date"] = pd.to_datetime(
    df["date"],
    format="%Y-%m-%d"
)

# =====================================
# LABEL CLUSTER OTOMATIS
# =====================================

cluster_mean = (
    df.groupby("Cluster")["jumlah_positif"]
    .mean()
    .sort_values()
)

cluster_ids = cluster_mean.index.tolist()

cluster_label = {
    cluster_ids[0]: "Risiko Rendah",
    cluster_ids[1]: "Risiko Sedang",
    cluster_ids[2]: "Risiko Tinggi"
}

df["Kategori"] = df["Cluster"].map(cluster_label)

# =====================================
# DASHBOARD
# =====================================

@app.route("/")
def index():

    selected_cluster = request.args.get("cluster")
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")

    filtered_df = df.copy()

    # FILTER CLUSTER

    if selected_cluster:
        filtered_df = filtered_df[
            filtered_df["Kategori"] == selected_cluster
        ]

    # FILTER TANGGAL

    if start_date:
        filtered_df = filtered_df[
            filtered_df["date"] >= pd.to_datetime(start_date)
        ]

    if end_date:
        filtered_df = filtered_df[
            filtered_df["date"] <= pd.to_datetime(end_date)
        ]

    # STATISTIK

    total_positif = int(filtered_df["jumlah_positif"].sum())
    total_sembuh = int(filtered_df["jumlah_sembuh"].sum())
    total_meninggal = int(filtered_df["jumlah_meninggal"].sum())
    total_dirawat = int(filtered_df["jumlah_dirawat"].sum())

    # DISTRIBUSI CLUSTER

    cluster_counts = (
        filtered_df["Kategori"]
        .value_counts()
        .to_dict()
    )

    # DATA CHART

    chart_labels = list(cluster_counts.keys())
    chart_values = list(cluster_counts.values())

    total_cluster = sum(chart_values)

    persen_rendah = round(
        cluster_counts.get("Risiko Rendah", 0)
        / total_cluster * 100,
        2
    ) if total_cluster else 0

    persen_sedang = round(
        cluster_counts.get("Risiko Sedang", 0)
        / total_cluster * 100,
        2
    ) if total_cluster else 0

    persen_tinggi = round(
        cluster_counts.get("Risiko Tinggi", 0)
        / total_cluster * 100,
        2
    ) if total_cluster else 0

    # INSIGHT

    if total_cluster > 0:

        cluster_terbanyak = max(
            cluster_counts,
            key=cluster_counts.get
        )

        insight = (
            f"Hasil clustering K-Means menunjukkan "
            f"mayoritas data berada pada kategori "
            f"{cluster_terbanyak}."
        )

    else:

        insight = (
            "Tidak ada data sesuai filter."
        )

    # TABEL

    table_df = filtered_df.copy()

    table_df["date"] = (
        table_df["date"]
        .dt.strftime("%Y-%m-%d")
    )

    table_data = (
        table_df[
            [
                "date",
                "jumlah_positif",
                "jumlah_meninggal",
                "Kategori"
            ]
        ]
        .head(100)
        .to_dict("records")
    )

    return render_template(
        "index.html",
        total_positif=total_positif,
        total_sembuh=total_sembuh,
        total_meninggal=total_meninggal,
        total_dirawat=total_dirawat,
        cluster_counts=cluster_counts,
        table_data=table_data,
        selected_cluster=selected_cluster,
        start_date=start_date,
        end_date=end_date,
        insight=insight,
        chart_labels=chart_labels,
        chart_values=chart_values,
        persen_rendah=persen_rendah,
        persen_sedang=persen_sedang,
        persen_tinggi=persen_tinggi
    )

# =====================================
# RUN APP
# =====================================

if __name__ == "__main__":
    app.run(debug=True)