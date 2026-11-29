import matplotlib.pyplot as plt   # untuk membuat grafik / visualisasi
import numpy as np                # untuk np.arange dan np.polyfit (garis tren)
import pandas as pd               # untuk DataFrame dan manipulasi data


# Dataset penjualan per produk per kuartal (dalam juta rupiah)
data = {
    'kuartal': ['Q1', 'Q2', 'Q3', 'Q4', 'Q1', 'Q2', 'Q3', 'Q4',
                'Q1', 'Q2', 'Q3', 'Q4'],
    'tahun':   [2022, 2022, 2022, 2022, 2023, 2023, 2023, 2023,
                2024, 2024, 2024, 2024],
    'laptop':  [450, 520, 480, 610, 530, 590, 560, 720,
                600, 650, 630, 810],
    'tablet':  [180, 210, 195, 240, 200, 230, 215, 270,
                220, 255, 238, 305],
    'aksesoris': [95, 115, 108, 142, 112, 128, 120, 158,
                  130, 148, 138, 185],
}

# Konversi dictionary menjadi DataFrame
df = pd.DataFrame(data)

# Kolom 'total' = penjumlahan ketiga produk untuk tiap baris (kuartal)
df['total'] = df['laptop'] + df['tablet'] + df['aksesoris']


def plot_grouped_bar_2024(ax: plt.Axes) -> None:
    """Bar chart grouped: membandingkan ketiga produk per kuartal tahun 2024."""
    # Ambil hanya baris tahun 2024, reset index agar urut 0..3
    df_2024 = df[df['tahun'] == 2024].reset_index(drop=True)

    produk = ['laptop', 'tablet', 'aksesoris']          # daftar produk
    warna = ['#1f77b4', '#2ca02c', '#ff7f0e']           # warna berbeda tiap produk
    x = np.arange(len(df_2024))                          # posisi dasar tiap kuartal (0..3)
    width = 0.25                                          # lebar satu bar

    # Loop tiap produk: geser posisi bar ke samping (x + i*width) agar berdampingan
    for i, (p, c) in enumerate(zip(produk, warna)):
        bars = ax.bar(x + i * width, df_2024[p], width, label=p, color=c)
        # Tampilkan nilai penjualan tepat di atas setiap bar
        ax.bar_label(bars, padding=2, fontsize=8)

    # Letakkan label kuartal di tengah grup bar (offset setengah dari 3 bar)
    ax.set_xticks(x + width)
    ax.set_xticklabels(df_2024['kuartal'])

    ax.set_title('Penjualan per Produk per Kuartal 2024')
    ax.set_xlabel('Kuartal')
    ax.set_ylabel('Penjualan (Juta Rp)')
    ax.legend(title='Produk')


def plot_multi_line_trend(ax: plt.Axes) -> None:
    """Multi-line chart: tren total penjualan untuk tiga tahun sekaligus."""
    kuartal = ['Q1', 'Q2', 'Q3', 'Q4']   # sumbu x berupa kategori kuartal

    # Gaya garis, marker, dan warna yang berbeda untuk tiap tahun
    gaya = {
        2022: {'linestyle': 'solid', 'marker': 'o', 'color': '#d62728'},
        2023: {'linestyle': 'dashed', 'marker': 's', 'color': '#9467bd'},
        2024: {'linestyle': 'dotted', 'marker': '^', 'color': '#8c564b'},
    }

    # Gambar satu garis per tahun menggunakan total penjualan tiap kuartal
    for tahun, s in gaya.items():
        total_tahun = df[df['tahun'] == tahun]['total'].values
        ax.plot(kuartal, total_tahun, label=str(tahun), **s)

    ax.set_title('Tren Total Penjualan per Tahun')
    ax.set_xlabel('Kuartal')
    ax.set_ylabel('Total Penjualan (Juta Rp)')
    ax.legend(title='Tahun')


def plot_scatter_annotated(ax: plt.Axes) -> None:
    """Scatter plot: hubungan laptop (x) vs total (y), dengan trend line dan anotasi."""
    # Warna berbeda untuk tiap tahun pada scatter plot
    warna_tahun = {2022: '#d62728', 2023: '#9467bd', 2024: '#8c564b'}

    # Gambar titik scatter per tahun
    for tahun, c in warna_tahun.items():
        sub = df[df['tahun'] == tahun]
        ax.scatter(sub['laptop'], sub['total'], color=c, label=str(tahun), s=60)

    # Hitung koefisien garis tren (regresi linear derajat 1) lalu gambar garisnya
    koef = np.polyfit(df['laptop'], df['total'], 1)
    x_trend = np.linspace(df['laptop'].min(), df['laptop'].max(), 100)
    ax.plot(x_trend, np.polyval(koef, x_trend), 'k--', label='Trend line')

    # Cari baris dengan penjualan laptop tertinggi, lalu beri anotasi panah
    idx_max = df['laptop'].idxmax()
    row = df.loc[idx_max]
    ax.annotate(
        f"Laptop tertinggi\n({row['kuartal']} {row['tahun']})",
        xy=(row['laptop'], row['total']),
        xytext=(row['laptop'] - 110, row['total'] + 40),
        arrowprops=dict(arrowstyle='->', color='black'),
        fontsize=8,
    )

    ax.set_title('Hubungan Laptop vs Total Penjualan')
    ax.set_xlabel('Penjualan Laptop (Juta Rp)')
    ax.set_ylabel('Total Penjualan (Juta Rp)')
    ax.legend(title='Tahun')


def main() -> None:
    # Buat satu figure dengan 3 panel (1 baris x 3 kolom)
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # Isi masing-masing panel dengan grafiknya
    plot_grouped_bar_2024(axes[0])
    plot_multi_line_trend(axes[1])
    plot_scatter_annotated(axes[2])

    # Rapikan jarak antar grafik lalu tampilkan semuanya
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
