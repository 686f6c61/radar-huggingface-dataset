# temasictfic/citeparse-32m-int8

## Resumen

citeparse-32m-int8 es una versión cuantizada a INT8 del modelo hedwigai/citeparse-32m, un clasificador de tokens basado en ModernBERT de 32 millones de parámetros especializado en el análisis de referencias bibliográficas (citation parsing). Lo publica el usuario temasictfic y se distribuye en formato ONNX para inferencia rápida en CPU. El modelo etiqueta entidades BIO en referencias académicas: autores, editores, título, contenedor, editorial, fecha, volumen, número, páginas, DOI, URL, ISBN y otros identificadores.

La relevancia de esta versión radica en su cuantización dinámica INT8 con `QUInt8` y cuantización por canal, que reduce el tamaño del modelo de 122,47 MB (FP32) a 31,00 MB (4×) manteniendo un 98,91 % de acuerdo de tokens con el modelo original, con una latencia de 16,5 ms p50 en CPU de un solo hilo. Es una pieza de infraestructura para sistemas de verificación de bibliografía, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para token classification |
| Parametros totales | 32 millones (modelo base citeparse-32m) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico, QUInt8, cuantizacion por canal (per-channel) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (31,00 MB / 32.507.410 bytes) |

## Arquitectura y entrenamiento

El modelo base hedwigai/citeparse-32m es un ModernBERT de 32 millones de parámetros configurado para token classification con 16 tipos de entidad en formato BIO: AUTHOR, EDITOR, TITLE, CONTAINER, PUBLISHER, LOCATION, DATE, VOLUME, ISSUE, PAGES, DOI, URL, ISBN, EDITION, IDENTIFIER y NOTE. Esta versión no reentrena el modelo: aplica cuantización dinámica INT8 sobre el modelo ONNX FP32 mediante ONNX Runtime (`quant_pre_process` + `QuantType.QUInt8` con `per_channel=True`).

La model card documenta un hallazgo técnico relevante: ModernBERT presenta saturación U8S8 en x86 bajo `QuantType.QInt8` con firmado, lo que degrada el acuerdo de tokens al ~76,5 %. El uso de `QUInt8` sin firmar con cuantización por canal evita ese problema y mantiene el 98,91 % de acuerdo con FP32 (32.697 tokens evaluados sobre 500 referencias académicas reales). Se desconoce el proceso de entrenamiento del modelo base (datos, número de tokens, si hubo ajuste fino supervisado o datos sintéticos).

## Capacidades

- Etiquetado de entidades nombradas (NER) sobre referencias bibliográficas en 16 tipos BIO.
- Extracción estructurada de campos: autor, título, editorial, fecha, DOI, URL, ISBN, páginas, volumen, número, edición.
- Inferencia en CPU con latencia baja (16,5 ms p50, 27,5 ms p95 con 1 hilo).
- Ejecución en ONNX Runtime, sin dependencia de GPU.
- No es un modelo generativo: no produce texto, no razona ni hace tool calling.
- No dispone de modo de razonamiento ni capacidades multimodales.
- Capacidades multilingües: no disponibles (la model card no las documenta).

## Casos de uso

- Verificación de bibliografía en gestores de referencias: el modelo etiqueta cada campo de una referencia académica para compararla con la fuente original y detectar errores de cita. Es adecuado porque la tarea es de extracción estructurada, no generativa, y el coste por documento es mínimo en CPU.
- Normalización de bases de datos bibliográficas: procesar lotes de referencias de artículos para poblar campos DOI, ISBN, autor y fecha en un catálogo. La latencia de 16,5 ms por referencia permite procesar miles de entradas por minuto en un solo núcleo.
- Sistemas de control de plagas bibliográficas o citas fantasma: extraer DOI y título de cada referencia para cruzarlos con índices externos (Crossref, OpenAlex). El etiquetado BIO separa título de contenedor, lo que evita confusiones en la consulta.
- Integración en pipelines de edición científica: un editor o una revista puede validar automáticamente las referencias de un manuscrito antes de la revisión por pares, marcando campos ausentes o mal formados.
- Extracción de metadatos en repositorios institucionales: digitalización de PDFs con referencias escaneadas, donde el modelo recupera autor, año y editorial para indexar el documento.
- Preprocesado para motores de búsqueda académica: convertir referencias en bruto en registros estructurados que alimenten un índice de búsqueda por campo (autor, año, revista).
- Despliegue en entornos sin GPU: el formato ONNX INT8 de 31 MB cabe en cualquier servidor o incluso en dispositivos edge, lo que permite procesar referencias en una Raspberry Pi o en un contenedor ligero.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo de tokens FP32 vs INT8 | 98,91 % (32.697 tokens, 500 referencias reales) |
| Tamano ONNX INT8 | 31,00 MB (32.507.410 bytes) |
| Tamano FP32 de referencia | 122,47 MB |
| Reduccion de tamano | 4× |
| Latencia CPU p50 (1 hilo) | 16,5 ms |
| Latencia CPU p95 (1 hilo) | 27,5 ms |
| Acuerdo con QInt8 firmado (descartado) | ~76,5 % |
| Acuerdo de tokens con RoBERTa INT8 | ~2,6× más rápido que RoBERTa INT8 (latencia) |

No se han publicado resultados de benchmarks estándar (F1 por entidad, MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB (inferencia en CPU con ONNX Runtime; el modelo pesa 31 MB en INT8).
- GPU recomendadas: no son necesarias; el modelo está optimizado para CPU. Si se usa GPU, cualquier tarjeta con soporte ONNX Runtime sirve, pero no aporta ventaja significativa.
- Cabe en cualquier GPU consumer y en CPU de gama baja; también en dispositivos edge.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), con `quant_pre_process` ya aplicado en el artefacto. No se distribuye en GGUF, safetensors ni formatos de vLLM/Ollama/TGI.
- Latencia y throughput: 16,5 ms p50 y 27,5 ms p95 por referencia con 1 hilo; el throughput escala con núcleos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| citeparse-32m-int8 | 32 M | ONNX INT8 | 31 MB | Apache-2.0 | Cuantizado, CPU-first |
| hedwigai/citeparse-32m | 32 M | safetensors/ONNX FP32 | 122,47 MB | Apache-2.0 | Modelo base sin cuantizar |
| RoBERTa INT8 (referencia de la model card) | no disponible | ONNX INT8 | no disponible | no disponible | ~2,6× más lento según la model card |

No se dispone de comparativas con otros modelos de parsing de referencias (p. ej. SciBERT o modelos NER genéricos) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser un modelo entrenado sobre referencias académicas, puede tener sesgo hacia formatos de cita occidentales y en inglés.
- Riesgo de alucinación: no aplica en sentido generativo, pero el etiquetado puede fallar en referencias con formatos atípicos, idiomas no cubiertos o campos ausentes.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas soportados no están disponibles. El modelo base se entrenó presumiblemente con referencias en inglés, pero no se confirma.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; se hereda del modelo base.
- Caveat para producción: el acuerdo del 98,91 % con FP32 no equivale a precisión absoluta del etiquetado; no hay métricas F1 por entidad publicadas, por lo que conviene validar sobre el corpus propio antes de desplegar.
- La cuantización QUInt8 está optimizada para x86; en ARM el comportamiento puede diferir y no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temasictfic/citeparse-32m-int8
- Modelo base: https://huggingface.co/hedwigai/citeparse-32m
- Repositorio del proyecto que lo motivó (Atf-ı Memnu): https://github.com/temasictfic/ATF-I-MEMNU-NEV
