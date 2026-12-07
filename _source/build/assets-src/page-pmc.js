/*! Calculadora del periodo medio de cobro (fórmula de la Central de Balances del Banco de España) */
(function () {
  "use strict";
  var U = window.UI, B = window.B2B, $ = U.$;
  if (!$("pmc-form") || !B) return;
  var d1 = function (x) { return B.fmt(x, 1); }, d2 = function (x) { return B.fmt(x, 2); };
  function calc(fromButton) {
    var out = $("pmc-out"), fin = B.parseAmount($("pmc-fin").value), ini = B.parseAmount($("pmc-ini").value), ant = B.parseAmount($("pmc-ant").value) || 0,
      ven = B.parseAmount($("pmc-ven").value), iva = B.parseAmount($("pmc-iva").value) || 0, errs = [];
    if (fin == null || fin < 0) errs.push("Escribe el saldo de clientes al cierre.");
    if (ven == null || ven <= 0) errs.push("Escribe las ventas netas del año (mayores que cero).");
    if (iva < 0 || ant < 0) errs.push("El IVA y los anticipos no pueden ser negativos.");
    if (errs.length) { U.statusBox(out, "warn", "Faltan datos", { errors: errs }); U.reveal(out, fromButton); return; }
    var medio = ini != null && $("pmc-ini").value.trim() !== "", saldo = (medio ? (ini + fin) / 2 : fin) - ant, den = ven + iva;
    var pmc = saldo / den * 365, sel = $("pmc-sec"), ref = +sel.value, refName = sel.options[sel.selectedIndex].text;
    var notes = [
      "Saldo de clientes usado: " + d2(saldo) + " € (" + (medio ? "saldo medio (" + d2(ini) + " + " + d2(fin) + ") ÷ 2" : "saldo al cierre") + (ant ? " − anticipos " + d2(ant) + " €" : "") + ").",
      "Ventas " + (iva ? "con IVA: " + d2(ven) + " + " + d2(iva) + " = " + d2(den) + " €." : "sin IVA: " + d2(den) + " €. Si tu saldo de clientes incluye IVA, añade el IVA repercutido para no inflar el resultado."),
      "PMC = " + d2(saldo) + " ÷ " + d2(den) + " × 365 = " + d1(pmc) + " días.",
      refName + " (Banco de España, 2024): " + ref + " días. Tu resultado está " + (pmc > ref ? d1(pmc - ref) + " días por encima." : d1(ref - pmc) + " días por debajo.")
    ];
    if (pmc > 60) notes.push("Más de 60 días: por encima del máximo pactable entre empresas (art. 4.3 Ley 3/2004). Revisa facturas vencidas y los intereses de demora.");
    U.statusBox(out, pmc > 60 ? "warn" : "ok", "Periodo medio de cobro: " + d1(pmc) + " días", { notes: notes, copy: true });
    U.reveal(out, fromButton);
  }
  $("pmc-form").addEventListener("submit", function (e) { e.preventDefault(); calc(true); });
  $("pmc-ex").addEventListener("click", function () { $("pmc-fin").value = "45.000,00"; $("pmc-ini").value = "35.000,00"; $("pmc-ant").value = ""; $("pmc-ven").value = "300.000,00"; $("pmc-iva").value = "63.000,00"; calc(true); });
})();
