# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Está post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y se orienta de forma explícita a capacidades de programación agéntica (agentic coding), con entrenamiento sobre cerca de un millón de entornos y tareas en ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D. Emplea una arquitectura híbrida Nemotron-H que combina capas Mamba-2 con un número reducido de capas de atención (6 según las referencias disponibles).

La ficha corresponde a la cuantización GGUF publicada por Xylolabs, que ofrece diez builds cuantizados entre 17,04 GB (Q3_M) y 33,45 GB (Q8_0), generados con cuantización MoE calibrada por Hessian, proyecciones Mamba-2 y de atención en BF16 e importance matrix disjunta con `c=4096`. Esta versión permite ejecutar el modelo con llama.cpp en hardware de consumo, manteniendo una fidelidad medida frente a la referencia BF16 GGUF mediante KL medio y acuerdo Top-1.

La relevancia actual radica en la combinación de un modelo MoE de 30B con solo 3B activos, lo que reduce el coste computacional por token, junto con un contexto declarado de 32.768 tokens en el ejemplo de despliegue y un enfoque de entrenamiento específico para agentes que operan sobre repositorios y terminales. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H híbrida (Mamba-2 + atención) con Mixture-of-Experts |
| Parametros totales | 31.577.940.288 (31,58B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama.cpp (valor máximo no confirmado) |
| Tipos de cuantizacion | Q3_M, IQ4_XS, IQ4_NL, IQ4_NL_M, Q4_1, Q5_0, Q4_K_M, Q5_K_M, Q6_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Nemotron-H de tipo híbrido: combina capas Mamba-2 (state space model) con un conjunto reducido de capas de atención (6 capas de atención según la referencia web) y un bloque Mixture-of-Experts con 30B parámetros totales y 3B activos. Esta configuración reduce el coste por token respecto a un transformer denso del mismo tamaño y mantiene una memoria de estado compacta (se cita un coste de caché de aproximadamente 6 KiB por token en las referencias disponibles).

El post-entrenamiento se realizó sobre NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilación on-policy multidominio (MOPD). El conjunto de datos de entrenamiento agéntico comprende cerca de 1 millón de entornos y tareas repartidos entre ingeniería de software, uso de terminal, programación front-end, ciberseguridad y creación 3D. No se dispone de datos sobre el número de tokens de preentrenamiento ni sobre la composición exacta del dataset.

La versión GGUF de Xylolabs aplica cuantización MoE calibrada con Hessian, mantiene las proyecciones Mamba-2 y de atención en BF16 y utiliza una importance matrix disjunta con `c=4096`. Los builds se evaluaron contra la referencia BF16 GGUF en particiones Wiki, Chat y Held-out, con comparación frente a 22 builds de la comunidad.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Programación agéntica: resolución de tareas de ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.
- Razonamiento multi-paso orientado a agentes, con entrenamiento específico en entornos interactivos.
- Capacidad de operar sobre repositorios y herramientas de línea de comandos (según el enfoque de entrenamiento declarado).
- Soporte multilingüe: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación agéntica en IDE: el modelo puede recibir el estado de un repositorio y ejecutar planes multi-paso de edición de código, aprovechando su entrenamiento en entornos SWE y su ventana de 32.768 tokens para mantener el contexto de varios ficheros.
- Automatización de tareas de terminal: integrado en un agente que interpreta comandos, ejecuta scripts y verifica resultados, gracias al entrenamiento específico en terminal use.
- Generación de código front-end: producción de componentes y maquetación a partir de descripciones, apoyándose en el entrenamiento en desarrollo front-end.
- Análisis de seguridad y ciberseguridad: revisión de código y asistencia en tareas de auditoría, dado el dominio de ciberseguridad incluido en el entrenamiento.
- Despliegue local en estación de trabajo: con el build IQ4_NL_M (18,90 GB) o Q4_K_M (22,79 GB) puede ejecutarse en una GPU de consumo de 24 GB con llama.cpp, manteniendo un acuerdo Top-1 del 90,82% y 93,43% respectivamente frente a la referencia BF16.
- Servicio de inferencia con vLLM o llama-server: el modelo es compatible con endpoints y puede servirse con `llama-server -hf Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF:IQ4_NL_M -ngl 99 -fa on --ctx-size 32768`.
- Evaluación comparativa de cuantizaciones: los datos de KL medio y Top-1 por build permiten elegir el compromiso tamaño/fidelidad adecuado para cada presupuesto de memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa con modelos similares, valores tal como aparecen):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Nemotron-Labs-Cascade-3-30B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |

