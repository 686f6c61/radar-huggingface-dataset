# tahamajs/bert-fused-svd-kernel-sst2

## Resumen

`tahamajs/bert-fused-svd-kernel-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (110 millones de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `fused_svd_kernel`, perteneciente a la librería NeuralOps. El modelo se ha ajustado y evaluado sobre la tarea SST-2 del benchmark GLUE y se distribuye con licencia MIT.

La relevancia del checkpoint reside en su enfoque de eficiencia: el mecanismo de atención propuesto reduce la complejidad operativa de O(N²) a O(N) u O(N log N), y el proceso de destilación de representaciones en caché (sin asignar VRAM al modelo profesor) permite recuperar casi todo el rendimiento del profesor en 276 pasos de optimización y 50,3 segundos de entrenamiento sobre una única RTX 3090.

El repositorio no almacena los pesos completos de BERT, sino únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB). El código remoto (`modeling_neuralops_bert.py`) reconstruye el modelo base congelado desde `bert-base-uncased` y aplica los parámetros destilados en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas) con atención `fused_svd_kernel` en lugar de softmax cuadrática |
| Parametros totales | 110 M (modelo base BERT-Base); el repositorio solo serializa los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base BERT-Base admite 512 tokens) |
| Tipos de cuantizacion | no disponible; los pesos de atención se publican en FP16 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, ~55 MB) con código remoto (`custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 millones de parámetros, y reemplaza en todas las capas el bloque de multi-head attention estándar por `fused_svd_kernel`. Según la model card, este mecanismo ofrece una complejidad efectiva subcuadrática, O(N) u O(N log N), frente a la O(N²) de la atención softmax convencional.

El entrenamiento sigue el protocolo NeuralOps Cached Representation Distillation, que cachea las representaciones del profesor de forma offline para evitar reservar VRAM adicional durante la destilación. El proceso consta de dos etapas: alineación de subespacios ocultos y, después, KL de logits combinada con entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB durante 50,3 segundos, con 276 pasos de optimización, un throughput efectivo de 44 992,8 tokens/s y un pico de VRAM de 13 512 MB. No se detalla el número total de tokens de entrenamiento ni la composición completa del dataset más allá de GLUE/SST-2.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento positivo/negativo) en inglés, con salida de logits por secuencia.
- Inferencia con la API estándar de Hugging Face `AutoModelForSequenceClassification` usando `trust_remote_code=True`.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`), que reconstruye el modelo base y aplica los pesos de atención destilados.
- Atención subcuadrática con escalado O(N) u O(N log N), orientada a reducir el coste computacional en secuencias largas.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve una etiqueta binaria por secuencia y se integra directamente en pipelines de Hugging Face `text-classification`.
- Moderación de contenido basada en polaridad: clasificación rápida de mensajes en inglés para priorizar revisiones humanas según el sentimiento detectado.
- Monitorización de opinión pública en redes sociales: procesamiento por lotes de textos cortos en inglés con un checkpoint de ~55 MB que reduce el coste de almacenamiento y despliegue.
- Investigación en mecanismos de atención eficientes: el checkpoint sirve como referencia reproducible para comparar `fused_svd_kernel` frente a atención softmax estándar en tareas GLUE.
- Evaluación de técnicas de destilación: el protocolo de destilación en caché con métricas publicadas (pre-KD 69,84 % frente a post-KD 90,71 %) permite reproducir y comparar metodologías de knowledge distillation.
- Clasificación de tickets de soporte en inglés: etiquetado automático de quejas o solicitudes según su tono para enrutamiento en sistemas de atención al cliente.
- Componente base para experimentos de sustitución de atención en BERT: al cargar solo los pesos de atención, se puede aplicar el mecanismo sobre el backbone congelado en prototipos de investigación.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`fused_svd_kernel`) | Modelo destilado post-KD | Delta |
|---|---|---|---|---|
| Exactitud GLUE SST-2 | 91,63 % | 69,84 % | 90,71 % | +20,87 % |
| Entropía cruzada de validación | 0,2428 | sin calibrar | 0,3001 | convergido |

Telemetría de entrenamiento: 276 pasos, 50,3 s, 44 992,8 tokens/s, pico de VRAM de 13 512 MB en una RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de BERT-Base (110 M de parámetros) con pesos de atención en FP16 (~55 MB), la huella en inferencia es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 3090 de 24 GB con un pico de 13 512 MB.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4090 o similares; no se publican cifras específicas por modelo.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` (requiere el código remoto `modeling_neuralops_bert.py`) y la API de NeuralOps (`neuralops.hub`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de entrenamiento fue de 44 992,8 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-fused-svd-kernel-sst2` | 110 M (base BERT-Base) | no disponible | 90,71 % | MIT | Hugging Face (requiere código remoto) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia de la model card) | Apache 2.0 | Hugging Face |
| Otros modelos BERT ajustados en SST-2 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés y una única tarea (clasificación binaria de sentimiento en SST-2); no es un modelo de propósito general.
- La exactitud destilada (90,71 %) queda 0,92 puntos por debajo del profesor (91,63 %) y la entropía cruzada es algo mayor (0,3001 frente a 0,2428).
- Requiere ejecutar código remoto (`trust_remote_code=True`), lo que implica revisar `modeling_neuralops_bert.py` antes de usarlo en producción.
- La carga depende de `bert-base-uncased` como modelo base congelado; el repositorio no contiene los pesos completos y necesita descargar el backbone.
- No se documentan sesgos específicos, riesgos de alucinación ni evaluaciones fuera de SST-2.
- La licencia MIT permite uso comercial, pero la documentación de la librería NeuralOps y el código remoto deben auditarse por separado.
- No se han publicado datos sobre latencia, throughput de inferencia ni comportamiento con secuencias cercanas al límite de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-fused-svd-kernel-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
