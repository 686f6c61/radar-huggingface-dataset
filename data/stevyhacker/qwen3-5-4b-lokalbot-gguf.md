# stevyhacker/Qwen3.5-4B-LokalBot-GGUF

## Resumen

Qwen3.5-4B-LokalBot-GGUF es un fine-tune del modelo base Qwen/Qwen3.5-4B, desarrollado por Stevan Bogosavljević (usuario stevyhacker) para su aplicación LokalBot. Se trata de un modelo orientado a tareas de procesamiento de reuniones en dispositivo (on-device), como la generación de notas de reunión con fuentes enlazadas, extracción de decisiones y acciones, retención de memoria de contexto personal y extracción de foco para resúmenes diarios, con soporte nativo de tool calling en inglés y serbio (tanto en alfabeto latino como cirílico).

El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M con calibración imatrix (inglés, serbio y JSON), lo que permite su despliegue en hardware de consumo. La versión recomendada es v4, entrenada sobre 4.117 filas verificadas con Swift, y que corrige los colapsos de "cero acciones" observados en v3 con reuniones reales que contienen hablantes diarizados sin nombre.

Su relevancia actual radica en que demuestra que un modelo de 4B parámetros puede ejecutar tareas estructuradas de extracción de información y tool calling con calidad competitiva frente al modelo base, manteniendo una huella de memoria idéntica (2,741 GB) y con menores tasas de rechazo del validador y menor latencia en el pipeline de LokalBot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; detalles específicos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configurado en las evaluaciones con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M con calibración imatrix (EN + SR + JSON) |
| Idiomas soportados | Inglés (en) y serbio (sr), latino y cirílico |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3.5-4B y se ha especializado mediante fine-tuning con LoRA (escala 1.0 en v4, 0.85 en v3). El entrenamiento se realizó sobre 4.117 filas verificadas con Swift, utilizando exclusivamente datos de licencia abierta: fuentes públicas con licencias Apache-2.0, ODC-By-1.0, CC-BY-4.0, MIT y CC0, además de salidas sintéticas de modelos profesor de pesos abiertos validadas contra el validador de evidencias y propiedad de LokalBot. No se emplearon reuniones privadas de usuarios en el entrenamiento.

La cuantización Q4_K_M se calibró con imatrix específicamente para inglés, serbio y JSON, lo que preserva el rendimiento en tareas estructuradas y multilingües. El modelo está diseñado para ejecutarse con `enable_thinking=false` por defecto en LokalBot, aunque soporta modo thinking (con etiquetas think) cuando se activa mediante `enable_thinking=true`, si bien en las pruebas ThinkOnSmoke6 la versión v4 pasa 4 de 6 casos con una fuga de etiqueta de cierre.

## Capacidades

- Generación de texto conversacional en inglés y serbio (latino y cirílico).
- Generación de notas de reunión con enlaces a fuentes (source-linked meeting notes).
- Extracción de decisiones y acciones a partir de transcripciones de reuniones.
- Retención de memoria de contexto personal (Personal Context Memory Retention).
- Extracción de foco para resúmenes diarios (Day Digest focus extraction).
- Tool calling nativo (Ask tool-calling) con bucle de agente multi-paso.
- Salida estructurada en JSON validada.
- Modo thinking opcional (etiquetas think) mediante `enable_thinking=true`.
- Manejo de hablantes diarizados sin nombre (`them 1..8`, `local 1..3`, `them`, `them unclear`).
- Capacidad multilingüe limitada a inglés y serbio.

## Casos de uso

