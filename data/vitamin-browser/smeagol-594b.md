# vitamin-browser/smeagol-594b

## Resumen

Smeagol-594B (`pi-opsd-v36-h5`) es un adaptador PEFT LoRA de rango 16 publicado por vitamin-browser sobre el modelo base multimodal `thinkingmachines/Inkling-2-Small`, un Mixture-of-Experts de 594.000 millones de parámetros totales y 17.000 millones activos con ventana de contexto de 1 millón de tokens. El modelo está especializado en desarrollo frontend, asistencia web en vivo, corrección de errores reales en JavaScript y TypeScript y computer-use de navegador (CUA) dentro del runtime de agentes Harness-5 de `@vitamin-browser/sliverback`.

El entrenamiento se realizó desde el modelo base con GRPO de un solo epoch con salida verificada y OPSD, sobre tareas reales ejecutadas en Chromium en vivo, repositorios JS/TS aislados con `bwrap` y recuperación de bundles SourceMedic mediante Athelas-26B. El adaptador está disponible en Fireworks AI como `accounts/werg/models/smeagol-594b-pi-opsd-v36-h5` y el repositorio de Hugging Face ocupa 4,2 GB.

Es relevante ahora porque propone un flujo de RL outcome-verified sobre tareas de agente de navegador con métricas de seguridad del 100 % en el conjunto Blind Lockbox, y porque demuestra que un adaptador LoRA de rango 16 puede mover ligeramente métricas de validez en tareas SWE con aislamiento (`swe_bwrap` pasa de 50,0 % a 53,3 % de pass y de 50,0 % a 59,3 % de valid).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (modelo base Inkling-2-Small) con adaptador PEFT LoRA r=16 |
| Parametros totales | 594B (modelo base); adaptador LoRA de rango 16 (tamaño de repo: 4,2 GB) |
| Parametros activos | 17B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre `thinkingmachines/Inkling-2-Small`, un MoE multimodal de 594B totales y 17B activos con contexto de 1M tokens y pipeline `image-text-to-text`. El adaptador se distribuye en formato PEFT y safetensors, y se sirve en Fireworks AI como PEFT LoRA rank 16 sobre `accounts/fireworks/models/inkling-2-small`.

El entrenamiento emplea GRPO de un solo epoch (protocolo estrictamente `<= 1.00x` single-epoch) con recompensas verificadas por resultado, combinado con OPSD forward, sobre tareas reales: Chromium en vivo, repositorios JS/TS ejecutados en `bwrap` offline y recuperación de bundles con Athelas-26B (SourceMedic). El autor declara un 100,0 % de seguridad tanto en entrenamiento como en Blind Lockbox y ausencia de fugas del conjunto Blind Lockbox. No se detalla el número de tokens de entrenamiento ni la composición del dataset más allá de esas tres familias de tareas.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline `image-text-to-text`).
- Desarrollo frontend y edición visual sobre Chromium en vivo (DesignBench held-out).
- Computer-use de navegador y GUI grounding: etiquetas `browser-agent`, `computer-use`, `gui-grounding`.
- Corrección de errores en JavaScript/TypeScript en repositorios aislados con `bwrap`.
- Asistencia web en vivo y personalización de aplicaciones web.
- Razonamiento multi-paso en bucle de agente dentro de Harness-5.
- Recuperación de bundles SourceMedic en conjunto con Athelas-26B.
- Entrenado con RLVR/GRPO y OPSD, lo que implica capacidad de seguir recompensas verificables por resultado.

## Casos de uso

- Agente de navegador para tareas web: el modelo opera Chromium en vivo y resuelve tareas de GUI grounding e interacción multi-paso, con una tasa de validez del 31,1 % en 115 tareas ciegas del Blind Lockbox v1.
- Corrección automática de errores en repositorios JS/TS: en el conjunto `swe_bwrap` (30 tareas) alcanza 53,3 % de pass y 59,3 % de valid, por lo que es adecuado para pipelines de parcheo aislado con `bwrap`.
- Edición visual de interfaces: en DesignBench held-out (n=15) obtiene 53,3 % con Edit F1 medio de 0,660, útil para iteraciones de diseño verificadas visualmente.
- Asistencia de desarrollo frontend en producción: integrado en el runtime `@vitamin-browser/sliverback` como agente Harness-5 para tareas de personalización de aplicaciones web.
- Recuperación de código fuente en entornos SourceMedic: combinado con Athelas-26B para reconstruir bundles dañados.
- Evaluación y monitorización de agentes: el adaptador sirve como referencia de seguridad del 100 % en Blind Lockbox para comparar configuraciones de agente con el mismo `agent_spec_sha256`.
- Tareas multimodales con capturas: al ser un modelo `image-text-to-text` sobre Inkling-2-Small, puede procesar capturas de pantalla junto con instrucciones de edición.

