# tahamajs/bert-comp-dobi-svd-sst2

## Resumen

`bert-comp-dobi-svd-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) comprimido mediante la técnica `dobi_svd` del proyecto NeuralOps, desarrollado por el usuario `tahamajs`. El modelo parte de un BERT-Base afinado en GLUE SST-2 (clasificación de sentimiento en inglés) con una precisión de referencia del 91,63 %, y se le aplica una compresión SVD física de rango `k=64` que reduce los parámetros de 109,48 M a 35,17 M (ratio de compresión 3,11x, -67,9 %), seguida de un proceso de "LoRA healing" para recuperar parte de la precisión perdida.

El resultado es un clasificador binario de sentimiento (0 = negativo, 1 = positivo) de 67,2 MB de pesos, con una precisión de validación en GLUE SST-2 del 64,22 %, lo que supone una caída de 27,41 puntos respecto al profesor original. Es relevante como ejemplo reproducible de compresión agresiva de modelos transformer con recuperación mediante LoRA de bajo rango, útil para estudiar el compromiso entre tamaño y rendimiento en despliegues con recursos limitados.

La ficha se basa únicamente en la información publicada en la model card y los metadatos del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder), 12 capas, dimensión oculta 768 |
| Parametros totales | 35.170.562 (comprimido; original 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, no se especifica en la ficha) |
| Tipos de cuantizacion | no disponible (compresión SVD de rango k=64, no cuantización) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets del tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo es un BERT-Base estándar (`bert-base-uncased`, 12 capas, 768 dimensiones ocultas) afinado previamente en GLUE SST-2 por el autor del modelo base. Sobre ese checkpoint se aplica el compresor `dobi_svd` (familia `svd`, clase `dobi_factory`) del registro `COMPRESSOR_REGISTRY` de NeuralOps, que realiza una descomposición en valores singulares de las matrices de peso para reducir su rango a `k=64`. La compresión es física: el checkpoint serializado contiene los factores de bajo rango ya integrados, no una máscara.

Tras la compresión, el pipeline aplica "LoRA healing" con adaptadores de rango `r=8`, 50 pasos de entrenamiento y tasa de aprendizaje `2e-4` en un presupuesto de 45 segundos. La model card indica que esta recuperación se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. El autor reporta evaluaciones multi-rango (k = 256, 128, 64, 32) sobre el split de validación de GLUE SST-2 (872 muestras) ejecutadas en una NVIDIA GeForce RTX 3090 de 24 GB. No se proporcionan detalles sobre el dataset de entrenamiento del modelo base original ni sobre el proceso de afinado previo a la compresión.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre texto de una sola frase o párrafo corto.
- Generación de logits y predicción de clase mediante `BertForSequenceClassification`.
- Integración con el ecosistema NeuralOps mediante `load_surgeried_model` para carga directa desde el Hub.
- Reconstrucción del modelo comprimido a partir del checkpoint serializado usando `compress_model` con `method: "dobi_svd"` y `rank: 64`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión, audio ni modo de pensamiento: es un clasificador de secuencia, no un modelo generativo.
- Capacidad multilingüe limitada al inglés (tokenizer `bert-base-uncased`).

## Casos de uso

- Análisis de sentimiento en reseñas de productos o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria directamente desde los logits, adecuado para pipelines de moderación o monitorización de opiniones donde el coste computacional importa más que la precisión máxima.
- Clasificación de tuits o mensajes cortos en tiempo real: con 35 M de parámetros y 67,2 MB de pesos, cabe en CPU y permite procesar lotes grandes con baja latencia en entornos sin GPU.
- Prototipado de pipelines de compresión de modelos: sirve como referencia reproducible para comparar el efecto de distintos rangos SVD (k = 256, 128, 64, 32) sobre la precisión en una tarea estándar como SST-2.
- Investigación sobre LoRA healing: el repositorio incluye `compression_summary.json` con telemetría de todos los rangos evaluados, útil para estudiar cuándo y cómo la recuperación con LoRA compensa la pérdida de precisión por compresión.
- Despliegue en dispositivos edge o entornos con memoria restringida: al ocupar menos de 100 MB en disco y ~35 M de parámetros, puede ejecutarse en Raspberry Pi o contenedores ligeros para clasificación de sentimiento offline.
- Filtrado previo en pipelines de datos: como clasificador rápido y barato, puede usarse para etiquetar o descartar grandes volúmenes de texto antes de pasarlos a un modelo más grande y costoso.
- Benchmark de referencia en estudios de compresión: el checkpoint permite reproducir la comparativa multi-rango del autor y validar implementaciones de SVD sobre transformers.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo / variante | Dataset | Metrica | Valor |
|---|---|---|---|
| `bert-comp-dobi-svd-sst2` (k=64, LoRA healing) | GLUE SST-2 (validación) | Accuracy | 64,22 % |
| Profesor `bert-base-uncased` afinado en SST-2 | GLUE SST-2 | Accuracy | 91,63 % |
| Variante k=256 (LoRA) | GLUE SST-2 (validación) | Accuracy | 50,92 % |
| Variante k=128 (LoRA) | GLUE SST-2 (validación) | Accuracy | 50,92 % |
| Variante k=32 (LoRA) | GLUE SST-2 (validación) | Accuracy | 65,83 % |
| Variante k=64 zero-shot | GLUE SST-2 (validación) | Accuracy | 51,38 % |

La model card también reporta ratios de compresión y recuentos de parámetros por rango: k=256 y k=128 con 45.792.002 parámetros (-58,2 %, ratio 2,39x); k=64 con 35.170.562 parámetros (-67,9 %, ratio 3,11x); k=32 con 29.859.842 parámetros (-72,7 %, ratio 3,67x). La evaluación se realizó sobre 872 muestras de validación en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~140 MB para 35 M de parámetros) y ~70 MB en FP16; el checkpoint en disco ocupa 67,2 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; el autor evaluó en una RTX 3090 de 24 GB, pero el modelo no necesita ni una fracción de esa memoria.
- Cabe en GPU consumer y en CPU: al ser un BERT-Base comprimido, puede ejecutarse en CPU sin problemas para lotes pequeños y en GPUs de gama baja o integradas.
- Opciones de despliegue: el flujo documentado usa `transformers` + `neuralops` (reconstrucción del modelo con `compress_model` y carga del `pytorch_model.bin`). No se documentan exportaciones a GGUF, ONNX ni compatibilidad con vLLM, Ollama o TGI; al ser un clasificador de secuencia y no un modelo generativo, las herramientas de serving de LLM no aplican directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-dobi-svd-sst2` (este) | 35,17 M | no disponible | 64,22 % | MIT | Hugging Face (87 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | 512 tokens (estándar BERT) | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| Variante k=32 del mismo zoo | 29,86 M | no disponible | 65,83 % | MIT | No publicada como repo separado en la información disponible |
| DistilBERT-base-uncased | ~66 M | 512 tokens (estándar) | no disponible en la información | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con el profesor original: este checkpoint sacrifica 27,41 puntos de precisión a cambio de una reducción del 67,9 % en parámetros y un tamaño de 67,2 MB. La variante k=32 del mismo zoo obtiene una precisión ligeramente superior (65,83 %) con aún menos parámetros, aunque no se indica que esté publicada como repositorio independiente.

## Limitaciones y advertencias

- Caída de precisión severa: 64,22 % frente al 91,63 % del profesor original (-27,41 puntos), lo que limita su uso en producción donde se requiera alta fiabilidad.
- El resultado de 64,22 % está marcado como `verified: false` en el `model-index`; no ha sido verificado de forma independiente.
- Solo inglés: el tokenizer y el modelo base están entrenados para `bert-base-uncased` y no se documenta soporte multilingüe.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto al de SST-2 (reseñas de películas).
- Restricción de licencia: MIT permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; conviene revisar la compatibilidad en despliegues comerciales.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida con `compress_model` antes de cargar el state dict; no es un checkpoint estándar de `transformers` cargable directamente con `from_pretrained`.
- La evaluación se realizó sobre solo 872 muestras de validación, lo que introduce incertidumbre estadística en las cifras reportadas.
- No se documentan detalles sobre sesgos del modelo base ni sobre el proceso de afinado original en SST-2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/bert-comp-dobi-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación del compresor `dobi_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/dobi_svd.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
