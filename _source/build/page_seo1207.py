# -*- coding: utf-8 -*-
"""Pasada de Search Console (07/12/2026). Consultas con impresiones (GSC, 28 días hasta el 05/12/2026):
- «periodo medio de pago a proveedores» (51), «calcular periodo pago a proveedores», «formula pmp», «cómo se calcula el plazo medio de pago a proveedores»
  -> mejoras en /periodo-medio-pago-proveedores/ (sección de fórmula con esas palabras + referencias del Banco de España);
- «calculo interes morosidad operaciones comerciales» (17), «calculadora intereses de demora operaciones comerciales» -> título y sección en /intereses-demora-comerciales/;
- «calculo periodo medio de cobro», «periodo medio de cobro» -> página nueva /periodo-medio-de-cobro/;
- «calculo intereses de demora reintegro subvenciones» -> página nueva /intereses-demora-subvenciones/;
- «facturacion electronica plazos», «calendario factura electrónica obligatoria» -> título de /factura-electronica-obligatoria/.
Datos: Banco de España, Central de Balances 2024 (cuadros 2.25 y 2.26) y BOE (Ley 38/2003, Ley 31/2022, Orden HAC/310/2026). Nada inventado.
"""
import page_b2b as PB

# ---------------------------------------------------------------- fuentes
BDE_CB24 = ("Banco de España: Central de Balances. Resultados anuales de las empresas no financieras 2024, capítulo 2 (cuadros 2.25 y 2.26, PDF)",
            "https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesAnuales/CentralBalances/24/Fich/ceba24c2.pdf",
            "publicado el 26/11/2025; datos de 2024; método de cálculo en la nota de cada cuadro")
BDE_CC = ("Banco de España (2015): «Evolución reciente del crédito comercial de las empresas no financieras en España»",
          "https://repositorio.bde.es/handle/123456789/505", "definición de los periodos medios de cobro y de pago")
LGS = ("Ley 38/2003, de 17 de noviembre, General de Subvenciones – arts. 37 y 38 (BOE-A-2003-20977)", "https://www.boe.es/buscar/act.php?id=BOE-A-2003-20977",
       "art. 38.2: interés legal del dinero + 25 %, salvo que la LPGE fije otro; notas de vigencia 2021-2023 en el texto consolidado")
LPGE23 = ("Ley 31/2022, de 23 de diciembre, de Presupuestos Generales del Estado para 2023 – disposición adicional 42.ª (BOE-A-2022-22128)",
          "https://www.boe.es/buscar/act.php?id=BOE-A-2022-22128", "interés legal 3,25 % e interés de demora de subvenciones 4,0625 %; presupuestos prorrogados en 2024, 2025 y 2026")
ORDEN310 = ("Orden HAC/310/2026, de 12 de marzo: liquidación de intereses de demora de un reintegro (BOE-A-2026-7607)", "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-7607",
            "aplica 3,75 % en 2022 y 4,0625 % en 2023, 2024, 2025 y 2026")
BDE_DEMORA = ("Banco de España: tabla de tipos de interés de demora", "https://clientebancario.bde.es/pcb/es/menu-horizontal/podemosayudarte/tiposinteres/guia_textual/tiposinteresreferenciaotrostiposfrecuentes/tabla_tipos_interes_demora.html",
              "4,0625 % en 2023, 2024, 2025 y 2026; 3,75 % de 2016 a 2022")
RLGS = ("Real Decreto 887/2006, Reglamento de la Ley General de Subvenciones – art. 90, devolución a iniciativa del perceptor (BOE-A-2006-13371)", "https://www.boe.es/buscar/act.php?id=BOE-A-2006-13371", "intereses hasta la devolución efectiva")
AEAT_IRPF25 = ("AEAT, Manual práctico IRPF 2025: interés legal e interés de demora", "https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/irpf-2025/guia-principales-novedades/otras-cuestiones-interes.html",
               "para 2026 se mantienen el 3,25 % y el 4,0625 % hasta que entre en vigor la LPGE de 2026")

