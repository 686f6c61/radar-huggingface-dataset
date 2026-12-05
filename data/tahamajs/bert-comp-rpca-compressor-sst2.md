# tahamajs/bert-comp-rpca-compressor-sst2

## Resumen

`bert-comp-rpca-compressor-sst2` es un checkpoint comprimido y posteriormente "curado" mediante LoRA del modelo `google-bert/bert-base-uncased`, ajustado para clasificación de sentimiento en GLUE SST-2. Lo publica el autor tahamajs dentro de su proyecto NeuralOps, una librería de compresión de modelos que agrupa distintos motores de reducción de parámetros bajo una misma API. El modelo no introduce una arquitectura nueva: es un BERT-Base estándar (12 capas, dimensión oculta 768, 109,48 M de parámetros) al que se le ha aplicado el compresor `rpca_compressor`, basado en descomposición Robust PCA (W = L + S) con factorización SVD de la componente de bajo rango.

La relevancia de esta ficha no está en el rendimiento absoluto, sino en su valor como artefacto de referencia para estudiar técnicas de compresión. El checkpoint empaquetado corresponde al rango k=128, que reduce el modelo a 45,79 M de parámetros (-58,17 %, ratio físico 2,391x) y alcanza un 72,71 % de accuracy en la partición de validación de SST-2, frente al 91,63 % del modelo profesor original. El autor documenta además una evaluación multi-rango (k=256, 128, 64 y 32) con y sin curación LoRA, lo que permite analizar el compromiso entre ratio de compresión y degradación de accuracy.

Se trata, por tanto, de un modelo pequeño (0,1 GB de repositorio), monolingüe en inglés, con licencia MIT y pensado para experimentación en compresión de modelos más que para despliegue en producción de clasificación de sentimiento de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta 768), comprimido con RPCACompressor (descomposición Robust PCA + SVD de bajo rango) y curación LoRA r=8 |
| Parametros totales | 45.792.002 (modelo comprimido empaquetado, k=128); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo base BERT-Base admite 512 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantizacion | no disponible (la model card menciona "quantization buffers" en el state dict, sin especificar formatos) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

La arquitectura de partida es BERT-Base uncased: un transformer encoder con 12 capas, 768 dimensiones ocultas y 109.483.778 parámetros, preentrenado por Google y ajustado posteriormente en GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese modelo se aplica el motor `RPCACompressor` de NeuralOps, que descompone cada matriz de pesos W en una componente de bajo rango L y una componente dispersa S (Robust PCA), factorizando L mediante una capa SVDLinear. El resultado es una topología comprimida en la que los pesos se almacenan como factores de bajo rango en lugar de matrices densas.

El checkpoint empaquetado usa rango k=128, que da lugar a 45.792.002 parámetros y un ratio de compresión físico de 2,391x (-58,17 %). Según la model card, cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica una curación LoRA dirigida con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos. En el caso de k=128, la accuracy zero-shot fue del 52,87 % y tras la curación LoRA subió al 72,71 %. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de SST-2 (872 muestras). No se detalla en la información disponible la composición del dataset de ajuste más allá de GLUE SST-2, ni si hubo RLHF o DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos tipo SST-2.
- Inferencia estándar de `BertForSequenceClassification` una vez reconstruida la topología comprimida y cargado el state dict.
- Reconstrucción programática mediante `compress_model` de NeuralOps con el método `rpca_compressor` y rango 128.
- Carga unificada a través de la API `load_surgeried_model` del Hub de NeuralOps (modelo y tokenizer en una sola llamada).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés (vocabulario `bert-base-uncased`).
- Sirve como referencia reproducible para estudiar el efecto de la compresión de bajo rango con y sin curación LoRA.

## Casos de uso

