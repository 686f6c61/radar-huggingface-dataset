# ruedtim/kraken-zh-kanzlei-v3

## Resumen

kraken-zh-kanzlei-v3 es un modelo de reconocimiento de texto manuscrito (HTR) desarrollado por ruedtim (Staatsarchiv des Kantons Zürich) para leer las manos de la cancillería de Zúrich entre circa 1450 y 1550. Resuelve el problema de transcribir documentos históricos manuscritos del Archivo Estatal de Zúrich, en particular el volumen StAZH B VIII 87 (Abschiede, c. 1510–1530) y volúmenes similares. Es relevante porque alcanza un error de caracteres (CER) del 2,8 % en líneas aleatorias verificadas del volumen objetivo, frente al 9,58 % del modelo base PP-OCRv6.

El modelo está afinado en tres rondas a partir de PP-OCRv6 (medium), un reconocedor multilingüe de texto manuscrito e impreso, con pseudoetiquetas generadas del propio volumen B VIII 87 en las rondas posteriores. No es un modelo generativo sino un reconocedor de líneas: la entrada es una página y la segmentación de líneas la realiza kraken junto con el reconocedor. El repositorio ocupa 0,1 GB.

Se publica con licencia MIT para la contribución propia (ajuste fino, model card y metadata), mientras que los pesos derivan de PP-OCRv6 bajo Apache-2.0, cuyos términos se aplican a lo derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de líneas kraken (`PPOCRv6Model`, medium), altura de línea 96 px, normalización NFD |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto, entrada por línea) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | MIT para el repositorio; Apache-2.0 para los pesos derivados de PP-OCRv6 |
| Formato de pesos | safetensors (`kraken-zh-kanzlei-v3.safetensors`, kraken >= 7.1) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas basado en kraken 7.1.1 con el modelo `PPOCRv6Model` (medium), realizado mediante ajuste fino en tres rondas: de PP-OCRv6 (medium) se pasa a `kraken-zh-kanzlei-v1`, luego a `ruedtim/kraken-zh-kanzlei-v2` y finalmente a esta versión v3. La segmentación de líneas se realiza con el modelo de segmentación general para impreso y manuscrito (Apache-2.0) y el reconocedor lee cada línea a lo largo de su línea base.

El entrenamiento de la ronda 3 duró 2 épocas desde v2 con todos los orígenes mezclados: 284 líneas de A 62 (peso x3), 4.298 líneas de QZH realineadas, 4.245 líneas de Rats- und Richtebücher XV–XVI, 3.582 líneas de Ratsmanuale del siglo XVI, 15.469 líneas de SSRQ ZH 1425–1560 y 10.007 pseudoetiquetas de B VIII 87. Las pseudoetiquetas son líneas donde kraken v2, TrOCR-large v2 y el modelo Bullinger se desvían como máximo un 8 % de la lectura del conjunto. Hiperparámetros destacados: tasa de aprendizaje 5e-5, warmup 200, schedule coseno (cos-max 2, cos-min-lr 1e-6), acumulación de gradientes 2, resize union. La precisión de validación por época fue 93,03 % y 93,10 % sobre 75 páginas reservadas. El entrenamiento se realizó el 2026-10-07 en una Apple M2 Max (GPU de 38 núcleos, 64 GB) en unas 3,5 horas.

## Capacidades

- Reconocimiento de texto manuscrito histórico en alemán (manos de la cancillería de Zúrich, c. 1450–1550).
- Segmentación de páginas completa: kraken detecta las líneas y el reconocedor las lee a lo largo de la línea base.
- Lectura de páginas completas; el rendimiento cae en recortes rectangulares de líneas pre-segmentadas (14,96 % CER leniente frente a ~6 % de modelos TrOCR).
- Salida de texto alineado por línea, apto para transcripción masiva de documentos de archivo.
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión general ni modo de razonamiento.
- Evaluado con métricas CER en modo leniente (normaliza convenciones de transcripción) y estricto (texto NFC).

## Casos de uso

- Digitalización masiva de actas y expedientes del Archivo Estatal de Zúrich: con el 2,8 % de CER leniente en B VIII 87, permite transcribir cientos de páginas de Abschiede c. 1510–1530 con revisión humana acotada.
- Proyectos de edición crítica de fuentes medievales y modernas: el modelo lee a lo largo de la línea base y produce texto alineado por línea, adecuado para cotejar contra ediciones impresas (QZH, SSRQ ZH).
- Búsqueda y acceso en corpus de archivo: transcripciones con error de caracteres del orden del 3–5 % permiten recuperación full-text aproximada sobre fondos que antes solo eran consultables en sala.
- Colaboración entre archivos y humanidades digitales: el pipeline kraken es reproducible y de código abierto, lo que facilita integrar el modelo en flujos de trabajo compartidos con el museo o la universidad.
- Adaptación a nuevos volúmenes de la misma tipografía y época: el modelo sirve como punto de partida para ajuste fino adicional sobre nuevos fondos con las herramientas de kraken.
- Investigación paleográfica cuantitativa: el CER por tipo de mano y documento (A 62, QZH, SSRQ) permite comparar la dificultad de lectura entre series documentales.
- Revisión asistida en pipelines de OCR: al ser una lectura rápida y determinista de líneas, puede combinarse con otros reconocedores (TrOCR, Bullinger) en esquemas de consenso o ensemble.