# Banco de España, Central de Balances 2024, cuadros 2.25 (cobro) y 2.26 (pago), columna 2024 (días)
SECTORES = [("Agricultura, ganadería, silvicultura y pesca", 50, 65), ("Industrias extractivas", 64, 111), ("Industria manufacturera", 48, 59),
            ("Suministro de energía eléctrica, gas, vapor y aire acondicionado", 66, 56), ("Suministro de agua, saneamiento y residuos", 89, 119),
            ("Construcción", 73, 99), ("Comercio; reparación de vehículos", 32, 55), ("Transporte y almacenamiento", 44, 62), ("Hostelería", 13, 58),
            ("Información y comunicaciones", 68, 122), ("Actividades inmobiliarias", 42, 114), ("Actividades profesionales, científicas y técnicas", 82, 137),
            ("Actividades administrativas y servicios auxiliares", 54, 67), ("Otros servicios", 39, 66), ("Total empresas", 47, 64)]
TAMANOS = [("Grandes", 45, 67), ("PYMES", 50, 56), ("Medianas (50 a 250 empleados)", 55, 54), ("Pequeñas (menos de 50 empleados)", 49, 58), ("Microempresas (menos de 10 empleados)", 47, 61)]


def _tabla(rows, cols):
    return ('<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % ("".join("<th>%s</th>" % c for c in cols), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % x for x in r) for r in rows)))


SECT_PMC = _tabla([(n, "%d días" % c) for n, c, _p in SECTORES] + [(n, "%d días" % c) for n, c, _p in TAMANOS], ["Sector o tamaño", "Periodo medio de cobro 2024"])
SECT_BOTH = _tabla([(n, "%d días" % c, "%d días" % p) for n, c, p in SECTORES], ["Sector", "Cobro a clientes", "Pago a proveedores"])
SECT_PMP = _tabla([(n, "%d días" % p) for n, _c, p in SECTORES] + [(n, "%d días" % p) for n, _c, p in TAMANOS], ["Sector o tamaño", "Periodo medio de pago 2024 (ratio contable)"])

# ======================================================================================
# 1. Periodo medio de cobro (nueva)
# ======================================================================================
PMC_TOOL = """
<section class="tool" aria-labelledby="pmc-h">
<h2 id="pmc-h">Calculadora del periodo medio de cobro (PMC)</h2>
<form id="pmc-form" novalidate>
<div class="grid3">
<div class="field"><label for="pmc-fin">Saldo de clientes al cierre (€)</label><input id="pmc-fin" type="text" inputmode="decimal" placeholder="45.000,00"></div>
<div class="field"><label for="pmc-ini">Saldo de clientes al inicio (€, opcional: usa el saldo medio)</label><input id="pmc-ini" type="text" inputmode="decimal" placeholder="35.000,00"></div>
<div class="field"><label for="pmc-ant">Anticipos de clientes al cierre (€, opcional)</label><input id="pmc-ant" type="text" inputmode="decimal" placeholder="0,00"></div>
</div>
<div class="grid3">
<div class="field"><label for="pmc-ven">Ventas netas del año: importe neto de la cifra de negocios (€)</label><input id="pmc-ven" type="text" inputmode="decimal" placeholder="300.000,00"></div>
<div class="field"><label for="pmc-iva">IVA repercutido en ventas interiores (€, opcional)</label><input id="pmc-iva" type="text" inputmode="decimal" placeholder="63.000,00"></div>
<div class="field"><label for="pmc-sec">Compara con tu sector (Banco de España, 2024)</label><select id="pmc-sec">SECT_OPTS</select></div>
</div>
<div class="btns"><button class="btn" type="submit">Calcular periodo medio de cobro</button><button class="btn ghost small" type="button" id="pmc-ex">Cargar ejemplo</button></div>
</form>
<div id="pmc-out" class="status" role="status" aria-live="polite" tabindex="-1"></div>
<p class="hint">PMC = saldo de clientes ÷ (ventas + IVA repercutido) × 365. El saldo de clientes de tu balance incluye el IVA, por eso las ventas deben incluirlo también. Los datos no salen de tu navegador.</p>
</section>
""".replace("SECT_OPTS", "".join('<option value="%d"%s>%s</option>' % (c, " selected" if n == "Total empresas" else "", n) for n, c, _p in SECTORES + TAMANOS))

PMC_CONTENT = """
<h2 id="que-es">Qué es el periodo medio de cobro</h2>
<p>El <strong>periodo medio de cobro (PMC)</strong> es el número medio de días que una empresa tarda en cobrar a sus clientes desde que vende. Es la otra cara del <a href="/periodo-medio-pago-proveedores/">periodo medio de pago a proveedores</a>: si cobras a 75 días y pagas a 45, estás financiando a tus clientes durante un mes con tu propia tesorería. El Banco de España lo define como la ratio entre la cifra de clientes del balance y las ventas anuales, multiplicada por 365, y lo usa para medir el crédito comercial que las empresas se conceden entre sí.</p>
<p>A diferencia del PMP del ICAC, el periodo medio de cobro <strong>no es un dato obligatorio</strong> en la memoria de las cuentas anuales: es una ratio de gestión. Por eso no hay una única fórmula legal, y conviene usar siempre la misma para comparar un año con otro.</p>

<h2 id="formula">Cálculo del periodo medio de cobro: la fórmula</h2>
<div class="formula"><p><strong>PMC</strong> = saldo de clientes ÷ (ventas netas + IVA repercutido) × 365</p></div>
<p>La Central de Balances del Banco de España calcula la ratio así: (saldo a fin de año de deudores comerciales no corrientes + saldo de clientes, neto de anticipos de clientes) ÷ (importe neto de la cifra de negocios + IVA repercutido a clientes por operaciones interiores) × 365. El IVA se suma a las ventas porque el saldo de clientes de tu balance está expresado con IVA; si no lo sumas, el resultado sale más alto de lo real. Los anticipos de clientes se restan porque son cobros recibidos antes de vender.</p>
<p>Muchas empresas usan el <strong>saldo medio</strong> de clientes ((saldo inicial + saldo final) ÷ 2) en lugar del saldo al cierre, para que una venta grande en diciembre no distorsione el dato. La calculadora usa el saldo medio si escribes el saldo inicial y el saldo de cierre si lo dejas vacío.</p>

<h2 id="ejemplo">Ejemplo de cálculo del periodo medio de cobro</h2>
<p>Una pyme cierra el año con 45.000 € en clientes (35.000 € al inicio), sin anticipos. Su cifra de negocios es de 300.000 € y el IVA repercutido de esas ventas, 63.000 € (21 %).</p>
<ul><li>Saldo medio de clientes = (35.000 + 45.000) ÷ 2 = <strong>40.000 €</strong>.</li>
<li>Ventas con IVA = 300.000 + 63.000 = <strong>363.000 €</strong>.</li>
<li>PMC = 40.000 ÷ 363.000 × 365 = <strong>40,2 días</strong>. Con el saldo de cierre (45.000 €) saldrían 45,2 días.</li></ul>
<p>Comparado con el dato del total de empresas del Banco de España para 2024 (47 días), cobra algo más rápido que la media; frente a la construcción (73 días), mucho más rápido.</p>

<h2 id="sectores">Periodo medio de cobro por sector en España (2024)</h2>
<p>Estos son los periodos medios de cobro a clientes que publica el Banco de España en su Central de Balances 2024 (cuadro 2.25), calculados con la fórmula anterior sobre más de 650.000 empresas no financieras:</p>
""" + SECT_PMC + """
<p>Hay mucha diferencia entre actividades: la hostelería cobra casi al contado (13 días) y las actividades profesionales, científicas y técnicas tardan 82 días de media. Compárate con tu sector, no con el total.</p>

<h2 id="cobro-vs-pago">Periodo medio de cobro y de pago: el ciclo de caja</h2>
<p>La misma publicación da la ratio contable de pago a proveedores (cuadro 2.26), calculada como saldo de proveedores ÷ (compras + trabajos realizados por otras empresas + IVA soportado) × 365. Poner las dos juntas muestra quién financia a quién en cada sector:</p>
""" + SECT_BOTH + """
<p>Si tu periodo de cobro es mayor que tu periodo de pago, financias a tus clientes con tu caja o con deuda. Para el periodo medio de pago que debes informar en la memoria se usa otra metodología, la del ICAC: lo explicamos en la <a href="/periodo-medio-pago-proveedores/">calculadora del periodo medio de pago a proveedores</a>.</p>

<h2 id="limite-legal">¿Hay un plazo máximo para cobrar?</h2>
<p>Sí, para las operaciones entre empresas. La Ley 3/2004 de morosidad fija un plazo de pago de 30 días naturales desde la entrega de los bienes o la prestación de los servicios si no se pacta otro, ampliable por acuerdo hasta un máximo de <strong>60 días naturales</strong> (art. 4). Si tus clientes pagan más tarde, tienes derecho a intereses de demora y a 40 € por factura por costes de cobro sin necesidad de reclamarlos antes (arts. 5 a 8); puedes calcularlos con la <a href="/intereses-demora-comerciales/">calculadora de intereses de demora</a>. Un PMC muy por encima de 60 días en ventas a empresas suele indicar facturas vencidas, no solo plazos largos.</p>

<h2 id="reducir">Cómo reducir el periodo medio de cobro</h2>
<ol class="steps">
<li><strong>Factura el mismo día</strong> que entregas o terminas el servicio: el plazo legal corre desde la entrega, pero tu cliente suele contar desde la factura.</li>
<li><strong>Pacta el plazo por escrito</strong> y no aceptes más de 60 días; las cláusulas que lo superan pueden ser nulas (art. 9 de la Ley 3/2004).</li>
<li><strong>Revisa cada semana las facturas vencidas</strong> y reclama los intereses de demora: es un derecho, no un favor.</li>
<li><strong>Prepárate para la factura electrónica B2B:</strong> con el <a href="/factura-electronica-obligatoria/">RD 238/2026</a>, el destinatario tendrá que informar de la fecha de pago de cada factura, y los periodos de pago reales serán visibles.</li>
</ol>
"""

PMC_FAQ = [
    ("¿Cómo se calcula el periodo medio de cobro?", "PMC = saldo de clientes ÷ (ventas netas + IVA repercutido) × 365. Es la fórmula de la Central de Balances del Banco de España, que además suma los deudores comerciales a largo plazo y resta los anticipos de clientes."),
    ("¿Se usa el saldo medio o el saldo final de clientes?", "Las dos versiones se usan. El Banco de España usa el saldo a fin de año; muchas empresas usan el saldo medio (inicial + final) ÷ 2 para suavizar picos. Lo importante es usar siempre la misma para comparar años."),
    ("¿Hay que sumar el IVA a las ventas?", "Sí, si el saldo de clientes incluye IVA, como ocurre en el balance. Si no lo sumas, el periodo medio de cobro sale más alto de lo real."),
    ("¿Cuál es el periodo medio de cobro normal en España?", "Según la Central de Balances del Banco de España, 47 días en 2024 para el total de empresas no financieras, con grandes diferencias: 13 días en hostelería, 32 en comercio, 73 en construcción y 82 en actividades profesionales."),
    ("¿Qué diferencia hay con el periodo medio de pago?", "El periodo medio de cobro mide lo que tardan tus clientes en pagarte; el de pago, lo que tardas tú en pagar a tus proveedores. El PMP a proveedores es obligatorio en la memoria (Ley 15/2010, método ICAC); el de cobro es una ratio de gestión."),
    ("¿Cuál es el plazo máximo de cobro entre empresas?", "30 días desde la entrega si no hay pacto y como máximo 60 días pactados (art. 4 de la Ley 3/2004). Pasado el plazo, se devengan intereses de demora automáticamente."),
]

PMC = dict(
    title="Periodo medio de cobro: fórmula, cálculo y media por sector",
    desc="Calcula gratis el periodo medio de cobro (PMC) con la fórmula del Banco de España, con ejemplo y los días medios de cobro por sector en España (2024).",
    app_name="Calculadora del periodo medio de cobro a clientes",
    h1="Calculadora del periodo medio de cobro (PMC)",
    intro="Calcula cuántos días tardas de media en cobrar a tus clientes con la fórmula de la Central de Balances del Banco de España y compáralo con la media de tu sector en 2024.",
    trail=[("Inicio", "/"), ("Periodo medio de cobro", "/periodo-medio-de-cobro/")],
    tool=PMC_TOOL, content=PMC_CONTENT, faq=PMC_FAQ, scripts=["b2b.js", "page-pmc.js"],
    sources=[BDE_CB24, BDE_CC, PB.S.LEY3, PB.S.RD238],
)

# ======================================================================================
# 2. Intereses de demora en el reintegro de subvenciones (nueva)
# ======================================================================================
TIPOS_SUBV = [("2026", "4,0625 %", "Ley 31/2022, DA 42.ª, prorrogada (Ley de Presupuestos de 2026 no aprobada)"),
              ("2025", "4,0625 %", "Ley 31/2022, DA 42.ª, prorrogada"), ("2024", "4,0625 %", "Ley 31/2022, DA 42.ª, prorrogada"),
              ("2023", "4,0625 %", "Ley 31/2022, DA 42.ª.3"), ("2022", "3,75 %", "Ley 22/2021, DA 46.ª"), ("2021", "3,75 %", "Ley 11/2020, DA 49.ª")]

SUBV_TOOL = """
<section class="tool" aria-labelledby="sv-h">
<h2 id="sv-h">Calculadora de intereses de demora del reintegro de una subvención</h2>
<form id="sv-form" novalidate>
<div class="grid3">
<div class="field"><label for="sv-imp">Importe a reintegrar (€)</label><input id="sv-imp" type="text" inputmode="decimal" placeholder="34.610,00"></div>
<div class="field"><label for="sv-ini">Fecha de pago de la subvención</label><input id="sv-ini" type="date"></div>
<div class="field"><label for="sv-fin">Fecha del acuerdo de reintegro (o del ingreso, si es anterior)</label><input id="sv-fin" type="date"></div>
</div>
<div class="btns"><button class="btn" type="submit">Calcular intereses de demora</button><button class="btn ghost small" type="button" id="sv-ex">Cargar ejemplo del BOE</button></div>
</form>
<div id="sv-out" class="status" role="status" aria-live="polite" tabindex="-1"></div>
<div id="sv-res"></div>
<p class="hint">Tipos del art. 38.2 de la Ley 38/2003 fijados por las leyes de presupuestos (2021-2026). Cálculo por años naturales: año completo = importe × tipo; tramo parcial = importe × tipo × días ÷ 36.500, contando el primer y el último día, como en las liquidaciones publicadas en el BOE. Orientativo.</p>
</section>
"""

SUBV_CONTENT = """
<h2 id="cuando">Cuándo hay que pagar intereses de demora por una subvención</h2>
<p>El artículo 37.1 de la <strong>Ley 38/2003, General de Subvenciones</strong>, obliga a devolver la subvención cobrada y a pagar además el <strong>interés de demora</strong> «desde el momento del pago de la subvención hasta la fecha en que se acuerde la procedencia del reintegro, o la fecha en que el deudor ingrese el reintegro si es anterior a ésta» en casos como: obtenerla falseando las condiciones, incumplir total o parcialmente el objetivo o la actividad, no justificarla o justificarla de forma insuficiente, no cumplir las medidas de difusión, o resistirse a los controles. Es lo que se conoce como <strong>reintegro de subvenciones</strong>.</p>
<p>Los intereses no se calculan desde que la Administración te notifica nada, sino desde el día en que recibiste el dinero. Por eso, en subvenciones antiguas, pueden ser una parte importante de la deuda.</p>

<h2 id="tipo">Qué tipo de interés se aplica</h2>
<p>El artículo 38.2 dice que «el interés de demora aplicable en materia de subvenciones será el interés legal del dinero incrementado en un 25 por ciento, salvo que la Ley de Presupuestos Generales del Estado establezca otro diferente». En la práctica, cada ley de presupuestos fija el tipo para su año. La última aprobada es la Ley 31/2022 (presupuestos de 2023), que fija el interés legal en el 3,25 % y el interés de demora de subvenciones en el <strong>4,0625 %</strong> (disposición adicional 42.ª). Como no se han aprobado presupuestos después, esa ley está prorrogada y el tipo sigue siendo el 4,0625 % en 2024, 2025 y 2026; así lo aplica, por ejemplo, la Orden HAC/310/2026 publicada en el BOE.</p>
<div class="table-wrap"><table><thead><tr><th>Año</th><th>Interés de demora (subvenciones, art. 38.2 LGS)</th><th>Norma</th></tr></thead><tbody>
""" + "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in TIPOS_SUBV) + """
</tbody></table></div>
<p>Si se aprueba la Ley de Presupuestos de 2026 con otro tipo, el nuevo tipo se aplicará desde su entrada en vigor; actualizaremos la tabla cuando se publique en el BOE.</p>

<h2 id="calculo">Cálculo de los intereses de demora del reintegro, paso a paso</h2>
<ol class="steps">
<li><strong>Importe:</strong> la cantidad que hay que reintegrar (no necesariamente toda la subvención: si el incumplimiento es parcial, solo la parte proporcional).</li>
<li><strong>Periodo:</strong> desde la fecha de pago de la subvención hasta la fecha del acuerdo de reintegro (o del ingreso, si devuelves antes).</li>
<li><strong>Tramos por año natural:</strong> cada año se calcula con su tipo. Un año completo es importe × tipo ÷ 100; un tramo parcial, importe × tipo × días ÷ 36.500.</li>
<li><strong>Suma</strong> los intereses de todos los tramos.</li>
</ol>

<h2 id="ejemplo">Ejemplo real publicado en el BOE</h2>
<p>La Orden HAC/310/2026, de 12 de marzo (BOE-A-2026-7607), liquida el reintegro de 34.610,00 € de unos incentivos regionales pagados el 18/11/2022, con fecha final del cómputo el 12/03/2026:</p>
<div class="table-wrap"><table><thead><tr><th>Tramo</th><th>Días</th><th>Tipo</th><th>Cálculo</th><th>Intereses</th></tr></thead><tbody>
<tr><td>18/11/2022 – 31/12/2022</td><td>44</td><td>3,75 %</td><td>34.610,00 × 3,75 × 44 ÷ 36.500</td><td>156,46 €</td></tr>
<tr><td>01/01/2023 – 31/12/2023</td><td>365</td><td>4,0625 %</td><td>34.610,00 × 4,0625 ÷ 100</td><td>1.406,03 €</td></tr>
<tr><td>01/01/2024 – 31/12/2024</td><td>366</td><td>4,0625 %</td><td>34.610,00 × 4,0625 ÷ 100</td><td>1.406,03 €</td></tr>
<tr><td>01/01/2025 – 31/12/2025</td><td>365</td><td>4,0625 %</td><td>34.610,00 × 4,0625 ÷ 100</td><td>1.406,03 €</td></tr>
<tr><td>01/01/2026 – 12/03/2026</td><td>71</td><td>4,0625 %</td><td>34.610,00 × 4,0625 × 71 ÷ 36.500</td><td>273,50 €</td></tr>
<tr><td colspan="4"><strong>Total intereses de demora</strong></td><td><strong>4.648,05 €</strong></td></tr>
</tbody></table></div>
<p>El botón «Cargar ejemplo del BOE» de la calculadora reproduce este cálculo y da el mismo resultado. Fíjate en que los días se cuentan incluyendo el primer y el último día y en que 2024, aunque fue bisiesto, se liquida como año completo.</p>

<h2 id="diferencias">Demora de subvenciones, tributaria y comercial: no confundirlas</h2>
<ul>
<li><strong>Subvenciones (art. 38.2 LGS):</strong> 4,0625 % desde 2023; el que calcula esta página.</li>
<li><strong>Deudas con Hacienda (art. 26.6 LGT):</strong> también 4,0625 % en 2023-2026 según la misma ley de presupuestos; lo explicamos en <a href="/blog/intereses-demora-hacienda-vs-comerciales/">intereses de demora de Hacienda y comerciales</a>.</li>
<li><strong>Facturas entre empresas (Ley 3/2004):</strong> tipo del BCE + 8 puntos, publicado cada semestre en el BOE (10,40 % en el segundo semestre de 2026). Se calcula con la <a href="/intereses-demora-comerciales/">calculadora de intereses de demora comerciales</a>.</li>
</ul>

<h2 id="devolucion">Devolver antes para pagar menos intereses</h2>
<p>Si sabes que no vas a poder justificar una subvención, la devolución voluntaria sin requerimiento previo corta el cómputo: el artículo 90 del Reglamento de la Ley General de Subvenciones (RD 887/2006) prevé que, en ese caso, la Administración calcule los intereses hasta el momento en que se produjo la devolución efectiva. Pregunta al órgano concedente cómo hacer el ingreso y conserva el justificante.</p>
"""

SUBV_FAQ = [
    ("¿Qué interés de demora se aplica al reintegro de subvenciones en 2026?", "El 4,0625 %: el fijado por la disposición adicional 42.ª de la Ley 31/2022 para el art. 38.2 de la Ley General de Subvenciones, vigente por la prórroga de los presupuestos hasta que se apruebe una nueva ley."),
    ("¿Desde cuándo se calculan los intereses del reintegro?", "Desde el momento del pago de la subvención hasta la fecha en que se acuerda la procedencia del reintegro, o hasta el ingreso si es anterior (art. 37.1 de la Ley 38/2003)."),
    ("¿Cómo se calculan los intereses de demora de una subvención?", "Por años naturales con el tipo de cada año: año completo = importe × tipo ÷ 100; tramo parcial = importe × tipo × días ÷ 36.500, contando el primer y el último día. Es el método de las liquidaciones publicadas en el BOE."),
    ("¿El interés de demora de subvenciones es el mismo que el de Hacienda?", "En 2023-2026, sí: ambos son el 4,0625 % según la Ley 31/2022 prorrogada. Son tipos distintos en la ley (art. 38.2 LGS y art. 26.6 LGT) y podrían diferir en el futuro."),
    ("¿Qué tipo se aplicaba en 2021 y 2022?", "El 3,75 %, según la DA 49.ª de la Ley 11/2020 (2021) y la DA 46.ª de la Ley 22/2021 (2022), como recogen las notas del art. 38 en el texto consolidado de la Ley 38/2003."),
    ("¿Sirve para subvenciones autonómicas o locales?", "La Ley 38/2003 es básica en buena parte, pero algunas comunidades autónomas tienen su propia ley de subvenciones; comprueba en la resolución de reintegro qué tipo y qué norma se citan."),
]

SUBV = dict(
    title="Intereses de demora en el reintegro de subvenciones 2026",
    desc="Calcula los intereses de demora del reintegro de una subvención con el tipo del art. 38.2 de la Ley 38/2003 (4,0625 % en 2023-2026) y un ejemplo real del BOE.",
    app_name="Calculadora de intereses de demora del reintegro de subvenciones",
    h1="Calculadora de intereses de demora del reintegro de subvenciones",
    intro="Calcula los intereses de demora que se suman al reintegro de una subvención, desde la fecha de pago hasta el acuerdo de reintegro, con los tipos de las leyes de presupuestos (4,0625 % desde 2023).",
    trail=[("Inicio", "/"), ("Intereses de demora de subvenciones", "/intereses-demora-subvenciones/")],
    tool=SUBV_TOOL, content=SUBV_CONTENT, faq=SUBV_FAQ, scripts=["b2b.js", "page-subv.js"],
    sources=[LGS, LPGE23, ORDEN310, RLGS, BDE_DEMORA, AEAT_IRPF25],
)

# ======================================================================================
# 3. Mejoras de páginas existentes según las consultas
# ======================================================================================
PB.PMP["content"] = PB.PMP["content"] + """
<h2 id="como-se-calcula">Cómo se calcula el plazo medio de pago a proveedores (fórmula PMP)</h2>
<p>Resumen para calcular el periodo medio de pago a proveedores sin leer toda la resolución: 1) separa las facturas del ejercicio en <strong>pagadas</strong> y <strong>pendientes al cierre</strong>; 2) para cada una cuenta los días naturales desde la entrega o la prestación del servicio hasta el pago (o hasta el cierre, si está pendiente); 3) multiplica días × importe y suma; 4) aplica la fórmula del PMP: <strong>PMP = (Σ días × importe de las pagadas + Σ días × importe de las pendientes) ÷ (total pagado + total pendiente)</strong>. Es la misma fórmula del artículo 5.1 expresada en un solo paso. Si formulas memoria abreviada, la fórmula del PMP simplificada es saldo medio de acreedores comerciales ÷ (compras netas + servicios exteriores) × 365.</p>
<p>No confundas este PMP con el de las Administraciones públicas, que se calcula con el Real Decreto 635/2014 (días desde la aprobación de la factura, explicado en <a href="/blog/periodo-medio-pago-entidades-locales/">periodo medio de pago de las entidades locales</a>), ni con el periodo medio de cobro a clientes, que tiene su propia <a href="/periodo-medio-de-cobro/">calculadora del periodo medio de cobro</a>.</p>