- Investigación en compresión de modelos: permite reproducir el pipeline completo (compresión RPCA a k=128, evaluación zero-shot, curación LoRA de 50 pasos) y comparar la curva de Pareto publicada frente a otros compresores de NeuralOps.
- Docencia y formación técnica: útil para explicar en un curso cómo Robust PCA descompone matrices de pesos y cómo una curación LoRA breve recupera parte de la accuracy perdida, con cifras concretas (52,87 % → 72,71 %).
- Prototipado rápido de clasificadores de sentimiento de baja exigencia: con 87,5 MB de pesos y 45,79 M de parámetros, se puede desplegar en entornos con recursos muy limitados donde un BERT completo no cabría.
- Pruebas de integración de la librería NeuralOps: el repositorio incluye `compression_summary.json` con telemetría de los rangos 256, 128, 64 y 32, lo que facilita validar la API `load_surgeried_model` y el registro `COMPRESSOR_REGISTRY`.
- Benchmarking interno de pipelines de compresión: sirve como línea base comprimida contra la que medir otros métodos (cuantización, poda, destilación) sobre la misma tarea y dataset.
- Análisis de degradación por rango: los datos multi-rango permiten estudiar empíricamente qué rango k ofrece el mejor compromiso entre tamaño y accuracy para una tarea concreta, antes de aplicar la técnica a modelos mayores.
- Filtrado de reseñas a gran escala en entornos con presupuesto de cómputo ajustado: aceptable si se tolera una accuracy en torno al 72 %, muy por debajo del profesor.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo / configuración | Ratio físico | Parámetros (reducción) | Accuracy zero-shot | Accuracy con LoRA | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (bert-base-uncased SST-2) | 1,00x | 109.483.778 | 91,63 % | — | — |
| k=256 | 1,63x | 67.034.882 (-38,8 %) | 59,75 % | 50,92 % | -40,71 % |
| k=128 (empaquetado) | 2,39x | 45.792.002 (-58,2 %) | 52,87 % | 72,71 % | -18,92 % |
| k=64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 49,08 % | -42,55 % |
| k=32 | 3,67x | 29.859.842 (-72,7 %) | 49,43 % | 66,74 % | -24,89 % |

Evaluación sobre GLUE SST-2, partición de validación (872 muestras), en una RTX 3090 de 24 GB. El resultado de accuracy 72,71 % figura en el model-index como no verificado.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 45,79 M de parámetros en fp32 el modelo ocupa aproximadamente 0,18 GB de pesos, y el repositorio completo pesa 0,1 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3090 (la usada por el autor para la evaluación), así como GTX 1660, RTX 3060, RTX 4060 o superiores; también funciona en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El flujo previsto es PyTorch + Transformers + NeuralOps, reconstruyendo la topología con `compress_model` y cargando el state dict con `strict=False`.
- Latencia y throughput: no disponibles en la información proporcionada. El presupuesto de curación LoRA es de 45 segundos por rango, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-rpca-compressor-sst2 (k=128) | 45,79 M | no disponible | 72,71 % | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor ajustado) | 109,48 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased (referencia de destilación) | 66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con DistilBERT se incluye por proximidad de tamaño (66 M frente a 45,79 M), pero no se dispone de su accuracy SST-2 en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento rigurosa. No se han identificado en la información disponible otros checkpoints comprimidos con RPCA directamente comparables.

## Limitaciones y advertencias

- Degradación notable de accuracy: 72,71 % frente al 91,63 % del profesor, una pérdida de 18,92 puntos porcentuales. No es adecuado para producción donde se exija calidad cercana al estado del arte.
- Comportamiento no monótono en la curación LoRA: k=256 y k=64 empeoran tras el healing (59,75 % → 50,92 % y 51,38 % → 49,08 %), lo que sugiere que el procedimiento de recuperación no es estable entre rangos y debe validarse caso por caso.
- Solo inglés: el vocabulario y el ajuste están limitados a inglés; no se debe esperar un rendimiento aceptable en castellano u otros idiomas.
- Riesgo de alucinación y sesgos: al ser un clasificador binario de sentimiento, el riesgo se manifiesta como clasificaciones erróneas sistemáticas; no se documentan análisis de sesgo en la model card.
- Licencia MIT: permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0, por lo que conviene revisar ambas licencias antes de un despliegue comercial.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida con `compress_model` y cargar el state dict con `strict=False`; no es un checkpoint cargable directamente con `from_pretrained` estándar de Transformers.
- Resultados no verificados: la accuracy del model-index figura como `verified: false` y la evaluación se limita a 872 muestras de validación.
- Fecha de creación futura en los metadatos (2026-11-10), lo que conviene tener en cuenta al citar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-rpca-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor RPCA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/rpca_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