- Generación automática de notas de reunión: el modelo procesa transcripciones y produce notas estructuradas con enlaces a las fuentes originales, aprovechando su entrenamiento específico en tareas de meeting notes y su ventana de 32K tokens para reuniones largas.
- Extracción de decisiones y acciones en pipelines de productividad: con una tasa de solapamiento de decisiones del 45,0% en el holdout Blind21 (frente al 7,5% del modelo base), es adecuado para sistemas que necesitan identificar compromisos y tareas pendientes en reuniones de trabajo.
- Memoria de contexto personal en asistentes on-device: con una retención del 98,3% en 120 casos held-out (frente al 67,5% del stock) y 13/13 en recuerdo en serbio, el modelo es apto para asistentes personales que deben recordar información del usuario entre sesiones.
- Tool calling y agentes multi-paso: el modelo pasa 6/6 herramientas nativas y bucles de agente multi-paso en SparkX26, por lo que puede integrarse en flujos de automatización que requieran invocar funciones externas (calendario, correo, bases de datos).
- Procesamiento de reuniones en serbio: es uno de los pocos modelos de 4B con fine-tuning específico para serbio (latino y cirícilo) en tareas estructuradas, con 0 derivas al ruso frente a 21 del modelo base en el replay Golden6.
- Resúmenes diarios y extracción de foco: la capacidad de Day Digest focus extraction permite construir resúmenes personalizados de la jornada a partir de múltiples reuniones, con latencia mediana de 5,28 s en Golden6.
- Despliegue en dispositivo con recursos limitados: al ocupar 2,741 GB en Q4_K_M, cabe en GPUs de consumo y en equipos con poca VRAM, lo que lo hace adecuado para aplicaciones de escritorio o móviles con procesamiento local.

## Benchmarks y rendimiento

Evaluaciones realizadas en la misma GPU (NVIDIA RTX PRO 6000 Blackwell) con `llama.cpp v1.0.0` (commit `b1b770d9`), `-c 32768 -ngl 99 --jinja --reasoning on`, `enable_thinking: false`, temperatura 0.

| Benchmark | Métrica | Stock Qwen3.5-4B | LokalBot v4 |
|---|---|---|---|
| Blind21 (21 reuniones EN, 85 acciones ref, 40 decisiones ref) | Trabajos completados | 20/21 | 21/21 |
| Blind21 | Recall de segmentos de acción | 47/85 (55,3%) | 40/85 (47,1%) |
| Blind21 | Recall de acciones de 2 palabras | 44/85 (51,8%) | 38/85 (44,7%) |
| Blind21 | Aciertos limpios con propietario resuelto | 38 | 27 |
| Blind21 | Precisión de acciones candidatas | 27,9% (179 emitidas) | 22,8% (193 emitidas) |
| Blind21 | Tasa de propietario resuelto | 57,0% | 47,2% |
| Blind21 | Solapamiento de segmentos de decisión | 3/40 (7,5%) | 18/40 (45,0%) |
| Blind21 | Reuniones con decisión acertadas | 3/12 | 12/12 |
| Blind21 | Falsos positivos en reuniones sin decisiones (9 mtgs) | 6 | 25 |
| Blind21 | Rechazos del validador | 175 | 69 (-60,6%) |
| Blind21 | Latencia mediana | 24,24 s | 13,64 s (1,78x más rápido) |
| Private28 (28 reuniones reales, 147 acciones ref, 58 decisiones ref) | Recall de acciones | 73/147 (49,7%) | 76/147 (51,7%) |
| Private28 | Solapamiento de decisiones | 0/58 | 14/58 (24,1%) |
| Private28 | Rechazos del validador | 160 | 67 (-58,1%) |
| Private28 | Latencia mediana | 21,88 s | 17,74 s (1,23x más rápido) |
| Personal Context Memory (120 casos held-out) | Retención | 81/120 (67,5%, 12 no deseados) | 118/120 (98,3%, 1 no deseado) |
| Personal Context Memory (serbio) | Recall | 0/13 (9 no deseados) | 13/13 (0 no deseados) |
| Golden6 (replay Swift producción) | Completados | — | 6/6, 8 decisiones, 29 acciones, 1 rechazo, 0 derivas al ruso, 5,28 s mediana vs 6,46 s |
| SparkX26 (extracción + tool calling nativo) | Casos / campos | 8/12, 38/43 campos | 9/12, 39/43 campos; 6/6 herramientas nativas; bucle multi-paso aprobado |
| ThinkOnSmoke6 (`enable_thinking=true`) | Aprobados | — | 4/6 con una fuga de etiqueta de cierre |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,741 GB de pesos en Q4_K_M; con overhead de contexto de 32K tokens, se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; el autor evaluó en NVIDIA RTX PRO 6000 Blackwell con `-ngl 99` (descarga completa a GPU).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y similares; también en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (servidor integrado en LokalBot con `enable_thinking=false`, temperatura 0, contexto 32K), Ollama, y cualquier runtime compatible con GGUF (llama.cpp, KoboldCpp, LM Studio). No se menciona soporte para vLLM o TGI (requieren formatos safetensors y no se distribuyen en este repo).
- Latencia y throughput estimados: latencia mediana de 13,64 s en Blind21 y 17,74 s en Private28 para el pipeline completo de reuniones (RTX PRO 6000 Blackwell, llama.cpp v1.0.0); 5,28 s en Golden6.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento en tareas LokalBot | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B (stock) | 4B | 32K | Apache 2.0 | GGUF Q4_K_M | Blind21: 55,3% acción, 7,5% decisión; Personal Memory: 67,5% | Hugging Face (Qwen/Qwen3.5-4B) |
| Qwen3.5-4B-LokalBot v4 | 4B | 32K | Apache 2.0 | GGUF Q4_K_M | Blind21: 47,1% acción, 45,0% decisión; Personal Memory: 98,3% | Hugging Face (stevyhacker/Qwen3.5-4B-LokalBot-GGUF) |
| Qwen3.5-4B-LokalBot v3 | 4B | 32K | Apache 2.0 | GGUF Q4_K_M | Corrige colapsos de cero acciones de v3; escala LoRA 0,85 | Hugging Face (mismo repo) |

