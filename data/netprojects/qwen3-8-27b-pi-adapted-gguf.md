# netprojects/Qwen3.8-27B-pi-adapted-GGUF

## Resumen

`netprojects/Qwen3.8-27B-pi-adapted-GGUF` es una coleccion de ficheros GGUF cuantizados del modelo Qwen3.8-27B (27.320.697.856 parametros segun los metadatos del Hub) con el adaptador LoRA de `harness-hub` ya fusionado en los pesos. El adaptador fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir al modelo en el motor del agente de programacion `pi` de Earendil Works, orientado a tareas de ingenieria de software y terminal. No hace falta cargar ningun LoRA aparte con `--lora`: los ficheros se ejecutan directamente en llama.cpp, LM Studio u Ollama.

La relevancia practica esta en dos ejes. Primero, el adaptador mejora de forma sustancial las cifras publicadas por el autor del adaptador sobre la base: Terminal-Bench 2.1 pasa de 39,5 % a 55,8 % y SWE-bench Pro (hard 51) de 29,4 % a 62,7 %, con entre un 55 % y un 64 % menos de llamadas a herramientas por tarea. Segundo, la cuantizacion cubre desde 9,9 GB (Q2_K_XL) hasta 29,0 GB (Q8_0), lo que permite desplegar un modelo de 27B en equipos de 16 GB de memoria unificada o VRAM.

