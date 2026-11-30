// Painel em Apps Script: código do SERVIDOR (roda nos computadores do Google)

// Chamada quando alguém abre o link do painel. Devolve a página Index.html.
function doGet() {
  return HtmlService.createHtmlOutputFromFile("Index");
}

// Chamada pela página. Devolve os preços dos diamantes do corte escolhido.
function getPrices(cut) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  const rows = sheet.getDataRange().getValues();

  const prices = [];
  for (let i = 1; i < rows.length; i++) {  // a linha 0 é o cabeçalho
    // Coluna 1: cut, coluna 6: price
    if (rows[i][1] === cut) {
      prices.push(rows[i][6]);
    }
  }
  return prices;
}
