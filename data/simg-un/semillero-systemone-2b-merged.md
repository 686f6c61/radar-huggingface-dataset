# simg-un/semillero-systemone-2b-merged

## Resumen

`semillero-systemone-2b-merged` es un modelo de decisión tipificada de 1,88 mil millones de parámetros desarrollado por el grupo simg-un. Se trata de la versión fusionada (pesos completos en bf16) de `simg-un/semillero-systemone-2b`, un ajuste fino mediante LoRA sobre `Qwen/Qwen3.5-2B` en el que el adaptador ya está integrado en los pesos, por lo que se carga con `transformers` estándar sin necesidad de `peft`.

El modelo no está pensado para generar texto libre, sino para responder preguntas estructuradas de tres tipos —elección entre opciones (`choice`), sí/no (`noul`) y puntuación ordinal (`score`)— devolviendo probabilidades calibradas en una sola pasada hacia adelante. Para ello se leen los logits de las letras A, B, C… en la posición de respuesta y se aplica un softmax con temperaturas específicas por tipo de pregunta definidas en `decision_config.json`.

Su relevancia radica en que ofrece una alternativa ligera y determinista a los pipelines de clasificación zero-shot basados en generación: una única pasada, salida probabilística calibrada y soporte multilingüe (inglés, español y portugués) sobre una ventana de contexto heredada de Qwen3.5-2B. El autor reporta una puntuación de 66,7 en la capacidad de OpenDecisions.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-2B, familia `qwen3_5_text`) |
| Parámetros totales | 1.881.825.088 (aproximadamente 1,88B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 (pesos publicados); convertible a GGUF según la model card |
| Idiomas soportados | en, es, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA que posteriormente se fusiona en los pesos base. La variante publicada aquí es la versión *merged*: los pesos ya contienen el adaptador, de modo que el modelo se comporta como un checkpoint convencional de `AutoModelForCausalLM` con 1,88B de parámetros en bf16.

El entrenamiento se orienta a la tarea de decisión tipificada y utiliza un prompt de sistema fijo (`You are a System One decision model...`) junto con plantillas específicas para cada tipo de pregunta. Los conjuntos de datos declarados en la model card incluyen `caiovicentino1/eikos-decisions`, `AmazonScience/massive`, `google-research-datasets/paws-x`, `google/civil_comments`, `nvidia/HelpSteer2`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` y `nvidia/Nemotron-Safety-Guard-Dataset-v3`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal es el mecanismo de lectura de logits: en lugar de generar texto, el modelo restringe la salida a las letras de las opciones y aplica temperaturas por tipo de pregunta (`temperatures` en `decision_config.json`) para obtener probabilidades calibradas. El autor indica que la versión fusionada produce las mismas predicciones y temperaturas que el repositorio del adaptador.

## Capacidades

- Decisión tipificada en tres modalidades: elección entre opciones (`choice`), sí/no (`noul`) y puntuación ordinal (`score`).
- Salida de probabilidades calibradas en una única pasada hacia adelante, con temperaturas por tipo de pregunta.
- Clasificación zero-shot mediante opciones definidas en el prompt.
- Soporte multilingüe en inglés, español y portugués.
- Procesamiento de estado estructurado (JSON o texto) como entrada, tratado como datos y no como instrucciones.
- Integración con `transformers` sin necesidad de `peft` (versión fusionada).
- Compatibilidad con endpoints y con el pipeline `text-classification` de Hugging Face.
- No dispone de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (el prompt de ejemplo desactiva el modo thinking con `enable_thinking=False`).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado del ticket en JSON y una pregunta `choice` con las colas disponibles (facturación, IT, ventas, otros) y devuelve la cola con su distribución de probabilidad, lo que permite aplicar umbrales de confianza para escalado humano.
- Priorización de incidencias: mediante preguntas `noul` ("¿requiere atención en las próximas horas?") y `score` (niveles de severidad ordenados), se obtiene una puntuación esperada y una distribución completa para ordenar la cola de trabajo.
- Moderación de contenido: con los datasets de seguridad de NVIDIA declarados en el entrenamiento, el modelo puede clasificar comentarios como aceptables o problemáticos usando preguntas sí/no y escalas de gravedad.
- Evaluación de calidad de respuestas: usando preguntas `score` con rúbricas ordenadas, se puede puntuar automáticamente la calidad de respuestas generadas por otros modelos en pipelines de evaluación.
- Clasificación de intenciones en asistentes conversacionales: con el dataset MASSIVE como referencia, el modelo puede asignar intenciones y dominios a enunciados de usuario en inglés, español y portugués.
- Detección de paráfrasis o equivalencia semántica: con PAWS-X como referencia, se formulan preguntas `noul` para decidir si dos frases son equivalentes, útil en deduplicación y control de calidad de datos.
- Filtrado previo en pipelines RAG: el modelo puede decidir si un documento recuperado es relevante para la consulta antes de invocar a un modelo generador más costoso, reduciendo latencia y coste.

## Benchmarks y rendimiento

La model card menciona únicamente una puntuación de capacidad de OpenDecisions de 66,7. No se han publicado resultados detallados de benchmarks en la información disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| OpenDecisions (Capability) | 66,7 | Dato reportado por el autor en la model card |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,8 GB de pesos más overhead de activaciones y KV cache, en torno a 5-6 GB en función de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; A100, H100 o L40S para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090; también es viable en cuantización de 4 u 8 bits para GPUs de 6-8 GB.
- Opciones de despliegue: `transformers` (uso previsto, con lectura directa de logits), vLLM según la model card, y conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de una única pasada hacia adelante sobre un modelo de 1,88B, la latencia esperada es baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semillero-systemone-2b-merged | 1,88B | no disponible | Decisión tipificada con probabilidades calibradas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| simg-un/semillero-systemone-2b (adapter) | 1,88B + LoRA | no disponible | Igual que la versión fusionada, requiere `peft` | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no debe usarse como generador de texto libre: su uso previsto es la lectura de logits de letras de opción en la posición de respuesta con el prompt de entrenamiento.
- Cambiar el prompt de sistema o la plantilla de opciones puede degradar las predicciones y la calibración, ya que el modelo fue entrenado con un formato concreto.
- El estado de entrada se trata como datos, pero conviene aplicar saneamiento en producción para evitar inyecciones de prompt en el campo `state`.
- Riesgo de alucinación no aplica en el sentido habitual al no generar texto, pero sí existe riesgo de calibración deficiente en dominios alejados de los datos de entrenamiento.
- Cobertura lingüística limitada a inglés, español y portugués; no se garantiza comportamiento en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de los datasets de entrenamiento declarados, algunos con términos propios (por ejemplo, los de NVIDIA).
- No se especifican en la información disponible la longitud de contexto efectiva ni el comportamiento del modelo con entradas que la excedan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simg-un/semillero-systemone-2b-merged
- Repositorio del adaptador original: https://huggingface.co/simg-un/semillero-systemone-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset `caiovicentino1/eikos-decisions`: https://huggingface.co/datasets/caiovicentino1/eikos-decisions
- Dataset `AmazonScience/massive`: https://huggingface.co/datasets/AmazonScience/massive
- Dataset `google-research-datasets/paws-x`: https://huggingface.co/datasets/google-research-datasets/paws-x
- Dataset `google/civil_comments`: https://huggingface.co/datasets/google/civil_comments
- Dataset `nvidia/HelpSteer2`: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset `nvidia/Nemotron-Safety-Guard-Dataset-v3`: https://huggingface.co/datasets/nvidia/Nemotron-Safety-Guard-Dataset-v3
