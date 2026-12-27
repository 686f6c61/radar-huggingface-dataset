# nnumbers/Reflex-27B-B3c

## Resumen

Reflex-27B-B3c es un adaptador LoRA publicado por nnumbers sobre el modelo base Qwen/Qwen3.8-27B. Se presenta como un "modelo de decisión" (decision-model) orientado a agentes y uso de herramientas (tool-use), con un pipeline declarado de clasificación de texto. El repositorio ocupa 0,5 GB, lo que es coherente con un checkpoint de adaptador PEFT y no con los pesos completos de un modelo de 27B.

Es relevante ahora porque los adaptadores LoRA sobre modelos grandes permiten especializar el comportamiento de un LLM (por ejemplo, decidir cuándo invocar una herramienta o seleccionar una acción) con una huella de almacenamiento y unos requisitos de entrenamiento muy inferiores a un fine-tuning completo. La ficha se publica como checkpoint de investigación ("research-checkpoint"), con acceso restringido en Hugging Face, licencia propia nnumbers-open-model-license y soporte declarado de inglés, español y portugués.

No se dispone de información pública sobre el dataset de entrenamiento, hiperparámetros del adaptador, número de tokens vistos ni resultados de evaluación; todos esos campos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.8-27B (transformer); arquitectura del adaptador no disponible |
| Parámetros totales | No disponible (el repositorio de 0,5 GB corresponde al adaptador, no a los 27B del modelo base) |
| Parámetros activos | No es MoE según la información disponible; no disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.8-27B, no especificada en la información proporcionada) |
| Tipos de cuantización | No disponible (al ser un adaptador PEFT en safetensors, la cuantización depende del modelo base y del runtime) |
| Idiomas soportados | Inglés (en), español (es), portugués (pt) |
| Licencia | nnumbers-open-model-license (etiquetada como "other") |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) gestionado con la librería PEFT, que se aplica sobre el modelo base Qwen/Qwen3.8-27B. No se especifican en la información disponible el rango (rank), el alpha, los módulos objetivo del adaptador ni si se entrenó en precisión completa o cuantizado. Tampoco se indica si el modelo base se modificó de alguna otra forma (por ejemplo, con fusiones o podas).

Respecto al entrenamiento, no hay datos sobre el número de tokens, la composición del dataset, el uso de RLHF o DPO, ni las técnicas de optimización empleadas. Las etiquetas del repositorio (reflex, decision-model, agents, tool-use, research-checkpoint) sugieren que el adaptador se entrenó para tareas de decisión en el contexto de agentes y llamadas a herramientas, pero no se aporta evidencia cuantitativa de ello.

## Capacidades

- Clasificación de texto como pipeline declarado en Hugging Face.
- Modelo de decisión (decision-model): selección de acciones o etiquetas dentro de flujos de agente, según las etiquetas del repositorio.
- Soporte de uso de herramientas (tool-use) y de agentes, según las etiquetas declaradas.
- Multilingüe: inglés, español y portugués.
- Capacidades de generación de texto, razonamiento, código o matemáticas: no disponibles de forma explícita, ya que dependen del modelo base y no se documentan en la información proporcionada.
- Modo de pensamiento (thinking) y etiquetas think: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de herramientas en agentes: el adaptador puede utilizarse para decidir qué herramienta invocar en un flujo de agente, clasificando la intención del usuario en categorías predefinidas; es adecuado porque el repositorio se etiqueta explícitamente como decision-model y tool-use.
- Clasificación de intenciones en atención al cliente: aplicar el pipeline de text-classification sobre conversaciones en inglés, español o portugués para derivar tickets a departamentos o activar respuestas predefinidas.
- Filtrado previo en pipelines de recuperación (RAG): decidir si una consulta requiere búsqueda documental o puede responderse directamente, reduciendo latencia y coste de recuperación.
- Control de flujos multi-paso: usar el modelo como componente de decisión que determina si un agente debe continuar, pedir aclaración o finalizar una tarea, integrándolo en un orquestador de agentes.
- Moderación o triaje de contenido en tres idiomas: clasificar mensajes entrantes en categorías de riesgo o prioridad antes de pasarlos a un modelo generativo mayor.
- Prototipado de investigación: al ser un checkpoint de investigación con licencia propia y acceso restringido, sirve como base para experimentos reproducibles de adaptación LoRA sobre Qwen3.8-27B en tareas de decisión.
- Evaluación comparativa de adaptadores: cargar y descargar el adaptador sobre el modelo base para medir la variación en precisión de clasificación frente al modelo base sin adaptar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB; la VRAM real depende del modelo base Qwen/Qwen3.8-27B, que no se detalla en la información disponible.
- Para inferencia con un modelo base de 27B en precisión de 16 bits se requerirían del orden de 54 GB solo para pesos, más memoria para el contexto y el adaptador; no hay datos confirmados en la ficha.
- GPU recomendadas: no disponibles. Con un modelo base de ese tamaño, las opciones habituales serían A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se especifica en la información proporcionada.
- GPU de consumo (RTX 4090, etc.): no disponible; dependería de la cuantización del modelo base, que no se documenta.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, su carga requiere un runtime compatible con PEFT (por ejemplo, Transformers con PEFT). No se listan en la información disponible soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores LoRA comparables ni sobre resultados de evaluación de este adaptador. La única referencia clara es el modelo base Qwen/Qwen3.8-27B, sobre el que se aplica.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| Reflex-27B-B3c | Adaptador LoRA sobre Qwen3.8-27B | No disponible (adaptador de 0,5 GB) | No disponible | nnumbers-open-model-license | Restringido (gated) |
| Qwen/Qwen3.8-27B | Modelo base | 27B (según el identificador) | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Otros adaptadores de decisión | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos del adaptador ni del dataset de entrenamiento.
- Riesgo de alucinación: no evaluado. Al ser un modelo de clasificación/decisión, el riesgo principal no es la alucinación generativa sino la clasificación errónea, que no se ha medido.
- Limitaciones de contexto e idioma: solo se declaran inglés, español y portugués; el resto de idiomas no está soportado de forma explícita. La longitud de contexto no está documentada.
- Restricciones de licencia: la licencia nnumbers-open-model-license se etiqueta como "other"; deben revisarse sus términos antes de cualquier uso comercial. Además, el acceso al repositorio es restringido (gated) y requiere aceptar las condiciones en Hugging Face.
- Checkpoint de investigación: el propio repositorio se etiqueta como research-checkpoint, por lo que no debe asumirse estabilidad ni validación para producción.
- Dependencia del modelo base: el comportamiento final depende de Qwen/Qwen3.8-27B y de su propia licencia y condiciones de acceso, que no se detallan en la información disponible.
- Ausencia de métricas: no hay benchmarks, evaluaciones ni documentación de hiperparámetros, lo que impide verificar el rendimiento real del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/nnumbers/Reflex-27B-B3c
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (referenciado como base_model en los metadatos)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