<h2 id="medias">¿Cuál es el periodo medio de pago normal? Datos del Banco de España</h2>
<p>La Central de Balances del Banco de España publica una ratio contable de pago a proveedores para más de 650.000 empresas (saldo de proveedores ÷ compras con IVA × 365). No es exactamente el PMP del ICAC, que va factura a factura, pero sirve de referencia. Datos de 2024 (cuadro 2.26):</p>
""" + SECT_PMP + """
<p>Varias actividades superan de media el máximo legal de 60 días, lo que confirma que el PMP es una media y que convendrá vigilarlo cuando la factura electrónica obligue a informar de cada pago.</p>
"""
PB.PMP["faq"] = PB.PMP["faq"] + [
    ("¿Cuál es la fórmula del PMP?", "PMP = (ratio de operaciones pagadas × total pagado + ratio de operaciones pendientes × total pendiente) ÷ (total pagado + total pendiente), según el art. 5.1 de la Resolución del ICAC de 29/01/2016. En memoria abreviada: saldo medio de acreedores comerciales ÷ (compras netas + servicios exteriores) × 365."),
    ("¿Cuál es el periodo medio de pago a proveedores medio en España?", "La ratio contable del Banco de España para el total de empresas fue de 64 días en 2024 (Central de Balances, cuadro 2.26): 56 días en las pymes y 67 en las grandes empresas."),
]
PB.PMP["sources"] = PB.PMP["sources"] + [BDE_CB24]

PB.DEM["title"] = "Calculadora de intereses de demora y morosidad comercial"
PB.DEM["content"] = PB.DEM["content"] + """
<h2 id="morosidad">Cálculo del interés de morosidad en operaciones comerciales</h2>
<p>El «interés de morosidad» de las operaciones comerciales es el interés de demora de la Ley 3/2004: se aplica a cualquier pago entre empresas, o entre una empresa y la Administración, que se hace después del plazo legal o pactado. El cálculo del interés de morosidad tiene tres pasos: fecha de vencimiento (30 días desde la entrega sin pacto, máximo 60 pactados), días de retraso hasta el pago y tipo de cada semestre publicado en el BOE (BCE + 8 puntos). A eso se suman 40 € por factura. La calculadora de arriba hace los tres pasos y separa los tramos por semestre.</p>
<p>No es el mismo interés que el de las deudas con la Administración ni el del <a href="/intereses-demora-subvenciones/">reintegro de subvenciones</a> (4,0625 % desde 2023), que fijan las leyes de presupuestos.</p>
"""
PB.DEM["faq"] = PB.DEM["faq"] + [
    ("¿Cómo se calcula el interés de morosidad en operaciones comerciales?", "Importe adeudado (con IVA) × tipo legal del semestre × días de retraso ÷ 365, tramo a tramo, más 40 € por factura (arts. 7 y 8 de la Ley 3/2004). El tipo legal es el del BCE + 8 puntos: 10,40 % en el segundo semestre de 2026."),
]

PB.B2B["title"] = "Factura electrónica obligatoria: plazos y calendario 2027-28"

# Lista de las nuevas páginas para build.py y common (tarjetas y pie, no menú superior)
NEW_PAGES = [("/periodo-medio-de-cobro/", PMC), ("/intereses-demora-subvenciones/", SUBV)]
NEW_TOOLS = [("/periodo-medio-de-cobro/", "Calculadora del periodo medio de cobro", "PMC", "Días medios de cobro a clientes con la fórmula del Banco de España y la media de tu sector."),
             ("/intereses-demora-subvenciones/", "Intereses de demora de subvenciones", "Subvenciones", "Reintegro de subvenciones: 4,0625 % (art. 38.2 LGS), por años, con un ejemplo real del BOE.")]
