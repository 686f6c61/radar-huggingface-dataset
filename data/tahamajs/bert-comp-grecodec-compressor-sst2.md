# tahamajs/bert-comp-grecodec-compressor-sst2

## Resumen

`bert-comp-grecodec-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para análisis de sentimiento en GLUE SST-2 y comprimido con el motor `grecodec_compressor` (familia `low_rank`) de la librería NeuralOps, desarrollada por tahamajs. El modelo reduce el tamaño físico del BERT base de 109,48 millones de parámetros a 35,17 millones (un 67,88 % menos, ratio de compresión de 3,113x) mediante compresión de bajo rango en el rango k=64, seguida de una fase de recuperación con LoRA de rango r=8.

El problema que aborda es el despliegue de clasificadores BERT en entornos con recursos limitados sin reentrenar desde cero: el checkpoint empaqueta los factores de bajo rango y los adaptadores LoRA ya integrados en el state dict, de modo que puede reconstruirse la topología comprimida y cargar los pesos directamente. Es relevante ahora porque forma parte de un zoo de compresores («compressor-zoo») con evaluación Pareto multi-rango (k=256, 128, 64 y 32) sobre la partición de validación de SST-2 (872 muestras).

El coste de la compresión es notable: frente a la línea base del profesor (91,63 % de exactitud en SST-2), el checkpoint final en k=64 alcanza un 75,57 %, una pérdida de paridad de -16,06 puntos porcentuales. El repositorio ocupa 0,1 GB y está publicado bajo licencia MIT, con idioma declarado inglés.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base comprimido (compresor de bajo rango `grecodec_compressor`) |
| Parámetros totales | 35.165.954 comprimidos (base original: 109.483.778; reducción del 67,88 %) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (la model card menciona factores de bajo rango y buffers de cuantización, sin detallar formatos numéricos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `pytorch_model.bin` (no hay safetensors ni GGUF en el repositorio) |

Otros datos del repositorio: rango de compresión k=64, ratio físico 3,113x, tamaño del repo 0,1 GB, 12 capas y dimensión oculta D=768 en la arquitectura base, `pipeline_tag` text-classification, librería `neuralops`, 32 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, D=768, 109,48 millones de parámetros), un encoder transformer bidireccional. Sobre esa base se aplica el compresor `grecodec_compressor` de NeuralOps, de la familia `low_rank`, en el rango k=64. La compresión reduce físicamente el número de parámetros a 35.165.954. Según la model card, el checkpoint serializa el state dict completo con los factores de bajo rango, los buffers de cuantización y los adaptadores de recuperación LoRA integrados.

El fine-tuning de clasificación se realizó sobre GLUE SST-2 (configuración `sst2`, dos etiquetas: negativo y positivo). La evaluación se llevó a cabo en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de 872 muestras. La política de NeuralOps aplica una recuperación LoRA (r=8, 50 pasos, lr=2e-4, presupuesto de 45 segundos) cuando la compresión zero-shot degrada la exactitud más de 2,0 puntos con una reducción superior a 1,10x. En k=64, la exactitud zero-shot fue del 51,38 % y la recuperada del 75,57 %. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de SST-2 ni si hubo RLHF o DPO (no aplicable a un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) con `BertForSequenceClassification` y `num_labels=2`.
- Generación de logits por secuencia para integrarse en pipelines de `text-classification` de Transformers.
- Inferencia comprimida con reconstrucción de la topología mediante `compress_model` y `load_surgeried_model` de NeuralOps.
- Carga directa desde el Hub con la API universal de NeuralOps (`load_surgeried_model`), que devuelve modelo y tokenizador.
- Evaluación multi-rango documentada (k=256, 128, 64, 32) con telemetría en `compression_summary.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo «thinking»: es un clasificador puro de dos clases.
- Capacidades multilingües: no disponibles; el vocabulario es `bert-base-uncased` y el idioma declarado es solo inglés.

## Casos de uso

