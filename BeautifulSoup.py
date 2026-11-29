from bs4 import BeautifulSoup


def parse_stock_table(html_content: str, table_id: str = "prices") -> list[dict[str, str]]:
    """Mengekstrak baris data saham dari tabel HTML menjadi list of dictionary."""
    soup = BeautifulSoup(html_content, "html.parser")
    table = soup.find("table", id=table_id)
    if table is None:
        return []

    rows = table.find_all("tr")
    data_rows = [row.find_all("td") for row in rows]

    return [
        {
            "kode": cols[0].get_text(strip=True),
            "nama": cols[1].get_text(strip=True),
            "harga": cols[2].get_text(strip=True),
            "perubahan": cols[3].get_text(strip=True),
        }
        for cols in data_rows
        if len(cols) == 4
    ]


if __name__ == "__main__":
    html = """
    <html>
      <body>
        <div class="stock-table">
          <table id="prices">
            <tr>
              <th>Kode</th><th>Nama</th><th>Harga</th><th>Perubahan</th>
            </tr>
            <tr>
              <td class="code">BBCA</td>
              <td class="name">Bank Central Asia</td>
              <td class="price">9.250</td>
              <td class="change positive">+1.65%</td>
            </tr>
            <tr>
              <td class="code">TLKM</td>
              <td class="name">Telkom Indonesia</td>
              <td class="price">3.980</td>
              <td class="change negative">-0.75%</td>
            </tr>
          </table>
        </div>
      </body>
    </html>
    """

    stock_data = parse_stock_table(html)
    print(stock_data)