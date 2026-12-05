# tahamajs/bert-bam-umoe-sst2

## Resumen

`tahamajs/bert-bam-umoe-sst2` es un checkpoint de clasificación de sentimiento derivado de `bert-base-uncased` en el que el autor (Taha Majlesi) ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `bam_umoe`, perteneciente a su librería NeuralOps. El objetivo es demostrar que es posible reemplazar la atención estándar O(N²) por una variante subcuadrática O(N) u O(N log N) manteniendo una precisión competitiva en la tarea SST-2 del benchmark GLUE.

El modelo se distribuye como un conjunto de pesos modulares "attention-only" en FP16 (unos 55 MB en `attention_weights.safetensors`), que se aplican sobre los pesos congelados de BERT-Base (110 M de parámetros) inicializados desde el repositorio original. La destilación se realizó con el protocolo Cached Representation Distillation de NeuralOps, sin asignar VRAM al profesor durante el entrenamiento, sobre una única RTX 3090.

Es relevante como pieza de investigación sobre eficiencia atencional y destilación modular: alcanza un 88,88 % de accuracy en SST-2 frente al 91,63 % del profesor BERT-Base, con un coste de entrenamiento de 211 pasos y 49,7 segundos. No es un modelo generativo ni un LLM; es un clasificador binario de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención subcuadrática `bam_umoe` en las 12 capas |
| Parametros totales | 110 M (BERT-Base completo; los pesos publicados son solo de atención y cabeza, ~55 MB) |
| Parametros activos | no disponible (no es MoE en el sentido de mezcla de expertos dispersos; `umoe` es el nombre del mecanismo) |
| Longitud de contexto | no disponible (heredada de BERT-Base, típicamente 512 tokens) |
| Tipos de cuantizacion | FP16 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | Clasificación de secuencias (sentimiento binario, SST-2) |
| Librería | neuralops (requiere `trust_remote_code=True`) |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de BERT-Base (12 capas, 768 de dimensión oculta, 110 M de parámetros) y reemplaza la atención multi-cabeza softmax cuadrática por el mecanismo `bam_umoe` de NeuralOps, con complejidad operativa efectiva O(N) u O(N log N). Solo se entrenan y publican los pesos de atención y la cabeza de clasificación; el resto de pesos del transformer se cargan congelados desde `bert-base-uncased` mediante un shim de código remoto (`modeling_neuralops_bert.py`).

El entrenamiento emplea el protocolo Cached Representation Distillation en dos etapas: primero una alineación de representaciones ocultas en subespacio (Stage 1) y después una combinación de KL sobre logits del profesor más entropía cruzada sobre la tarea (Stage 2). El profesor (BERT-Base) no ocupa VRAM durante el proceso porque sus representaciones se cachean offline. La ejecución física se realizó en una NVIDIA RTX 3090 de 24 GB, con 211 pasos de optimización, 49,7 segundos de entrenamiento, throughput de 34 782 tokens/s y un pico de 8 487 MB de VRAM.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés.
- Inferencia sobre secuencias de entrada tipo BERT (tokenizador `bert-base-uncased`).
- Integración con `transformers` mediante `AutoModelForSequenceClassification` y `trust_remote_code=True`.
- Carga modular a través de la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- No se documentan capacidades multilingües: solo inglés.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Análisis de opiniones en inglés: clasificar reseñas de productos o comentarios de usuarios en positivas o negativas usando la cabeza SST-2, adecuado por su tamaño reducido (55 MB de pesos descargables sobre BERT-Base congelado).
- Filtrado de feedback en pipelines de datos: preetiquetar grandes volúmenes de texto en inglés antes de una revisión humana, aprovechando la complejidad subcuadrática de la atención para secuencias largas.
- Investigación en eficiencia atencional: servir como checkpoint de referencia para comparar mecanismos subcuadráticos frente a atención softmax estándar en tareas GLUE.
- Destilación modular: ejemplo reproducible de sustitución de bloques de atención con pesos "attention-only" que se pueden recombinar sobre el modelo base.
- Prototipado rápido en entornos con poca VRAM: al cargar solo los pesos de atención destilados y el BERT base congelado, el consumo es bajo y cabe en GPUs de consumo.
- Benchmarking de atención: medir latencia y throughput de `bam_umoe` frente a MHA cuadrática en hardware Ampere (RTX 3090) usando el mismo tokenizador y datos SST-2.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`bam_umoe`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 52,06 % | 88,88 % | +36,81 pp |
| Entropía cruzada de validación | 0,2428 | sin calibrar | 0,3569 | convergido |

Telemetría de entrenamiento (RTX 3090, clúster Sharif HPC):

| Métrica | Valor |
|---|---|
| Duración del entrenamiento | 49,7 s |
| Pasos de optimización | 211 |
| Throughput efectivo | 34 782 tokens/s |
| VRAM pico | 8 487 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en FP16 requiere aproximadamente 220 MB para los 110 M de parámetros de BERT-Base más la cabeza; los pesos de atención publicados son ~55 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor validó el entrenamiento en una RTX 3090 (24 GB), pero la inferencia es mucho más ligera.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta el throughput de entrenamiento (34 782 tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-bam-umoe-sst2` | 110 M (BERT-Base) + atención `bam_umoe` | no disponible (heredado de BERT, ~512) | 88,88 % | MIT | Hugging Face |
| `bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `roberta-base` fine-tuned en SST-2 | 125 M | 512 | no disponible en la información proporcionada | MIT | Hugging Face |

La comparación directa con alternativas solo es posible frente al profesor, ya que la información proporcionada no incluye métricas de otros modelos en SST-2. La ventaja diferencial del checkpoint es su formato modular (solo pesos de atención) y su mecanismo subcuadrático, no una mejora de precisión.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni sirve para otras tareas sin reentrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor (`modeling_neuralops_bert.py`) y depende de la librería NeuralOps.
- Los pesos publicados son solo de atención y cabeza (~55 MB); el resto se descarga desde `bert-base-uncased`, por lo que la reproducibilidad depende de la disponibilidad del modelo base.
- Precisión inferior al profesor (88,88 % frente a 91,63 %), con una brecha de 2,75 puntos en SST-2.
- El estudiante pre-KD tenía una accuracy del 52,06 %, lo que indica que el mecanismo `bam_umoe` sin destilación no funciona bien de forma aislada; el rendimiento depende críticamente del protocolo de destilación.
- No se documentan sesgos específicos, pero hereda los del corpus GLUE/SST-2 y de BERT-Base (sesgos de dominio y de anotación).
- Riesgo de alucinación no aplicable en sentido estricto al ser un clasificador, pero sí puede producir etiquetas erróneas en dominios alejados de SST-2 (reseñas de películas).
- Licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base (Apache 2.0) y de la librería NeuralOps.
- No se documenta soporte para cuantización más allá de FP16 ni para despliegue en motores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-bam-umoe-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