- Análisis de sentimiento de reseñas en producción: clasificar reseñas de productos o comentarios de usuarios en positivo y negativo con un modelo de 35 millones de parámetros, adecuado para servicios de baja latencia en CPU o GPU modesta.
- Monitorización de redes sociales: procesar lotes de menciones o tuits en inglés para detectar polaridad negativa y activar alertas, aprovechando el tamaño reducido del checkpoint para desplegar varias instancias.
- Enrutamiento de tickets de soporte: usar la polaridad del texto como señal auxiliar para priorizar quejas o escalados en un sistema de atención al cliente.
- Filtrado previo en pipelines de datos: etiquetar grandes volúmenes de texto en inglés antes de alimentar modelos mayores, reduciendo coste computacional en la fase de cribado.
- Investigación en compresión de modelos: reproducir la evaluación Pareto multi-rango (k=256 a 32) y comparar la política de recuperación LoRA frente a otros compresores del zoo de NeuralOps.
- Docencia y experimentación: servir de ejemplo reproducible de compresión de bajo rango con reconstrucción de topología y carga de pesos comprimidos en entornos con una única GPU consumer.
- Prototipado en entornos con memoria limitada: ejecutar el modelo en GPUs de gama baja o incluso en CPU para pruebas de concepto que no requieran la precisión del BERT original.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en GLUE SST-2, partición de validación (872 muestras), medidos en NVIDIA GeForce RTX 3090:

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Exactitud zero-shot | Exactitud con LoRA | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,40 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 68,12 % (LoRA) | -23,51 % |
| 64 (checkpoint publicado) | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 75,57 % (LoRA) | -16,06 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,89 % | 72,36 % (LoRA) | -19,27 % |

Línea base del profesor (`bert-base-uncased` afinado en SST-2): 91,63 % de exactitud. El checkpoint empaquetado en el repositorio es el de k=64 con 75,57 % de exactitud.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,1 GB (repositorio completo); con 35,17 millones de parámetros en fp32 serían unos 141 MB de pesos, y la VRAM total con activaciones es muy reducida (no se publica una cifra concreta).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), sobredimensionada para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: PyTorch con Transformers reconstruyendo la topología vía NeuralOps (`compress_model`), carga directa con `load_surgeried_model` de `neuralops.hub`, y servicio mediante `text-classification` de Transformers/Hugging Face. No hay pesos GGUF publicados, por lo que llama.cpp y Ollama no funcionan sin conversión propia. vLLM y TGI no están documentados para este formato comprimido.
- Latencia y throughput: no disponible en la información proporcionada. La política de recuperación LoRA menciona un presupuesto de 45 segundos para 50 pasos de entrenamiento en RTX 3090, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-grecodec-compressor-sst2` (este modelo) | 35,17 M comprimidos (3,11x sobre BERT base) | no disponible | 75,57 % | MIT | Hugging Face Hub |
| `bert-base-uncased` (profesor en la model card) | 109,48 M | 512 (según arquitectura BERT estándar) | 91,63 % | Apache 2.0 | Hugging Face Hub |
| Mismo compresor en otros rangos (k=128, k=32) | 45,78 M / 29,86 M | no disponible | 68,12 % / 72,36 % | MIT | Mismo repositorio |
| Otros clasificadores SST-2 del catálogo | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativa resumida: frente al profesor, el checkpoint publicado ofrece un 67,9 % menos de parámetros a cambio de 16,06 puntos de exactitud. Dentro de la propia familia, k=64 es el punto Pareto de mayor exactitud (75,57 %) por delante de k=32 (72,36 %) y k=128 (68,12 %), con una compresión de 3,11x frente a 2,39x de k=128. No se dispone de datos comparativos con otros modelos externos comprimidos en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de exactitud significativa: 75,57 % frente al 91,63 % del profesor (-16,06 puntos). No es apto para escenarios donde se exija precisión cercana a BERT base.
- Resultados no verificados: el `model-index` marca la métrica como `verified: false`; la exactitud procede del autor.
- Confusión en la tabla del autor: en k=256 la exactitud con LoRA (50,92 %) es inferior a la zero-shot (59,40 %), lo que sugiere que la recuperación LoRA no siempre mejora; conviene validar la integración antes de confiar en la política de «healing».
- Alucinación y sesgos: al ser un clasificador binario, no genera texto, pero hereda los sesgos del corpus SST-2 y del vocabulario `bert-base-uncased`; dominios fuera de reseñas (sarcasmo, negaciones complejas, jerga técnica) pueden degradar la precisión.
- Idioma: solo inglés. El tokenizador `uncased` no es adecuado para otros idiomas.
- Contexto: no se detalla la longitud máxima; la arquitectura BERT estándar está limitada a 512 tokens, por lo que textos largos requerirán truncado.
- Formato de pesos: solo `pytorch_model.bin` (pickle) sin safetensors ni GGUF; requiere la librería NeuralOps y seguir los pasos de reconstrucción (`compress_model` + `load_state_dict(strict=False)`), lo que añade dependencias no estándar.
- Licencia MIT: permisiva para uso comercial, pero el código base de NeuralOps y la implementación del compresor deben revisarse por separado en el repositorio del proyecto.
- Caveat de producción: al usar `strict=False` en la carga, posibles desajustes de claves se ignoran silenciosamente; conviene comprobar el número de pesos cargados.
- La model card citada aparece truncada en la información disponible (se corta en la sección de la API universal de NeuralOps), por lo que pueden faltar advertencias adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-grecodec-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/grecodec_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
