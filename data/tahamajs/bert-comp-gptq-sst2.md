# tahamajs/bert-comp-gptq-sst2

## Resumen

bert-comp-gptq-sst2 es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente procesado con el motor de cuantización GPTQ de la librería NeuralOps. Lo publica el usuario tahamajs dentro del proyecto NeuralOps Compressor Zoo, un banco de pruebas de técnicas de compresión de modelos (cuantización, low-rank, LoRA healing) evaluadas sobre tareas downstream concretas. El modelo resuelve una tarea acotada: clasificación binaria de sentimiento (negativo/positivo) en inglés, con 2 etiquetas de salida.

La relevancia de esta ficha no está en el rendimiento bruto, sino en su valor como referencia metodológica: documenta de forma explícita el pipeline de compresión (GPTQ con soporte de compressed-tensors), la evaluación Pareto multi-rango (k=256, 128, 64, 32) y la política de "LoRA healing" con presupuesto de 45 segundos. En este checkpoint concreto el ratio de compresión físico es 1.00x, es decir, no se ha reducido el número de parámetros (109.483.778, idéntico al modelo base), y la precisión final en validación SST-2 es 90,48% frente al 91,63% del profesor.

Arquitectónicamente es un transformer encoder estándar de 12 capas y dimensión oculta 768, con 109,48 M de parámetros, contexto máximo de 512 tokens y vocabulario WordPiece en minúsculas. No incorpora innovaciones de arquitectura propias; la novedad está en el envoltorio de compresión y en la telemetría publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de bert-base-uncased) |
| Tipos de cuantizacion | GPTQ (via `GPTQCompressor` de NeuralOps, con soporte de compressed-tensors); en este checkpoint el ratio fisico es 1.00x |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); assets de tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | Clasificacion de texto, 2 etiquetas (SST-2) |
| Dataset de evaluacion | nyu-mll/glue, configuracion sst2, split validation (872 muestras) |
| Tamano del repositorio | 0,2 GB |
| Libreria | neuralops |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base uncased: un transformer encoder bidireccional de 12 capas, 12 cabezas de atención, dimensión oculta 768 y 109.483.778 parámetros, preentrenado con masked language modeling y next sentence prediction sobre texto en inglés en minúsculas. Sobre esa base se añade una cabeza de clasificación de secuencia con 2 etiquetas y se afina en GLUE SST-2, alcanzando el 91,63% de accuracy en validación (baseline "teacher" declarado por el autor).

Sobre ese modelo afinado se aplica el compresor GPTQ de NeuralOps. La model card describe una evaluación Pareto en cuatro rangos (k=256, 128, 64 y 32) ejecutada físicamente en una NVIDIA GeForce RTX 3090 de 24 GB sobre las 872 muestras de validación de SST-2. La política de healing activa LoRA con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos solo cuando la compresión zero-shot degrada más de 2,0 puntos y reduce más de 1,10x. En este caso ninguna configuración cumplió esas condiciones: los cuatro rangos dan 1.00x de ratio físico, 109.483.778 parámetros y 90,48% de accuracy tanto en zero-shot como tras healing, con un delta de -1,15 puntos respecto al profesor. El checkpoint empaquetado corresponde a k=32 y lleva marcado `LoRA Recovery Applied: False`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset de afinado ni si hubo RLHF o DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificación binaria de sentimiento en inglés (negativo/positivo) sobre texto de hasta 512 tokens.
- Codificación contextual bidireccional reutilizable como extractor de features para tareas downstream en inglés.
- Inferencia por lotes con tokenizer WordPiece estándar de bert-base-uncased.
- Carga mediante la API universal de NeuralOps (`load_surgeried_model`) o reconstrucción manual del grafo comprimido con `compress_model`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo: limitado a inglés; el vocabulario uncased no cubre de forma fiable otros idiomas.

## Casos de uso

