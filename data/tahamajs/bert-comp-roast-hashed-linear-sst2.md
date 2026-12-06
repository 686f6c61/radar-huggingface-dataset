# tahamajs/bert-comp-roast-hashed-linear-sst2

## Resumen

`bert-comp-roast-hashed-linear-sst2` es un checkpoint experimental de BERT-Base (`google-bert/bert-base-uncased`) comprimido físicamente mediante el motor `ROASTCompressor` (clave de registro `roast_hashed_linear`) de la librería NeuralOps, y posteriormente "curado" con adaptadores LoRA de bajo rango. Lo publica el usuario tahamajs dentro de un zoo de modelos comprimidos orientado a estudiar el equilibrio entre reducción de parámetros y precisión en tareas downstream. El modelo está afinado para clasificación de sentimiento binaria sobre GLUE SST-2 (etiquetas 0 = negativo, 1 = positivo) en inglés.

La propuesta técnica es sustituir capas lineales y Conv1D elegibles por `ROASTLinear`, un esquema de compartición de pesos con hashing consciente del hardware, que reduce el recuento de parámetros de 109.483.778 a 24.622.850 (un 77,51 % menos, ratio físico de compresión 4,446x). Sobre esa topología comprimida se aplica un "healing" LoRA con rango r=8 durante 50 pasos (lr=2e-4, presupuesto de 45 s) para recuperar parte de la precisión perdida por la compresión agresiva.

El resultado es, sin embargo, muy limitado: la precisión final en la partición de validación de SST-2 es del 50,92 %, frente al 91,63 % del modelo profesor original, lo que supone un delta de paridad de -40,71 puntos. Con 872 muestras de validación y una tasa de acierto cercana al azar en una tarea binaria, el checkpoint debe considerarse una pieza de investigación sobre metodología de compresión, no un clasificador utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta D=768) con capas lineales/Conv1D sustituidas por `ROASTLinear` (weight sharing con hashing) |
| Parametros totales | 24.622.850 (comprimido); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y activos de tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones ocultas, ya afinado sobre GLUE SST-2. Sobre esa base, NeuralOps aplica el compresor `roast_hashed_linear` (`ROASTCompressor`, familia experimental), que reemplaza las capas lineales y Conv1D elegibles por `ROASTLinear`: un esquema de compartición de pesos mediante hashing que agrupa pesos en un espacio reducido y consciente del hardware, reduciendo el número de parámetros almacenados físicamente.

La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un healing LoRA dirigido (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) para recuperar capacidad. Se evaluaron cuatro rangos (k=256, 128, 64 y 32); el checkpoint publicado corresponde a k=64. Los datos de la model card muestran que el ratio físico y el recuento de parámetros son idénticos en los cuatro rangos (4,45x y 24.622.850 parámetros), y que las precisiones healed oscilan entre 50,46 % y 50,92 %, sin una tendencia clara de mejora con el rango.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) sobre frases en inglés, con salida de dos logits (0 = negativo, 1 = positivo).
- Inferencia mediante reconstrucción de la topología comprimida con `neuralops.core.compression_pipeline.compress_model` y carga del state dict con `strict=False`.
- Carga simplificada a través de la API universal `neuralops.hub.load_surgeried_model`.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe: no disponible; solo inglés.
- Capacidad de generación de texto, código o matemáticas: no disponible (arquitectura encoder de clasificación).

## Casos de uso

