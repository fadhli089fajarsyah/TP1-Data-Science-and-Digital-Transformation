from bs4 import BeautifulSoup


def _has_class(tag, class_name: str) -> bool:
    """Memeriksa apakah elemen HTML memiliki class tertentu."""
    classes = tag.get("class") or []
    return class_name in classes


def parse_positive_stocks(
    html_content: str,
    table_id: str = "prices",
    target_class: str = "positive",
) -> list[dict[str, str]]:
    """Mengekstrak baris data saham yang memiliki class tertentu pada kolom perubahan."""
    soup = BeautifulSoup(html_content, "html.parser")
    table = soup.find("table", id=table_id)
    if table is None:
        return []

    positive_stocks: list[dict[str, str]] = []

    for row in table.find_all("tr"):
        cols = row.find_all("td")
        if len(cols) != 4:
            continue

        change_col = cols[3]
        if not _has_class(change_col, target_class):
            continue

        positive_stocks.append({
            "kode": cols[0].get_text(strip=True),
            "nama": cols[1].get_text(strip=True),
            "harga": cols[2].get_text(strip=True),
            "perubahan": change_col.get_text(strip=True),
        })

    return positive_stocks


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

    result = parse_positive_stocks(html)
    print(result)