- Análisis de opiniones en inglés a escala: clasificar reseñas de producto, comentarios de foros o tickets como positivos o negativos con un modelo de 109 M de parámetros que cabe en cualquier GPU consumer y procesa lotes grandes con latencia baja.
- Moderación de comentarios: primera pasada de filtrado de tono negativo en pipelines de contenido en inglés, dejando la decisión final a un modelo mayor o a revisión humana.
- Enriquecimiento de datasets: etiquetar automáticamente corpus no anotados de sentimiento para entrenar o validar otros modelos, usando la salida de BERT como pseudo-etiqueta.
- Baseline de referencia en experimentos de compresión: sirve como punto de comparación controlado (mismo profesor, misma tarea, mismos 872 ejemplos) para medir el impacto de GPTQ, low-rank o LoRA healing en trabajos propios.
- Extracción de embeddings para búsqueda semántica: reutilizar las representaciones del encoder (pooler o media de tokens) para indexar documentos en inglés en sistemas de recuperación ligera.
- Servicio de clasificación en entornos con recursos limitados: despliegue en CPU o en GPU de gama baja para APIs internas de análisis de sentimiento donde no se justifica un modelo generativo.
- Validación de pipelines MLOps: por su tamaño reducido y su licencia MIT, es útil como modelo de humo en pruebas de integración de despliegues con vLLM, TGI o TorchServe antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| GLUE SST-2, validacion, accuracy (checkpoint publicado, k=32) | 90,48% |
| GLUE SST-2, validacion, accuracy (zero-shot, k=32) | 90,48% |
| GLUE SST-2, validacion, accuracy (teacher baseline) | 91,63% |
| Delta frente al teacher | -1,15 puntos |
| Ratio de compresion fisico | 1.00x (0,0% de reduccion) |
| Parametros comprimidos | 109.483.778 |

Evaluacion Pareto multi-rango declarada por el autor (RTX 3090, 872 muestras de validación):

| Rango (k) | Ratio fisico | Parametros | Zero-shot | Healed | Delta vs teacher |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1.00x | 109.483.778 | 90,48% | 90,48% | -1,15% |
| 128 | 1.00x | 109.483.778 | 90,48% | 90,48% | -1,15% |
| 64 | 1.00x | 109.483.778 | 90,48% | 90,48% | -1,15% |
| 32 | 1.00x | 109.483.778 | 90,48% | 90,48% | -1,15% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de comparación directa con otros checkpoints comprimidos de BERT.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 0,44 GB solo para pesos (109,48 M × 4 bytes), más activaciones y overhead del runtime; en la práctica menos de 2 GB para lotes moderados.
- VRAM estimada en fp16/bf16: alrededor de 0,22 GB para pesos; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB libres; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está muy sobredimensionado para estas últimas.
- Cabe holgadamente en GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch + Transformers con reconstrucción vía NeuralOps (flujo documentado en la model card), exportación a ONNX Runtime, TorchServe o un servicio FastAPI propio. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo menciona que la evaluación se ejecutó en una RTX 3090 sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Notas |
|---|---|---:|---:|---|---|
| tahamajs/bert-comp-gptq-sst2 | 109,48 M | 512 | 90,48% (declarado) | MIT | Checkpoint comprimido con GPTQ via NeuralOps, ratio 1.00x |
| google-bert/bert-base-uncased (afinado SST-2, teacher) | 109,48 M | 512 | 91,63% (declarado por el autor) | Apache 2.0 | Referencia sin comprimir del mismo pipeline |
| DistilBERT-base-uncased (afinado SST-2) | ~66 M | 512 | no disponible en la informacion | Apache 2.0 | Alternativa destilada, aproximadamente un 40% menos de parametros |
| RoBERTa-base (afinado SST-2) | ~125 M | 512 | no disponible en la informacion | MIT | Encoder comparable con entrenamiento mas largo; habitualmente superior en SST-2 |

La comparación cuantitativa con DistilBERT y RoBERTa no puede completarse porque la información proporcionada no incluye sus resultados en SST-2 bajo el mismo protocolo.

## Limitaciones y advertencias

- El checkpoint no reduce parámetros (ratio 1.00x) y pierde 1,15 puntos frente al profesor: no aporta ventaja de eficiencia frente a bert-base-uncased afinado de forma convencional.
- El resultado de 90,48% está declarado por el autor y marcado como no verificado (`verified: false`); conviene reproducirlo antes de usarlo como referencia.
- Solo inglés: el vocabulario uncased y el dataset SST-2 limitan su uso a texto en inglés.
- Sesgos heredados de bert-base-uncased (corpus BookCorpus y Wikipedia en inglés) y del etiquetado de SST-2, centrado en reseñas de películas; el dominio de aplicación puede desviar la calibración.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de sobreconfianza en la probabilidad softmax fuera de dominio.
- La carga requiere el paquete NeuralOps y una reconstrucción manual del grafo comprimido con `compress_model` antes de `load_state_dict(strict=False)`; no es un checkpoint plug-and-play con `AutoModelForSequenceClassification.from_pretrained` sin ese paso.
- El formato de pesos es `pytorch_model.bin` (pickle), no safetensors; conviene auditar el archivo antes de cargarlo en entornos sensibles.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías ni soporte del autor.
- El repositorio tiene 91 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-gptq-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor GPTQ: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/gptq.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
- Paper de referencia de GPTQ: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
