# XiajieGuo/vyutpatti-tangut-ocr

## Resumen

Vyutpatti-Tangut-OCR es una suite de OCR especializada en escritura tangut (西夏文) desarrollada por XiajieGuo, construida sobre el backbone ONNX `tangut-mixocr` (`mixocr-v4.9`) de FlagRain con licencia MIT. Ataca dos cuellos de botella concretos de la digitalizacion filologica tangut: el reconocimiento de manuscritos cursivos y manuscritos de Khara-Khoto, y la extraccion estructurada de tablas academicas de traduccion interlineal del formato CASS (四行對譯法).

La suite se distribuye en dos modulos: `mixocr-v4.9-cursive-v2` (8,5 MB), un adaptador residual con doble embedding que cubre 505 caracteres Unicode tangut, y `cass-table-v1` (11,5 MB), un OCR de tablas con decodificador conjunto fonologico-lexico. El repositorio ocupa 0,1 GB y se ejecuta en CPU mediante ONNX, lo que lo hace accesible para proyectos de humanidades digitales sin GPU dedicada.

Su relevancia actual radica en que mejora la linea base en +23,23 puntos de Top-1 sobre el manuscrito `Tang. 5116` no visto y en +27,16 puntos sobre manuscritos cursivos de BabelStone, manteniendo un 100,00 % de exactitud en material impreso/xilografico sin regresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ONNX `tangut-mixocr` (`mixocr-v4.9`) con adaptador residual lineal de doble embedding (512 dimensiones, L2-normalizado) y banco multiprototipo; clasificador de rol de fila y reconocedores auxiliares locales en el modulo de tablas |
| Parametros totales | No disponible (pesos: `mixocr-v4.9-cursive-v2` 8,5 MB; `cass-table-v1` 11,5 MB; repo completo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportacion ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | `txg` (tangut), `zh` (chino), `en` (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`glyph.onnx`, `glyph_embed.onnx`) y NPZ (`cursive_adapter.npz`, `cass_table_adapter.npz`) |

## Arquitectura y entrenamiento

El modulo cursivo parte de `glyph.onnx` y, mediante parcheo de protobuf en Python puro, expone dos capas de embedding de 512 dimensiones L2-normalizadas (`/base/Div_output_0` y `/expert/Div_output_0`) junto con los logits de clasificacion originales, con una diferencia maxima de 0,0000. Sobre esas representaciones se entrena un adaptador residual lineal (`cursive_adapter.npz`) con un banco multiprototipo que cubre 505 caracteres Unicode tangut. Los datos de entrenamiento combinan 210 especimenes cursivos historicos de BabelStone, 2.986 especimenes manuscritos reales alineados de los manuscritos de Khara-Khoto (`Tang. 2892`, `Tang. 2546`, `Tang. 5116`; balanceados a 2.643 especimenes nucleo mas 12.672 aumentaciones de pincel) y 1.965 controles negativos impresos/degradados. La fusion se modula mediante una compuerta logistica condicionada por confianza y dominio (clasificador manuscrito frente a impreso), con valor medio de 0,9155 en cursivo no visto, 0,9942 en `Tang. 5116` no visto y 0,2950 en controles impresos, lo que evita derivas sobre xilografia.

El modulo de tablas (`cass-table-v1`) usa un enfoque de geometria primero: un parser de rejilla morfologica que extrae reglas horizontales y verticales con consenso de columna entre filas, recorta pixeles de borde sin danar trazos de glifos, gestiona celdas combinadas (`colspan=2` en glosas y traducciones a ancho completo), conserva columnas separadoras vacias, detecta lagunas (`□`) y elipsis, elimina puntuacion y circulos de nota al pie adyacentes, y divide celdas dhāraṇī con multiples glifos. El adaptador incluye un clasificador de rol de fila (`TANGUT`, `RECON_IPA`, `RHYME_NUM`, `GLOSS_ZH`, `SANSKRIT_IAST`, `FREE_TRANS`, `PROSE_BLOCK`), un adaptador residual de tangut impreso con compuerta de confianza sobre 1.074 caracteres, y reconocedores locales de IPA de Gong, codigos de rima de Sofronov y etiquetas de glosa. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de caracteres tangut cursivos y manuscritos de Khara-Khoto (`Tang. 5116`, `Tang. 2892`, `Tang. 2546`), con salida Top-1, Top-5 y Top-24.
- Reconocimiento de tangut impreso y xilografico (*kaishu*) sin regresion sobre la linea base.
- OCR de tablas academicas interlineales CASS de cuatro y tres lineas, incluyendo texto tangut, reconstruccion IPA de Gong Hwang-cherng, codigos de rima de Sofronov, glosas chinas/Leipzig y traducciones fusionadas de frase.
- Clasificacion automatica del rol de cada fila de tabla y deteccion de lagunas y elipsis.
- Extraccion de tablas dhāraṇī/sanscrito de tres lineas e interpretacion de celdas con multiples glifos.
- Exportacion a Leipzig `gloss` Markdown, LaTeX (`expex` / `gb4e`) y JSON.
- Generacion de informe HTML interactivo de auditoria de calidad con semaforo rojo/amarillo/verde.
- Ejecucion en CPU mediante ONNX, sin dependencia de GPU.
- Capacidades multilingues limitadas a tangut, chino e ingles.
- No se documentan tool calling, soporte de agentes, modo de razonamiento ni capacidades de audio o vision general.

## Casos de uso

- Digitalizacion de manuscritos cursivos de Khara-Khoto: el modelo reconoce especimenes de `Tang. 5116` y `Tang. 2892` con 56,72 % y 79,92 % de Top-1 respectivamente, lo que permite transcripciones asistidas y revision manual priorizando casos por confianza; los 85,73 % y 95,68 % de Top-24 son utiles para presentar candidatos al filologo.
- Extraccion estructurada de publicaciones tangutologicas del CASS: el modulo `cass-table-v1` convierte tablas de cuatro lineas con IPA, codigos de rima, glosa y traduccion en JSON o Leipzig `gloss`, eliminando la transcripcion manual.
- Construccion de corpus paralelos fonologico-lexicos: el decodificador conjunto de reconstruccion IPA, codigos de rima y glosas permite generar lexicos estructurados a partir de tablas impresas, con 99,96 % de exactitud en tablas limpias y 96,50 % en degradadas.
- Publicacion de ediciones criticas en LaTeX: la exportacion directa a `expex` y `gb4e` reduce el trabajo de composicion tipografica de glosas interlineales en articulos y monografias.
- Auditoria de calidad de transcripciones: el informe HTML rojo/amarillo/verde senala celdas dudosas para revision humana, lo que permite priorizar el esfuerzo de verificacion.
- Reconocimiento de material dhāraṇī y sánscrito en tablas de tres lineas: el clasificador de rol de fila distingue `SANSKRIT_IAST` y divide celdas con multiples glifos como `kjwi¹njɨ²`.
- Procesamiento por lotes sin GPU: el despliegue ONNX en CPU hace viable el procesado de colecciones completas en equipos de investigacion sin infraestructura acelerada.
- Digitalizacion de impresos y xilografias tangut: con 100,00 % de Top-1 en el holdout impreso y una compuerta media de 0,2950 en controles impresos, el modelo no degrada el reconocimiento de material *kaishu*.

## Benchmarks y rendimiento

| Conjunto de evaluacion (holdout sin fuga) | Muestras | Base `mixocr-v4.9` | `mixocr-v4.9-cursive-v2` | Diferencia |
|---|---:|---:|---:|---:|
| `Tang. 5116` no visto (Leave-Witness-Out, Top-1) | 848 | 33,49 % | 56,72 % | +23,23 pts |
| `Tang. 5116` no visto (Top-5 / Top-24) | 848 | 52,48 % / 69,81 % | 76,53 % / 85,73 % | +24,05 / +15,92 pts |
| `Tang. 2892` no visto (Leave-Witness-Out, Top-1) | 1.205 | 68,38 % | 79,92 % | +11,54 pts |
| `Tang. 2892` no visto (Top-5 / Top-24) | 1.205 | 85,06 % / 92,53 % | 92,12 % / 95,68 % | +7,06 / +3,15 pts |
| Manuscritos cursivos no vistos (BabelStone LOOCV, Top-1) | 173 | 30,64 % | 57,80 % | +27,16 pts |
| Manuscritos cursivos no vistos (Top-5 / Top-24) | 173 | 47,40 % / 65,90 % | 78,03 % / 85,55 % | +30,63 / +19,65 pts |
| Holdout impreso/xilografico (Top-1) | 982 | 100,00 % | 100,00 % | 0,00 pts |

Para el modulo de tablas la model card indica 99,96 % en tablas limpias y 96,50 % en tablas degradadas, sin detallar la metrica exacta ni la composicion del conjunto.

## Requisitos de hardware

- Inferencia en CPU viable: toda la suite se distribuye como modelos ONNX (`glyph.onnx`, `glyph_embed.onnx`) y adaptadores NPZ de 8,5 MB y 11,5 MB, sin necesidad declarada de GPU.
- VRAM estimada: no aplica en despliegue CPU; en GPU, el footprint de pesos (inferior a 30 MB sumando ambos modulos) es despreciable y cabe en cualquier GPU consumer.
- GPU recomendadas: no se documentan requisitos ni recomendaciones de GPU.
- Cabe en GPU consumer: si, cualquier GPU consumer puede alojar los pesos, aunque no se especifican ganancias de latencia.
- Opciones de despliegue: runtime ONNX (`onnxruntime`) en CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este pipeline de image-to-text basado en ONNX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-OCR (`mixocr-v4.9-cursive-v2` + `cass-table-v1`) | 8,5 MB + 11,5 MB (ONNX) | No disponible | Top-1 56,72 % en `Tang. 5116`; 100,00 % en impreso | MIT | Hugging Face |
| `tangut-mixocr` (`mixocr-v4.9`, FlagRain) | No disponible | No disponible | Top-1 33,49 % en `Tang. 5116`; 100,00 % en impreso | MIT | Backbone de referencia |
| OCR generalista (p. ej. Tesseract, PaddleOCR) | No disponible | No aplica | No disponible para tangut cursivo en la informacion proporcionada | Variable | No aplicable a la tarea |

No se dispone de otros modelos comparables especializados en tangut cursivo o en tablas CASS en la informacion proporcionada.

## Limitaciones y advertencias

- El Top-1 en manuscritos cursivos desconocidos sigue siendo bajo (56,72 % en `Tang. 5116`, 57,80 % en BabelStone); en produccion filologica es imprescindible revision humana o uso de los candidatos Top-5/Top-24.
- El clasificador de dominio y la compuerta de fusion pueden relegar material manuscrito que morfologicamente parezca impreso, o viceversa; no se documentan curvas de calibracion detalladas.
- La cobertura de caracteres es acotada: 505 caracteres en el adaptador cursivo y 1.074 en el adaptador de tablas impresas; caracteres fuera de ese conjunto recaen en la linea base sin mejora.
- No se documentan sesgos de genero, culturales o de otra indole; al ser un modelo de OCR y no generativo, el riesgo de alucinacion se materializa en sustituciones erroneas de glifos, especialmente en regiones degradadas o con tinta deficiente.
- El modulo de tablas depende del formato de rejilla de Word del CASS; tablas sin bordes, con maquetacion irregular o procedentes de otros estilos editoriales pueden fallar en el parser de rejilla.
- La licencia MIT permite uso comercial sin restricciones adicionales declaradas, pero la model card no especifica condiciones particulares sobre los datos de entrenamiento de terceros (BabelStone, Khara-Khoto).
- El pipeline se etiqueta como `image-to-text`; no es un modelo conversacional y no debe usarse como tal.
- No hay informacion sobre idiomas distintos de tangut, chino e ingles.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-ocr
