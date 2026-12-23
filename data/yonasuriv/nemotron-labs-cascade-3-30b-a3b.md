# yonasuriv/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por NVIDIA Labs dentro de la familia Nemotron, publicado en el repositorio `yonasuriv/Nemotron-Labs-Cascade-3-30B-A3B`. Cuenta con 30.000 millones de parametros totales de los que solo 3.000 millones se activan por token, lo que le permite ofrecer un rendimiento propio de un modelo denso grande con un coste de inferencia mucho menor. Esta especializado en tareas de codigo agentico, uso de herramientas y razonamiento, y se ha post-entrenado a partir de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`.

La propuesta diferencial del modelo es el entrenamiento sobre cerca de un millon de entornos y tareas agenticas que cubren ingenieria de software, uso de terminal, desarrollo front-end, ciberseguridad y creacion 3D. El post-entrenamiento combina Cascade RL con destilacion on-policy multidominio (MOPD). La relevancia actual radica en que se publica bajo la licencia OpenMDW 1.1, con pesos en formato transformers/safetensors y soporte de `tool-use`, lo que permite integrarlo en pipelines de agentes y evaluarlo frente a alternativas de la misma clase como Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B y Qwen4 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (tipo `nemotron_h`) |
| Parametros totales | 30B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement, version 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 30.000 millones de parametros totales y 3.000 millones activos por token, implementada bajo el tipo de modelo `nemotron_h` de la libreria transformers con codigo personalizado. Se trata de un transformer MoE de la familia Nemotron 3 Nano, del que hereda el modelo base `NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`.

El post-entrenamiento se ha realizado con Cascade RL y destilacion on-policy multidominio (MOPD), escalando el entrenamiento a cerca de un millon de entornos y tareas agenticas en dominios de ingenieria de software (SWE), uso de terminal, codigo front-end, ciberseguridad y creacion 3D. Esta combinacion busca mejorar la capacidad del modelo para operar en bucles de agente con multiples pasos, invocar herramientas y resolver tareas de repositorio reales. No se han detallado en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento general.
- Razonamiento matematico y STEM (evaluado en AIME26 y LiveCodeBench v6).
- Codigo agentico: resolucion de incidencias en repositorios reales (SWE Verified, SWE Multilingual, SWE Pro V1/V2, DeepSWE, FrontierCode-AA).
- Uso de terminal y entornos de linea de comandos (Terminal Bench 2.1, 4.0 y 4.1).
- Generacion de codigo a partir de lenguaje natural a nivel de repositorio (NL2Repo).
- Ciberseguridad (CyberGym).
- Tool calling / function calling y soporte de agentes con razonamiento multi-paso.
- Navegacion web agentica (BrowseComp) e interaccion con herramientas de terceros (Tau3).
- Capacidades conversacionales y de generacion de texto en general.
- Capacidades multilingues: no se especifican idiomas soportados en la informacion disponible.

## Casos de uso

- Resolucion automatica de incidencias en repositorios: el modelo puede recibir un issue y el arbol del proyecto, planificar cambios y generar un parche. Su puntuacion de 75,7 en SWE Verified y 73,1 en SWE Multilingual lo hace adecuado para pipelines de triaje de bugs.
- Agentes de terminal y automatizacion de DevOps: con 85,3 en Terminal Bench 2.1, puede ejecutar comandos, interpretar salidas y encadenar acciones en entornos de shell para tareas de despliegue o diagnostico.
- Generacion de codigo front-end y prototipado: su entrenamiento incluye desarrollo front-end, por lo que puede producir componentes y paginas a partir de descripciones en lenguaje natural.
- Asistentes de ciberseguridad: con 74,5 en CyberGym, puede apoyar en analisis de vulnerabilidades, revision de configuraciones y tareas de pentesting asistido dentro de un bucle de agente.
- Agentes de navegacion web y automatizacion de tareas: con 70,5 en BrowseComp y 72,9 en Tau3, es util para asistentes que consultan paginas, extraen datos y llaman a APIs externas mediante tool calling.
- Generacion de codigo a partir de especificaciones (NL2Repo): con 55,6, puede convertir una descripcion funcional en un esqueleto de repositorio con multiples ficheros, util para arrancar proyectos o generar pruebas.
- Tutoria y resolucion de problemas matematicos: con 93,8 en AIME26, puede emplearse en asistentes educativos de nivel avanzado.
- Creacion 3D asistida: el entrenamiento cubre dominios de creacion 3D, por lo que puede apoyar en la generacion de scripts y activos en pipelines de modelado.

## Benchmarks y rendimiento

Resultados publicados en la model card (un guion indica que la puntuacion no esta disponible u omitida en el informe oficial):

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

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el. Como referencia general, un modelo MoE de 30B en BF16 ocuparia del orden de 60 GB de pesos, pero este dato es una estimacion de categoria, no un dato publicado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye con libreria `transformers` y codigo personalizado (`custom_code`), por lo que el despliegue estandar es via transformers. No se especifican soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE Verified | Terminal Bench 2.1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cascade-3-30B-A3B | 30B totales / 3B activos | no disponible | 75,7 | 85,3 | OpenMDW 1.1 | Hugging Face |
| Qwen3.6 35B-A3B | 35B totales / 3B activos | no disponible | 73,4 | 44,9 | no disponible | no disponible |
| Qwen3.8 27B | 27B | no disponible | — | 73,0 | no disponible | no disponible |
| Muse Glimmer-30B | 30B | no disponible | 76,0 | 51,7 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B (loop) | 26B totales / 5B activos | no disponible | 79,2 | 71,6 | no disponible | no disponible |
| Qwen4 35B-A3B | 35B totales / 3B activos | no disponible | — | 85,7 | no disponible | no disponible |

En la comparativa publicada, Cascade-3 destaca en Terminal Bench 2.1 (85,3, empatado en la practica con Qwen4 35B-A3B), NL2Repo (55,6, el mejor de la tabla) y CyberGym (74,5), mientras que queda por detras de Inkling2 Mini en SWE Verified (75,7 frente a 79,2) y de Qwen4 en DeepSWE v1.1 (55,4 frente a 61,8).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como modelo de lenguaje generativo, existe riesgo en tareas factuales y de codigo sin verificacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada y no se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingue.
- Restricciones de licencia: se distribuye bajo OpenMDW 1.1; es necesario revisar los terminos del acuerdo antes de un uso comercial.
- Caveats para produccion: el recuento de parametros no esta verificado, el modelo usa codigo personalizado (`custom_code`) que puede requerir `trust_remote_code`, y el repositorio tiene 0 descargas y 0 likes, lo que indica que no existe validacion comunitaria publica. El identificador de autor (`yonasuriv`) no coincide con la organizacion oficial `nvidia`, por lo que conviene verificar la procedencia de los pesos antes de desplegarlos.
- El tamano del repositorio es de 63,2 GB, lo que implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/yonasuriv/Nemotron-Labs-Cascade-3-30B-A3B
- Blog de NVIDIA Labs: https://research.nvidia.com/labs/nemotron/nemotron-cascade-3/
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Coleccion Nemotron-Cascade: https://huggingface.co/collections/nvidia/nemotron-cascade
- Coleccion Nemotron-Cascade-2: https://huggingface.co/collections/nvidia/nemotron-cascade-2
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
