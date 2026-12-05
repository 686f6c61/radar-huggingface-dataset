# tahamajs/bert-landmark-local-attention-sst2

## Resumen

`tahamajs/bert-landmark-local-attention-sst2` es un checkpoint de BERT-Base (110M parámetros) en el que las 12 capas de atención softmax cuadrática originales han sido sustituidas por el mecanismo `landmark_local_attention` de la librería NeuralOps, con complejidad efectiva subcuadrática (O(N) u O(N log N)). Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps Attention Zoo, y su propósito es servir como banco de pruebas reproducible de mecanismos de atención alternativos sobre un backbone estándar, evaluados en la tarea SST-2 del benchmark GLUE.

El modelo no se publica como pesos completos, sino como un fichero de solo atención en FP16 (~55 MB, `attention_weights.safetensors`) junto con la cabeza de clasificación; el código remoto reconstruye la base congelada desde `bert-base-uncased` y aplica encima los parámetros destilados. La destilación se hizo con el protocolo Cached Representation Distillation de NeuralOps (sin asignación de VRAM para el profesor, alineamiento offline de representaciones) sobre una única RTX 3090 de 24 GB, en 53,3 segundos y 94 pasos de optimización.

Es relevante ahora como referencia práctica de que un mecanismo de atención subcuadrático puede recuperar buena parte del rendimiento del profesor mediante destilación: el estudiante pasa del 50,92% al 82,45% de accuracy en SST-2 tras el proceso, frente al 91,63% del profesor. El alcance es deliberadamente acotado: clasificación binaria de sentimiento en inglés, no un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base con atención `landmark_local_attention` (subcuadrática) en las 12 capas |
| Parametros totales | 110M (base BERT-Base); el repo solo serializa atención + cabeza de clasificación |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, 512 tokens como máximo estándar; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110M parámetros) y reemplaza el bloque de multi-head attention cuadrático por `landmark_local_attention`, un mecanismo de atención con puntos de referencia (landmarks) y ventana local que reduce la complejidad operativa efectiva de O(N²) a O(N) u O(N log N). La base BERT permanece congelada; solo se entrenan los parámetros de atención y la cabeza de clasificación de secuencia, que se serializan de forma modular.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol en dos etapas: primero alineamiento de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB, Ampere) del clúster HPC de Sharif, con 94 pasos totales, 53,3 segundos de duración, throughput efectivo de 14.435,6 tokens/s y pico de VRAM de 14.749 MB. El profesor (`bert-base-uncased` afinado en SST-2) no consume VRAM durante el entrenamiento porque sus representaciones se cachean offline. El conjunto de evaluación es el split de validación de SST-2 (872 muestras binarias).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, salida de 2 logits.
- Aprendizaje de representaciones contextuales de BERT-Base con atención subcuadrática, útil para estudiar eficiencia computacional en secuencias largas.
- Compatible con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`.
- Carga modular vía API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios: el modelo clasifica frases en inglés en positivo/negativo; encaja en pipelines de moderación o análisis de opinión por su tamaño reducido (~55 MB de pesos descargables más la base congelada).
- Investigación en mecanismos de atención eficiente: sirve como punto de comparación reproducible frente a atención softmax estándar en la misma tarea y backbone, con métricas y telemetría de entrenamiento documentadas.
- Destilación de bajo coste en hardware de consumo: el protocolo de representaciones cacheadas permite reproducir el entrenamiento en una única RTX 3090 en menos de un minuto, útil para experimentos académicos con recursos limitados.
- Evaluación de robustez de atención subcuadrática: al sustituir solo la atención, se puede aislar el efecto del mecanismo sobre la precisión en GLUE sin reentrenar el backbone.
- Prototipado de clasificadores de texto ligeros: la serialización de solo atención reduce el almacenamiento y facilita versionar variantes del mecanismo sobre una base común.
- Docencia y divulgación: ejemplo autocontenido de cómo medir la brecha profesor-estudiante (91,63% frente a 82,45%) y de las decisiones de diseño en atención lineal.

## Benchmarks y rendimiento

Evaluación en el split de validación de GLUE SST-2 (872 muestras):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63% | 50,92% | 82,45% | +31,54% |
| Entropia cruzada de validacion | 0,2428 | sin calibrar | 0,4403 | convergido |

No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con base BERT-Base en FP16 y pesos de atención de ~55 MB, el modelo completo ocupa del orden de cientos de MB, holgado en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos ~2-4 GB de VRAM; el entrenamiento de referencia usó una RTX 3090 (24 GB) con pico de 14.749 MB.
- Cabe en GPU consumer: sí, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entrenamiento a 14.435,6 tokens/s en RTX 3090; latencia de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-landmark-local-attention-sst2` | 110M (base) | no disponible | 82,45% | MIT | Hugging Face, código remoto |
| `bert-base-uncased` afinado en SST-2 (profesor) | 110M | 512 | 91,63% | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros modelos del NeuralOps Attention Zoo | 110M (base) | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Brecha de rendimiento respecto al profesor: 82,45% frente a 91,63% en SST-2, casi 9 puntos porcentuales por debajo.
- Ámbito muy restringido: solo clasificación binaria de sentimiento en inglés; no es un modelo generativo ni sirve para otras tareas sin reentrenar la cabeza.
- Riesgo de alucinación no aplicable en sentido estricto (tarea de clasificación), pero sí de clasificaciones erróneas en dominios alejados de SST-2.
- Requiere `trust_remote_code=True` y ejecuta código remoto (`modeling_neuralops_bert.py`), lo que implica revisar el código antes de usarlo en producción.
- Dependencia de la base `bert-base-uncased`: hay que descargarla aparte; el repo no contiene los pesos completos.
- Longitud de contexto no documentada explícitamente; asumir el límite estándar de BERT-Base (512 tokens) es una precaución razonable, pero no está confirmado.
- Sesgos: no documentados en la model card; al heredar la base BERT y entrenarse solo en SST-2, pueden persistir sesgos del corpus original.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia de la base subyacente y del código NeuralOps.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-landmark-local-attention-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
