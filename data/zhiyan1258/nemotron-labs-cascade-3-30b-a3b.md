# zhiyan1258/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por NVIDIA Labs dentro de la familia Nemotron. Esta publicado en Hugging Face bajo el identificador `zhiyan1258/Nemotron-Labs-Cascade-3-30B-A3B` y se presenta como un modelo abierto orientado a programacion agéntica (agentic coding), razonamiento, uso de herramientas y conversacion.

El modelo parte del checkpoint base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` y se ha post-entrenado con Cascade RL y destilacion on-policy multidominio (MOPD). NVIDIA afirma haber escalado el entrenamiento a cerca de un millon de entornos y tareas repartidas entre ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. La relevancia actual radica en que combina un coste de inferencia bajo (3B parametros activos) con resultados competitivos frente a modelos MoE de tamano similar en benchmarks de programacion agéntica.

La licencia es OpenMDW 1.1, una licencia abierta de NVIDIA orientada a modelos y datos, lo que facilita su uso en investigacion y en despliegues comerciales sujetos a los terminos del acuerdo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo de modelo `nemotron_h` en transformers |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar en la ficha de HF) |
| Parametros activos | 3B (segun el nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no enumera idiomas) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`), enlazada en https://openmdw.ai/license/1-1/ |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

Cascade-3-30B-A3B es un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 3B de sus 30B parametros por token. En la ficha de Hugging Face aparece etiquetado con el tipo de modelo `nemotron_h` y requiere `custom_code`, es decir, codigo personalizado dentro del repositorio para cargar la arquitectura en transformers. No se detallan en la informacion disponible el numero de capas, la dimension del modelo, el numero de expertos por capa ni el mecanismo exacto de enrutamiento.

El post-entrenamiento se realizo sobre `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` (el mismo checkpoint base que Nemotron-Cascade 2) y emplea dos tecnicas declaradas: Cascade RL (aprendizaje por refuerzo en cascada) y destilacion on-policy multidominio (MOPD). El autor indica que se construyeron cerca de 1 millon de entornos y tareas para el entrenamiento agéntico, cubriendo ingenieria de software (SWE), uso de terminal, programacion front-end, ciberseguridad y creacion 3D. No se especifican en la documentacion disponible el volumen total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Razonamiento y resolucion de problemas de matematicas y STEM (se reportan resultados en AIME26 y GPQA-Diamond).
- Programacion agéntica: resolucion de issues en repositorios (SWE Verified, SWE Multilingual, SWE Pro), generacion de codigo a nivel de repositorio (NL2Repo) y tareas de terminal (Terminal Bench).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Comportamiento agéntico multi-paso y navegacion web (resultados en BrowseComp y Tau3).
- Ciberseguridad ofensiva/defensiva evaluada en CyberGym.
- Creacion 3D como dominio declarado en el entrenamiento.
- Modo de razonamiento explicito: la model card menciona etiquetas think para el bloque de pensamiento del modelo.
- Capacidades multilingues: la model card incluye el benchmark SWE Multilingual, pero no se documenta la lista de idiomas soportados.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un problema descrito en lenguaje natural junto con el codigo del repositorio y generar un parche. Los resultados en SWE Verified (75,7) y SWE Multilingual (73,1) lo sitúan como candidato para pipelines de mantenimiento asistido.
- Agente de terminal y automatizacion de operaciones: con un 85,3 en Terminal Bench 2.1, puede integrarse en entornos donde deba ejecutar comandos, interpretar salidas y corregir errores de forma iterativa.
- Generacion de codigo a partir de especificaciones (NL2Repo): util para prototipado rapido de proyectos completos a partir de una descripcion textual, con un resultado de 55,6 en NL2Repo.
- Asistente de ciberseguridad: el resultado de 74,5 en CyberGym sugiere uso en tareas de analisis de vulnerabilidades, generacion de pruebas de penetracion controladas o revision de configuraciones.
- Agente de navegacion y busqueda web: con 70,5 en BrowseComp y 72,9 en Tau3, es adecuado para asistentes que deban consultar fuentes externas y sintetizar respuestas con uso de herramientas.
- Tutoria y resolucion de problemas matematicos: el 93,8 en AIME26 lo hace util en entornos educativos o de validacion de razonamiento numerico.
- Copiloto de desarrollo front-end: el entrenamiento incluye programacion front-end y el modelo puede generar y revisar componentes de interfaz dentro de un flujo agéntico.
- Evaluacion de codigo en CI/CD: puede actuar como revisor automatico de pull requests, generando comentarios y parches sugeridos antes de la fusion.

