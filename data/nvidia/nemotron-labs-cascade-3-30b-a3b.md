# nvidia/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA, con 30.000 millones de parámetros totales y 3.000 millones activos por token. Se post-entrena a partir del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 y está orientado específicamente a tareas de codificación agéntica, uso de herramientas y razonamiento multi-paso.

Su relevancia radica en que NVIDIA ha escalado masivamente los entornos y datos de entrenamiento para codificación agéntica, construyendo cerca de 1 millón de entornos y tareas que cubren ingeniería de software (SWE), uso de terminal, desarrollo front-end, ciberseguridad y creación 3D. El modelo se entrena con Cascade RL y destilación on-policy multidominio (MOPD), y se publica bajo la licencia OpenMDW 1.1.

Con solo 3B parámetros activos, el modelo busca ofrecer capacidades de nivel frontier en tareas agénticas con un coste de inferencia reducido, compitiendo directamente con modelos como Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B y Qwen4 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia nemotron_h |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement, version 1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts de tipo transformer, identificada en los tags como `nemotron_h`, con 30B parámetros totales y 3B activos por token. Se post-entrena desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo modelo base utilizado por Nemotron-Cascade 2, lo que lo sitúa como la tercera iteración de la familia Cascade de NVIDIA Labs.

El entrenamiento combina Cascade RL con destilación on-policy multidominio (MOPD). El punto diferenciador es la escala de datos de entornos agénticos: cerca de 1 millón de entornos y tareas repartidos entre ingeniería de software, uso de terminal, programación front-end, ciberseguridad y creación 3D. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento general, con modo de razonamiento (etiquetas think) orientado a tareas complejas.
- Codificación agéntica: resolución de issues en repositorios reales (SWE Verified, SWE Multilingual, SWE Pro), generación de repositorios a partir de lenguaje natural (NL2Repo) y tareas de terminal (Terminal Bench).
- Uso de herramientas (tool use / function calling), con resultados destacados en Tau3 y BrowseComp para agentes generales.
- Razonamiento STEM y matemáticas: AIME26 (93.8), GPQA-Diamond (84.8) y LiveCodeBench v6 (84.2).
- Capacidades de ciberseguridad evaluadas en CyberGym (74.5).
- Razonamiento multi-paso y comportamiento agéntico en entornos de varios turnos.
- Capacidades multilingües en código (SWE Multilingual: 73.1); el soporte de idiomas naturales no está detallado en la información disponible.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo puede recibir un issue de GitHub junto con el contexto del repositorio y proponer un parche verificable, gracias a su entrenamiento específico en SWE Verified y SWE Multilingual.
- Agentes de terminal y automatización de operaciones: con Terminal Bench 2.1 en 85.3, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Generación de repositorios completos desde especificaciones: NL2Repo (55.6) lo hace útil para prototipado rápido de proyectos a partir de descripciones en lenguaje natural.
- Asistentes de programación front-end: el entrenamiento incluye desarrollo front-end, por lo que puede integrarse en pipelines de generación de componentes y páginas web.
- Agentes de navegación y búsqueda web: BrowseComp (70.5) y Tau3 (72.9) lo respaldan para agentes que consultan fuentes externas y ejecutan flujos de tool calling.
- Auditoría y análisis de ciberseguridad: CyberGym (74.5) lo sitúa como candidato para tareas de análisis de vulnerabilidades y razonamiento sobre código malicioso.
- Tutores o asistentes STEM: AIME26 (93.8) y GPQA-Diamond (84.8) permiten usarlo en resolución de problemas matemáticos y científicos de nivel avanzado.
- Creación 3D asistida: el entrenamiento incluye tareas de creación 3D, aunque no se detallan benchmarks específicos en la información disponible.

## Benchmarks y rendimiento