## Benchmarks y rendimiento

CEP (character error rate) en conjuntos de prueba, en modo leniente y estricto:

| Conjunto de prueba | Líneas | Leniente | Estricto |
|---|---|---|---|
| B VIII 87, líneas aleatorias verificadas por una persona | 121 | 2,8 % (2,2–3,5) | 3,7 % |
| B VIII 87, lecturas de referencia | 111 | 4,93 % | 10,96 % |
| A 62, páginas 2r y 5v | 73 | 3,03 % | 4,35 % |
| QZH, piezas 061, 084, 100 | 193 | 2,91 % | 6,31 % |
| SSRQ ZH, 11 documentos 1465–1530 | 527 | 4,86 % | 6,63 % |

Comparación con el modelo base PP-OCRv6 (leniente): 9,58 % en B VIII 87 referencia, 4,92 % en A 62, 6,05 % en QZH y 8,13 % en SSRQ. La versión v2 está en `ruedtim/kraken-zh-kanzlei-v2`.

Advertencia de solapamiento: 81 de las 121 líneas aleatorias también estaban en entrenamiento como pseudoetiquetas (texto de lectura automática), con correcciones humanas solo para evaluación; el CER leniente es 1,8 % en esas 81 líneas y 4,7 % en las otras 40. Las cifras del 2,8 % describen el volumen al que el modelo está adaptado; en un volumen nuevo cabe esperar un CER mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,1 GB.
- GPU recomendadas: no hay recomendaciones específicas; el entrenamiento se hizo en Apple M2 Max (GPU de 38 núcleos, 64 GB) en 3,5 horas.
- Inferencia: kraken >= 7.1 con Python; funciona en CPU y en GPU; requisito de `pip install "kraken>=7.1"`.
- Opciones de despliegue: línea de comandos kraken (`kraken -i page.jpg page.txt segment -bl ocr -m <ruta>`); pesos accesibles con `huggingface_hub.hf_hub_download`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | CER leniente relevante | Licencia | Disponibilidad |
|---|---|---|---|---|
| kraken-zh-kanzlei-v3 (este) | HTR kraken, PPOCRv6 medium | 2,8 % B VIII 87 aleatorio; 4,93 % referencia; 3,03 % A 62; 2,91 % QZH; 4,86 % SSRQ | MIT (repo) + Apache-2.0 (pesos base) | Hugging Face, kraken >= 7.1 |
| PP-OCRv6 (medium) | Reconocedor multilingüe base | 9,58 % B VIII 87 ref.; 4,92 % A 62; 6,05 % QZH; 8,13 % SSRQ | Apache-2.0 | Zenodo, DOI 10.5281/zenodo.21788410 |
| kraken-zh-kanzlei-v2 | Versión anterior del mismo proyecto | no disponible en los datos dados (referida en la model card) | MIT | Hugging Face `ruedtim/kraken-zh-kanzlei-v2` |
| TrOCR (referencia en líneas pre-recortadas) | HTR de línea | ~6 % en líneas pre-recortadas (comparativa cualitativa) | no disponible | no disponible |

## Limitaciones y advertencias

- El CER del 2,8 % es optimista: 81 de las 121 líneas aleatorias estaban en entrenamiento como pseudoetiquetas (1,8 % en ellas frente a 4,7 % en las 40 restantes), y la persona que verificó vio la propuesta del modelo; además, se saltaron 24 de las primeras 149 líneas (números aislados, recortes vacíos, manos posteriores). En un volumen nuevo, esperar un CER mayor.
- La evaluación en KZH y SSRQ compara texto de edición alineado a las líneas; las convenciones de edición elevan las cifras estrictas.
- El modelo solo reconoce alemán y está adaptado a manos de la cancillería de Zúrich, c. 1450–1550; otra caligrafía, época o idioma requiere reentrenamiento.
- El rendimiento cae en recortes rectangulares de líneas pre-segmentadas (14,96 % leniente) frente a páginas completas segmentadas por kraken.
- Licencia: MIT cubre la contribución propia del repositorio; los pesos derivan de PP-OCRv6 (Apache-2.0) y sus términos se aplican a lo derivado. Una copia está en `LICENSE-Apache-2.0`.
- Riesgo de alucinación propio de modelos de lectura: el modelo puede emitir caracteres o palabras inexistentes en pasajes degradados; se recomienda revisión humana.
- Sesgos documentados: no hay análisis de sesgos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ruedtim/kraken-zh-kanzlei-v3
- Versión anterior: https://huggingface.co/ruedtim/kraken-zh-kanzlei-v2
- Dataset Ratsmanuale: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Modelo de segmentación general: https://doi.org/10.5281/zenodo.22879549
- Base PP-OCRv6: https://doi.org/10.5281/zenodo.21788410
- Dataset Rats- und Richtebücher: `dh-unibe/image-text_rats-und-richtebuecher_xv-xvi`
