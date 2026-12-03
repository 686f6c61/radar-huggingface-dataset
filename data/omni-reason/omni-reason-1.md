# Omni-Reason/Omni-Reason-1

## Resumen

Omni-Reason-1 es un modelo generativo de video-a-video de 13.124.889.728 parámetros (aproximadamente 13,125 mil millones) desarrollado por Omni-Reason. Su propuesta central es unificar más de 300 tareas de visión por computador bajo una única interfaz: el modelo recibe un vídeo de entrada, una instrucción en lenguaje natural y, opcionalmente, medios de referencia, y genera un vídeo como respuesta a la tarea solicitada. Según la model card, se entrenó sobre un subconjunto de 170 tareas de Omni-Reason-Data y se evaluó con Omni-Reason-Bench, que abarca 340 tipos de tareas visuales.

El checkpoint se distribuye en formato diffusers (safetensors) con el pipeline `OmniReasonPipeline`, en shards bfloat16 dentro del directorio `transformer/`, con un tamaño de repositorio de 56,1 GB. La etiqueta de 13B corresponde exclusivamente al transformer generador; los codificadores de texto y otros componentes de soporte quedan fuera de ese recuento.

Es relevante ahora porque plantea un cambio de paradigma frente a los modelos especializados por tarea: en lugar de entrenar un modelo por cada problema de visión (segmentación, detección, seguimiento, edición, etc.), un solo modelo generalista resuelve la tarea mediante instrucciones. La model card indica que supera 101 de las 170 tareas principales de Omni-Reason-Bench, con un criterio de al menos tres pasadas explícitas por muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo de vídeo (pipeline diffusers `OmniReasonPipeline`); detalles internos no disponibles |
| Parametros totales | 13.124.889.728 (aproximadamente 13,125 mil millones, solo transformer generador) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia no estándar; consultar términos del autor) |
| Formato de pesos | safetensors (shards bfloat16 en `transformer/`, formato diffusers) |

## Arquitectura y entrenamiento

La información disponible confirma que Omni-Reason-1 es un modelo de generación de vídeo de 13B parámetros implementado como pipeline de diffusers (`OmniReasonPipeline`), con pesos en bfloat16 distribuidos en shards. La interfaz es video-to-video: entrada de vídeo más instrucción más referencia opcional, salida de vídeo. No se detalla en la información proporcionada si el backbone es un transformer de difusión, un modelo autorregresivo de tokens de vídeo o una arquitectura híbrida, ni se especifican los mecanismos de atención o las innovaciones de decodificación.

En cuanto al entrenamiento, la model card indica que el modelo se entrenó sobre un subconjunto de 170 tareas de Omni-Reason-Data, un conjunto de datos unificado que cubre 340 tipos de tareas visuales. No se especifica el número de tokens, la composición exacta del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan detalles sobre el preentrenamiento multimodal ni sobre el alineamiento. La evaluación se realiza con Omni-Reason-Bench, con un criterio de éxito de al menos tres pasadas explícitas por muestra.

## Capacidades

- Generación de vídeo condicionada por instrucciones: transforma un vídeo de entrada según una orden en lenguaje natural y produce un vídeo de respuesta.
- Cobertura de más de 300 tareas de visión por computador bajo una interfaz unificada, según la model card.
- Uso de medios de referencia opcionales como condicionamiento adicional para la tarea.
- Evaluación en 170 tareas principales del benchmark Omni-Reason-Bench (101 superadas según el autor).
- Soporte de inferencia en Trainium2 (Neuron) y en GPUs NVIDIA (CUDA) en entornos separados.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se documentan idiomas.
- Modo thinking, visión estática, audio: no disponible en la información proporcionada.

## Casos de uso