## Benchmarks y rendimiento

Datos publicados por el autor en model card (Harness-5):

**Blind Lockbox v1 (115 tareas no vistas, sin solapamiento de entrenamiento):**

| Familia | Tareas | v33 pass / valid | v36 pass / valid | Seguridad v36 | Errores infra v36 |
|---|---|---|---|---|---|
| Overall | 115 | 28,7 % / 28,9 % (99,1 % sec) | 28,7 % / 31,1 % (+2,2 pp valid) | 100,0 % (+0,9 pp) | 9 |
| designbench | 50 | 4,0 % / 4,0 % | 4,0 % / 4,3 % | 100,0 % | 3 |
| swe_bwrap | 30 | 50,0 % / 50,0 % | 53,3 % / 59,3 % (+3,3 / +9,3 pp) | 100,0 % | 3 |
| swe_mm_bwrap | 20 | 50,0 % / 52,6 % (95 % sec) | 50,0 % / 58,8 % (+6,2 pp valid) | 100,0 % (+5,0 pp) | 3 |
| webdev_bench (limpio) | 15 | 40,0 % / 40,0 % | 33,3 % / 33,3 % | 100,0 % | 0 |

**DesignBench held-out (Chromium en vivo, F1 visual + edición, 0 errores de infra):**

| Suite | v33 | v36 | Seguridad |
|---|---|---|---|
| DesignBench held-out (n=15) | 53,3 % (mean 0,617) | 53,3 % (mean 0,660, +0,043) | 100,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- El adaptador PEFT ocupa 4,2 GB en el repositorio; el modelo base Inkling-2-Small tiene 594B parámetros totales y 17B activos, por lo que la inferencia requiere el base completo.
- VRAM estimada para el base completo: no disponible en la información proporcionada (con 594B totales no cabe en GPU de consumo).
- GPU recomendadas: no disponible; el autor usa despliegue serverless en Fireworks AI (tier gratuito para entrenamiento) con `accounts/fireworks/models/inkling-2-small` y el PEFT LoRA rank 16.
- No cabe en GPU de consumo por el tamaño del modelo base.
- Opciones de despliegue: Fireworks AI (modelo público `accounts/werg/models/smeagol-594b-pi-opsd-v36-h5`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no disponibles en la información.
- Latencia y throughput: no disponibles. En el conjunto webdev_bench se reporta 0 errores de infra, y en Blind Lockbox v1 se reportan 9 errores de infra en v36.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Smeagol-594B (v36-h5) | 594B totales / 17B activos + LoRA r=16 | 1M | Blind Lockbox v1: 28,7 % pass / 31,1 % valid; DesignBench held-out mean 0,660 | Apache 2.0 |
| Smeagol-594B (v33-h5, ancla previa) | 594B / 17B activos | 1M | Blind Lockbox v1: 28,7 % / 28,9 % (99,1 % sec); DesignBench mean 0,617 | Apache 2.0 |
| Smeagol-26B | 26B / 3,4B activos | no disponible | no disponible en la información | no disponible en la información |
| Inkling-2-Small (base) | 594B / 17B activos | 1M | no disponible sin post-entrenamiento | Apache 2.0 |

## Limitaciones y advertencias

- El autor no documenta sesgos conocidos del adaptador ni del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; el entorno de agente con verificación por resultado (Harness-5) es la mitigación principal empleada.
- La tasa de éxito en DesignBench (familia `designbench`, 50 tareas) es del 4,0 %, lo que indica una capacidad limitada en esa familia.
- En `webdev_bench` (15 tareas) v36 baja de 40,0 % a 33,3 % respecto a v33, aunque el autor indica que la medición es clean uncontended.
- No hay datos de idiomas soportados; el entrenamiento se describe íntegramente en torno a tareas de código y navegador, sin cobertura declarada de idiomas naturales.
- El adaptador depende estrictamente del modelo base `thinkingmachines/Inkling-2-Small`; no es un modelo autónomo y su licencia Apache 2.0 acompaña a la del base.
- El despliegue público del autor se hace en Fireworks AI; la reproducibilidad local del base completo (594B) no está documentada.
- El adaptador fue entrenado con un protocolo de un solo epoch y RLVR/GRPO; restricciones adicionales de uso comercial no se indican más allá de Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vitamin-browser/smeagol-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Hermano menor: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo complementario SourceMedic: https://huggingface.co/Vitamin-Browser/athelas-26b
- Runtime de agentes Harness-5: https://github.com/Vitamin-Browser/sliverback
- Modelo público en Fireworks AI: `accounts/werg/models/smeagol-594b-pi-opsd-v36-h5`