No se dispone de datos comparativos con otros modelos de la misma categoría (por ejemplo, Llama 3.2 3B o Gemma 2 2B) en la información proporcionada.

## Limitaciones y advertencias

- En Blind21, el modelo base stock obtiene mayor recall bruto de acciones (55,3% vs 47,1%, p = 0,2478) y menos falsos positivos de decisión en reuniones sin decisiones (6 vs 25).
- En modo thinking (`enable_thinking=true`), v4 pasa 4/6 casos en ThinkOnSmoke6 con una fuga de etiqueta de cierre; LokalBot lo ejecuta con `enable_thinking=false` por defecto.
- El soporte multilingüe se limita a inglés y serbio; no hay evidencia de rendimiento en otros idiomas.
- Riesgo de alucinación en extracción de acciones y decisiones: la precisión de acciones candidatas es del 22,8% en Blind21, lo que implica una proporción significativa de candidatos no válidos que requieren validación posterior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está especializado en tareas concretas de LokalBot; su uso fuera de ese dominio no está evaluado.
- El recuento de parámetros (4B) proviene del nombre del modelo base y no está verificado; no se debe inferir VRAM a partir de él.
- El modelo se distribuye solo en GGUF Q4_K_M; no hay versiones en safetensors ni en otras cuantizaciones en este repositorio.
- Los benchmarks se realizaron con una configuración específica (llama.cpp v1.0.0, RTX PRO 6000 Blackwell, temperatura 0); el rendimiento puede variar en otro hardware o runtime.

## Enlaces

- Hugging Face: https://huggingface.co/stevyhacker/Qwen3.5-4B-LokalBot-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio LokalBot: https://github.com/stevyhacker/LokalBot
- Perfil del autor: https://stevan.bogosavljevic.me/
- X (Twitter): https://x.com/stevyhacker
- LinkedIn: https://www.linkedin.com/in/stevan-bogosavljevic/
