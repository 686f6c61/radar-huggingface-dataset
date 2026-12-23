# OpenVINO/Muse-Glimmer-1.5-30B-int4-ov

## Resumen

Muse-Glimmer-1.5-30B-int4-ov es la conversion al formato OpenVINO IR del modelo multimodal Muse-Glimmer-1.5-30B de Meta, en su variante cuantizada a 4 bits (INT4). El modelo original es un modelo de lenguaje y vision (image-text-to-text) de 30.000 millones de parametros orientado a conversacion, razonamiento y comprension de imagenes. Esta version ha sido producida por el equipo de OpenVINO para ejecutar inferencia optimizada sobre hardware Intel (CPU, GPU integrada y NPU) sin necesidad de GPUs de gran memoria.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de 30B en equipos con recursos limitados gracias a la cuantizacion INT4 y al runtime de OpenVINO, manteniendo los pesos 4-bit del checkpoint oficial entrenado con quantization-aware training (Muse-Glimmer-1.5-30B-INT4) sin recuantizar. El repositorio ocupa 18,3 GB, lo que da una idea del peso en disco de los pesos en INT4 junto con los componentes de vision y tokenizer.

Se trata de un modelo marcado como experimental por el propio autor: no ha sido validado completamente con OpenVINO y requiere versiones de desarrollo (nightly) de OpenVINO, Optimum Intel y OpenVINO GenAI. Su licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el modelo base es de tipo transformer, detalle no especificado en la informacion) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (pesos 4-bit del checkpoint oficial quantization-aware trained) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, mecanismo de atencion, composicion del dataset o proceso de entrenamiento). Lo que si se indica es que el modelo es multimodal de tipo image-text-to-text, con un pipeline de vision-lenguaje que procesa imagenes junto con texto conversacional.

El punto tecnico destacable de esta version es el proceso de conversion: los pesos del lenguaje mantienen la cuantizacion 4-bit del checkpoint oficial Muse-Glimmer-1.5-30B-INT4, entrenado con quantization-aware training, y se convierten a OpenVINO IR sin recuantizacion adicional. Esto preserva la calidad del modelo original cuantizado y evita la perdida adicional que introduciria una cuantizacion post-entrenamiento. Ademas, el ecosistema incluye un modelo draft (DFlash-2, OpenVINO/Muse-Glimmer-1.5-30B-assistant-int4-ov) para acelerar la generacion mediante decodificacion especulativa, y el pipeline admite el parametro `reasoning_effort` para controlar el esfuerzo de razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno con historial de chat.
- Comprension de imagenes (image-text-to-text): descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Razonamiento con control de esfuerzo mediante el parametro `reasoning_effort` (por ejemplo, "low").
- Soporte de tool calling / function calling: el ejemplo de la model card muestra definicion de herramientas en formato JSON y continuacion de la conversacion con resultados de herramientas.
- Soporte de conversaciones con roles (user, assistant, tool) y plantillas de chat.
- Decodificacion especulativa mediante modelo draft DFlash-2 para acelerar la generacion.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente visual en atencion al cliente: el modelo puede recibir imagenes enviadas por el usuario (capturas de pantalla, fotos de productos) y responder preguntas sobre ellas en conversaciones multi-turno, gracias a su pipeline image-text-to-text y soporte de historial de chat.
- Automatizacion de agentes con herramientas: el soporte de tool calling permite integrar el modelo en flujos donde debe invocar funciones externas (consultas a APIs, bases de datos) y continuar la conversacion con los resultados, como se muestra en el ejemplo de la model card con una funcion de temperatura.
- Analisis de documentos e imagenes en entornos con hardware Intel: al ejecutarse en OpenVINO IR sobre CPU, GPU integrada o NPU, es adecuado para despliegues en portatiles, mini-PCs o servidores sin GPU dedicada, donde un modelo de 30B en INT4 cabe en memoria razonable.
- Prototipado de asistentes multimodales en local: investigadores y desarrolladores pueden probar un modelo de 30B con vision en equipos de consumo usando OpenVINO GenAI, sin depender de servicios en la nube.
- Generacion asistida con decodificacion especulativa: en aplicaciones interactivas donde la latencia importa, el uso del modelo draft DFlash-2 acelera la generacion manteniendo el modelo principal de 30B como verificador.
- Razonamiento controlado por coste: el parametro `reasoning_effort` permite ajustar el esfuerzo de razonamiento segun la tarea (respuestas rapidas con "low" o razonamiento mas profundo cuando se requiera), util en pipelines con presupuesto de latencia variable.
- Evaluacion y benchmarking de cuantizacion INT4: util para comparar la calidad de un modelo 30B cuantizado a 4 bits frente a versiones de mayor precision en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 18,3 GB en disco; con pesos INT4 de un modelo de 30B, se espera un uso de memoria en el entorno de 16-20 GB para inferencia, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible en la informacion. El modelo esta disenado para el runtime OpenVINO, orientado a CPU, GPU integrada Intel y NPU, mas que a GPUs dedicadas de NVIDIA.
- Cabe en GPU de consumo: no se especifica; por el tamano en INT4 (18,3 GB de repo) podria caber en GPUs con 24 GB de VRAM, pero no hay confirmacion oficial.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.VLMPipeline`), Optimum Intel con backend OpenVINO (`OVModelForVisualCausalLM`), y modelo draft DFlash-2 para decodificacion especulativa con backend de atencion `PA`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible.
- Versiones requeridas: OpenVINO nightly 2027.0.0.dev20261218 o superior, Optimum Intel 2.4.1 o superior, transformers 5.15.1, openvino-genai nightly.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-int4-ov | 30B | no disponible | image-text-to-text | Apache 2.0 | OpenVINO IR (INT4) |
| Muse-Glimmer-1.5-30B (original) | 30B | no disponible | image-text-to-text | Apache 2.0 | no disponible |
| Muse-Glimmer-1.5-30B-INT4 (original cuantizado) | 30B | no disponible | image-text-to-text | Apache 2.0 | no disponible |
| Muse-Glimmer-1.5-30B-assistant-int4-ov (draft) | no disponible | no disponible | asistente para decodificacion especulativa | Apache 2.0 | OpenVINO IR (INT4) |

No se dispone de datos de rendimiento ni de contexto para comparar con modelos de otras familias; la comparativa se limita a las variantes del mismo modelo mencionadas en la informacion.

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explicitamente de que no ha sido validado completamente con OpenVINO y usa versiones de desarrollo de Optimum Intel y OpenVINO GenAI; no es recomendable para produccion sin validacion previa.
- Requiere versiones nightly de OpenVINO (2027.0.0.dev20261218 o superior) y openvino-genai nightly, lo que implica inestabilidad potencial de la API.
- Riesgo de alucinacion: no se documenta en la informacion, pero es inherente a los modelos de lenguaje de 30B; debe validarse en tareas criticas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base en el enlace proporcionado.
- La cuantizacion INT4 puede degradar la precision en tareas de razonamiento o vision respecto a versiones de mayor precision; no hay benchmarks publicados que lo cuantifiquen.
- El ejemplo de inferencia usa `reasoning_effort="low"`; no se documentan los valores admitidos ni su efecto medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Muse-Glimmer-1.5-30B-int4-ov
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint INT4 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo draft DFlash-2: https://huggingface.co/OpenVINO/Muse-Glimmer-1.5-30B-assistant-int4-ov
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Documentacion OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Inferencia con Optimum Intel: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-optimum-intel.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