## Benchmarks y rendimiento

Los resultados publicados en la model card se presentan a continuacion. Un guion indica que el dato no esta disponible en el informe oficial.

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | — | 48,2 | 61,8 | 55,4 |
| FrontierCode-AA 2.0 | — | 14,9 | — | 15,1 | 16,1 | 15,7 |
| Terminal Bench 2.1 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 | 85,3 |
| Terminal Bench 4.0 | 0 | 3,3 | — | 5,6 | 19,9 | 19,1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21,2 | 18,5 |
| NL2Repo | 29,4 | 42,3 | — | — | 51,7 | 55,6 |
| CyberGym | 38,5 | 73,6 | — | — | — | 74,5 |
| BrowseComp | 66,0 | 70,5 | — | — | — | 70,5 |
| Tau3 | 67,2 | 75,5 | — | — | — | 72,9 |
| AIME26 | 92,7 | — | 94,7 | — | — | 93,8 |
| LiveCodeBench v6 | 80,4 | 90,3 | — | — | — | 84,2 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni GPQA-Diamond numericos (GPQA-Diamond solo aparece mencionado en la figura comparativa, sin valores en la tabla).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 30B en BF16 requiere aproximadamente 60 GB solo para pesos; en FP8 unos 30 GB; en cuantizacion de 4 bits unos 15-18 GB. Estas cifras son estimaciones generales y no estan confirmadas en la documentacion del modelo.
- GPU recomendadas: para BF16, GPUs con 80 GB como A100 o H100; para FP8, H100 o L40S; para cuantizaciones de 4 bits, puede caber en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) siempre que el soporte de la arquitectura MoE y `custom_code` lo permita.
- Cabe en consumer GPU: probablemente en cuantizacion de 4 bits en RTX 4090/3090 (24 GB), condicionado a que existan conversiones GGUF o AWQ/BnB compatibles con `nemotron_h`, algo que no esta documentado.
- Opciones de despliegue: no se documentan oficialmente. Al ser un modelo transformers con `custom_code`, la carga requiere `trust_remote_code=True`. El soporte en vLLM, llama.cpp, Ollama o TGI no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | Terminal Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cascade-3-30B-A3B | 30B totales, 3B activos (MoE) | no disponible | 75,7 | 85,3 | OpenMDW 1.1 | Hugging Face |
| Qwen3.6 35B-A3B | 35B totales, 3B activos (MoE) | no disponible | 73,4 | 44,9 | no disponible | no disponible |
| Muse Glimmer-30B | 30B (arquitectura no detallada) | no disponible | 76,0 | 51,7 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B totales, 5B activos (MoE) | no disponible | 79,2 | 71,6 | no disponible | no disponible |
| Qwen4 35B-A3B | 35B totales, 3B activos (MoE) | no disponible | — | 85,7 | no disponible | no disponible |

Cascade-3 destaca especialmente en Terminal Bench 2.1 (85,3, practicamente empatado con Qwen4 35B-A3B) y en SWE Multilingual (73,1), mientras que Inkling2 Mini 26B-A5B obtiene mejores resultados en SWE Verified (79,2). En DeepSWE v1.1, Qwen4 35B-A3B supera a Cascade-3 (61,8 frente a 55,4).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo entrenado principalmente para programacion y tareas agénticas, es previsible un sesgo hacia dominios tecnicos en ingles.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir codigo o referencias inexistentes; los resultados en benchmarks no garantizan correccion en produccion sin validacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y la lista de idiomas no se especifica. El soporte multilingue se evalua solo en programacion (SWE Multilingual), no en generacion general.
- Restricciones de licencia: OpenMDW 1.1 es una licencia abierta, pero conviene revisar sus terminos (atribucion, condiciones de uso comercial y redistribucion) antes de desplegar en produccion.
- Caveat importante: el recuento de parametros de la ficha de Hugging Face no esta verificado; las cifras de 30B/3B provienen del nombre del modelo. Ademas, el modelo requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo del repositorio antes de ejecutarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el identificador de autor (`zhiyan1258`) no coincide con la organizacion oficial de NVIDIA, por lo que conviene verificar la procedencia y comparar con el checkpoint oficial si existe.
- El tamano del repositorio es de 63,2 GB, coherente con pesos en BF16 de un modelo de 30B, lo que exige espacio en disco y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyan1258/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