Resultados publicados en la model card (un guion indica puntuación no disponible u omitida del informe oficial):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73.4 | — | 76.0 | 79.2 | — | 75.7 |
| SWE Multilingual | 67.2 | — | 66.9 | 73.7 | — | 73.1 |
| SWE Pro V1 | 49.5 | 61.7 | 51.2 | — | — | 59.4 |
| SWE Pro V2 | — | — | — | — | — | 95.3 |
| SWE Pro V2 (Hard) | — | — | — | 77.9 | — | 79.2 |
| DeepSWE v1.1 | — | 42.2 | — | 48.2 | 61.8 | 55.4 |
| Terminal Bench 2.1 | 44.9 | 73.0 | 51.7 | 71.6 | 85.7 | 85.3 |
| Terminal Bench 4.0 | 0 | 3.3 | — | 5.6 | 19.9 | 19.1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21.2 | 18.5 |
| NL2Repo | 29.4 | 42.3 | — | — | 51.7 | 55.6 |
| CyberGym | 38.5 | 73.6 | — | — | — | 74.5 |
| BrowseComp | 66.0 | 70.5 | — | — | — | 70.5 |
| Tau3 | 67.2 | 75.5 | — | — | — | 72.9 |
| AIME26 | 92.7 | — | 94.7 | — | — | 93.8 |
| LiveCodeBench v6 | 80.4 | 90.3 | — | — | — | 84.2 |
| GPQA-Diamond | 86.0 | 89.2 | 83.5 | — | — | 84.8 |
| HLE (no tool) | 21.4 | 30.0 | 22.0 | — | — | 15.4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia estructural, un MoE de 30B totales y 3B activos almacena todos los pesos en memoria, por lo que el requisito de VRAM viene determinado por el tamaño total de pesos más la caché KV, no por los parámetros activos.
- GPU recomendadas: no disponible. El tamaño del repositorio (63,2 GB) sugiere pesos en precisión alta (BF16/FP16), lo que en la práctica exige GPUs de centro de datos como A100 80GB o H100 80GB para cargar el modelo completo sin cuantizar.
- ¿Cabe en consumer GPU? No disponible en la información proporcionada. Con cuantización agresiva podría caber en GPUs de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el modelo declara compatibilidad con `transformers` y `endpoints_compatible`, además de requerir `custom_code`. No se especifican soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos (MoE) | no disponible | OpenMDW 1.1 | Hugging Face |
| Qwen3.6 35B-A3B | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible |
| Qwen3.8 27B | 27B (denso, presumiblemente) | no disponible | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | no disponible | no disponible |
| Inkling2 Mini 26B-A5B | 26B totales / 5B activos (MoE) | no disponible | no disponible | no disponible |
| Qwen4 35B-A3B | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible |

En los benchmarks publicados, Cascade-3-30B-A3B destaca en SWE Multilingual (73.1, segundo tras Inkling2 Mini), NL2Repo (55.6, el mejor de la tabla), CyberGym (74.5, el mejor) y Terminal Bench 2.1 (85.3, prácticamente empatado con Qwen4 35B-A3B). Queda por detrás en HLE sin herramientas (15.4 frente a 21.4-30.0) y en LiveCodeBench v6 respecto a Qwen3.8 27B (84.2 frente a 90.3).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se publican tasas de alucinación; el rendimiento en HLE sin herramientas (15.4) es el más bajo de la comparativa, lo que sugiere debilidad en conocimiento factual de alta dificultad sin apoyo externo.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible; el soporte de idiomas naturales no está detallado. El rendimiento multilingüe está documentado únicamente para código (SWE Multilingual).
- Restricciones de licencia: se distribuye bajo OpenMDW License Agreement 1.1, que debe revisarse antes de uso comercial; no es una licencia permisiva estándar tipo Apache 2.0.
- Caveats para producción: el modelo requiere `custom_code` en `transformers`, lo que implica confiar en código remoto del repositorio. El tamaño del repo (63,2 GB) y la ausencia de datos de cuantización publicados complican el despliegue en hardware limitado. El recuento de parámetros no está verificado y no debe inferirse de él el tamaño de los pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Colección Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Colección Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
