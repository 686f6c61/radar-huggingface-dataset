# stevyhacker/Qwen3.5-2B-LokalBot-GGUF

## Resumen

Qwen3.5-2B-LokalBot-GGUF (v4) es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por Stevan Bogosavljević (usuario stevyhacker) para el proyecto LokalBot. Se trata de una cuantización Q4_K_M calibrada con imatrix, orientada a tareas locales ligeras de "pensamiento" (think tasks): generación de notas de reunión con enlaces a fuentes, extracción de decisiones y acciones, retención de memoria de contexto personal, extracción de foco para resúmenes diarios y tool calling nativo en inglés y serbio (tanto en alfabeto latino como cirílico).

El modelo parte de Qwen3.5-2B, un transformer de aproximadamente 1.882 millones de parámetros, y ha sido ajustado con 4.117 filas verificadas en Swift procedentes de un dataset de licencia abierta (v4). El resultado es un GGUF de 1,285 GB que sustituye a Qwen3.5-0.8B en el preset ligero de LokalBot y que, según el autor, supera al Qwen3.5-2B original en todas las suites de evaluación con el modo de pensamiento desactivado.

Su relevancia actual radica en que demuestra que un ajuste fino pequeño y bien dirigido sobre un modelo de 2B puede mejorar de forma sustancial tareas estructuradas de extracción y memoria personal en un entorno local, con licencia Apache 2.0 y sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (~1.88B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K por slot en el servidor llama.cpp de LokalBot (evaluado con contexto de 16K en la suite SparkX26) |
| Tipos de cuantizacion | Q4_K_M (imatrix calibrada con EN + SR + JSON) |
| Idiomas soportados | Inglés (en) y serbio (sr), latino y cirílico |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-2B original mediante LoRA con escala 1.0 y fusión en fp32, entrenado sobre 4.117 filas verificadas en Swift procedentes del dataset abierto v4. La cuantización final es Q4_K_M con calibración imatrix específica para inglés, serbio y JSON, lo que explica que el archivo resultante (1.285 GB) coincida en tamaño con el Qwen3.5-2B-Q4_K_M original.

El entrenamiento se realizó exclusivamente con datos de licencia abierta (Apache 2.0 y ODC-By) y ejemplos sintéticos de profesores de pesos abiertos, validados contra el validador de evidencias y propiedad de LokalBot en producción. No se usaron reuniones privadas de usuarios en el entrenamiento. Las capas de visión del modelo base se dejaron intactas, por lo que el mmproj-F16.gguf original sigue siendo compatible si se usa entrada multimodal. El autor indica que el modelo funciona con el servidor llama.cpp incluido en LokalBot con enable_thinking=false, temperatura 0 y 32K de contexto por slot.

## Capacidades

- Generación de texto conversacional en inglés y serbio (latino y cirílico).
- Extracción estructurada de notas de reunión con enlaces a fuentes.
- Extracción de decisiones, acciones y propietarios responsables a partir de transcripciones.
- Retención de memoria de contexto personal (Personal Context).
- Extracción de foco para resúmenes diarios (Day Digest).
- Tool calling nativo (Ask tools) y bucle de agente multi-paso.
- Salida estructurada en JSON.
- Compatibilidad con mmproj-F16.gguf para entrada multimodal si se requiere.
- Modo de pensamiento desactivable (etiquetas think) para inferencia rápida.

## Casos de uso

- Notas de reunión con trazabilidad: el modelo genera notas estructuradas con enlaces a las fuentes originales de la transcripción, lo que permite auditar cada afirmación. Es adecuado porque el ajuste fino se entrenó específicamente con el validador de evidencias de LokalBot.
- Extracción de acciones y propietarios: en flujos de trabajo de gestión de proyectos, el modelo identifica tareas pendientes y asigna responsables a partir de reuniones reales, con una tasa de acierto de propietarios del 38,3% en Private28 frente al 20,7% del modelo base.
- Memoria personal persistente: para asistentes personales locales que deben recordar preferencias y contexto del usuario entre sesiones, el modelo logra 46/52 aciertos de recuperación en inglés con solo 3 recuperaciones no deseadas, frente a 136 del modelo base.
- Resúmenes diarios con separación de líneas: en la generación de digests diarios, el modelo alcanza un 63,1% de separación por línea propia (frente al 46,2% del base) y cero fugas de ruido, lo que lo hace útil para resúmenes de actividad personal.
- Agentes locales con tool calling: el modelo soporta tool calling nativo y bucles de agente multi-paso, lo que permite integrarlo en asistentes que consultan calendarios, correo o bases de datos locales sin salir del dispositivo.
- Atención al cliente en serbio e inglés: con soporte para ambos idiomas y sus alfabetos, el modelo puede gestionar conversaciones multi-turno en entornos bilingües con 32K de contexto por slot.
- Extracción de información en pipelines de CI/CD: la salida JSON estructurada y la baja tasa de rechazos del validador (97 frente a 322 en Blind21) lo hacen adecuado para tareas de extracción automatizada en producción.

## Benchmarks y rendimiento

Los resultados publicados por el autor se obtuvieron en una NVIDIA RTX PRO 6000 Blackwell con llama.cpp b12977, con enable_thinking=false, thinking_budget_tokens=0 y temperatura 0.

| Suite / Metrica | Stock Qwen3.5-2B | v4-2B (s=1.0) |
|---|---:|---:|
| Private28 completadas (28 reuniones) | 27/28 | 28/28 |
| Private28 recall de acciones (147 ref) | 40/147 (27,2%) | 58/147 (39,5%) |
| Private28 propietarios resueltos | 20,7% | 38,3% |
| Private28 recall serbio y mixto (28 ref) | 8/28 | 13/28 |
| Private28 rechazos del validador | 200 | 122 (-39,0%) |
| Private28 latencia mediana | 23,99 s | 19,26 s (1,25x) |
| Blind21 completadas (21 reuniones) | 19/21 | 21/21 |
| Blind21 recall de acciones (85 ref) | 17/85 (20,0%) | 23/85 (27,1%) |
| Blind21 propietarios resueltos | 17,8% | 26,5% |
| Blind21 rechazos del validador | 322 | 97 (-69,9%) |
| Blind21 latencia mediana | 32,55 s | 14,41 s (2,26x) |
| Memoria en inglés (96 casos, 52 gold) | 10/52 útil, 136 no deseado | 46/52 útil, 3 no deseado |
| Memoria en serbio (24 casos, 13 gold) | 0/13 útil, 42 no deseado | 10/13 útil, 0 no deseado |
| SparkX26 extracción | 6/12 exacto | 7/12 exacto (9/12 total) |
| SparkX26 contexto largo 16K | 5/6 | 6/6 |
| Golden6 hechos de rúbrica | 70,5% | 88,6% |
| DayDigest recall | 81,5% | 90,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para los pesos en Q4_K_M, más overhead de contexto; con 32K de contexto se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada en las evaluaciones del autor), A100, H100 para despliegues de mayor concurrencia; RTX 4090 y RTX 3090 para uso local de alta velocidad.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4070, etc.); también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (versión b12977 o superior, recomendada por el autor), Ollama, vLLM con soporte GGUF, TGI con backend GGUF.
- Latencia y throughput estimados: latencia mediana de 14,41 s en Blind21 y 19,26 s en Private28 sobre RTX PRO 6000 Blackwell con llama.cpp b12977; el modelo es 1,25x a 2,26x más rápido que el base en esas suites.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-LokalBot v4 (este) | ~1.88B | 32K | Apache 2.0 | Hugging Face (GGUF) | Ajuste fino para tareas LokalBot en EN/SR |
| Qwen3.5-2B (stock) | ~1.88B | 32K | Apache 2.0 | Hugging Face | Modelo base; peor en extracción estructurada y memoria |
| Qwen3.5-0.8B | ~0.8B | no disponible | Apache 2.0 | Hugging Face | Preset ligero anterior de LokalBot; 0/52 recall en inglés |
| Qwen3.5-2B-Q4_K_M (stock) | ~1.88B | 32K | Apache 2.0 | Hugging Face | Mismo tamaño de archivo (1.285 GB) que este ajuste |

