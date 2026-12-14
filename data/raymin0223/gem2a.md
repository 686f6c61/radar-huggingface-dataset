# raymin0223/Gem2a

## Resumen

Gem2a es un checkpoint de investigación desarrollado por Sangmin Bae (usuario raymin0223) a partir de Gemma 4 E4B IT de Google, entrenado para la competición White Circle Halo en la categoría de post-entrenamiento de Gemma. El objetivo es mejorar las capacidades de uso de herramientas (tool use) y razonamiento multi-paso en un modelo pequeño mediante una arquitectura de doble pasada sobre capas intermedias y entrenamiento por refuerzo con recompensas de verificador.

La innovación principal es la aplicación repetida de las capas 7 a 24, una o dos veces por token, con un mecanismo denominado Cross-Loop Differential Attention que permite a la segunda pasada leer los mensajes generados en la primera. Esto eleva el coste de inferencia de 42 a 60 aplicaciones de capa por token y añade 323,55 millones de parámetros respecto al checkpoint original completo. El modelo resultante tiene aproximadamente 8.260 millones de parámetros totales.

Es relevante porque explora una vía poco convencional para mejorar agentes de herramientas sin aumentar el número de parámetros de forma masiva, combinando profundidad de cómputo adaptativa con destilación inversa on-policy desde un profesor de 31B. Los resultados en desarrollo muestran una mejora moderada frente al modelo base en tareas de agentes, aunque con matices según el benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B, con doble pasada sobre capas 7-24 y Cross-Loop Differential Attention |
| Parametros totales | 8.264.654.666 (8,26B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, con código personalizado (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B IT y modifica el flujo de cómputo para permitir aplicar las capas 7 a 24 una o dos veces por token. La segunda pasada utiliza Cross-Loop Differential Attention para leer los mensajes de la primera pasada, lo que añade trabajo de inferencia (de 42 a 60 aplicaciones de capa por token) y 323,55 millones de parámetros adicionales. El modelo arranca por defecto en modo de dos pasadas y expone un método `set_loop_passes` para alternar entre una y dos pasadas, recomendándose reiniciar la caché KV tras cambiar la profundidad.

El entrenamiento se realizó en el marco Halo con recompensas de verificador y On-Policy Reverse Distillation desde un profesor congelado de Gemma 4 31B IT, cuya contribución se anuló progresivamente hasta el update 30. Gemma 4 12B IT se usó para simular clientes en el catálogo de entrenamiento de agentes v3.0, que aportó 1.376 asignaciones sobre 1.069 tareas distintas hasta el update 43. Los pesos exportados corresponden a ese update 43. No se detalla el número de tokens de entrenamiento ni la composición completa del dataset más allá de esta descripción.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes.
- Uso de herramientas (tool use) y function calling, evaluado en AppWorld y τ² Support.
- Razonamiento agéntico con planificación en varios pasos dentro de entornos simulados.
- Capacidad multimodal de entrada imagen-texto heredada del pipeline image-text-to-text del modelo base.
- Soporte de profundidad de cómputo configurable (una o dos pasadas) para ajustar coste y precisión.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan modos de pensamiento explícitos ni capacidades de audio.

## Casos de uso

- Automatización de soporte al cliente: el modelo se entrenó con clientes simulados por Gemma 4 12B IT y evalúa en τ² Support, por lo que encaja en flujos de atención con uso de herramientas internas (consultas a CRM, gestión de tickets) en inglés.
- Agentes de operaciones sobre aplicaciones: su evaluación en AppWorld sugiere uso en tareas que requieren invocar APIs y manipular estado de aplicaciones dentro de un sandbox con permisos supervisados.
- Enrutamiento y orquestación de herramientas en pipelines: el soporte de tool calling permite integrarlo como planificador que decide qué función invocar en cada paso.
- Investigación en post-entrenamiento: sirve como banco de pruebas para estudiar destilación inversa on-policy y recompensas de verificador en modelos pequeños.
- Prototipado de agentes multi-paso en entornos controlados: la doble pasada ofrece un compromiso entre coste y calidad que puede activarse o desactivarse según la fase del pipeline.
- Evaluación comparativa de arquitecturas de bucle: útil para medir el efecto de repetir capas intermedias frente a aumentar parámetros en tareas de agentes.
- Experimentos académicos de competición: reproduce el setup de White Circle Halo para comparar checkpoints en las mismas 214 tareas Dev v3.0.

## Benchmarks y rendimiento

Resultados de desarrollo sobre 214 tareas Dev v3.0, media de pass@1 sobre semillas 42, 43 y 44, con ponderación equitativa entre benchmarks:

| Benchmark | Una pasada | Dos pasadas |
|---|---:|---:|
| AppWorld | 32,76% | 37,36% |
| τ² Support | 67,27% | 70,30% |
| AgentHop | 43,56% | 40,26% |
| Media | 47,87% | 49,31% |

El modelo base Gemma 4 E4B IT promedió 29,92% en las mismas tareas y semillas. La doble pasada consumió más tokens de salida en los tres benchmarks y obtuvo peor resultado en AgentHop. El autor advierte que estas mediciones no aíslan el efecto de componentes individuales ni demuestran generalización.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16-17 GB solo para pesos, más caché KV y activaciones; el repositorio ocupa 16,6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue cómodo en BF16; en consumer, RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado, y GPUs de 16 GB requerirían cuantización no documentada.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 5090) en BF16; en GPUs de 12-16 GB no está garantizado sin cuantización, que no se documenta.
- Despliegue: Transformers 5.24.1 con `trust_remote_code=True` para carga directa en Python; vLLM requiere un entorno separado según la model card. Transformers 5.12.1 no es compatible por falta del import KVSharingDict.
- Latencia y throughput: no disponibles; la doble pasada incrementa el coste de cómputo de 42 a 60 aplicaciones de capa por token respecto al modelo base.
- Es necesario descargar el snapshot completo y revisar los módulos Python incluidos antes de ejecutar, dado el uso de código personalizado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento agentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gem2a (este) | 8,26B | no disponible | 49,31% media Dev v3.0 (dos pasadas) | apache-2.0 | Hugging Face |
| Gemma 4 E4B IT | no disponible | no disponible | 29,92% media Dev v3.0 | apache-2.0 | Hugging Face |
| Gemma 4 12B IT | no disponible | no disponible | no disponible (usado como simulador de clientes) | no disponible | Hugging Face |
| Gemma 4 31B IT | no disponible | no disponible | no disponible (usado como profesor) | no disponible | Hugging Face |

La comparación directa con el modelo base es la única con datos numéricos publicados en la información disponible. No se aportan cifras de los modelos de 12B y 31B en las mismas tareas.

## Limitaciones y advertencias

- Solo se evaluaron tareas de texto; las capacidades multimodales heredadas no están validadas en este checkpoint.
- El modelo está entrenado y evaluado únicamente en inglés.
- La doble pasada aumenta el consumo de tokens de salida y empeora el resultado en AgentHop, por lo que no es una mejora uniforme.
- El autor advierte que los resultados son de desarrollo, no aíslan componentes y no demuestran generalización.
- Riesgo de alucinación en tool calling: se recomienda uso en sandbox con permisos de herramientas supervisados.
- El código personalizado (`trust_remote_code`) implica revisar los módulos Python antes de ejecutar en producción.
- La licencia apache-2.0 aplica al modelo base, pero el framework de entrenamiento y los datasets tienen sus propios términos.
- No se documentan sesgos específicos ni límites de contexto; el checkpoint es de investigación y no está pensado como producto final.
- El modelo arranca en modo de dos pasadas por defecto, lo que puede sorprender en despliegues que esperen el comportamiento del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raymin0223/Gem2a
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Profesor 31B: https://huggingface.co/google/gemma-4-31B-it
- Simulador de clientes 12B: https://huggingface.co/google/gemma-4-12B-it
- Guía de evaluación Halo: https://github.com/raymin0223/halo/blob/work/competition/gemma12b/reproduce/EVALUATION.md
- Instrucciones de entrenamiento y restauración: https://github.com/raymin0223/halo/blob/work/competition/gemma12b/reproduce/README.md
- Writeup del modelo: https://huggingface.co/spaces/raymin0223/gem2a
- Dataset de entrenamiento: https://huggingface.co/datasets/raymin0223/gem2a-agents-v3
