# R3tro14/NeonOCR

## Resumen

NeonOCR v0.3 preview es un sistema de OCR especializado en facturas indias con GST (Goods and Services Tax), desarrollado por el usuario R3tro14. El modelo lee facturas escaneadas y digitales en CPU y extrae siete campos estructurados: número de factura, fecha, GSTIN del vendedor, GSTIN del comprador, valor imponible, impuesto total y total general. Todos los componentes entrenables se entrenaron desde inicialización aleatoria, sin usar pesos OCR preentrenados ni servicios de reconocimiento externos.

El pipeline combina un detector de máscaras de texto basado en CNN, un reconocedor de palabras y líneas (NeonOCR-Line: CNN + BiLSTM de 2 capas + CTC, 3,1 millones de parámetros) y un módulo de reglas que enlaza etiquetas con valores por posición y valida GSTIN mediante checksum. El modelo se distribuye en formato ONNX y está pensado para ejecutarse en CPU sin GPU.

Es relevante porque aborda un caso de uso muy concreto (extracción de campos de facturas GST indias) con un modelo pequeño y desplegable localmente, aunque se trata de una versión preview con una precisión exacta de campos del 45,9% en el conjunto de test held-out, por lo que requiere verificación humana de cada valor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: detector CNN de máscaras de texto + reconocedor NeonOCR-Line (CNN, BiLSTM de 2 capas, CTC) + clasificador de roles de región y módulo de reglas |
| Parámetros totales | 3,1 millones (reconocedor NeonOCR-Line); detector y clasificador: no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR, no generativo); entrada de imagen 1×32×W en escala de grises con W ≤ 640 |
| Tipos de cuantización | No disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (solo texto impreso en inglés; no soporta escritura manual ni hindi ni otros alfabetos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model/detector.onnx`, `model/line/neonocr-line.onnx`, `model/print/neonocr.onnx`, `model/neonocr-india.onnx`) |

## Arquitectura y entrenamiento

El pipeline procesa cada página renderizándola a 2.200 px en su lado largo, corrige la inclinación mediante búsqueda de perfil de proyección sobre ±6° y comprueba la orientación con un giro de 180° eligiendo la de mayor confianza del reconocedor. El detector (`model/detector.onnx`) es una red convolucional pequeña que predice una máscara de texto; los componentes conectados de esa máscara se convierten en recortes de palabras. El reconocedor NeonOCR-Line (`model/line/neonocr-line.onnx`) procesa cada recorte: CNN, BiLSTM de 2 capas y CTC, con 66 clases (mayúsculas, dígitos, puntuación y espacio), entrada 1×32×W en escala de grises con W ≤ 640. Finalmente, `fields.py` enlaza etiquetas con valores por posición y resuelve los campos: repara GSTIN con reglas de slots y checksum, elige conjuntamente total, valor imponible, impuesto y redondeo para que cuadren a un tipo estándar de GST o VAT, y usa el importe en letras como comprobación cruzada.

El entrenamiento de NeonOCR-Line partió de inicialización aleatoria y consistió en aproximadamente 9.000 pasos de AdamW con EMA. Los datos fueron texto sintético de facturas indias (GSTIN con checksum válido, importes agrupados en lakh, fechas, números de factura) en 166 fuentes con degradación de escaneo, más 10.175 recortes de palabras renderizados desde PDFs de facturas digitales públicas y degradados. El detector se entrenó desde inicialización aleatoria con parches de documento generados. El clasificador de roles de región (`model/layout.json`) se entrenó con regiones etiquetadas a mano de facturas públicas. El repositorio incluye en `v0.3/training/` el generador, el modelo, el bucle de entrenamiento y la exportación a ONNX, pero no los datos de entrenamiento ni los checkpoints.

## Capacidades

- Reconocimiento de texto impreso en inglés sobre facturas escaneadas y digitales (PDF, PNG, JPEG).
- Extracción de siete campos estructurados: número de factura, fecha de factura, GSTIN del vendedor, GSTIN del comprador, valor imponible, impuesto total y total general.
- Detección de texto y agrupación de palabras con cajas delimitadoras y regiones agrupadas en la salida JSON.
- Borradores de líneas de detalle (line items), direcciones y nombres de las partes (marcados como borradores, no evaluados).
- Corrección de inclinación (±6°) y detección de orientación (giro de 180°).
- Validación de GSTIN mediante checksum y reglas de slots.
- Cuadre aritmético de totales a un tipo estándar de GST o VAT y comprobación cruzada con el importe en letras.
- Procesamiento de páginas seleccionadas de un PDF (`--pages 1,3`).
- Ejecución en CPU sin GPU.
- No soporta: escritura manual, hindi ni otros alfabetos; el reconocedor devuelve mayúsculas.
- No dispone de tool calling, function calling, modo agente ni razonamiento multi-paso (no es un modelo generativo).

## Casos de uso

- Extracción de campos de facturas GST indias en local: el pipeline lee facturas escaneadas o digitales y devuelve un JSON con los siete campos, útil para digitalizar archivos contables sin enviar documentos a servicios externos.
- Prellenado de sistemas de contabilidad: los campos extraídos (GSTIN, valor imponible, impuesto, total) pueden alimentar un ERP o software de contabilidad, con verificación humana obligatoria dado el 45,9% de precisión exacta en test held-out.
- Validación de GSTIN: el checksum y las reglas de slots permiten detectar GSTIN mal formados o mal leídos antes de registrarlos.
- Comprobación de coherencia fiscal: el módulo de reglas cuadra total, valor imponible, impuesto y redondeo a un tipo estándar de GST o VAT, lo que sirve para marcar facturas con importes inconsistentes.
- Digitalización de documentos de acreditación: el conjunto de evaluación procede de documentos públicos de acreditación (NAAC), por lo que el modelo es aplicable a digitalización de facturas incluidas en expedientes administrativos.
- Procesamiento por lotes en CPU: al ejecutarse en CPU y distribuirse en ONNX, puede integrarse en un servidor sin GPU para procesar lotes de PDFs y generar un JSON por página.
- Extracción de texto OCR con cajas: la salida incluye palabras reconocidas con cajas y regiones agrupadas, útil para tareas de document understanding que requieran localización además de los campos.

## Benchmarks y rendimiento

| Conjunto | Páginas | Campos | Exactitud exacta | Notas |
|---|---|---|---|---|
| TEST2 (held out, congelado) | 7 | 37 | 45,9% | Cinco proveedores; escaneadas y digitales; incluye un escaneo invertido |
| dev2 | 11 | 56 | 73,2% | Escaneos reales, en su mayoría de baja calidad; usado para depurar las reglas, cifra optimista |
| dev | 7 | 39 | 94,9% | Páginas digitales con ruido de escaneo simulado; usadas para ajuste y sus palabras estaban en el entrenamiento del reconocedor |

Reconocimiento aislado sobre 94 recortes de palabras etiquetados a mano de escaneos reales: 89,4% exacto, frente al 63,8% del reconocedor impreso de v0.2. En TEST2, los números de factura son el campo más débil (0/6): uno o dos caracteres mal leídos invalidan el campo (por ejemplo, `JSLT/109F/2021` en lugar de `JSL/TI/1091/2021`). Los escaneos tenues o de baja resolución pueden perder pares etiqueta/valor completos.

## Requisitos de hardware

- VRAM estimada: no aplica; el pipeline está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en consumer GPU: sí, aunque no es necesario; el modelo es de 3,1 millones de parámetros en el reconocedor y un detector CNN pequeño.
- Opciones de despliegue: Python 3.12 con `requirements.txt` y ONNX Runtime; script `extract.py` para PDF, PNG y JPEG; salida JSON por página en `results/<name>-<page>.json`.
- Latencia y throughput: no disponible. El renderizado de página a 2.200 px en el lado largo y el procesamiento por recortes de palabras condicionan el tiempo; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NeonOCR v0.3 preview | OCR especializado en facturas GST indias (ONNX, CPU) | 3,1 M (reconocedor) | Imagen 1×32×W, W ≤ 640 | 45,9% exactitud de campos en TEST2; 89,4% en recortes de palabras | Apache-2.0 | Hugging Face (R3tro14/NeonOCR) |
| NeonOCR v0.2 | Reconocedor OCR anterior del mismo proyecto | No disponible | No disponible | 63,8% en recortes de palabras reales | Apache-2.0 | Incluido en el mismo repo (ruta legacy) |
| Tesseract OCR | OCR generalista | No disponible | Imagen de página completa | No disponible en esta ficha | Apache-2.0 | Open source, ampliamente distribuido |
| Otros OCR de documentos (no especificados) | OCR generalista o especializado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros motores OCR en la información proporcionada; la única comparación interna es con la versión v0.2 del propio proyecto.

## Limitaciones y advertencias

- Solo texto impreso en inglés; no soporta escritura manual, hindi ni otros alfabetos. El reconocedor devuelve mayúsculas.
- Solo se evalúan los siete campos indicados; las líneas de detalle, direcciones y nombres de las partes son borradores no evaluados.
- El conjunto de test es pequeño (7 páginas, 37 campos), por lo que el 45,9% de TEST2 tiene intervalos de error amplios.
- Los valores de confianza no están calibrados; hay que verificar cada campo antes de usarlo en contabilidad o presentación de impuestos.
- Los números de factura son el campo más débil (0/6 en TEST2): un solo carácter mal leído invalida el campo.
- Los escaneos tenues o de baja resolución pueden perder pares etiqueta/valor completos.
- Tres de los PDFs fuente de TEST2 aportaron otras páginas digitales al entrenamiento del reconocedor, por lo que la impresión de algunos proveedores puede resultar familiar al modelo.
- El OCR en bruto puede incluir datos bancarios y de contacto; los archivos de salida deben mantenerse privados.
- Es una versión preview (v0.3); el objetivo para v1.0 es alcanzar el 95% de exactitud de campos en facturas reales held-out.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/R3tro14/NeonOCR
- Repositorio de código y scripts de entrenamiento: incluidos en el propio repositorio de Hugging Face (`v0.3/training/`, `extract.py`, `fields.py`)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información proporcionada.
