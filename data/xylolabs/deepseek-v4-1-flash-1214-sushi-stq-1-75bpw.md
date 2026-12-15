# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw es un empaquetado cuantizado de terceros del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por Xylolabs con su formato propio Sushi STQ (trellis) a 1,75 bits por peso. El modelo base lo desarrolla DeepSeek AI y es un modelo de imagen-texto-a-texto con torre de visión en BF16, orientado a tareas de razonamiento, código, agentes y matemáticas de nivel investigación. La relevancia de esta publicación concreta es que comprime el modelo hasta un tamaño de repositorio de 331,7 GB manteniendo 119,8 GiB residentes en memoria unificada, lo que permite ejecutarlo en Macs Apple Silicon de 128 a 192 GB.

El pack incluye además un drafter DSpark de tres etapas para decodificación especulativa y deja las tablas Engram en FP8 sin tocar, transmitiéndolas desde SSD en streaming. No se dispone de datos públicos sobre la arquitectura interna del modelo base (parámetros totales, parámetros activos, longitud de contexto) en la información proporcionada; la model card solo documenta el proceso de cuantización y métricas de fidelidad frente a la referencia FP8/MXFP4.

La licencia declarada es MIT, lo que facilita el uso comercial, aunque conviene verificar las condiciones del modelo base antes de desplegarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal imagen-texto-a-texto; el pack usa formato trellis/Sushi STQ) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sushi STQ a 1,75 bpw (trellis); tablas Engram en FP8 sin cuantizar; torre de visión en BF16; drafter DSpark de 3 etapas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería trellis) |

Otros datos del repositorio: tamaño total 331,71 GB, memoria residente 119,8 GiB, modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (commit `8108c1f477ea`), pipeline `image-text-to-text`, creado el 2026-12-15.

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base en la documentación disponible: no consta si es transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. La model card del pack solo describe el proceso de cuantización.

Lo que sí está documentado es el esquema de compresión: Sushi STQ en formato trellis a 1,75 bits por peso, con las tablas Engram mantenidas en FP8 original y transmitidas en streaming desde SSD, y una torre de visión en BF16. El pack incorpora un drafter DSpark de tres etapas para decodificación especulativa, lo que sugiere que el modelo base emplea decodificación especulativa como optimización de inferencia. La cuantización se midió en 2x NVIDIA H200 contra la referencia FP8/MXFP4 del modelo original.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento de nivel investigación en matemáticas: el modelo base obtiene 65,7 en THU-ResearchMath, un benchmark privado de 65 problemas de matemáticas de nivel investigación de la Universidad de Tsinghua.
- Tareas de agente de código: Terminal-Bench 4.1 (61,1), Terminal-Bench Science 0.1 (46,5) y SWE-sweep (13,1), evaluados con el harness de Claude Code.
- Control de escritorio y agentes de sistema operativo: OSWorld V2.1 con 83,3.
- Llamada a herramientas en paralelo (parallel tool calling), que según la model card reduce el número de rondas de llamadas a herramientas y el tiempo de espera en tareas de largo horizonte.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Agentes de código autónomos en terminal: el modelo base puntúa 61,1 en Terminal-Bench 4.1 y 46,5 en Terminal-Bench Science 0.1, por lo que es adecuado para tareas de depuración, ejecución de comandos y resolución de problemas de ingeniería en entornos de terminal con múltiples pasos.
- Automatización de flujos de trabajo de desarrollo (SWE-sweep): con 13,1 en SWE-sweep y soporte de tool calling en paralelo, puede integrarse en pipelines que requieran explorar repositorios, ejecutar pruebas y aplicar parches con menos rondas de interacción.
- Control de escritorio y automatización de sistemas operativos: OSWorld V2.1 de 83,3 lo sitúa como candidato para agentes que operan interfaces gráficas, gestionan ventanas y ejecutan tareas administrativas en escritorio.
- Asistencia en investigación matemática: THU-ResearchMath de 65,7 permite usarlo como apoyo en problemas de matemáticas avanzadas, generación de demostraciones y verificación de razonamiento simbólico.
- Inferencia local en Apple Silicon: el pack está diseñado para Macs de 128 a 192 GB con 119,8 GiB residentes, lo que habilita despliegues privados en estaciones de trabajo con Apple Silicon sin depender de GPUs de datacenter.
- Procesamiento de documentos con imagen y texto: al ser un modelo image-text-to-text con torre de visión en BF16, puede usarse para extracción de información de capturas, diagramas y documentos escaneados combinados con texto.
- Evaluación de cuantizaciones en investigación: las métricas de fidelidad publicadas (KL de 0,2853 en WikiText-2, 0,1623 en chat y 0,1729 en held-out, con top-1 de 84,21 %, 82,63 % y 82,91 % respectivamente) lo convierten en un caso de estudio para comparar formatos de cuantización sub-4 bits.

