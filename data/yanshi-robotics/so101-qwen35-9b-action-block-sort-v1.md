# yanshi-robotics/so101-qwen35-9b-action-block-sort-v1

## Resumen

`so101-qwen35-9b-action-block-sort-v1` es un ajuste fino (fine-tuning) del modelo `Qwen/Qwen3.5-9B` publicado por `yanshi-robotics`, orientado a robótica y, en concreto, a tareas de clasificación y ordenación de bloques de acción (`action-blocks`) sobre la plataforma SO-101. El modelo transforma observaciones multimodales (visión y texto) en una representación intermedia denominada `ActionBlock v1.1`, que después se traduce de forma determinista a una salida de control `S0`.

El modelo deriva de una arquitectura híbrida de Qwen3.5 (atención completa combinada con Gated DeltaNet y bloques MLP, más un merger de visión con LoRA en la parte superior del ViT). Los pesos se exportan en formato GGUF para su uso con `llama.cpp`, lo que facilita el despliegue en entornos de inferencia locales. El repositorio ocupa 16,1 GB y cuenta con 8.953.803.264 parámetros según los metadatos del Hub.

Su relevancia radica en que demuestra un pipeline completo de VLM a acción robótica determinista, con un experimento canónico documentado (`RUA-ActionBlock-Sorting-V1-2026-12-21`) y una etapa ganadora identificada (`S3_a1_vqa-ep2`). Está publicado bajo licencia Apache 2.0 y es compatible con endpoints conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: atención completa + Gated DeltaNet + MLP + merger de visión con LoRA en ViT superior (derivada de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (backend de exportación `gguf_llamacpp`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y conserva su arquitectura híbrida: capas de atención completa combinadas con capas Gated DeltaNet (una variante de atención lineal con estado recurrente) y bloques MLP. Para la parte multimodal se incorpora un merger de visión y un LoRA aplicado a la parte superior del ViT. El ajuste fino se realizó con pesos maestros en FP32 y con el modo de razonamiento desactivado (`enable_thinking=False`), de modo que la generación es directa y no produce cadenas de pensamiento intermedias.

El objetivo del ajuste es mapear directamente de entrada VLM a un `ActionBlock v1.1` y, a partir de ahí, a una salida `S0` determinista para la ordenación de bloques. El experimento canónico asociado es `RUA-ActionBlock-Sorting-V1-2026-12-21`, y la etapa ganadora es `S3_a1_vqa-ep2`, lo que sugiere un entrenamiento por etapas con una fase final de tipo VQA (visual question answering) durante dos épocas. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de entradas de visión y texto.
- Producción de representaciones estructuradas `ActionBlock v1.1` a partir de observaciones.
- Traducción determinista de `ActionBlock v1.1` a salida de control `S0` para tareas de ordenación de bloques.
- Integración con la plataforma robótica SO-101.
- Modo de generación directa sin etiquetas think (`enable_thinking=False`).
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Ordenación de bloques en robótica de laboratorio: el modelo recibe observaciones visuales del entorno SO-101 y genera un `ActionBlock v1.1` que se traduce de forma determinista en una secuencia de acciones `S0`, adecuado para tareas repetitivas de clasificación física.
- Automatización de pick-and-place estructurado: al producir una representación intermedia explícita (`ActionBlock`), permite auditar y depurar la decisión del modelo antes de ejecutar el movimiento, algo útil en entornos de investigación.
- Evaluación de pipelines VLM-a-acción: sirve como referencia para comparar estrategias de mapeo directo frente a mapeos en dos etapas (VLM → representación intermedia → control determinista).
- Prototipado en investigación robótica: su formato GGUF permite ejecutarlo con `llama.cpp` en estaciones de trabajo locales sin depender de infraestructura en la nube.
- Generación de datos sintéticos de entrenamiento: el modelo puede etiquetar observaciones con `ActionBlock v1.1` para ampliar datasets de robótica.
- Integración en endpoints conversacionales: al ser compatible con endpoints, puede exponerse como servicio para consultas sobre el estado del entorno y la acción recomendada.
- Reproducción de experimentos: el experimento canónico documentado facilita replicar resultados en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8,95 B de parámetros, en FP16 rondaría los 18 GB y en cuantizaciones GGUF de 4 bits podría situarse en torno a 5-6 GB, aunque estos valores son estimaciones y no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el formato GGUF sugiere que podría ejecutarse en GPU de consumo con cuantización agresiva, pero no hay datos oficiales.
- Opciones de despliegue: `llama.cpp` (backend de exportación declarado `gguf_llamacpp`); otras opciones como vLLM, Ollama o TGI no están confirmadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101-qwen35-9b-action-block-sort-v1 | 8,95 B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen3.5-9B (modelo base) | 9 B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de robótica VLM-a-acción | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos de robótica comparables; la única referencia clara es su modelo base `Qwen/Qwen3.5-9B`.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: al ser un VLM ajustado para acción robótica, puede generar `ActionBlock` inválidos o inconsistentes con la observación; el pipeline determinista `S0` mitiga parcialmente este riesgo, pero no lo elimina.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- Caveats para producción: el modelo está especializado en una tarea concreta (ordenación de bloques SO-101) y no debe asumirse su generalización a otras tareas robóticas sin validación. El modo `enable_thinking=False` implica ausencia de razonamiento explícito, lo que puede afectar a la robustez en escenarios ambiguos.
- El repositorio tiene 471 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/yanshi-robotics/so101-qwen35-9b-action-block-sort-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
