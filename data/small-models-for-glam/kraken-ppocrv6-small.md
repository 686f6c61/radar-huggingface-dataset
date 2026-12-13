# small-models-for-glam/kraken-ppocrv6-small

## Resumen

kraken-ppocrv6-small es un modelo de reconocimiento de texto (OCR/HTR) de líneas de texto, desarrollado originalmente por Benjamin Kiessling (ALMAnaCH, Inria Paris) y distribuido en Hugging Face como espejo del lanzamiento canónico en Zenodo. Forma parte de la familia PP-OCRv6 de kraken, compuesta por las variantes `tiny`, `small` y `medium`, y está pensado para reconocer tanto texto manuscrito como impreso en documentos históricos y contemporáneos.

La variante `small` cuenta con aproximadamente 3,24 millones de parámetros, lo que la sitúa como una opción de compromiso entre precisión y velocidad de inferencia. Cubre 44 idiomas repartidos en 10 sistemas de escritura (árabe, armenio, cirílico, etíope, georgiano, griego, hebreo, latino, malayalam y siríaco), lo que la hace especialmente útil para proyectos de digitalización de patrimonio documental en archivos y bibliotecas (GLAM).

Su relevancia actual radica en que ofrece una alternativa determinista y de alto rendimiento a los reconocedores basados en modelos de lenguaje y visión (VLM), evitando el riesgo de alucinación y con un throughput muy superior. Es un modelo base diseñado para funcionar razonablemente bien de serie y para ser ajustado con facilidad (fine-tuning) sobre colecciones concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC-based line recognizer con backbone convolucional ligero y neck de modelado de secuencia no recurrente (PP-OCRv6 adaptado por kraken) |
| Parametros totales | ~3,24 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (reconocimiento por línea de imagen; altura de línea fijada a 128 px, anchura sin límite) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 44 idiomas: ara, cat, ces, chu, cos, dan, deu, dum, eng, fas, fin, fra, frm, gez, gle, grc, heb, hun, ita, kat, lat, lav, lit, mal, mul, nld, nor, oci, ota, pcd, pol, por, ron, rus, slk, slv, spa, srp, swe, syr, ukr, urd, xcl, yid |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`small.safetensors`) |

## Arquitectura y entrenamiento

PP-OCRv6 es un reconocedor de líneas basado en CTC, con un backbone convolucional ligero y un cuello de modelado de secuencia no recurrente; no emplea atención ni decodificación autorregresiva. La arquitectura original de PaddlePaddle fue adaptada para ATR histórico por kraken con tres cambios principales: aumento de la altura de línea a 128 px, eliminación del límite de anchura de línea y del presupuesto de etiquetas CTC, y sustitución del optimizador por Adam+Muon.

El modelo se entrenó desde cero con datos de línea que incluyen baseline y polígono delimitador, procedentes de un corpus muy diverso con documentos históricos, contemporáneos y born-digital, tanto manuscritos como impresos. La mezcla combina conjuntos públicos (varios fondos de Riksarkivet: Göteborgs poliskammare, Svea hovrätt, Krigshovrättens domböcker, Bergskollegium, Frihetstidens utskottshandlingar, Carl Fredrik Pahlmans resejournaler, Trolldomskommissionen, Göta hovrätt, Bergmästaren i Nora, Älvsborgs lösen y Jönköpings rådhusrätt) y conjuntos privados no redistribuibles. Determinados idiomas, marcados con daga en la model card, se aumentaron con datos sintéticos generados con la herramienta pangoline. El texto se normalizó a Unicode NFD y se normalizaron los espacios en entrenamiento y evaluación.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) e impreso (OCR) sobre imágenes de líneas de texto.
- Cobertura multilingüe de 44 idiomas en 10 sistemas de escritura, incluyendo lenguas históricas como latín, griego antiguo, siríaco, ge'ez, armenio clásico, francés medio, alto alemán medio y turco otomano.
- Salida determinista sin decodificación generativa, lo que reduce el riesgo de alucinación frente a reconocedores basados en VLM.
- Integración con el pipeline de kraken mediante segmentación (`segment -bl`) y reconocimiento (`ocr -m`).
- Capacidad de fine-tuning sobre colecciones específicas gracias a su tamaño reducido y a su condición de modelo base.
- Alto throughput de inferencia en comparación con modelos VLM de reconocimiento.

## Casos de uso