## Benchmarks y rendimiento

El modelo base DeepSeek-V4.1-Flash-1214 publica los siguientes resultados frente a versiones anteriores y modelos de la competencia:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Fidelidad del pack cuantizado frente a la referencia FP8/MXFP4 (medida en 2x NVIDIA H200, 8.176 tokens predichos por split, 40 prompts greedy):

| Pack | Tamaño | Residente | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-1.75bpw | 331,71 GB | 119,8 GiB | 0,285300 | 84,21 % | 0,162303 | 82,63 % | 0,172852 | 82,91 % | 40/40 |

## Requisitos de hardware

- Memoria unificada: el pack está pensado para Macs Apple Silicon de 128 a 192 GB, con 119,8 GiB residentes y el resto de las tablas Engram en FP8 transmitidas desde SSD.
- Almacenamiento: el repositorio ocupa 331,71 GB, por lo que se necesita un SSD con al menos ese espacio libre y ancho de banda suficiente para el streaming de las tablas Engram.
- GPU de referencia para medición: 2x NVIDIA H200 se usaron para evaluar la fidelidad del pack frente a la referencia; no se documenta el rendimiento en inferencia sobre esas GPUs.
- Compatibilidad con GPU de consumo: no disponible. El pack está orientado a Apple Silicon y no se indica soporte para GPUs NVIDIA o AMD de consumo.
- Opciones de despliegue: `sushi serve Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw` con el runtime sushi en Apple Silicon. Existen formatos alternativos del mismo autor: GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-2.7bpw y Basalt, que pueden cubrir otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Residente | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs STQ-1.75bpw (este) | trellis/safetensors | 331,71 GB | 119,8 GiB | MIT | Menor tamaño del catálogo Sushi |
| Xylolabs Sushi-STQ-2.7bpw | trellis/safetensors | no disponible | no disponible | MIT | Más bits por peso, presumiblemente mayor fidelidad |
| Xylolabs MLX-4bit | MLX | no disponible | no disponible | MIT | Cuantización de 4 bits para Apple Silicon |
| Xylolabs MLX-3bit | MLX | no disponible | no disponible | MIT | Cuantización de 3 bits para Apple Silicon |
| Xylolabs GGUF | GGUF | no disponible | no disponible | MIT | Formato compatible con llama.cpp |
| Xylolabs NVFP4 | NVFP4 | no disponible | no disponible | MIT | Orientado a GPUs NVIDIA |

No se dispone de datos de parámetros, contexto ni rendimiento de los packs alternativos en la información proporcionada.

## Limitaciones y advertencias

- No hay información publicada sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación: no evaluado en la documentación disponible; el pack solo reporta métricas de fidelidad de la cuantización, no de veracidad.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar cobertura multilingüe.
- La cuantización a 1,75 bits por peso introduce degradación medible: KL de 0,2853 en WikiText-2 y top-1 de 84,21 %, frente a la referencia FP8/MXFP4. Para tareas sensibles a la precisión conviene evaluar el pack de 2,7bpw o los formatos MLX.
- Las tablas Engram se transmiten desde SSD en streaming: la latencia dependerá del ancho de banda del almacenamiento y puede degradarse en discos lentos.
- El pack está orientado exclusivamente a Apple Silicon; no se documenta soporte para otras plataformas en este formato.
- La licencia MIT se declara en el repositorio del pack, pero conviene verificar la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio del pack: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Versión inicial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Formatos alternativos: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw, https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Organización DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