- Investigación sobre compresión de modelos: sirve como referencia reproducible para estudiar el efecto de `roast_hashed_linear` con k=64 sobre un BERT-Base afinado, comparando la curva zero-shot frente a la healed en los cuatro rangos publicados.
- Docencia y divulgación de técnicas de compresión: el par `compression_summary.json` + model card permite ilustrar el compromiso entre ratio de compresión (4,45x) y precisión downstream (-40,71 puntos de paridad) en un caso real.
- Baseline negativo en experimentos de destilación o pruning: útil como cota inferior de precisión (50,92 %) frente a la que medir métodos alternativos sobre el mismo dataset y split.
- Pruebas de integración de la librería NeuralOps: valida el flujo `compress_model` + `load_state_dict(strict=False)` + `load_surgeried_model` en pipelines de CI antes de aplicar el compresor a modelos mayores.
- Reproducción de experimentos de LoRA healing: el checkpoint permite verificar el efecto de un adaptador r=8 con 50 pasos y lr=2e-4 sobre una topología ya comprimida, útil para calibrar presupuestos de recuperación.
- Análisis de telemetría de compresión: el archivo `compression_summary.json` facilita estudios comparativos de ratios físicos y recuentos de parámetros entre configuraciones del zoo.
- No se recomienda su uso para clasificación de sentimiento real en producción, dado que su precisión es prácticamente la de un clasificador aleatorio en una tarea binaria.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados externamente):

| Modelo / configuracion | Dataset | Split | Precision | Paridad vs profesor |
|---|---|---|---|---|
| Profesor `bert-base-uncased` (SST-2) | GLUE SST-2 | validation | 91,63 % | referencia |
| `roast_hashed_linear`, k=256, healed (LoRA) | GLUE SST-2 | validation | 50,92 % | -40,71 |
| `roast_hashed_linear`, k=128, healed (LoRA) | GLUE SST-2 | validation | 50,80 % | -40,83 |
| `roast_hashed_linear`, k=64, healed (LoRA) | GLUE SST-2 | validation | 50,92 % | -40,71 |
| `roast_hashed_linear`, k=32, healed (LoRA) | GLUE SST-2 | validation | 50,46 % | -41,17 |
| `roast_hashed_linear`, zero-shot (todos los k) | GLUE SST-2 | validation | 49,20 % | -42,43 |

El autor indica que la evaluación se realizó físicamente sobre 872 muestras de la partición de validación de GLUE SST-2 en una RTX 3090. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 47,2 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más; en CPU también es viable para lotes pequeños.
- GPU recomendadas: RTX 3090 (la utilizada por el autor para la evaluación), RTX 4090, A100 o H100; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en todas las generaciones recientes (GTX 1060 6 GB en adelante, RTX 20/30/40, etc.).
- Opciones de despliegue: la carga requiere la librería NeuralOps (`compress_model` + `load_state_dict`) o la API `load_surgeried_model`; no hay variantes publicadas para vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint no está en formato GGUF ni en un formato estándar de transformers sin reconstrucción previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (24,6 M de parámetros) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-roast-hashed-linear-sst2` (k=64) | 24,6 M (comprimido) | no disponible | 50,92 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens | no disponible en esta información | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 tokens | no disponible en esta información | Apache 2.0 | Hugging Face |

La comparativa se limita a arquitecturas BERT de clasificación; no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que solo se contrastan parámetros, contexto y licencia. El checkpoint comprimido ofrece el menor recuento de parámetros del grupo, pero con una precisión muy inferior al profesor.

## Limitaciones y advertencias

- Precisión muy baja: 50,92 % en una tarea binaria equivale prácticamente a un clasificador aleatorio; el delta de -40,71 puntos frente al profesor lo invalida para uso real.
- El healing LoRA apenas mejora el resultado (de 49,20 % zero-shot a 50,92 % healed), lo que sugiere que la compresión destruye información que el adaptador no recupera.
- Los cuatro rangos evaluados (k=256, 128, 64, 32) producen el mismo recuento de parámetros y ratio físico (4,45x), lo que apunta a que el rango no está controlando efectivamente el grado de compresión en esta configuración.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus original y del dataset de reseñas de cine.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas sistemáticas por la baja precisión.
- Limitaciones de idioma: solo inglés; no se ha evaluado en otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, pero la precisión hace desaconsejable cualquier despliegue productivo.
- Requiere la librería NeuralOps para reconstruir la topología antes de cargar los pesos; no es un checkpoint estándar de transformers y la carga con `strict=False` puede ocultar discrepancias en el state dict.
- Modelo marcado como `experimental` por el propio autor; no hay garantías de mantenimiento ni de compatibilidad futura con la librería.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-roast-hashed-linear-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/roast_hashed_linear.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
