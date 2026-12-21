# tahamajs/bert-svd-compressed-sst2

## Resumen

`tahamajs/bert-svd-compressed-sst2` es un checkpoint de clasificación de sentimientos en inglés derivado de `bert-base-uncased` (110 M de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `svd_compressed` de la librería NeuralOps. El resultado es un modelo de atención subcuadrática (complejidad efectiva O(N) u O(N log N) frente a O(N²) de la atención multi-cabeza estándar) destilado sobre la tarea SST-2 del benchmark GLUE.

Lo relevante es el enfoque de serialización: el repositorio no redistribuye los 450 MB del BERT base congelado, sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, ~55 MB). El código remoto (`modeling_neuralops_bert.py`) reconstruye el modelo cargando los pesos base desde `bert-base-uncased` y aplicando encima los parámetros destilados. La destilación se realizó con el protocolo *Cached Representation Distillation* de NeuralOps (sin asignar VRAM al profesor, mediante caché offline de representaciones) sobre una RTX 3090 de 24 GB.

El modelo alcanza un 90,25 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased` y el 72,48 % del estudiante antes de la destilación. Es un experimento de investigación sobre eficiencia de atención más que un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención `svd_compressed` (subcuadrática) en las 12 capas |
| Parametros totales | 110 M (base BERT) + adaptadores de atención y cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, típicamente 512 tokens; no especificado en la model card) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (solo atención y cabeza, FP16, ~55 MB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención softmax cuadrática por el mecanismo `svd_compressed` de NeuralOps, que reduce la complejidad operativa efectiva a O(N) u O(N log N). El repositorio solo almacena los pesos de atención especializados y la cabeza de clasificación en `attention_weights.safetensors` (FP16, ~55 MB); los pesos base congelados se inicializan dinámicamente desde `bert-base-uncased` mediante código remoto.

El entrenamiento siguió un protocolo de destilación en dos etapas: primero alineación de subespacio en representaciones ocultas y después KL sobre logits más entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) con 263 pasos de optimización, 51,6 s de duración total, throughput efectivo de 41 791,5 tokens/s y un pico de VRAM de 7376 MB, sin asignación de VRAM al profesor gracias al almacenamiento en caché offline de representaciones.

## Capacidades

- Clasificación binaria de sentimientos en inglés (0 = negativo, 1 = positivo) sobre la tarea SST-2 de GLUE.
- Atención subcuadrática con escalado O(N) u O(N log N), pensada para secuencias más largas que la atención cuadrática estándar.
- Carga modular: solo se descargan los pesos de atención y la cabeza de clasificación, reconstruyendo el resto desde `bert-base-uncased`.
- Integración con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`.
- Integración con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No se documentan capacidades de generación, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo está ajustado específicamente sobre SST-2 y alcanza 90,25 % de accuracy, suficiente para clasificar opiniones binarias en pipelines de análisis de feedback.
- Investigación en atención subcuadrática: sirve como referencia reproducible para comparar mecanismos `svd_compressed` frente a atención softmax estándar en tareas de clasificación de GLUE.
- Evaluación de destilación con caché offline de representaciones: el checkpoint documenta el protocolo de destilación de NeuralOps (263 pasos, 51,6 s en RTX 3090) y permite reproducir el experimento con bajo consumo de VRAM.
- Despliegue con huella de disco reducida: al distribuir solo ~55 MB de pesos de atención en lugar de los 450 MB del BERT base completo, es adecuado para entornos con almacenamiento o ancho de banda limitados que ya dispongan de `bert-base-uncased` en caché.
- Clasificación de texto en entornos de investigación con GPU de consumo: el pico de VRAM de entrenamiento (7376 MB) y la inferencia en FP16 caben en tarjetas como la RTX 3090 o inferiores.
- Prototipado de modelos de NLP con atención eficiente: útil para validar la API de NeuralOps (`load_surgeried_model`) y el flujo de carga modular antes de escalar a otros modelos del zoo.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`svd_compressed`) | Modelo destilado |
|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 72,48 % | 90,25 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,2956 |
| Delta de accuracy | — | — | +17,78 % |

Telemetría de entrenamiento (clúster Sharif HPC, RTX 3090 24 GB): 263 pasos de optimización, 51,6 s de duración, 41 791,5 tokens/s de throughput efectivo, pico de VRAM de 7376 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base BERT (110 M de parámetros) en FP16 ocupa aproximadamente 220 MB de pesos, más los ~55 MB de atención y cabeza, por lo que la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: la model card documenta entrenamiento en NVIDIA GeForce RTX 3090 (24 GB); para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (41 791,5 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-svd-compressed-sst2` | 110 M (base) + adaptadores | No disponible | 90,25 % | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens (típico) | 91,63 % | Apache 2.0 | Hugging Face, estándar |
| Estudiante `svd_compressed` pre-KD | 110 M (base) + adaptadores | No disponible | 72,48 % | MIT | Mismo repositorio |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Es un modelo de clasificación binaria de sentimientos, no un modelo generativo: no puede usarse para generación de texto, razonamiento, código ni tool calling.
- Riesgo de alucinación no aplica en el sentido generativo, pero la accuracy del 90,25 % implica un ~10 % de errores de clasificación en SST-2.
- Requiere `trust_remote_code=True` y la librería NeuralOps, lo que introduce dependencia de código remoto y de una librería de terceros para cargar el modelo.
- La reconstrucción del modelo depende de que `bert-base-uncased` esté disponible en el Hub o en caché local; sin él, el checkpoint de ~55 MB no es funcional por sí solo.
- El modelo se ha evaluado únicamente en la partición de validación de SST-2 (872 muestras); no hay datos de generalización a otros dominios o datasets.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia (MIT permite uso comercial), pero la licencia MIT aplica al repositorio; el modelo base `bert-base-uncased` tiene su propia licencia Apache 2.0.
- El repositorio tiene un tamaño de 0.0 GB según la ficha de Hugging Face, lo que sugiere que los pesos pueden no estar efectivamente subidos o son muy pequeños; conviene verificar la disponibilidad real de `attention_weights.safetensors` antes de usarlo en producción.
- La model card contiene enlaces a una organización "Hooshaai" y a un repositorio de GitHub distintos del autor `tahamajs`; la procedencia y el mantenimiento del proyecto no están claramente consolidados.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-svd-compressed-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset GLUE: https://huggingface.co/datasets/glue