## Limitaciones y advertencias

- El ajuste fino está especializado en tareas LokalBot (notas de reunión, memoria personal, digests); su rendimiento en tareas generales fuera de ese dominio no está evaluado.
- Soporte lingüístico limitado a inglés y serbio (latino y cirílico); no se han publicado evaluaciones en otros idiomas.
- Riesgo de alucinación en extracción de acciones y decisiones: aunque el validador reduce rechazos, el recall de acciones es del 39,5% en Private28, lo que implica que más de la mitad de las acciones de referencia no se recuperan.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene sus propias condiciones que deben revisarse.
- El modelo se entrenó con datos sintéticos de profesores de pesos abiertos; puede heredar sesgos de esos profesores.
- Las evaluaciones se realizaron con configuración específica (enable_thinking=false, temperatura 0, llama.cpp b12977); otros entornos pueden dar resultados distintos.
- El modelo está pensado para ejecución local en el servidor llama.cpp de LokalBot; no se ha validado en otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Qwen3.5-2B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio LokalBot: https://github.com/stevyhacker/LokalBot
- Perfil del autor: https://stevan.bogosavljevic.me/
- X del autor: https://x.com/stevyhacker
- LinkedIn del autor: https://www.linkedin.com/in/stevan-bogosavljevic/
