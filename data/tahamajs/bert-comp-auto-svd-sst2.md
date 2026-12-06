# tahamajs/bert-comp-auto-svd-sst2

## Resumen

`tahamajs/bert-comp-auto-svd-sst2` es un checkpoint de BERT-Base comprimido físicamente y posteriormente "curado" con LoRA, publicado por el autor tahamajs dentro del ecosistema NeuralOps (model zoo de compresión). Parte de `google-bert/bert-base-uncased` afinado sobre GLUE SST-2 y aplica el compresor `auto_svd` (`AutoSVDCompressor`), que combina un perfilado de sensibilidad Fisher/Gram con una asignación multiobjetivo de rangos por capa según un frente de Pareto.

El resultado empaquetado corresponde al rango `k=32`: los 109.483.778 parámetros del BERT-Base original se reducen a 69.414.338 (un 36,6 % menos, ratio de compresión físico de 1,577x). Tras la compresión en zero-shot la precisión en SST-2 cae al 61,70 %, por lo que se aplica un "healing" con LoRA (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) que la eleva al 73,28 %, frente al 91,63 % del profesor original.

Es relevante ahora porque documenta de forma reproducible el compromiso entre ratio de compresión y degradación de precisión en un modelo pequeño y ampliamente conocido, con telemetría completa (`compression_summary.json`) y artefactos listos para inspección. No obstante, la pérdida de 18,35 puntos de accuracy frente al profesor lo sitúa lejos de un uso en producción sensible; su interés es principalmente metodológico y de investigación sobre compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, dimensión oculta D=768), con topología comprimida mediante SVD de bajo rango (`auto_svd`) y adaptadores LoRA de healing |
| Parametros totales | 69.414.338 (tras compresión; original del profesor: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (BERT-Base estándar: 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets del tokenizador `bert-base-uncased` |
| Ratio de compresion | 1,577x (36,6 % de reducción de parámetros) |
| Rango de compresion (`k`) | 32 (checkpoint serializado) |
| Libreria | `neuralops` |
| Tamano del repo | 0,1 GB (pesos: 132,6 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer encoder BERT-Base estándar (12 capas, D=768, 109.483.778 parámetros) preentrenado por Google y afinado para clasificación de sentimiento binaria en GLUE SST-2. Sobre esa base, NeuralOps aplica `AutoSVDCompressor`, que realiza un perfilado de sensibilidad por capa mediante información de Fisher y Gram, y a partir de ahí asigna rangos de descomposición SVD de forma multiobjetivo siguiendo un frente de Pareto. La compresión es física: las matrices de peso se sustituyen por factores de bajo rango, reduciendo el recuento de parámetros de forma efectiva.

Cuando la compresión en zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, el pipeline activa un healing con LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. Los adaptadores resultantes se integran ("baked in") en el state dict serializado. La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se detalla en la información disponible la composición exacta del dataset de entrenamiento más allá de GLUE SST-2, ni si hubo RLHF/DPO (no procede en una tarea de clasificación).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) en inglés sobre texto tipo SST-2.
- Inferencia de texto corto a moderado con el tokenizador WordPiece de `bert-base-uncased`.
- Ejecución en CPU y GPU de gama consumer gracias al reducido tamaño del checkpoint (132,6 MB).
- Integración con el ecosistema NeuralOps mediante `load_surgeried_model` o reconstrucción manual con `compress_model` + `load_state_dict`.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un clasificador, no un modelo generativo).
- No soporta agentes, visión, audio ni modo "thinking".
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- **Análisis de sentimiento en reseñas de producto**: clasificar reseñas cortas en inglés en positivas o negativas; adecuado por su tamaño reducido y bajo coste de inferencia, aunque con precisión moderada (73,28 % en SST-2) que exige umbrales de confianza.
- **Filtrado previo en pipelines de moderación**: usar el modelo como primera etapa para descartar contenido claramente negativo o positivo antes de pasar a un modelo mayor; su bajo coste permite desplegarlo en CPU.
- **Prototipado e investigación en compresión de modelos**: servir como referencia reproducible de la metodología `auto_svd` + LoRA healing, comparando la curva de Pareto entre rangos y precisión.
- **Docencia y demostraciones de SVD de bajo rango**: ilustrar cómo la compresión física afecta a un transformer pequeño con telemetría completa en `compression_summary.json`.
- **Evaluación de pipelines NeuralOps**: validar la reconstrucción de topologías comprimidas y la carga de checkpoints "curados" en entornos de CI.
- **Clasificación por lotes en entornos con recursos limitados**: procesar grandes volúmenes de texto en inglés en hardware modesto, aceptando el compromiso de precisión frente al profesor.
- **Baseline para comparativas de compresión**: punto de partida para medir el impacto de otras técnicas (cuantización, pruning) sobre el mismo profesor y dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 (validation, accuracy) | 73,28 % |
| Profesor BERT-Base SST-2 (referencia) | 91,63 % |
| Zero-shot tras compresión | 61,70 % |
| Parity delta vs profesor | -18,35 puntos |

Evaluación multi-rango (RTX 3090, 872 muestras de validación):

| Rank (`k`) | Ratio fisico | Parametros comprimidos | Zero-shot | Con LoRA | Parity vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,58x | 69.414.338 (-36,6 %) | 61,70 % | 73,28 % | -18,35 |
| 128 | 1,58x | 69.414.338 (-36,6 %) | 61,70 % | 73,28 % | -18,35 |
| 64 | 1,58x | 69.414.338 (-36,6 %) | 61,70 % | 73,28 % | -18,35 |
| 32 (checkpoint) | 1,58x | 69.414.338 (-36,6 %) | 61,70 % | 73,28 % | -18,35 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de clasificación.

## Requisitos de hardware

- **VRAM estimada**: muy baja; el checkpoint en FP32 ocupa unos 132,6 MB, por lo que cabe holgadamente en cualquier GPU consumer (incluso <1 GB de VRAM efectiva en inferencia).
- **GPU recomendadas**: cualquier GPU moderna; la evaluación se realizó en una RTX 3090 (24 GB), pero también funciona en RTX 3060, RTX 4090, T4, A10, A100 o H100 sin problema.
- **CPU**: viable para inferencia en CPU dado el reducido tamaño.
- **Opciones de despliegue**: `transformers` + `neuralops` (reconstrucción manual o `load_surgeried_model`); no se han publicado artefactos GGUF/Ollama ni integraciones con vLLM/TGI en la información disponible.
- **Latencia y throughput**: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-auto-svd-sst2` | 69,4 M (comprimido) | No disponible | 73,28 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en esta información | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | No disponible en esta información | Apache 2.0 | Hugging Face |

La comparación directa con DistilBERT y con el BERT afinado de TextAttack no puede completarse con cifras porque la información proporcionada no incluye sus resultados en SST-2. En términos de tamaño, el checkpoint comprimido (69,4 M) es comparable a DistilBERT (~66 M), pero su precisión declarada (73,28 %) queda por debajo del profesor (91,63 %) y, presumiblemente, de los afinados estándar, lo que limita su atractivo frente a alternativas ya destiladas.

## Limitaciones y advertencias

- **Pérdida de precisión significativa**: 73,28 % frente al 91,63 % del profesor, una caída de 18,35 puntos que lo hace inadecuado para producción sensible sin validación adicional.
- **Resultados no verificados**: el benchmark está marcado como `verified: false` y procede del propio autor.
- **Idioma**: solo inglés; no soporta castellano ni otros idiomas.
- **Tarea única**: clasificación binaria de sentimiento; no es un modelo generativo ni soporta tool calling, agentes o razonamiento.
- **Curva de Pareto plana en la model card**: los cuatro rangos evaluados reportan idénticos parámetros y precisión, lo que sugiere que la tabla multi-rango no refleja diferencias reales entre `k=256, 128, 64, 32` y conviene tratarla con cautela.
- **Dependencia del ecosistema NeuralOps**: la carga requiere reconstruir la topología comprimida con `neuralops`; no es un checkpoint estándar de `transformers` cargable directamente.
- **Riesgo de sesgos**: hereda los sesgos del corpus de preentrenamiento de BERT-Base y del dataset SST-2 (reseñas de películas), lo que puede afectar a dominios distintos.
- **Licencia MIT**: permite uso comercial, pero el modelo base subyacente (`bert-base-uncased`) está bajo Apache 2.0; conviene revisar la compatibilidad en despliegues comerciales.
- **Sin artefactos de cuantización**: no hay versiones GGUF/AWQ/GPTQ publicadas, lo que limita el despliegue en herramientas como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-auto-svd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación `auto_svd`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/auto_svd.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
