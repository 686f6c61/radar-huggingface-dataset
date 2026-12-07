# toriset/Qwen4-35B-A3B-EXL3-2.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.0bpw es una cuantizacion EXL3 de 2.0 bits por peso (bpw) del modelo Qwen4-35B-A3B, publicada por el usuario toriset. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen, disenado para tareas multimodales de imagen y texto con razonamiento extendido. Esta version comprimida reduce los pesos principales a 12,14 GB, lo que permite ejecutar el modelo en GPU de 16 GB de VRAM como la RTX 4080 SUPER.

La particularidad de este quant es su estrategia de compresion selectiva: los expertos MoE se cuantizan a 2.0 bpw, mientras que la atencion y las partes compartidas mantienen mayor precision, la cabeza de salida usa 6 bits y la torre de vision tambien 6 bits. Ademas, la tabla de n-gramas (engram) de 20,5B parametros se distribuye como un fichero separado de 10,56 GB que se mapea en memoria en lugar de cargarse en VRAM.

El interes de esta ficha radica en que documenta una de las primeras cuantizaciones publicas de Qwen4 en formato EXL3 y ofrece datos comparativos propios frente a otros quants de tamano similar (GSQ-RCO, LookAtMyQuant, Unsloth), medidos sobre una suite de 27 tareas con 4 semillas. La licencia Apache 2.0 facilita su uso comercial, aunque el rendimiento en aritmetica se resiente de forma notable a 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP; cuantizacion EXL3 (trellis) |
| Parametros totales | 36,34B en pesos principales + 20,48B en tabla n-gram (engram) = ~56,8B declarados; el fichero safetensors reporta 6.061.317.760 parametros reales |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 64k tokens (cache K/V de 4 bits usada en las pruebas); limite maximo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 2.0 bpw en expertos, mayor precision en atencion y partes compartidas, cabeza de salida a 6 bits, torre de vision a 6 bits, cabeza MTP a 4 bits, tabla n-gram a 4.12 bpw (trellis K=4) |
| Idiomas soportados | No disponible en la informacion proporcionada (las pruebas incluyen chino, rumano, japones, ingles y lenguajes de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, segun la nomenclatura A3B. Incorpora una torre de vision para entrada image-text-to-text, una cabeza MTP (multi-token prediction) y una tabla de n-gramas (engram) de 20,5B parametros que actua como memoria asociativa dispersa. Esta tabla se almacena aparte y solo se leen unas pocas filas por token, por lo que no consume VRAM de forma significativa.

La cuantizacion EXL3 emplea representaciones trellis para comprimir los pesos. El autor no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de este quant es la asignacion no uniforme de bits: 2.0 bpw para los expertos, mas precision en atencion y componentes compartidos, y 6 bits en la cabeza de salida y la torre de vision, lo que preserva la calidad en las partes mas sensibles.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking configurable (`off`, `low`, `high`, `xhigh`).
- Generacion de codigo en multiples lenguajes: las pruebas cubren Python, C++, JavaScript/TypeScript, Go, Rust, Elixir y Ruby, con compilacion y ejecucion real.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante torre de vision a 6 bits.
- Razonamiento aritmetico y matematico basico, aunque degradado respecto a BF16 (ver limitaciones).
- Escritura multilingue: las pruebas incluyen chino y rumano con verificacion de escritura y diacriticos, y japones en el conjunto de sondas.
- Role-play con verificacion de formato.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada, aunque el modelo base Qwen4 probablemente lo incluye.
- Capacidad de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Prediccion multi-token (cabeza MTP) para decodificacion especulativa.

## Casos de uso

- Despliegue en GPU de consumo para desarrollo local: con 12,14 GB de pesos principales y 11,3 GiB de VRAM efectivos con cache K/V de 4 bits a 64k tokens, cabe en una RTX 4080 SUPER de 16 GB, lo que permite probar un MoE de 35B en hardware de escritorio.
- Generacion de codigo en pipelines de CI/CD: el modelo resuelve tareas de compilacion y ejecucion en siete lenguajes, por lo que puede integrarse en revisiones automatizadas o generacion de tests con verificacion de salida esperada.
- Asistencia conversacional multi-turno: la ventana de 64k tokens permite mantener contexto largo en atencion al cliente o asistentes tecnicos, con modo thinking ajustable para equilibrar latencia y calidad.
- Procesamiento de documentos con imagenes: la torre de vision a 6 bits permite extraer informacion de capturas, diagramas o formularios en flujos image-text-to-text.
- Prototipado de agentes con razonamiento: el modo `reasoning_effort` configurable (`low`, `high`, `xhigh`) permite ajustar el coste computacional segun la complejidad de la tarea, util para experimentar con agentes multi-paso.
- Investigacion sobre cuantizacion: el modelo sirve como caso de estudio para evaluar el impacto de la compresion selectiva (2 bpw en expertos, 6 bits en cabeza) en calidad frente a BF16, con datos de sondas y margen de confianza publicados.
- Generacion de texto multilingue en entornos con recursos limitados: las pruebas cubren chino, rumano y japones, lo que lo hace adecuado para tareas de redaccion o traduccion en estas lenguas sin GPU de datacenter.
- Evaluacion comparativa de quants: util para equipos que necesiten decidir entre EXL3, GGUF IQ2 y otras alternativas de ~12 GB en funcion del rendimiento medido en tareas reales.

## Benchmarks y rendimiento

Datos de la suite propia del autor (27 tareas, 4 semillas, T=1.0, top-p 0.95, top-k 20, thinking low, limite 16k tokens):

| Quant (~12 GB) | Pesos principales | Tareas resueltas de 27 | Tokens por tarea resuelta | Alcanzo el limite de 16k |
|---|---|---|---|---|
| Este quant (EXL3 2.0 bpw) | 12,14 GB | 20,0 ± 2,0 (21, 21, 21, 17) | 2.515 | 0 |
| GSQ-RCO IQ2_S | 13,39 GB | 17,75 ± 1,7 (18, 16, 20, 17) | 3.014 | 2 |
| LookAtMyQuant 11.4GB | 11,57 GB | 17,0 ± 1,4 (16, 17, 16, 19) | 4.941 | 4 |
| Unsloth UD-IQ2_XXS | 11,88 GB | 16,0 ± 2,0 (15, 15, 19, 15) | 3.557 | 1 |

Sondas de acuerdo con BF16 (1.288 items de opcion multiple, thinking off):

| Quant | Pesos principales | Precision (BF16 87,7) | Misma respuesta que BF16 | Cambio de margen | KL de opciones |
|---|---|---|---|---|---|
| Este quant | 12,14 GB | 87,3 | 91,0% | -0,26 | 0,247 |
| LookAtMyQuant 11.4GB | 11,57 GB | 88,2 | 90,1% | -1,57 | 0,228 |
| Unsloth UD-IQ2_XXS | 11,88 GB | 87,4 | 91,8% | -1,60 | 0,189 |
| Unsloth UD-IQ2_XS | 12,95 GB | 87,4 | 91,5% | -1,66 | 0,187 |
| GSQ-RCO IQ2_S | 13,39 GB | 86,3 | 89,5% | -1,18 | 0,319 |
| GSQ-RCO IQ3_S | 16,61 GB | 87,8 | 92,9% | +0,06 | 0,164 |
| Unsloth UD-IQ3_XXS | 17,21 GB | 87,6 | 93,3% | -0,55 | 0,120 |

Punto debil medido: en aritmetica, el primer token de respuesta es exacto en el 49% de los items con teacher forcing (BF16 79%, Unsloth UD-IQ2_XXS 71%), aunque la precision aritmetica global es del 92,5% (BF16 95,0%).

## Requisitos de hardware

- VRAM estimada: 11,3 GiB con cache K/V de 4 bits a 64k tokens; los pesos principales ocupan 12,14 GB en disco.
- GPU recomendadas: RTX 4080 SUPER (16 GB) es la plataforma de prueba del autor; cualquier GPU con 16 GB o mas de VRAM (RTX 4090, RTX 5090, A100, H100) puede ejecutarlo con mayor margen.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; en GPUs de 12 GB no cabe con cache de 64k, aunque podria intentarse con contextos menores.
- Almacenamiento: el repo completo ocupa 22,7 GB; se necesitan ~10,56 GB adicionales de disco para la tabla n-gram, idealmente con page cache en RAM.
- Opciones de despliegue: ExLlamaV3 1.7.0 o superior (primera version con soporte de Qwen4); servidores basados en ExLlamaV3 como TabbyAPI, tambien en version 1.7.0 o superior. No es compatible con llama.cpp, Ollama ni vLLM en este formato.
- Latencia y throughput: no disponibles de forma explicita; el autor indica que carga en segundos en la version 1.7.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas resueltas (27) | Licencia | Formato |
|---|---|---|---|---|---|
| Este quant (EXL3 2.0 bpw) | 36,34B principales + 20,48B n-gram | 64k (probado) | 20,0 ± 2,0 | Apache 2.0 | EXL3 safetensors |
| GSQ-RCO IQ2_S | ~35B MoE | no disponible | 17,75 ± 1,7 | no disponible | GGUF |
| LookAtMyQuant 11.4GB | ~35B MoE | no disponible | 17,0 ± 1,4 | no disponible | runtime CUDA propio |
| Unsloth UD-IQ2_XXS | ~35B MoE | no disponible | 16,0 ± 2,0 | no disponible | GGUF |

Los cuatro quants compiten en el mismo rango de ~12 GB de pesos principales. Este quant obtiene el mayor numero de tareas resueltas y el menor consumo de tokens por tarea, ademas de conservar mejor el margen frente a BF16 (-0,26 nats frente a -1,18 a -1,66 del resto del grupo de ~2 bits). La comparacion con el modelo base sin cuantizar (BF16) muestra una precision de sonda de 87,3 frente a 87,7.

## Limitaciones y advertencias

- A 2 bits, la aritmetica sufre: el primer token de respuesta es exacto solo en el 49% de los items (BF16 79%), lo que puede afectar a tareas que dependan de calculo preciso.
- Los benchmarks son la suite propia del autor (27 tareas, 4 semillas, una sola GPU); diferencias de ±2 tareas deben tratarse como ruido. No hay resultados de MMLU, HumanEval o GSM8K estandar publicados en la informacion disponible.
- La tabla n-gram de 10,56 GB requiere espacio en disco y, idealmente, page cache en RAM; sin ella el rendimiento puede degradarse.
- Requiere ExLlamaV3 1.7.0 o superior; no funciona en llama.cpp, Ollama, vLLM ni TGI en este formato, lo que limita las opciones de despliegue en produccion.
- El modelo base Qwen4-35B-A3B no detalla en la informacion proporcionada los sesgos conocidos, la composicion del dataset ni el proceso de alineacion (RLHF/DPO), por lo que no se pueden evaluar riesgos de sesgo con rigor.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo en tareas de conocimiento factual y aritmetica.
- Idiomas soportados no documentados oficialmente; las pruebas cubren chino, rumano, japones e ingles, pero no hay garantias para otras lenguas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si impone restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toriset/Qwen4-35B-A3B-EXL3-2.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3 (repositorio): https://github.com/turboderp-org/exllamav3
- Quant GSQ-RCO IQ2_S: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Quant LookAtMyQuant 11.4GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Quant Unsloth UD-IQ2_XXS: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
