import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def build_sales_dataframe(
    top_deals: list[float],
    majority_mean: float = 15.0,
    majority_std: float = 4.0,
    majority_count: int = 18,
    seed: int = 42,
) -> pd.DataFrame:
    """Membentuk DataFrame nilai deal sales (dalam juta Rp) untuk analisis distribusi."""
    rng = np.random.default_rng(seed)
    majority_deals = np.clip(
        rng.normal(loc=majority_mean, scale=majority_std, size=majority_count),
        min=5.0,
        max=25.0,
    )
    values = np.concatenate([np.asarray(top_deals, dtype=float), majority_deals])
    segments = ["Top Deal"] * len(top_deals) + ["Mayoritas Tim"] * majority_count
    return pd.DataFrame({"segmen": segments, "nilai_juta": values})


def summarize_sales_performance(
    df: pd.DataFrame,
    previous_quarter_total: float,
) -> dict[str, object]:
    """Menghitung statistik deskriptif, median/IQR, kontribusi segmen, dan perbandingan kuartal."""
    stats = df["nilai_juta"].describe()
    q1 = float(df["nilai_juta"].quantile(0.25))
    median = float(df["nilai_juta"].quantile(0.50))
    q3 = float(df["nilai_juta"].quantile(0.75))
    iqr = q3 - q1

    total_current = float(df["nilai_juta"].sum())
    pct_change = ((total_current - previous_quarter_total) / previous_quarter_total) * 100

    segment_summary = (
        df.groupby("segmen", sort=False)["nilai_juta"]
        .agg(jumlah="count", total="sum", median="median", mean="mean")
        .assign(persen_total=lambda d: (d["total"] / total_current) * 100)
    )

    return {
        "stats": stats,
        "q1": q1,
        "median": median,
        "q3": q3,
        "iqr": iqr,
        "total_current": total_current,
        "previous_quarter_total": previous_quarter_total,
        "pct_change": pct_change,
        "segment_summary": segment_summary,
    }


def print_report(summary: dict[str, object]) -> None:
    """Mencetak ringkasan metrik kinerja tim sales ke terminal."""
    print("=== Statistik Deskriptif Lengkap (Juta Rp) ===")
    print(summary["stats"].round(2))

    print(
        f"\nMedian: Rp {summary['median']:.2f} jt | "
        f"IQR: Rp {summary['iqr']:.2f} jt "
        f"(Q1={summary['q1']:.2f}, Q3={summary['q3']:.2f})"
    )

    print("\n=== Kontribusi per Segmen ===")
    print(summary["segment_summary"].round(2))

    print("\n=== Perbandingan Kuartal (Baseline) ===")
    print(
        f"Kuartal Lalu: Rp {summary['previous_quarter_total']:.2f} jt | "
        f"Kuartal Ini: Rp {summary['total_current']:.2f} jt | "
        f"Perubahan: {summary['pct_change']:+.1f}%"
    )


def plot_sales_dashboard(df: pd.DataFrame, segment_summary: pd.DataFrame) -> None:
    """Menampilkan box plot, histogram, dan bar chart kontribusi per segmen."""
    fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.4))

    # 1. Box plot: median, IQR, dan outlier
    axes[0].boxplot(df["nilai_juta"], tick_labels=["Tim Sales"])
    axes[0].set_title("Box Plot (Median, IQR & Outlier)")
    axes[0].set_ylabel("Nilai Deal (Juta Rp)")

    # 2. Histogram: distribusi nilai dan skewness
    axes[1].hist(df["nilai_juta"], bins=8, edgecolor="black")
    axes[1].set_title("Histogram (Distribusi & Skewness)")
    axes[1].set_xlabel("Nilai Deal (Juta Rp)")
    axes[1].set_ylabel("Frekuensi")

    # 3. Bar chart: kontribusi total nilai deal per segmen
    bars = axes[2].bar(segment_summary.index, segment_summary["total"], width=0.55)
    axes[2].set_title("Kontribusi Total per Segmen")
    axes[2].set_ylabel("Total Nilai Deal (Juta Rp)")
    axes[2].set_ylim(0, segment_summary["total"].max() * 1.22)

    for bar, (_, row) in zip(bars, segment_summary.iterrows()):
        height = bar.get_height()
        axes[2].text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"Rp {height:.0f} jt\n({row['persen_total']:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=8.5,
        )

    plt.tight_layout(pad=1.5)
    plt.subplots_adjust(right=0.97)
    plt.show()


def main() -> None:
    df_sales = build_sales_dataframe(top_deals=[800.0, 800.0])
    summary = summarize_sales_performance(df_sales, previous_quarter_total=1555.0)
    print_report(summary)
    plot_sales_dashboard(df_sales, summary["segment_summary"])


if __name__ == "__main__":
    main()