# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs, con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Se presenta como un modelo abierto orientado a tareas de programacion agentica (agentic coding), entrenado mediante Cascade RL y destilacion on-policy multidominio (MOPD) a partir del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16.

La ficha corresponde a la cuantizacion GGUF publicada por Xylolabs, que ofrece ocho variantes cuantizadas (desde MXFP4_MOE de 17,94 GB hasta Q8_0 de 33,59 GB) generadas con asignacion de bits por Fisher y una matriz de importancia disjunta con `c=4096`. Cada archivo se evalua frente a la referencia BF16 en GGUF con metricas de KL y acuerdo Top-1 sobre los conjuntos Wiki, Chat y Held-out.

Su relevancia actual radica en que combina un diseno MoE eficiente en inferencia (solo 3B activos) con un entrenamiento masivo en entornos agenticos: cerca de 1 millon de entornos y tareas que cubren ingenieria de software, uso de terminal, programacion front-end, ciberseguridad y creacion 3D. Se distribuye bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tipo `nemotron_h`) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (30B-A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de `llama-server`; no se especifica maximo oficial) |
| Tipos de cuantizacion | MXFP4_MOE, IQ4_NL, Q4_1, Q5_0, Q4_K_M, Q5_K_M, Q6_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE de 30B parametros con 3B activos, construido sobre la misma base que Nemotron-Cascade 2: NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16. La arquitectura se etiqueta como `nemotron_h` en el repositorio GGUF. El post-entrenamiento se realiza con Cascade RL y destilacion on-policy multidominio (MOPD), tecnicas orientadas a mejorar el rendimiento en tareas agenticas de varios pasos.

El entrenamiento se apoya en un escalado masivo de entornos y datos para programacion agentica: cerca de 1 millon de entornos y tareas repartidos entre ingenieria de software (SWE), uso de terminal, programacion front-end, ciberseguridad y creacion 3D. La cuantizacion de Xylolabs aplica asignacion de bits por Fisher y una matriz de importancia disjunta (`c=4096`), con evaluacion de cada archivo frente a la referencia BF16 en GGUF (`0.000000` self-KL) sobre los splits Wiki, Chat y Held-out, y comparacion con 22 builds de la comunidad.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Programacion agentica: resolucion de tareas de ingenieria de software, uso de terminal, front-end, ciberseguridad y creacion 3D.
- Razonamiento de varios pasos en entornos agenticos (multi-step reasoning).
- Capacidades multilingues en programacion (benchmark SWE Multilingual).
- Compatibilidad con `llama.cpp` y endpoints compatibles (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de programacion autonoma: el modelo puede resolver issues y parchear repositorios en flujos tipo SWE-bench, gracias a su entrenamiento en cerca de 1M entornos de ingenieria de software y su rendimiento de 75,7 en SWE Verified.
- Asistentes de terminal y automatizacion de shell: su entrenamiento especifico en uso de terminal lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en bucles de varios pasos.
- Generacion de codigo front-end: puede producir y modificar componentes de interfaz en pipelines de desarrollo asistido, aprovechando el entrenamiento en programacion front-end.
- Revision y analisis de seguridad de codigo: el entrenamiento en ciberseguridad permite usarlo en tareas de deteccion de vulnerabilidades y analisis estatico asistido dentro de flujos de CI/CD.
- Despliegue local en estaciones de trabajo: las variantes Q4_K_M (22,77 GB) y Q4_1 (19,90 GB) permiten ejecutar el modelo con `llama-server` y `-ngl 99`, `-fa on`, `--ctx-size 32768` en equipos con GPU de gama alta consumer o profesional.
- Servicio de inferencia con contexto de 32K: adecuado para conversaciones multi-turno y tareas de codigo con archivos extensos, usando las cuantizaciones Q5_K_M o Q6_M cuando se dispone de mas VRAM.
- Evaluacion y benchmarking de cuantizaciones: los archivos publicados incluyen metricas KL y Top-1 frente a BF16, utiles para seleccionar el equilibrio tamano/calidad en produccion.

## Benchmarks y rendimiento

Resultados del modelo base (segun la model card):

| Benchmark | Nemotron-Labs-Cascade-3-30B-A3B | Qwen3.6 35B-A3B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) |
|---|---:|---:|---:|---:|
| SWE Verified | 75,7 | 73,4 | 76,0 | 79,2 |
| SWE Multilingual | 73,1 | 67,2 | 66,9 | 73,7 |

Las columnas de Qwen3.8 27B y Qwen4 35B-A3B no tienen valores en la informacion disponible. La model card menciona ademas GPQA-Diamond y ocho benchmarks de programacion agentica, pero los datos completos no estan incluidos en la informacion proporcionada.

Metricas de las cuantizaciones GGUF (frente a referencia BF16 en GGUF):

| Archivo | Tamano (GB) | Mean KL | Top-1 | ans7 |
|---|---:|---:|---:|---:|
| MXFP4_MOE | 17,94 | 0,1054 | 86,21% | 7/7 |
| IQ4_NL | 18,49 | 0,0782 | 88,23% | 7/7 |
| Q4_1 | 19,90 | 0,0397 | 91,39% | 7/7 |
| Q5_0 | 21,77 | 0,0362 | 91,93% | 7/7 |
| Q4_K_M | 22,77 | 0,0345 | 92,15% | 7/7 |
| Q5_K_M | 26,00 | 0,0322 | 92,29% | 7/7 |
| Q6_M | 29,39 | 0,0300 | 92,69% | 7/7 |
| Q8_0 | 33,59 | 0,0292 | 92,80% | 7/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~18 GB (MXFP4_MOE) y ~34 GB (Q8_0), segun la cuantizacion elegida.
- GPU recomendadas: A100, H100 o GPUs profesionales con 24-40 GB de VRAM para las cuantizaciones altas; RTX 4090 (24 GB) puede ejecutar Q4_K_M (22,77 GB) y Q5_0 (21,77 GB) con margen ajustado.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizaciones Q4_1, Q4_K_M o Q5_0; las variantes Q6_M y Q8_0 requieren mas de 24 GB.
- Opciones de despliegue: `llama.cpp` (`llama-server`), con soporte de `-ngl 99`, `-fa on` y `--ctx-size 32768`; tambien compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | SWE Multilingual | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B MoE / 3B activos | 32K (ejemplo) | 75,7 | 73,1 | OpenMDW 1.1 | GGUF en HF |
| Qwen3.6 35B-A3B | 35B MoE / 3B activos | no disponible | 73,4 | 67,2 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76,0 | 66,9 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B MoE / 5B activos | no disponible | 79,2 | 73,7 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo de texto generativo, existe riesgo en tareas de codigo y afirmaciones factuales.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto de 32K es el valor usado en el ejemplo de despliegue y puede no ser el maximo oficial.
- Restricciones de licencia: OpenMDW 1.1 (`other`); deben revisarse los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Las cuantizaciones de baja precision (MXFP4_MOE, IQ4_NL) degradan notablemente el acuerdo Top-1 (86,21% y 88,23% frente a 92,80% en Q8_0) y aumentan el Mean KL; para produccion sensible a calidad se recomienda Q4_K_M o superior.
- El repositorio ocupa 189,9 GB en total al incluir todas las variantes; conviene descargar solo el archivo necesario.
- El modelo es una cuantizacion de terceros (Xylolabs) del modelo base de NVIDIA; la calidad final depende del proceso de cuantizacion y de la version de `llama.cpp`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base de post-entrenamiento: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizaciones: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/accuracy-by-size.csv
