# nokkela-ai/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones de parametros activos por token, desarrollado por NVIDIA Labs dentro de la familia Nemotron-Cascade. Esta orientado de forma explicita a la codificacion agentica, el uso de herramientas y el razonamiento multi-paso, y se post-entrena a partir del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16.

La ficha corresponde a un fork independiente publicado por nokkela-ai (region EU) del modelo original de NVIDIA, con la misma licencia OpenMDW 1.1. El modelo es relevante porque combina un coste de inferencia bajo (solo 3B parametros activos) con resultados competitivos frente a modelos densos y MoE de su misma clase en benchmarks de ingenieria de software, terminal y ciberseguridad.

La informacion disponible no detalla la longitud de contexto, el numero de tokens de entrenamiento ni la composicion exacta del dataset; esos datos se marcan como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo `nemotron_h` |
| Parametros totales | 30B (segun denominacion del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (repo de 63,2 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts de tipo transformer con enrutamiento disperso: de los 30B parametros totales solo se activan 3B por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente. El identificador de arquitectura en Hugging Face es `nemotron_h`, dentro de la libreria `transformers` con codigo personalizado (`custom_code`).

El post-entrenamiento se realiza desde NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, el mismo modelo base que Nemotron-Cascade 2. Segun la model card, el entrenamiento combina Cascade RL (aprendizaje por refuerzo por etapas) y destilacion on-policy multidominio (MOPD). Para la parte de codificacion agentica se escalaron entornos y datos hasta cerca de 1 millon de entornos y tareas que cubren ingenieria de software (SWE), uso de terminal, codigo front-end, ciberseguridad y creacion 3D. No se especifican en la informacion disponible el numero total de tokens de preentrenamiento ni la composicion detallada del corpus.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (idiomas no listados de forma explicita).
- Razonamiento avanzado y resolucion de problemas de tipo STEM (se reporta puntuacion en AIME26, aunque el valor no aparece completo en la informacion proporcionada).
- Codificacion agentica: resolucion de issues en repositorios reales (SWE Verified, SWE Multilingual, SWE Pro V1/V2, DeepSWE).
- Uso de terminal y entornos de linea de comandos (Terminal Bench 2.1, 4.0 y 4.1).
- Generacion de repositorios completos a partir de lenguaje natural (NL2Repo).
- Ciberseguridad ofensiva/defensiva evaluada en CyberGym.
- Uso de herramientas y function calling (tag `tool-use`).
- Comportamiento agentico multi-paso y navegacion web (BrowseComp, Tau3).
- Modo de razonamiento explicito mediante etiquetas think (el modelo esta etiquetado como `reasoning`).

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un issue y el arbol del proyecto, planificar la modificacion y generar un parche verificable. Su puntuacion de 75,7 en SWE Verified y 73,1 en SWE Multilingual lo hace adecuado para pipelines de triaje y correccion de bugs en CI.
- Agentes de terminal y automatizacion de DevOps: con 85,3 en Terminal Bench 2.1, puede ejecutar secuencias de comandos, interpretar salidas y corregir errores en entornos shell, integrándose en flujos de aprovisionamiento o diagnostico.
- Generacion de codigo front-end y prototipado: el entrenamiento incluye codigo front-end dentro de los cerca de 1 millon de entornos; sirve para generar componentes, maquetacion y pequenas aplicaciones a partir de descripciones.
- Asistentes de ciberseguridad: con 74,5 en CyberGym, puede analizar vulnerabilidades, proponer parches y asistir en tareas de pentesting controlado dentro de un entorno aislado.
- Agentes de navegacion y busqueda web: con 70,5 en BrowseComp y 72,9 en Tau3, es util para agentes que consultan APIs, buscan informacion y completan tareas multi-turno con llamadas a herramientas.
- Generacion de repositorios completos desde especificacion (NL2Repo, 55,6): adecuado para scaffolding de proyectos y generacion de esqueletos de codigo a partir de requisitos en lenguaje natural.
- Razonamiento STEM en asistencia tecnica: util para resolver problemas matematicos y cientificos en herramientas de soporte a investigadores, aunque sin datos completos de AIME26 en la informacion disponible.

## Benchmarks y rendimiento

Resultados reportados en la model card (guion = no disponible u omitido en el informe oficial):

| Benchmark | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B (loop) | Qwen4 35B-A3B | Cascade-3-30B-A3B |
|---|---|---|---|---|---|---|
| SWE Verified | 73,4 | — | 76,0 | 79,2 | — | 75,7 |
| SWE Multilingual | 67,2 | — | 66,9 | 73,7 | — | 73,1 |
| SWE Pro V1 | 49,5 | 61,7 | 51,2 | — | — | 59,4 |
| SWE Pro V2 | — | — | — | — | — | 95,3 |
| SWE Pro V2 (Hard) | — | — | — | 77,9 | — | 79,2 |
| DeepSWE v1.1 | — | 42,2 | — | 48,2 | 61,8 | 55,4 |
| Terminal Bench 2.1 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 | 85,3 |
| Terminal Bench 4.0 | 0 | 3,3 | — | 5,6 | 19,9 | 19,1 |
| Terminal Bench 4.1 | 0 | — | — | — | 21,2 | 18,5 |
| NL2Repo | 29,4 | 42,3 | — | — | 51,7 | 55,6 |
| CyberGym | 38,5 | 73,6 | — | — | — | 74,5 |
| BrowseComp | 66,0 | 70,5 | — | — | — | 70,5 |
| Tau3 | 67,2 | 75,5 | — | — | — | 72,9 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de la puntuacion completa de AIME26.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo MoE de 30B en BF16 ocupa aproximadamente 60 GB de pesos, mientras que una cuantizacion de 4 bits reduciria el requisito a unos 15-18 GB; estos calculos son estimaciones y no figuran en la documentacion del modelo.
- GPU recomendadas: no disponible. Por tamano de pesos en BF16, encajaria en A100 80 GB, H100 80 GB o H200; en cuantizacion de 4 bits podria ejecutarse en GPUs consumer de 24 GB como RTX 4090, aunque no hay confirmacion oficial.
- Opciones de despliegue: se publica en `transformers` con `custom_code` y safetensors. No se confirman integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | Terminal Bench 2.1 | Licencia |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible | 75,7 | 85,3 | OpenMDW 1.1 |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | 73,4 | 44,9 | no disponible |
| Qwen3.8 27B | 27B | no disponible | no disponible | 73,0 | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76,0 | 51,7 | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B totales / 5B activos | no disponible | 79,2 | 71,6 | no disponible |
| Qwen4 35B-A3B | 35B totales / 3B activos | no disponible | no disponible | 85,7 | no disponible |

Cascade-3 destaca en SWE Multilingual (73,1), CyberGym (74,5) y NL2Repo (55,6) frente a los modelos comparados en la tabla, y queda cerca de Qwen4 35B-A3B en Terminal Bench 2.1 (85,3 frente a 85,7).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; como modelo generativo, puede producir codigo o afirmaciones incorrectas y requiere verificacion en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados no estan disponibles, por lo que no se puede garantizar el comportamiento en contextos largos o en idiomas distintos del ingles.
- Restricciones de licencia: la licencia OpenMDW 1.1 impone condiciones de uso; es necesario revisar el texto completo en https://openmdw.ai/license/1-1/ antes de un despliegue comercial.
- El modelo es un fork de terceros (nokkela-ai) del original de NVIDIA; conviene validar que el fork mantiene la integridad de los pesos y la trazabilidad de la licencia.
- El recuento de parametros no esta verificado por la plataforma; el tamano del repositorio (63,2 GB) sugiere pesos en BF16, pero no debe inferirse VRAM a partir de el.
- No hay datos publicados de latencia, throughput ni compatibilidad con motores de inferencia optimizados, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face (fork): https://huggingface.co/nokkela-ai/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