- Digitalización masiva de fondos de archivo histórico: el modelo procesa líneas segmentadas de documentos de los siglos XVI a XX en latín, sueco, alemán, francés y neerlandés, lo que permite generar transcripciones de colecciones completas con un coste computacional muy bajo.
- Reconocimiento de prensa histórica y documentos born-digital: al combinar material impreso contemporáneo con históricos en el entrenamiento, sirve para pipelines mixtos de digitalización de hemerotecas.
- Procesamiento de documentos multilingües en bibliotecas: cubre manuscritos en árabe, hebreo, griego, siríaco, georgiano, armenio y cirílico, útil para catalogación de colecciones orientales.
- Base para fine-tuning en proyectos GLAM: su pequeño tamaño (~3,24 M de parámetros) permite ajustarlo con recursos modestos sobre colecciones locales con convenciones de transcripción propias.
- Extracción de texto en pipelines de investigación en humanidades digitales: al ser determinista y no generativo, los resultados son reproducibles y auditables, lo que facilita su uso en estudios lingüísticos y filológicos.
- Despliegue en entornos con recursos limitados: puede ejecutarse en CPU o en GPU de gama baja dentro de flujos de kraken, adecuado para instituciones sin infraestructura de GPU dedicada.
- Reconocimiento de documentos con abreviaturas y glifos históricos: aunque con la advertencia de que la expansión de abreviaturas puede ser inconsistente, resulta útil como primera pasada en transcripción asistida.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test:

| Metrica | Valor |
|---|---|
| CER | 5,43 |
| WER | 20,22 |
| CER macro | 6,93 |
| WER macro | 25,33 |

No se han publicado en la información disponible resultados desglosados por idioma ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por el tamaño del modelo (~3,24 M de parámetros); no se han publicado cifras oficiales.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es lo bastante pequeño para ejecutarse en CPU con throughput razonable. GPU de gama alta (A100, H100) solo aportan ventaja en procesamiento por lotes a gran escala.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en sistemas integrados.
- Opciones de despliegue: kraken (>= 7.1.0) como librería principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a esta arquitectura CTC.
- Latencia y throughput: no disponibles en la información proporcionada; la model card afirma que ofrece un throughput muy superior al de reconocedores basados en VLM.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| kraken-ppocrv6-small | ~3,24 M | 44 | Apache 2.0 | Variante intermedia de la familia PP-OCRv6 de kraken |
| kraken-ppocrv6-tiny | no disponible | 44 (misma familia) | Apache 2.0 | Menor precisión, mayor velocidad y menor huella de memoria |
| kraken-ppocrv6-medium | no disponible | 44 (misma familia) | Apache 2.0 | Mayor precisión en el conjunto de test, menor velocidad |
| Reconocedores basados en VLM | cientos de millones a miles de millones | variable | variable | Mayor riesgo de alucinación y menor throughput según la model card |

No se dispone de datos numéricos comparativos entre variantes ni con modelos de otros proyectos en la información proporcionada.

## Limitaciones y advertencias

- El corpus de entrenamiento está muy sesgado hacia unos pocos idiomas de altos recursos (inglés, francés, alemán, latín, neerlandés, francés medio); los idiomas con poco material real presentan tasas de error notablemente superiores y requerirán fine-tuning para uso práctico.
- Los idiomas cubiertos solo con datos sintéticos (armenio clásico, ge'ez) y, en menor medida, los que comparten escritura latina (irlandés, letón, lituano, rumano, serbio, esloveno) probablemente tengan precisión limitada en datos reales, ya que pangoline solo aproxima texto impreso moderno.
- No se normalizaron las convenciones de transcripción de las fuentes, por lo que la salida puede ser inconsistente, especialmente en manuscritos europeos de escritura latina que mezclan CATMuS y TRIDIS.
- El modelo puede resolver abreviaturas o expandir glifos de forma impredecible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los conjuntos de datos de entrenamiento, algunos de ellos privados y no redistribuibles.
- Al ser un reconocedor CTC determinista, no genera texto libre, pero puede producir errores sistemáticos en escrituras o tipografías poco representadas.
- No se han publicado datos de sesgo demográfico ni evaluaciones específicas por dominio más allá de las métricas globales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-small
- Lanzamiento canónico en Zenodo: https://doi.org/10.5281/zenodo.21788405
- Variantes relacionadas en Zenodo: https://doi.org/10.5281/zenodo.21788403 y https://doi.org/10.5281/zenodo.21788410
- Documentación de kraken: https://kraken.re
- Perfil del autor: https://orcid.org/0000-0001-9543-7827
- Conjunto EPARCHOS (griego antiguo): https://zenodo.org/records/4095301
