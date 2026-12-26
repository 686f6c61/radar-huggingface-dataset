# strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF

## Resumen

`strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF` es una cuantización en formato GGUF para llama.cpp del modelo de OCR y análisis de documentos `openbmb/MiniCPM-OCR-1.0`, publicada por terceros (usuario `strangelab`) a partir del modelo base de OpenBMB. El repositorio empaqueta un lector de texto en Q4_K_M y un proyector visual (mmproj) en mezcla Q5_K_M de menor tamaño que el proyector original, reduciendo el peso conjunto del modelo a 1.054.964.096 bytes (unos 1,05 GB) frente a los 1.430.124.352 bytes (1,43 GB) de la versión F16 de OpenBMB.

El modelo resuelve la transcripción local de documentos escaneados, con detección de texto y reconstrucción de tablas, sin requerir GPU de gran capacidad ni servicios en la nube. Su relevancia está en que permite OCR de calidad razonable (distancia de edición normalizada media de 1,11 % y 2,70 % en dos particiones de OmniDocBench) en hardware modesto mediante llama.cpp y un proyector visual compacto que ahorra unos 375 MB respecto al original.

El pipeline es `image-text-to-text`, con visión codificada por el proyector y salida textual, y soporta los idiomas chino (zh) e inglés (en). El repositorio contiene unos 752 millones de parámetros en pesos según metadatos del Hub. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal de visión a texto con codificador visual y proyector, según etiquetas `vision-encoder` y `mmproj`) |
| Parametros totales | 752.167.744 (metadatos de pesos del Hub) |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lector en Q4_K_M y proyector visual en Q5_K_M (este repositorio); también existen Q8_0 (mradermacher) y F16 (OpenBMB) como referencia |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con proyector mmproj (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `openbmb/MiniCPM-OCR-1.0` es un modelo multimodal de visión a texto especializado en OCR y análisis de documentos. El pipeline del Hub indica `image-text-to-text`, y las etiquetas del repositorio incluyen `vision-encoder`, `mmproj`, `document-parsing` y `table-recognition`, lo que indica una arquitectura con codificador visual separado del modelo de texto y un proyector multimodal que traduce las características visuales al espacio del modelo de lenguajes.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon métodos como RLHF o DPO. Tampoco se describe si la arquitectura de texto subyacente es un transformer denso u otra variante. La contribución de esta publicación concreta es la mezcla de cuantización: lector Q4_K_M junto con un proyector visual Q5_K_M más reducido, de 525.857.280 bytes (unos 526 MB) de visión, frente a los 901.017.536 bytes (unos 901 MB) del proyector F16 original de OpenBMB.

## Capacidades

- Transcripción de texto de imágenes escaneadas, con salida de texto ordenada.
- Reconocimiento de tablas y reconstrucción de su estructura (el benchmark mide "Exact table layouts").
- Análisis de documentos: las etiquetas incluyen `document-parsing` y `mmproj`.
- Pipeline `image-text-to-text` con interfaz conversacional, adecuado para preguntas sobre la imagen.
- Soporte multilingüe limitado a chino e inglés.
- Integración con llama.cpp y flujos basados en `mmproj` para procesado local de imágenes.
- No consta soporte de tool calling, agentes, visión en vídeo ni audio en la información disponible.

## Casos de uso

- Digitalización local de facturas y recibos escaneados: el modelo transcribe y reconstruye tablas sin enviar documentos a la nube, algo relevante por privacidad y por el tamaño reducido del paquete (1,05 GB combinados).
- Extracción de tablas de informes PDF rasterizados: los datos del autor muestran 24 de 24 celdas correctas sobre dos páginas de un informe del USGS (USGS 2026 Aluminum), lo que lo hace apto para pipelines de extracción documental con verificación posterior.
- Procesado de documentos en entornos sin GPU dedicada: al ejecutarse con llama.cpp y un proyector visual de unos 526 MB, puede desplegarse en portátiles o equipos de oficina.
- Integración en flujos Haystack o similares: el autor cita una prueba "Local PDF OCR via Haystack" con un lector compacto de 1,05 GB y 2 páginas ordenadas correctamente, 8 de 8 encabezados y 24 de 24 celdas.
- Extracción de texto de capturas de pantalla o documentos administrativos en inglés y chino, con volcado a texto plano o Markdown.
- Etiquetado de archivos escaneados en sistemas de gestión documental: la salida estructurada permite alimentar motores de búsqueda o bases de datos sin OCR comercial.
- Aplicaciones de asistencia a la lectura: el pipeline conversacional permite preguntar por el contenido de una imagen concreta.

## Benchmarks y rendimiento

Los resultados provienen del `model-index` declarado por el autor (no verificados). Se comparan tres cuantizaciones del lector sobre el mismo proyector en dos particiones de OmniDocBench.

| Partición | Métrica | Q5_K_M mix (este repo) | mradermacher Q8_0 | OpenBMB F16 |
|---|---|---|---|---|
| sample_first24 (24 regiones) | Bytes visión | 525.857.280 | 616.813.984 | 901.017.536 |
| sample_first24 | Bytes combinados | 1.054.964.096 | 1.145.920.800 | 1.430.124.352 |
| sample_first24 | Lecturas exactas (de 24) | 12 | 12 | 12 |
| sample_first24 | Distancia de edición media (%) | 1,1147 | 1,1322 | 1,0446 |
| sample_first24 | Tablas exactas (de 24) | 8 | 8 | 8 |
| sample_first24 | Salidas truncadas | 0 | 0 | 0 |
| sample_first24 | Tiempo de pasada (s) | 96,83 | 97,93 | 103,45 |
| sample_next48 (48 regiones) | Lecturas exactas (de 48) | 25 | 25 | 25 |
| sample_next48 | Distancia de edición media (%) | 2,7011 | 2,592 | 2,592 |
| sample_next48 | Tablas exactas (de 48) | 15 | 15 | 15 |
| sample_next48 | Salidas truncadas | 0 | 0 | 0 |
| sample_next48 | Tiempo de pasada (s) | 120,66 | 94,69 | 85,61 |

| Prueba | Métrica | Valor |
|---|---|---|
| PDF OCR local via Haystack (USGS 2026 Aluminum, 2 páginas) | Bytes lector+proyector compacto | 1.054.964.096 |
| PDF OCR local via Haystack | Bytes lector+proyector stock | 1.430.124.352 |
| PDF OCR local via Haystack | Bytes modelo de layout compartido | 136.837.160 |
| PDF OCR local via Haystack | Páginas ordenadas (de 2) | 2 |
| PDF OCR local via Haystack | Encabezados de referencia correctos (de 8) | 8 |
| PDF OCR local via Haystack | Celdas de referencia correctas (de 24) | 24 |
| PDF OCR local via Haystack | Páginas con salida idéntica (de 2) | 2 |

## Requisitos de hardware

- VRAM o memoria estimada para inferencia: el paquete combinado ocupa 1.054.964.096 bytes (unos 1,05 GB) en el repositorio; con estado de ejecución y KV cache se añade un sobre adicional no cuantificado, no detallado en la información disponible.
- GPU recomendadas: no disponible; el modelo está empaquetado para llama.cpp y funciona en CPU. Según los tiempos del autor (96,83 s en 24 regiones y 120,66 s en 48 regiones en una pasada), el rendimiento es de varios segundos por región en el entorno de prueba, que no se detalla.
- Cabe en GPU de consumo: no disponible la lista concreta, pero el tamaño de 1,05 GB lo sitúa en la categoría de tarjetas de 4 GB o menos si se usa offload parcial o total.
- Despliegue: llama.cpp (formato GGUF con mmproj), integración en Haystack (se cita en la ficha del autor), y potenciales envoltorios compatibles con GGUF como Ollama o LM Studio, aunque no se listan oficialmente.
- Latencia y throughput: los datos del autor son en segundos por pasada, sin especificar la GPU/CPU empleada ni los tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (Q4_K_M + mmproj Q5_K_M) | 752.167.744 (pesos) | No disponible | Apache 2.0 | GGUF | 1.054.964.096 bytes combinados |
| openbmb/MiniCPM-OCR-1.0 (F16) | 752.167.744 (pesos) | No disponible | Apache 2.0 | F16 / safetensors (no confirmado) | 1.430.124.352 bytes combinados |
| mradermacher Q8_0 | 752.167.744 (pesos) | No disponible | Apache 2.0 | GGUF | 1.145.920.800 bytes combinados |

No se dispone de datos comparativos con modelos rivales de OCR (por ejemplo, PaddleOCR, Tesseract o Donut) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como `verified: false`; deben tomarse como indicativos.
- El benchmark de OmniDocBench se ha ejecutado sobre particiones pequeñas (24 y 48 regiones) y no demuestra generalización a corpus amplios.
- La tasa de acierto exacto de lectura es 12/24 en `sample_first24` y 25/48 en `sample_next48`; aunque la distancia de edición media es baja, los errores exactos son frecuentes.
- La tasa de "tablas exactas" es de 8/24 y 15/48, por lo que la reconstrucción de tablas debe verificarse en producción.
- Idiomas limitados a chino e inglés; no hay datos de rendimiento en castellano ni en otros idiomas.
- No consta el contexto máximo, por lo que documentos largos pueden requerir fragmentación manual.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de uso del modelo base de OpenBMB deben verificarse antes de explotación.
- Es una cuantización publicada por un tercero (`strangelab`), no por OpenBMB; los resultados pueden variar respecto al modelo original y la integridad del paquete no está garantizada más allá del repositorio del Hub.
- Riesgo de alucinación en OCR: en documentos con mala resolución o tipografías complejas, el modelo puede generar texto plausible no presente en la imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/strangelab/MiniCPM-OCR-1.0-mmproj-Q5_K_M-GGUF
- Modelo base: openbmb/MiniCPM-OCR-1.0 (https://huggingface.co/openbmb/MiniCPM-OCR-1.0)
- Dataset de benchmark: opendatalab/OmniDocBench (https://huggingface.co/datasets/opendatalab/OmniDocBench)
- Documento de prueba PDF: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
