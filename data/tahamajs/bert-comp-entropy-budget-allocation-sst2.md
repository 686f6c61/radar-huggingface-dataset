# tahamajs/bert-comp-entropy-budget-allocation-sst2

## Resumen

`bert-comp-entropy-budget-allocation-sst2` es un checkpoint de `google-bert/bert-base-uncased` comprimido físicamente mediante la técnica `entropy_budget_allocation` (clase `EntropyBudgetCompressor`, familia SVD) de la librería NeuralOps, y posteriormente "curado" con LoRA para recuperar parte de la precisión perdida. Lo publica el usuario `tahamajs` como parte de un zoo de modelos comprimidos orientado a experimentación con técnicas de compresión de transformers. El modelo resuelve una tarea muy concreta: clasificación binaria de sentimiento sobre GLUE SST-2.

La relevancia de esta ficha no está en el rendimiento absoluto (muy por debajo del profesor original: 75,92 % frente a 91,63 % de precisión en validación), sino en su valor como artefacto de investigación sobre compresión. El checkpoint empaquetado corresponde al rango `k=128` y reduce los parámetros de 109,48 M a 45,79 M, un 58,17 % menos, con un ratio de compresión físico de 2,39x. La model card documenta además una evaluación multi-rango (k=256, 128, 64 y 32) que resulta útil para estudiar el compromiso entre ratio de compresión y degradación de la tarea.

Se trata, por tanto, de un modelo pequeño (0,1 GB de repositorio), monolingüe en inglés, con licencia MIT y pensado para cargarse con la propia librería NeuralOps antes que con `transformers` de forma directa. No es un modelo de propósito general: es un clasificador de sentimiento comprimido y un ejemplo reproducible de una técnica de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta 768), comprimido mediante SVD con asignación de rango por entropía (`EntropyBudgetCompressor`) y curación LoRA |
| Parametros totales | 45.792.002 en el checkpoint empaquetado (k=128); el modelo base original tiene 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT acepta hasta 512 tokens; la model card no lo declara explícitamente) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin`, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); assets de tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un encoder transformer de 12 capas y 768 dimensiones ocultas, afinado previamente sobre GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese profesor se aplica el compresor `entropy_budget_allocation`, registrado en NeuralOps como `entropy_budget` y `entropy_budget_allocation`, que realiza una asignación global de rangos mediante la entropía de activaciones blanqueadas. La implementación vive en `neuralops/compression/svd/entropy_budget_allocation.py` y pertenece a la familia SVD.

El proceso de compresión se evalúa en cuatro rangos (256, 128, 64 y 32). Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica una curación LoRA dirigida con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. El checkpoint empaquetado corresponde a k=128 con curación LoRA aplicada. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras).

## Capacidades

- Clasificación binaria de sentimiento (negativo/positivo) sobre texto en inglés, con 2 etiquetas de salida.
- Inferencia de texto corto a moderado heredada de la arquitectura BERT-base (hasta 512 tokens, aunque no declarado en la model card).
- Carga y reconstrucción mediante la API de NeuralOps (`compress_model` + `load_state_dict` con `strict=False`).
- Carga mediante la API universal de hub de NeuralOps (`load_surgeried_model`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Investigación en compresión de modelos: reproducir el pipeline `entropy_budget_allocation` sobre BERT-base y comparar los cuatro rangos evaluados (256, 128, 64, 32) para estudiar la curva ratio-degradación.
- Análisis de sentimiento de baja latencia en inglés: clasificar reseñas o comentarios con un modelo de 45,79 M de parámetros, adecuado para entornos con recursos limitados.
- Prototipado de pipelines de clasificación en CPU: el tamaño reducido (87,5 MB de pesos) permite desplegar el clasificador en contenedores ligeros o dispositivos edge.
- Benchmark de técnicas de curación LoRA: el modelo documenta el efecto de la curación (de 52,41 % zero-shot a 75,92 % curado en k=128), lo que sirve para evaluar estrategias de recuperación de precisión.
- Docencia y divulgación sobre SVD y asignación de rangos: el repositorio incluye `compression_summary.json` con telemetría completa de todos los rangos, útil como material didáctico.
- Filtrado preliminar de sentimiento en pipelines de datos: usar el modelo como primera etapa de criba antes de un modelo mayor, dado su bajo coste computacional.
- Validación de integración con la librería NeuralOps: el quick start del repositorio sirve como test de humo del flujo de compresión y carga.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en RTX 3090:

| Modelo / rango | Ratio fisico | Parametros (reduccion) | Precision zero-shot | Precision curada (LoRA) | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (bert-base-uncased) | 1,00x | 109.483.778 | 91,63 % | — | 0,00 % |
| k=256 | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 49,08 % | -42,55 % |
| k=128 (empaquetado) | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 75,92 % | -15,71 % |
| k=64 | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 50,92 % | -40,71 % |
| k=32 | 3,67x | 29.859.842 (-72,7 %) | 50,00 % | 50,92 % | -40,71 % |

El único resultado declarado en el `model-index` oficial es la precisión de validación de 75,92 % en GLUE SST-2 para el checkpoint empaquetado (k=128), marcada como no verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido (45,79 M de parámetros, ~183 MB en fp32; el repositorio ocupa 0,1 GB con pesos en 87,5 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs consumer mucho menores.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1050 Ti o superior) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la vía documentada es la librería NeuralOps (`compress_model` + `load_state_dict`, o `load_surgeried_model`); no se publican artefactos GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible; la model card solo menciona un presupuesto de 45 segundos para la curación LoRA, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-entropy-budget-allocation-sst2` (k=128) | 45,79 M | no disponible | 75,92 % | MIT | Hugging Face (NeuralOps) |
| `google-bert/bert-base-uncased` (profesor, afinado SST-2) | 109,48 M | 512 tokens | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,96 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación con DistilBERT se ofrece como referencia de tamaño y tarea, pero no se dispone de su precisión SST-2 en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Degradación severa de precisión: 75,92 % frente a 91,63 % del profesor, una pérdida de 15,71 puntos; el modelo no es apto para producción sensible a la calidad.
- Comportamiento errático entre rangos: k=256 y k=64 quedan en torno al 49-51 %, cerca del azar en una tarea binaria, lo que sugiere inestabilidad del pipeline de compresión y curación.
- Resultados no verificados: el `model-index` marca la métrica como `verified: false`; no hay evaluación independiente.
- Sesgos: hereda los sesgos de `bert-base-uncased` y de los datos de GLUE SST-2 (reseñas de películas en inglés); no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: limitado por ser un clasificador, pero puede producir etiquetas erróneas con alta confianza en dominios alejados del entrenamiento.
- Restricción de idioma: solo inglés; el rendimiento en castellano no está evaluado y previsiblemente será pobre.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base subyacente es de Google y conviene revisar sus términos; además, el uso comercial de un clasificador con esta degradación no es recomendable.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida antes de aplicar el state dict; no es un checkpoint estándar de `transformers`.
- Caveat de producción: el checkpoint no incluye variantes cuantizadas ni formatos optimizados para servir, lo que limita su despliegue en stacks convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-entropy-budget-allocation-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/entropy_budget_allocation.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
