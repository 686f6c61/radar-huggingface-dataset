# stevyhacker/Qwen3.5-2B-LokalBot-GGUF

## Resumen

Qwen3.5-2B-LokalBot-GGUF es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por el autor independiente stevyhacker para el proyecto LokalBot, un asistente local ligero. El modelo está especializado en tareas de "Think" locales: generación de notas de reunión con enlaces a la fuente, extracción de decisiones y acciones, retención de memoria de contexto personal, extracción de foco para resúmenes diarios y tool calling nativo. Se distribuye únicamente como cuantización GGUF Q4_K_M calibrada con imatrix.

El modelo parte de la arquitectura de Qwen3.5-2B (transformer denso de aproximadamente 1.880 millones de parámetros según los safetensors del modelo base) y se ha entrenado mediante un merge de LoRA en fp32 con escala 1.0 sobre 4.117 filas verificadas con Swift del dataset abierto v4. Su relevancia radica en que mejora de forma medible al modelo base en tareas concretas de productividad (notas de reunión, memoria personal, extracción estructurada) manteniendo la misma huella de 1,285 GB que el Q4_K_M original, lo que permite sustituirlo directamente en despliegues existentes.

El ajuste está orientado a dos idiomas, inglés y serbio (tanto en alfabeto latino como cirílico), y se distribuye con licencia Apache 2.0. El modelo conserva las capas del tower de visión sin tocar, por lo que sigue siendo compatible con el mmproj-F16.gguf de Qwen3.5-2B si se necesita entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-2B) |
| Parametros totales | 1.881.825.088 (modelo base, safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K por slot en el servidor llama.cpp de LokalBot; evaluado con contexto de 16K |
| Tipos de cuantizacion | Q4_K_M (calibrada con imatrix EN + SR + JSON); única cuantización publicada |
| Idiomas soportados | Inglés (en), serbio (sr, latino y cirílico) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen3.5-2B-LokalBot-v4-Q4_K_M.gguf, 1.285 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3.5-2B, del que hereda la arquitectura completa, incluidas las capas del tower de visión. El ajuste se realizó mediante un merge de LoRA en fp32 con escala 1.0, entrenado sobre 4.117 filas verificadas con Swift procedentes del dataset abierto v4 del proyecto. Los datos de entrenamiento provienen exclusivamente de datasets públicos con licencias Apache-2.0 y ODC-By, además de ejemplos sintéticos generados por modelos maestros de pesos abiertos y validados contra el validador de evidencia y propiedad de LokalBot. No se usaron reuniones privadas de usuarios en el entrenamiento.

La cuantización Q4_K_M está calibrada con imatrix sobre datos en inglés, serbio y JSON, lo que busca preservar el rendimiento en las tareas objetivo tras la compresión. El modelo está pensado para ejecutarse con `enable_thinking=false`, temperatura 0 y contexto de 32K por slot en el servidor llama.cpp incluido en LokalBot. No se documentan innovaciones arquitectónicas propias más allá del ajuste y la calibración de la cuantización; las ganancias provienen del entrenamiento especializado en las tareas de extracción y memoria.

## Capacidades

- Generación de texto conversacional en inglés y serbio (latino y cirílico).
- Generación de notas de reunión con enlaces a la fuente (source-linked meeting notes).
- Extracción de decisiones y acciones a partir de transcripciones de reuniones, con resolución de propietarios de acciones.
- Retención de memoria de contexto personal (Personal Context memory retention), con alta precisión en recuperación y bajo número de recuperaciones no deseadas.
- Extracción de foco para resúmenes diarios (Day Digest focus extraction).
- Tool calling nativo (Ask tool-calling) y bucle de agente multi-paso.
- Salida estructurada en JSON.
- Manejo de contexto largo (evaluado a 16K).
- Capacidad multimodal potencial mediante el mmproj-F16.gguf del modelo base, ya que las capas del tower de visión no se modificaron (no evaluada en la información disponible).

## Casos de uso

- Actas de reunión automáticas: el modelo procesa transcripciones y genera notas con enlaces a la fuente, extrayendo decisiones y acciones; en la suite Private28 completó 28/28 reuniones reales frente a 27/28 del modelo base.
- Gestión de tareas de equipo: extrae acciones con propietarios resueltos (38,3% en Private28 frente a 20,7% del base), adecuado para integrarse en herramientas de seguimiento de proyectos.
- Asistente personal con memoria: retiene contexto personal del usuario con 89,2% de coincidencia exacta en 120 casos retenidos, lo que permite construir asistentes que recuerdan preferencias y datos previos sin inundar de recuperaciones no deseadas (solo 3 frente a 178 del base).
- Resúmenes diarios de actividad: la extracción DayDigest alcanza 90,8% de recall con 63,1% de separación por línea propia, útil para generar digests de foco diario a partir de registros de actividad.
- Pipelines de extracción estructurada: con salida JSON y tool calling nativo, puede integrarse en flujos que conviertan texto libre en estructuras de datos validadas, con menos rechazos del validador (97 frente a 322 en Blind21).
- Agentes multi-paso locales: el bucle de agente multi-paso verificado (6/6 en herramientas nativas) permite construir asistentes que encadenan llamadas a herramientas en entornos de escritorio o servidor local.
- Atención a usuarios serbios: único modelo de la comparativa con soporte explícito de serbio en latino y cirílico, con 13/28 de recall en reuniones serbias o mixtas frente a 8/28 del base.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con `llama.cpp b12977`, `enable_thinking: false`, temperatura 0 y `--jinja --reasoning auto` sobre NVIDIA RTX PRO 6000 Blackwell.

| Suite / métrica | Qwen3.5-2B stock | LokalBot v4-2B |
|---|---:|---:|
| Private28 completadas (28 reuniones) | 27/28 | 28/28 |
| Private28 recall de acciones (147 ref) | 40/147 (27,2%) | 58/147 (39,5%) |
| Private28 propietarios resueltos | 20,7% | 38,3% |
| Private28 recall serbio/mixto (28 ref) | 8/28 | 13/28 |
| Private28 solapamiento de decisiones | 4/58 | 8/58 |
| Private28 rechazos del validador | 200 | 122 (-39,0%) |
| Private28 latencia mediana | 23,99 s | 19,26 s (1,25x más rápido) |
| Blind21 completadas (21 reuniones) | 19/21 | 21/21 |
| Blind21 recall de acciones (85 ref) | 17/85 (20,0%) | 23/85 (27,1%) |
| Blind21 propietarios resueltos | 17,8% | 26,5% |
| Blind21 colapsos a cero acciones | 1 | 0 |
| Blind21 reuniones con decisión / solapamiento | 9/12 / 1/40 | 12/12 / 8/40 |
| Blind21 rechazos del validador | 322 | 97 (-69,9%) |
| Blind21 latencia mediana | 32,55 s | 14,41 s (2,26x más rápido) |

| Memoria de contexto personal (120 casos) | Qwen3.5-0.8B | Qwen3.5-2B stock | LokalBot v4-2B |
|---|---:|---:|---:|
| Inglés: recall útil / no deseados | 0/52 / 195 | 10/52 / 136 | 46/52 / 3 |
| Serbio: recall útil / no deseados | 0/13 / 30 | 0/13 / 42 | 10/13 / 0 |
| Combinado: coincidencia exacta / no deseados | 0/120 / 225 | 14/120 / 178 | 107/120 (89,2%) / 3 |

| Otras suites | Qwen3.5-0.8B | Qwen3.5-2B stock | LokalBot v4-2B |
|---|---:|---:|---:|
| SparkX26 extracción | no disponible | 7/12 (6/12 exactas) | 9/12 (7/12 exactas) |
| Contexto largo 16K | no disponible | 5/6 | 6/6 |
| Herramientas nativas | no disponible | 6/6 | 6/6 |
| Golden6 hechos de rúbrica | no disponible | 70,5% | 88,6% (39/44) |
| Golden6 trampas evitadas | no disponible | 8/12 | 11/12 |
| DayDigest recall | no disponible | 81,5% | 90,8% |
| DayDigest separación por línea propia | no disponible | 46,2% | 63,1% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB de pesos en Q4_K_M más overhead de contexto; con 32K de contexto por slot se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (hardware de referencia de los benchmarks); cualquier GPU consumer con 6 GB o más, como RTX 3060, RTX 4060 o RTX 4090, debería poder ejecutarlo.
- Cabe en GPU consumer: sí, es un modelo de 2B en Q4_K_M de 1,285 GB.
- Opciones de despliegue: llama.cpp (versión b12977 o superior, servidor incluido en LokalBot); también es compatible con otros runners que acepten GGUF, aunque no se documentan pruebas con vLLM, TGI u Ollama.
- Latencia y throughput: latencia mediana de 19,26 s en Private28 y 14,41 s en Blind21 sobre RTX PRO 6000 Blackwell con 32K de contexto por slot; no se publican cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-LokalBot v4 | 1,88B | 32K por slot | Apache 2.0 | GGUF Q4_K_M en HF | Especializado en notas, memoria y tool calling; EN/SR |
| Qwen3.5-2B (stock) | 1,88B | 32K por slot | Apache 2.0 | Múltiples formatos en HF | Base del ajuste; peor en todas las suites evaluadas |
| Qwen3.5-0.8B | ~0,8B (no confirmado) | no disponible | Apache 2.0 | HF | Predecesor en el preset ligero de LokalBot; sustituido por este modelo |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a tareas concretas (notas de reunión, memoria personal, extracción estructurada) y a dos idiomas; su rendimiento en tareas generales fuera de ese dominio no está documentado y podría degradarse respecto al modelo base.
- Solo se publica una cuantización Q4_K_M; no hay versiones en fp16, Q8 ni otras cuantizaciones para quienes necesiten mayor fidelidad.
- El modelo está pensado para ejecutarse con `enable_thinking=false`; el comportamiento con el modo de razonamiento activado no se documenta.
- Riesgo de alucinación inherente a modelos de 2B, especialmente en contextos largos o transcripciones ruidosas; el autor mitiga parte con validadores, pero no elimina el riesgo.
- El soporte multilingüe se limita a inglés y serbio; el rendimiento en castellano u otros idiomas no está evaluado.
- Los benchmarks son autoinformados por el autor, con conjuntos de evaluación propios (Private28, Blind21, SparkX26, Golden6, DayDigest) no estándar en la literatura, por lo que no son directamente comparables con MMLU, HumanEval u otros benchmarks públicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe cumplir también su propia licencia, que no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- El modelo se distribuye como GGUF y requiere un runner compatible; no se garantiza su funcionamiento en todos los frameworks de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Qwen3.5-2B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto LokalBot: https://github.com/stevyhacker/LokalBot