La model card menciona además ocho benchmarks de programación agéntica y GPQA-Diamond, pero los valores completos no están incluidos en la información proporcionada.

Fidelidad de las cuantizaciones GGUF frente a la referencia BF16 GGUF:

| Fichero | Tamano (GB) | KL medio | Top-1 | ans7 |
|---|---:|---:|---:|:---:|
| Q3_M | 17,04 | 0,1099 | 86,18% | 6/7 |
| IQ4_XS | 17,94 | 0,0854 | 87,62% | 7/7 |
| IQ4_NL | 18,49 | 0,0786 | 88,09% | 7/7 |
| IQ4_NL_M | 18,90 | 0,0458 | 90,82% | 7/7 |
| Q4_1 | 19,90 | 0,0333 | 92,18% | 7/7 |
| Q5_0 | 21,79 | 0,0267 | 93,06% | 7/7 |
| Q4_K_M | 22,79 | 0,0238 | 93,43% | 7/7 |
| Q5_K_M | 25,98 | 0,0182 | 94,36% | 7/7 |
| Q6_M | 29,46 | 0,0099 | 95,75% | 7/7 |
| Q8_0 | 33,45 | 0,0087 | 96,11% | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 17 y 34 GB según el build GGUF (17,04 GB para Q3_M hasta 33,45 GB para Q8_0), más el espacio de caché KV y el estado Mamba-2.
- GPU de consumo: los builds Q3_M, IQ4_XS, IQ4_NL e IQ4_NL_M caben en GPUs de 24 GB (RTX 4090, RTX 3090) con margen para contexto; Q4_K_M (22,79 GB) queda muy ajustado en 24 GB.
- GPU de centro de datos: A100 40/80 GB, H100, L40S y similares permiten builds Q6_M y Q8_0 con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF; el modelo está etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles. La referencia web menciona un coste de caché de aproximadamente 6 KiB por token, lo que reduce el consumo de memoria en contextos largos.
- Al ser un MoE con 3B parámetros activos, el coste computacional por token es sustancialmente menor que el de un modelo denso de 30B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | SWE Verified | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B | 3B | 32.768 (ejemplo) | 75,7 | OpenMDW 1.1 | GGUF (Xylolabs), base en NVIDIA |
| Qwen3.6 35B-A3B | 35B | 3B | no disponible | 73,4 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | 76,0 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B | 5B | no disponible | 79,2 | no disponible | no disponible |
| Qwen3.8 27B | 27B | denso | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta; como modelo de 30B con 3B activos, el riesgo en tareas de razonamiento abierto puede ser mayor que en modelos densos de mayor tamaño.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe más allá del inglés.
- Longitud de contexto: el ejemplo de despliegue usa 32.768 tokens, pero no se confirma el máximo real de la arquitectura.
- Licencia: OpenMDW 1.1; es necesario revisar sus términos antes de uso comercial, ya que el Hub la etiqueta como `other`.
- Las cuantizaciones de menor tamaño (Q3_M, IQ4_XS) degradan la fidelidad (KL medio 0,1099 y 0,0854; Top-1 86,18% y 87,62%), lo que puede afectar a tareas agénticas sensibles a errores.
- El modelo está orientado a programación agéntica; su rendimiento en otras tareas (matemáticas, visión, conversación general) no está documentado.
- El repositorio GGUF ocupa 225,8 GB en total por contener los diez builds; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de preentrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Artículo de terceros: https://dev.to/ginigen_ai_010d9180cbbdb1/nemotron-cascade-3-30b-a3b-on-your-own-device-agentic-coding-in-21-gib-and-a-cache-of-6-kib-per-5185
