# Wasabipapi223/Rebound-gemma-4-E4B-GGUF

## Resumen

Rebound (Gemma 4 E4B) GGUF es una versión cuantizada en formato GGUF del modelo Rebound, un ajuste derivado de Gemma 4 E4B en el que el autor ha editado dos matrices de pesos (`mlp.down_proj.weight` en las capas 23 y 29) sin entrenamiento adicional. El objetivo declarado es mejorar el comportamiento en llamadas a herramientas de varios turnos: el modelo "lo intenta de nuevo" cuando una llamada a herramienta falla, en lugar de abandonar la tarea.

El modelo se distribuye en cuantizaciones Q8_0 (8,0 GB) y Q6_K (6,2 GB), orientadas a su uso con llama.cpp. La model card reporta una mejora sustancial en BFCL v4 multi-turn (800 tareas largas de uso de herramientas, con el modo de razonamiento desactivado): 26,9% en Q8_0 frente al 15,4% del modelo original al mismo tamaño, y 27,3% en Q6_K frente al 15,9%. El autor no ofrece versión de 4 bits porque, según sus mediciones, retiene demasiado poco de la mejora (22,8% frente a 14,6%).

Es relevante porque demuestra que una intervención mínima sobre pesos (sin reentrenamiento) puede modificar de forma medible el comportamiento agéntico de un modelo pequeño, y porque el resultado se publica en un formato directamente desplegable con llama.cpp. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo base es `Wasabipapi223/Rebound-gemma-4-E4B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 E4B); detalles de arquitectura no disponibles |
| Parametros totales | 7.518.069.290 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8,0 GB) y Q6_K (6,2 GB); el autor indica que no ofrece 4 bits |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base es Gemma 4) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B y no ha sido entrenado: la model card indica explícitamente "two weight matrices edited and no training". Los cambios se limitan a la matriz `mlp.down_proj.weight` de las capas 23 y 29, tras lo cual el modelo se convirtió a GGUF y se cuantizó con llama.cpp. No se documenta el método exacto de edición de pesos, ni el número de tokens de entrenamiento del modelo base, ni si hubo RLHF/DPO en el proceso original de Gemma 4.

La innovación técnica declarada es de comportamiento, no de arquitectura: el ajuste busca que el modelo reintente llamadas a herramientas fallidas en lugar de rendirse, medido con BFCL v4 multi-turn. La model card recomienda desactivar el modo de razonamiento (thinking) y usar el formato de herramientas propio de Gemma, que es para lo que se hicieron las ediciones. La versión GGUF es solo de texto: no incluye las partes de imagen ni de audio del modelo base.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Uso de herramientas y function calling, con soporte explícito en los tags (`tool-use`, `function-calling`).
- Razonamiento multi-turno con reintento ante fallos de llamada a herramienta, según la evaluación BFCL v4 multi-turn.
- Modo de razonamiento (thinking) disponible en el modelo base, aunque la model card recomienda desactivarlo para el caso de uso de herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no incluidas en esta versión GGUF (solo texto).
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).

## Casos de uso

- Agentes de automatización con herramientas: el modelo está diseñado para reintentar llamadas fallidas en flujos multi-turno, lo que reduce la tasa de abandono en pipelines agénticos con APIs poco fiables.
- Integración en asistentes de desarrollo con llama.cpp: al distribuirse en GGUF Q6_K/Q8_0, puede ejecutarse localmente en estaciones de trabajo y conectarse a herramientas de edición de código o ejecución de comandos.
- Enrutamiento de peticiones a APIs internas: su función de reintento ante errores de llamada es útil en orquestadores donde una llamada fallida no debe detener la tarea completa.
- Evaluación de investigación sobre edición de pesos: sirve como caso reproducible de cómo modificar dos matrices MLP altera el rendimiento en BFCL v4 sin reentrenamiento.
- Chat de texto en local con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso en productos comerciales, siempre que se respeten los términos de la licencia de Gemma 4 enlazada.
- Prototipado de function calling en entornos sin GPU de gran memoria: las cuantizaciones de 6,2 GB y 8,0 GB permiten desplegarlo en hardware de consumo con llama.cpp.
- Benchmarking interno de agentes: puede usarse como línea base comparativa frente a modelos originales al mismo tamaño en tareas BFCL multi-turn.

## Benchmarks y rendimiento

Resultados publicados en la model card para BFCL v4 multi-turn (800 tareas largas de uso de herramientas, thinking desactivado, llama.cpp):

| Cuantizacion | Tamano | Original al mismo tamano | Este modelo |
|---|---:|---:|---:|
| Q8_0 | 8,0 GB | 15,4% | 26,9% |
| Q6_K | 6,2 GB | 15,9% | 27,3% |
| 4 bits (no ofrecida) | no disponible | 14,6% | 22,8% |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,2 GB para Q6_K y 8,0 GB para Q8_0, más el overhead de contexto y de la librería de inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070) para Q6_K, y en GPUs de 12 GB o más para Q8_0.
- Cabe en GPU de consumo: sí, en las cuantizaciones ofrecidas, siempre que la VRAM disponible supere el tamaño del fichero con margen para el contexto.
- Opciones de despliegue: llama.cpp (formato nativo del repo); el tag `endpoints_compatible` sugiere compatibilidad con endpoints del Hub. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 multi-turn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rebound (Gemma 4 E4B) GGUF | 7.518.069.290 | no disponible | 26,9% (Q8_0) / 27,3% (Q6_K) | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E4B original (cuantizado al mismo tamaño) | no disponible | no disponible | 15,4% (Q8_0) / 15,9% (Q6_K) | Apache 2.0 (licencia Gemma 4) | Disponible como modelo base |
| Rebound (Gemma 4 E4B) en 4 bits | 7.518.069.290 | no disponible | 22,8% | Apache 2.0 | No ofrecida por el autor |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: las capacidades de imagen y audio del modelo base no están incluidas en esta versión GGUF.
- La mejora en BFCL v4 multi-turn es modesta en términos absolutos (26,9-27,3%): el modelo sigue fallando en la mayoría de las tareas largas de uso de herramientas.
- No se ofrece cuantización de 4 bits; el autor la descarta por pérdida de rendimiento, lo que limita el despliegue en hardware con menos de 8 GB de VRAM.
- La model card recomienda desactivar el modo de razonamiento y usar el formato de herramientas de Gemma; otros formatos o el modo thinking pueden degradar el comportamiento esperado.
- No se documenta el método de edición de pesos ni se publican evaluaciones fuera de BFCL v4 multi-turn, por lo que el impacto en otras tareas (generación general, matemáticas, código) es desconocido.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; al derivar de Gemma 4, hereda los del modelo base, que no se detallan aquí.
- Licencia: Apache 2.0, pero con enlace a la licencia de Gemma 4 de Google; conviene revisar sus términos antes de uso comercial.
- El modelo no está afiliado ni respaldado por Google; Gemma es una marca de Google LLC.
- Repo con 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Wasabipapi223/Rebound-gemma-4-E4B-GGUF
- Modelo base Rebound: https://huggingface.co/Wasabipapi223/Rebound-gemma-4-E4B
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio BFCL (Gorilla): https://github.com/ShishirPatil/gorilla
