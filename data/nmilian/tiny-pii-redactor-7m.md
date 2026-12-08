# nmilian/tiny-pii-redactor-7m

## Resumen

tiny-pii-redactor-7m es un modelo de clasificación de tokens (token-classification) especializado en la detección y el redactado de información personal identificable (PII) en textos en inglés. Lo publica Nelson Milian bajo licencia MIT y deriva de kalyan-ks/ettin-17m-nemotron-pii, un modelo ModernBERT encoder-only de 16,89 millones de parámetros que se ha comprimido hasta 6,93 millones sin reentrenamiento ni pasos de gradiente.

La propuesta diferencial es el despliegue en CPU sin dependencias de Python: el modelo se distribuye en un formato cuantizado propio (.safetensors) empaquetado con un tokenizador compacto de unos 639 KB, y se ejecuta mediante una CLI en Rust construida sobre Candle. Detecta 55 tipos de entidad PII organizados en 107 etiquetas BIO, con un subconjunto de 35 entidades "core" activado por defecto.

Es relevante para pipelines de privacidad que necesitan anonimizar datos antes de enviarlos a modelos generativos, registrar logs o almacenar documentos, con un coste de memoria en ejecución de unos 53 MB y una latencia mediana de aproximadamente 37 ms por documento en una CPU de consumo (Ryzen 5 5600X, 4 hilos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder-only), 7 capas, atención global cada 3 capas |
| Parametros totales | 6.965.418 (6,93 M: 4,00 M backbone + 2,93 M embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 128 tokens; ventana de chunk por defecto de 1.024 tokens con solapamiento |
| Tipos de cuantizacion | INT8 por fila (variantes por defecto y lossless-9m); INT4 en embeddings + INT8 en cuerpo (variante ultra-5mb) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato cuantizado propio; no cargable con transformers.AutoModelForTokenClassification |

Otros datos técnicos: 4 cabezas de atención, hidden size de 256, intermediate size de 384 con activación GeGLU, vocabulario de 19.764 tokens (podado desde 50.368) y 107 etiquetas BIO correspondientes a 55 tipos de entidad.

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 7 capas con atención global aplicada cada tercera capa, 4 cabezas de atención y un bloque feed-forward de 384 unidades con GeGLU. La innovación principal no está en el entrenamiento, sino en la compresión: en el modelo base original, el 76,3 % de los parámetros (12,89 M de 16,89 M) residía en la tabla de embeddings, mientras que el backbone y la cabeza clasificadora solo sumaban 4,00 M. tiny-pii-redactor-7m conserva intactos el backbone transformer y las 107 filas del clasificador BIO, y comprime únicamente la tabla de embeddings, cuantizando los pesos para el almacenamiento.

No se ha realizado fine-tuning ni pasos de gradiente en el proceso de compresión. El modelo se entrena sobre el dataset nvidia/Nemotron-PII (documentos sintéticos en inglés) y las decisiones de compresión y decodificación se validaron sobre un conjunto separado. La cuantización solo reduce el tamaño de descarga: el cargador de referencia expande todos los tensores a f32 al arrancar, por lo que la memoria en ejecución y la latencia son prácticamente idénticas entre variantes cuantizadas.

## Capacidades

- Detección de PII con 107 etiquetas BIO que cubren 55 tipos de entidad (35 en el modo "core" por defecto): nombres, apellidos, SSN, fechas de nacimiento, correos electrónicos, direcciones IPv4, CVV, claves de API, entre otros.
- Salida de spans tipados con etiqueta, offsets en bytes y caracteres, y puntuación de confianza.
- Modos de redactado múltiples en la CLI: etiquetas tipadas (`[EMAIL]`), placeholders indexados reversibles (`<EMAIL_1>`), máscaras fijas o de longitud preservada, eliminación y salida JSON.
- Procesamiento de documentos de cualquier longitud: la CLI trocea entradas de más de 1.024 tokens con solapamiento de contexto.
- Ejecución local en CPU sin runtime de Python, mediante binario Rust sobre Candle.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo puramente discriminativo de etiquetado de tokens.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Anonimización previa a LLM: redactar PII de prompts y documentos antes de enviarlos a un modelo generativo externo, usando placeholders reversibles para poder restaurar los valores en la respuesta.
- Saneado de logs y telemetría: pasar por la CLI los registros de aplicación para enmascarar correos, IPs y credenciales antes de almacenarlos o enviarlos a un sistema de observabilidad.
- Cumplimiento de privacidad en pipelines de datos: integrar el binario como paso de preprocesado en ETL para cumplir requisitos de minimización de datos sobre textos en inglés.
- Enmascarado en atención al cliente: redactar conversaciones multi-turno antes de su revisión por analistas o de su uso en entrenamiento, con la ventana de 1.024 tokens por chunk y solapamiento para hilos largos.
- Protección de datos en herramientas de desarrollo: detectar claves de API, CVV y datos personales en fragmentos de código, issues o tickets antes de compartirlos.
- Despliegue en entornos air-gapped o de borde: al ejecutarse en CPU con ~53 MB de RSS y sin Python, encaja en contenedores ligeros, portátiles o servidores sin GPU.
- Preprocesado para auditoría de datasets: etiquetar y cuantificar la presencia de PII en corpus antes de su publicación o uso en entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 20.000 documentos sintéticos en inglés retenidos de nvidia/Nemotron-PII (test[10000:20000] con formatos de EE. UU. y test[60000:70000] con formatos internacionales). No verificados de forma independiente.

| Tarea | Metrica | Valor |
|---|---|---|
| Deteccion PII (35 entidades core) | Exact-Span Micro F1 | 96,76 |
| Deteccion PII (35 entidades core) | Precision | 96,92 |
| Deteccion PII (35 entidades core) | Recall | 96,60 |
| Deteccion PII (55 entidades) | Exact-Span Micro F1 | 92,56 |

Rendimiento de ejecución: latencia mediana de ~37 ms por documento en Ryzen 5 5600X con 4 hilos, y arranque en frío de ~60-70 ms. Memoria RSS de ~53 MB en la variante por defecto y ~61 MB en lossless-9m.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU.
- Memoria RAM: ~53 MB de RSS en la variante por defecto, ~61 MB en lossless-9m.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier equipo de consumo: la descarga por defecto pesa 6,69 MB más 639 KB de tokenizador; la variante ultra-5mb ocupa 5,44 MB.
- Opciones de despliegue: CLI en Rust sobre Candle incluida en el repositorio de GitHub (con releases binarios); no es compatible con vLLM, llama.cpp, Ollama ni TGI, y no se puede cargar con transformers.AutoModelForTokenClassification.
- Latencia y throughput: ~37 ms mediana por documento con 4 hilos; el throughput escala con el número de hilos de CPU disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 PII (Nemotron-PII) | Licencia | Ejecucion |
|---|---|---|---|---|---|
| tiny-pii-redactor-7m | 6,93 M | 128 (ventana) / 1.024 (chunk) | 96,76 (core-35) / 92,56 (all-55) | MIT | CPU, Rust/Candle |
| ettin-17m-nemotron-pii (base) | 16,89 M | No disponible | No disponible | No disponible | Requiere runtime Python/transformers |
| lossless-9m (variante incluida) | 9,06 M | 128 / 1.024 | No disponible en la informacion | MIT | CPU, Rust/Candle |
| ultra-5mb (variante incluida) | 6,93 M | 128 / 1.024 | No disponible en la informacion | MIT | CPU, Rust/Candle |

No se dispone de datos de benchmarks del modelo base ni de las variantes lossless-9m y ultra-5mb en la información proporcionada, por lo que no es posible comparar su precisión relativa más allá de la indicación del autor de que lossless-9m ofrece la mayor precisión.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni validado para otros idiomas, incluido el castellano.
- Datos sintéticos: los benchmarks proceden de un test sintético de Nemotron-PII y no han sido verificados de forma independiente; el rendimiento en texto real puede diferir.
- Ventana de atención de 128 tokens: los documentos largos dependen del troceado con solapamiento de la CLI, lo que puede partir entidades en los límites de chunk.
- Formato propietario: los pesos no se cargan con la API estándar de transformers, lo que limita la integración con ecosistemas Python y obliga a usar la CLI o el cargador de Candle.
- La cuantización no reduce la memoria en ejecución: todos los tensores se expanden a f32 al arrancar, por lo que el ahorro es solo de descarga y almacenamiento.
- Riesgo de falsos negativos en formatos de PII no representados en el dataset de entrenamiento (por ejemplo, documentos de identidad de países no cubiertos).
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; la validación legal corre a cargo del integrador.
- No detecta PII en imágenes, audio ni datos estructurados; se limita a texto plano UTF-8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nmilian/tiny-pii-redactor-7m
- Repositorio GitHub: https://github.com/nelsonmilian/tiny-pii-redactor
- Releases (binarios CLI): https://github.com/nelsonmilian/tiny-pii-redactor/releases
- Informe de experimentos: https://huggingface.co/nmilian/tiny-pii-redactor-7m/blob/main/docs/EXPERIMENT_REPORT.md
- Modelo base: https://huggingface.co/kalyan-ks/ettin-17m-nemotron-pii
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Candle (framework de inferencia): https://github.com/huggingface/candle
- Licencia: https://github.com/nelsonmilian/tiny-pii-redactor/blob/main/LICENSE