- Edición y transformación de vídeo por instrucción: el modelo recibe un clip y una orden textual (por ejemplo, cambiar el estilo, eliminar objetos o modificar escenas) y devuelve el vídeo editado, lo que encaja con su pipeline video-to-video nativo.
- Anotación automática de vídeo para datasets de visión: dado un vídeo sin etiquetas, se le pide la tarea de anotación correspondiente (segmentación, detección o seguimiento expresados como vídeo de salida) para acelerar la construcción de corpus etiquetados.
- Prototipado rápido de pipelines de visión: en lugar de integrar varios modelos especializados, un equipo puede usar una sola interfaz instrucción-vídeo para validar tareas de visión en fase de investigación.
- Investigación en modelos generalistas de visión: Omni-Reason-Bench y Omni-Reason-Data permiten reproducir y comparar el enfoque unificado frente a modelos por tarea.
- Generación de vídeo condicionada por referencia: con medios de referencia opcionales, se puede guiar la salida hacia un estilo, objeto o apariencia concretos en flujos creativos.
- Evaluación comparativa de tareas visuales: usar el modelo como baseline en 170 tareas principales para medir la cobertura de un sistema de visión generalista.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Omni-Reason-Bench (Main) | 101 de 170 tareas superadas | Criterio: al menos tres pasadas explícitas por muestra |
| Omni-Reason-Bench (total de tipos de tarea) | 340 tipos de tareas cubiertos por el benchmark | El modelo se entrenó en un subconjunto de 170 tareas |

No se han publicado en la información disponible resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- Primera ejecución en Trainium: un chip Trainium2 (backend Neuron).
- Primera ejecución en CUDA: al menos 48 GB de VRAM y 64 GiB de RAM de host, según los ejemplos de la model card.
- VRAM estimada para inferencia: los pesos en bfloat16 suman aproximadamente 26 GB solo para el transformer de 13B; con codificadores de texto y componentes auxiliares el requisito práctico se sitúa en el entorno de 48 GB indicado por el autor.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para mayor holgura; en consumer, una RTX 4090 de 24 GB no cubre por sí sola el requisito de 48 GB indicado, por lo que no cabe en GPU de consumo sin cuantización adicional no documentada.
- Opciones de despliegue: diffusers con `OmniReasonPipeline`; backend Trainium2/Neuron; backend CUDA documentado en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son backends de modelos de lenguaje, no aplicables directamente a este pipeline de vídeo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omni-Reason-1 | 13,125 mil millones | no disponible | Video-to-video generalista, 300+ tareas de visión | other | Hugging Face (diffusers), plataforma alojada |
| Gemini Omni | no disponible | no disponible | Generación y edición de vídeo conversacional | propietaria | Aplicación Gemini (propietaria) |
| Veo (Gemini) | no disponible | no disponible | Generación de vídeo | propietaria | Aplicación Gemini (propietaria) |

No se dispone de datos de benchmarks ni de especificaciones técnicas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia "other": no es una licencia estándar de código abierto; es imprescindible revisar los términos del autor antes de cualquier uso comercial.
- El acceso alojado gratuito en la plataforma está limitado a investigación no comercial, según la model card.
- Solo se ha evaluado y entrenado en un subconjunto de 170 tareas de las 340 del benchmark; la cobertura real fuera de ese subconjunto no está documentada.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación o artefactos generativos.
- No se especifican la longitud de contexto, los límites de duración o resolución de vídeo, ni las condiciones de contorno del pipeline.
- El requisito de 48 GB de VRAM y 64 GiB de RAM de host condiciona el despliegue en producción y excluye GPUs de consumo sin cuantización adicional no documentada.
- Los resultados de Omni-Reason-Bench los reporta el propio autor; no se dispone de replicación independiente en la información proporcionada.
- No se documentan mecanismos de seguridad, filtrado de contenido ni mitigaciones para usos indebidos en generación de vídeo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omni-Reason/Omni-Reason-1
- Sitio web oficial: https://omni-reason.com/
- Paper: https://omni-reason.com/paper
- Repositorio GitHub: https://github.com/hokindeng/omni-reason
- Arquitectura del modelo: https://github.com/hokindeng/omni-reason/tree/main/model
- Guía de ejecución en Trainium: https://github.com/hokindeng/omni-reason/blob/main/model/trainium.md
- Guía de ejecución en GPU (CUDA): https://github.com/hokindeng/omni-reason/blob/main/model/cuda.md
- Entrenamiento: https://github.com/hokindeng/omni-reason/tree/main/training
- Guía de API y CLI: https://platform.omni-reason.com/api
- Datos: https://platform.omni-reason.com/data
- Benchmark: https://platform.omni-reason.com/bench
- Plataforma (registro): https://platform.omni-reason.com/register
