# Uniboshi/Inkling-2-Mini-Uncensored-V1

## Resumen

Inkling-2-Mini-Uncensored-V1 es un ajuste fino (finetune) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario Uniboshi en Hugging Face. Se trata de una variante "abliterated" y "chiraliterated" que elimina los mecanismos de rechazo del modelo base, orientada a generacion de texto e imagen-a-texto sin las restricciones de alineacion habituales. El modelo conserva la arquitectura MoE del original y sus aproximadamente 26.400 millones de parametros totales.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El repositorio ocupa 20,2 GB e incluye pesos en safetensors con cuantizacion de 8 bits mediante modelopt, ademas de compatibilidad con endpoints. Es relevante para quienes necesitan un modelo multimodal sin filtros de seguridad para investigacion, generacion creativa o tareas donde el modelo base rechaza peticiones legitimas.

La informacion publica disponible es escasa: no se detallan idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks. Esta ficha se limita a los datos verificables del repositorio y a inferencias tecnicas razonables a partir de la arquitectura y el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en transformer, derivada de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modelopt); safetensors; se desconoce si hay GGUF disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos y capacidad multimodal image-text-to-text. El ajuste fino aplica tecnicas de abliteration y chiraliteration, que consisten en modificar o proyectar fuera las direcciones de activacion asociadas a los comportamientos de rechazo, de modo que el modelo deja de negarse a responder a ciertas peticiones. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en esta variante.

La etiqueta "inkling2_loop" sugiere un pipeline de entrenamiento o inferencia especifico del autor, pero no hay documentacion publica que lo describa. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El modelo base es de tipo conversacional y multimodal, por lo que se asume que conserva la torre de vision del original, aunque no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen-a-texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos.
- Razonamiento y generacion de codigo presumiblemente conservados del base, aunque no verificados en la informacion disponible.
- Ausencia de mecanismos de rechazo (uncensored/abliterated): responde a peticiones que el modelo base filtraria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Modo thinking explicito: no disponible; si el base usa etiquetas think, esta variante podria conservarlas, pero no se confirma.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como responde un modelo sin filtros a peticiones sensibles, comparandolo con el base para analizar el efecto de la abliteration en la utilidad y el sesgo.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas que el modelo base rechazaria, aprovechando la ventana conversacional del MoE.
- Analisis de imagenes en entornos de investigacion: descripcion y extraccion de informacion de imagenes medicas anonimizadas o material de archivo, donde los filtros del base podrian bloquear respuestas legitimas.
- Prototipado de asistentes conversacionales especializados: despliegue en endpoints compatibles para iterar rapidamente sobre dialogos multi-turno con contexto largo, usando la cuantizacion de 8 bits para reducir requisitos de VRAM.
- Red teaming y evaluacion de robustez: uso como modelo adversarial para probar las defensas de otros sistemas o clasificadores de contenido.
- Fine-tuning posterior para dominios concretos: al ser Apache 2.0 y estar disponible en safetensors, sirve como punto de partida para ajustes adicionales en nichos donde el base resulta demasiado restrictivo.
- Generacion de datos sinteticos: produccion de conversaciones e imagenes descritas para aumentar datasets de entrenamiento en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 8 bits: aproximadamente 26-30 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 40-48 GB para contexto largo.
- En fp16/bf16 el modelo completo requeriria del orden de 52-55 GB de VRAM, por lo que no cabe en GPUs de consumo de 24 GB sin cuantizacion adicional.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o dos RTX 4090/3090 de 24 GB en paralelo.
- En consumer GPU: posible en una RTX 4090 de 24 GB solo con cuantizaciones de 4 bits (no confirmadas en el repo) y contexto reducido.
- Opciones de despliegue: transformers (soporte nativo), endpoints compatibles segun la etiqueta del repo; vLLM, llama.cpp u Ollama no estan confirmados para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-V1 | ~26,4 mil millones (MoE) | no disponible | image-text-to-text | Apache 2.0 | gated |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4 mil millones (MoE) | no disponible | image-text-to-text | no disponible | no disponible |
| Alternativas uncensored de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta variante y el modelo base ni con otras alternativas, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Al ser un modelo abliterated, carece de filtros de seguridad: puede generar contenido danino, ilegal o sexualmente explicito; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, especialmente en tareas de vision y en dominios especializados, agravado por la falta de benchmarks publicados.
- La abliteration puede degradar capacidades del modelo base (razonamiento, codigo, coherencia) de forma no cuantificada.
- Idiomas soportados y calidad multilingue no documentados; no se recomienda asumir buen rendimiento en castellano sin evaluacion previa.
- Longitud de contexto desconocida: planificar el despliegue sin asumir ventanas largas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Aunque la licencia es Apache 2.0, el modelo base podria tener condiciones adicionales no reflejadas; verificar antes de uso comercial.
- El repositorio tiene muy pocas descargas y likes (5 y 2 respectivamente), lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Uniboshi/Inkling-2-Mini-Uncensored-V1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