Ademas, cada fichero conserva la capa de prediccion multi-token (MTP) original de Qwen, aprovechable por `llama-server` para acelerar la decodificacion, y se distribuye un proyector multimodal `mmproj-Qwen3.8-27B-pi-F16.gguf` de 0,9 GB que habilita la entrada de imagenes (pipeline `image-text-to-text`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3.8-27B con capa MTP (prediccion multi-token); adaptador LoRA fusionado |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q2_K_XL, IQ2_M, IQ3_XXS, Q3_K_XL, Q3_K_M, IQ4_XS, Q4_K_M, Q4_K_XL, Q5_K_M, Q6_K, Q8_0; proyector mmproj en F16; builds MLX aparte (2.5 a 8 bits y bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); variantes MLX en repositorios separados |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84), fusionado sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Tamano del repositorio | 191,0 GB |
| Pipeline | image-text-to-text (con mmproj-Qwen3.8-27B-pi-F16.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de 27.320.697.856 parametros con una capa de prediccion multi-token (MTP) que se mantiene intacta en todos los ficheros GGUF; `llama-server` puede emplearla como mecanismo de decodificacion acelerada. Sobre esa base, `harness-hub` entreno un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO en TRL, orientado a tareas de ingenieria de software y de terminal dentro del agente `pi`.

Los resultados publicados por el autor del adaptador se obtuvieron con el modo de razonamiento desactivado: Terminal-Bench 2.1 sube de 39,5 % a 55,8 % y SWE-bench Pro (hard 51) de 29,4 % a 62,7 % respecto al modelo base, con una reduccion del 55 % al 64 % en el numero de llamadas a herramientas por tarea. La cuantizacion se realizo con tecnicas de imatrix y mezclas por tensor (sufijo `_XL`) en varios niveles; el autor publica la divergencia KL frente al BF16 original o frente a Q8_0 para cada fichero, por ejemplo 0,0003 (99,2 % de coincidencia en el siguiente token) para Q8_0 frente a BF16 y 0,1308 (85,1 %) para Q2_K_XL en ventanas de 16, lo que permite elegir el compromiso tamano/fidelidad con datos medidos. El numero de tokens de entrenamiento, la composicion del dataset y los detalles del proceso de RL no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con soporte de entrada de imagenes mediante el proyector `mmproj-Qwen3.8-27B-pi-F16.gguf`.
- Ejecucion de tareas de agente de programacion: edicion de codigo, resolucion de issues y operaciones en terminal, optimizada para el arnes `pi`.
- Uso de herramientas con reduccion medida de llamadas por tarea (55-64 % menos que la base en los benchmarks publicados).
- Razonamiento multi-paso orientado a agentes, con la advertencia de que el adaptador se entreno y evaluo con el modo de pensamiento desactivado.
- Decodificacion acelerada mediante la capa MTP conservada, aprovechable en `llama-server`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo en terminal: el adaptador esta entrenado especificamente para el arnes `pi` en tareas de ingenieria de software, de modo que puede resolver issues y ejecutar comandos reduciendo el numero de llamadas a herramientas entre un 55 % y un 64 %.
- Resolucion automatizada de issues en repositorios (SWE-bench Pro): con 62,7 % en la variante hard 51 frente al 29,4 % de la base, es adecuado para pipelines de triaje y parcheo asistido de bugs.
- Asistente de codigo local en equipos de desarrollador: las cuantizaciones Q2_K_XL (9,9 GB) y Q3_K_XL (13,1 GB) permiten ejecutarlo en portatiles con 16-24 GB de memoria unificada sin depender de la nube.
- Automatizacion de tareas de CI/CD: integrado via `llama-server` con su API compatible con endpoints, puede generar y revisar parches o scripts dentro de etapas de build.
- Analisis de capturas y diagramas junto a codigo: con el proyector mmproj, el modelo acepta imagenes, util para interpretar capturas de error o esquemas de arquitectura en un flujo de depuracion.
- Despliegue en servidor con VRAM de 48 GB o mas: los ficheros Q6_K (22,4 GB, recomendado) y Q8_0 (29,0 GB) ofrecen fidelidad casi original (KL 0,0038 y 0,0003 respecto a BF16) para agentes en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador (harness-hub), evaluados bajo `pi` con el modo de pensamiento desactivado:

| Benchmark | Base Qwen3.8-27B | Qwen3.8-27B-pi-adapted |
|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % |
| Llamadas a herramientas por tarea | Referencia | 55-64 % menos |

Fidelidad de cuantizacion (divergencia KL y tasa de coincidencia del siguiente token, datos del autor):

| Fichero | Tamano | KL frente a BF16 (prompts cortos) | KL frente a Q8_0 (16 ventanas de texto) |
|---|---|---|---|
| Q8_0 | 29,0 GB | 0,0003 (99,2 %) | – |
| Q6_K | 22,4 GB | 0,0038 (98,4 %) | – |
| Q5_K_M | 19,5 GB | – | 0,0052 (97,1 %) |
| Q4_K_XL | 17,7 GB | – | 0,0075 (96,6 %) |
| Q4_K_M | 16,8 GB | 0,0595 (94,2 %) | – |
| IQ4_XS | 15,3 GB | – | 0,0197 (94,1 %) |
| Q3_K_XL | 13,1 GB | – | 0,0393 (91,4 %) |
| IQ3_XXS | 10,9 GB | – | 0,0874 (87,7 %) |
| Q2_K_XL | 9,9 GB | – | 0,1308 (85,1 %) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria recomendada segun fichero: 16 GB para Q2_K_XL (9,9 GB); 24 GB para Q3_K_XL (13,1 GB); 32 GB para Q4_K_XL (17,7 GB); 48 GB para Q6_K (22,4 GB, recomendado); 64 GB o mas para Q8_0 (29,0 GB).
- En 16 GB el autor recomienda cerrar otras aplicaciones, limitar los prompts a unos miles de tokens y, en macOS, ampliar el limite de memoria wired del GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.
- Sumar 0,9 GB si se usa el proyector multimodal F16.
- GPUs compatibles: no se enumeran modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible; los requisitos se expresan solo por cantidad de memoria.
- Si cabe en GPU de consumo y en memoria unificada de Apple, segun la tabla anterior; el autor ofrece builds MLX (2.5, 3, 4, 6 y 8 bits y bf16) para Mac.
- Opciones de despliegue: llama.cpp (incluido `llama-server`), LM Studio y Ollama para GGUF; MLX para Apple Silicon.
- Latencia y throughput: no disponibles; el autor indica que la capa MTP permite decodificacion mas rapida en `llama-server`, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted (este modelo, GGUF) | 27.320.697.856 | No disponible | Terminal-Bench 2.1 55,8 %; SWE-bench Pro 62,7 % | Apache 2.0 | GGUF, MLX |
| Qwen/Qwen3.8-27B (base) | 27.320.697.856 (revision base) | No disponible | Terminal-Bench 2.1 39,5 %; SWE-bench Pro 29,4 % | Apache 2.0 | No disponible |
| harness-hub/Qwen3.8-27B-pi-adapted (adaptador) | 27B + LoRA | No disponible | Mismas cifras que este modelo | Apache 2.0 | Pesos del adaptador |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el modo de pensamiento desactivado; el autor recomienda mantenerlo asi. Activar el razonamiento puede degradar el comportamiento para el que fue ajustado.
- Las mejoras de rendimiento reportadas (Terminal-Bench, SWE-bench Pro) corresponden al arnes `pi` y al modo de pensamiento desactivado; no hay garantia de que se trasladen a otros arneses o configuraciones.
- La cuantizacion Q4_K_M y los ficheros marcados como "older file" (Q3_K_M, IQ2_M) muestran una fidelidad claramente peor que las alternativas `_XL` de tamano similar.
- En equipos de 16 GB con Q2_K_XL la fidelidad cae (85,1 % de coincidencia del siguiente token en 16 ventanas) y el contexto practico queda muy limitado segun el propio autor.
- Riesgo de alucinacion en codigo y comandos de terminal: no se documentan tasas de alucinacion en la informacion disponible.
- Sesgos conocidos y comportamiento en idiomas distintos del ingles: no disponibles; la ficha de idiomas del Hub no lista idiomas.
- Licencia Apache 2.0, sin restricciones comerciales conocidas en la informacion proporcionada; conviene revisar las condiciones de los modelos base (Qwen3.8-27B) y del adaptador antes de uso en produccion.
- No se dispone de longitud de contexto soportada, lo que impide dimensionar ventanas largas con seguridad; el autor menciona "prompts a unos miles de tokens" solo para el caso de 16 GB.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Agente pi: https://github.com/earendil-works/pi
- Builds MLX: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit · https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
