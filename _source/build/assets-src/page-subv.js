/*! Intereses de demora del reintegro de subvenciones – Ley 38/2003, arts. 37.1 y 38.2; tipos de las leyes de presupuestos */
(function () {
  "use strict";
  var U = window.UI, B = window.B2B, K = window.VF, $ = U.$;
  if (!$("sv-form") || !B) return;
  // art. 38.2 LGS: 2021 DA 49.ª Ley 11/2020; 2022 DA 46.ª Ley 22/2021; 2023 DA 42.ª.3 Ley 31/2022 (prorrogada en 2024, 2025 y 2026)
  var TIPOS = { 2021: [3.75, "Ley 11/2020, DA 49.ª"], 2022: [3.75, "Ley 22/2021, DA 46.ª"], 2023: [4.0625, "Ley 31/2022, DA 42.ª"],
    2024: [4.0625, "Ley 31/2022 prorrogada"], 2025: [4.0625, "Ley 31/2022 prorrogada"], 2026: [4.0625, "Ley 31/2022 prorrogada"] };
  var d2 = function (x) { return B.fmt(x, 2); }, esc = K.esc;
  function calcular(imp, ini, fin) {
    var tramos = [], total = 0, y0 = new Date(ini).getUTCFullYear(), y1 = new Date(fin).getUTCFullYear();
    for (var y = y0; y <= y1; y++) {
      if (!TIPOS[y]) return { error: "No hay tipo publicado para " + y + " en esta calculadora (cubre 2021-2026)." };
      var a = Math.max(ini, B.ymd(y, 1, 1)), b = Math.min(fin, B.ymd(y, 12, 31)), dias = B.diffDays(a, b) + 1;
      var completo = a === B.ymd(y, 1, 1) && b === B.ymd(y, 12, 31), t = TIPOS[y][0];
      var i = B.round2(completo ? imp * t / 100 : imp * t * dias / 36500);
      tramos.push({ a: a, b: b, dias: dias, tipo: t, norma: TIPOS[y][1], completo: completo, interes: i });
      total += i;
    }
    return { tramos: tramos, total: B.round2(total) };
  }
  function calc(fromButton) {
    var out = $("sv-out"), res = $("sv-res"), imp = B.parseAmount($("sv-imp").value), ini = B.parseDate($("sv-ini").value), fin = B.parseDate($("sv-fin").value), errs = [];
    if (imp == null || imp <= 0) errs.push("Escribe el importe a reintegrar.");
    if (ini == null) errs.push("Indica la fecha de pago de la subvención.");
    if (fin == null) errs.push("Indica la fecha del acuerdo de reintegro o del ingreso.");
    if (!errs.length && fin < ini) errs.push("La fecha final no puede ser anterior a la fecha de pago.");
    if (errs.length) { res.innerHTML = ""; U.statusBox(out, "warn", "Faltan datos", { errors: errs }); U.reveal(out, fromButton); return; }
    var r = calcular(imp, ini, fin);
    if (r.error) { res.innerHTML = ""; U.statusBox(out, "bad", r.error); U.reveal(out, fromButton); return; }
    var rows = r.tramos.map(function (t) {
      return "<tr><td>" + B.es(t.a) + " – " + B.es(t.b) + "</td><td>" + t.dias + "</td><td>" + B.fmt(t.tipo, t.tipo % 1 ? 4 : 2) + " %</td><td>" +
        (t.completo ? d2(imp) + " × " + B.fmt(t.tipo, 4) + " ÷ 100" : d2(imp) + " × " + B.fmt(t.tipo, 4) + " × " + t.dias + " ÷ 36.500") + "</td><td>" + d2(t.interes) + " €</td><td>" + esc(t.norma) + "</td></tr>";
    }).join("");
    res.innerHTML = '<div class="table-wrap"><table class="detail"><thead><tr><th>Tramo</th><th>Días</th><th>Tipo</th><th>Cálculo</th><th>Intereses</th><th>Norma</th></tr></thead><tbody>' + rows + "</tbody></table></div>";
    U.statusBox(out, "ok", "Intereses de demora: " + d2(r.total) + " € (total a reintegrar " + d2(imp + r.total) + " €)", {
      notes: ["Desde el pago de la subvención (" + B.es(ini) + ") hasta " + B.es(fin) + ", art. 37.1 de la Ley 38/2003.", "Tipo del art. 38.2 LGS fijado por cada ley de presupuestos; detalle por años en la tabla."], copy: true });
    U.reveal(out, fromButton);
  }
  $("sv-form").addEventListener("submit", function (e) { e.preventDefault(); calc(true); });
  $("sv-ex").addEventListener("click", function () { $("sv-imp").value = "34.610,00"; $("sv-ini").value = "2022-11-18"; $("sv-fin").value = "2026-03-12"; calc(true); });
  window.SUBV_CALC = calcular;
})();
