# webmp3/Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Sakura · Nemotron-Labs-Cascade-3-30B-A3B (GGUF) es una cuantizacion comunitaria en formato GGUF del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones activos por token, disenado para razonamiento, programacion agentica y uso de herramientas. La cuantizacion la publica el usuario webmp3 bajo la etiqueta "Sakura" y no es una release oficial de NVIDIA.

El modelo base esta pensado para cargas de trabajo de agentes y coding: sus evaluaciones publicadas por NVIDIA se centran en benchmarks de SWE (SWE Verified, SWE Multilingual, SWE Pro), Terminal Bench, NL2Repo, CyberGym, BrowseComp y Tau3, ademas de conjuntos de razonamiento como AIME26 o GPQA-Diamond. La cuantizacion ofrece seis ficheros entre 17,9 GB (Q2_K) y 33,6 GB (Q8_0) para ejecutar el modelo con llama.cpp.

Es relevante ahora porque permite desplegar un MoE de 30B en hardware de consumo (una RTX 5090 de 32 GB admite Q4_K_M, y una RTX 4090/3090 de 24 GB admite Q2_K o Q3_K_M), manteniendo el soporte de tool calling y el modo de razonamiento del modelo original, con plantilla de chat embebida en los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformador; cuantizado a GGUF |
| Parametros totales | 31.577.940.288 (aproximadamente 30B) |
| Parametros activos | 3B (segun la model card del cuantizador) |
| Longitud de contexto | No especificada en la informacion disponible; el ejemplo de llama-server usa `-c 32768`, pero no se confirma que sea el maximo nativo |
| Tipos de cuantizacion | Q8_0 (33,6 GB), Q6_K (33,5 GB), Q5_K_M (26,0 GB), Q4_K_M (24,5 GB), Q3_K_M (19,8 GB), Q2_K (17,9 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (licencia del modelo original, heredada por la cuantizacion) |
| Formato de pesos | GGUF (compatible con llama.cpp; metadatos del Hub en safetensors/BF16) |

Otros datos tecnicos de la cuantizacion:

| Parametro | Valor |
|---|---|
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Relacion con el modelo base | quantized |
| Pipeline | text-generation |
| Libreria | gguf |
| Tamano del repo | 155,4 GB |
| Descargas / likes | 1441 / 1 |
| Fecha de creacion | 2026-12-21 |
| Ultima actualizacion | 2026-12-28 |
| Metodo de cuantizacion | `llama-quantize` sin modificar; imatrix de bartowski para Q6_K, Q5_K_M, Q4_K_M, Q3_K_M y Q2_K; Q8_0 sin imatrix |
| Endpoints compatibles | si (tag endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 31,58B parametros totales y 3B activos, orientado a razonamiento, programacion agentica y tool use. La model card del cuantizador no aporta detalles adicionales sobre el numero de capas, dimensiones de atencion, algoritmo de ruteo, datos de entrenamiento (tokens, composicion del dataset) ni sobre si hubo RLHF, DPO u otras tecnicas de alineacion: estos datos no estan disponibles en la informacion proporcionada y remiten a la ficha del modelo original de NVIDIA.

La cuantizacion consiste en convertir los pesos BF16 del modelo a GGUF con `llama-quantize`. Los ficheros Q6_K, Q5_K_M, Q4_K_M, Q3_K_M y Q2_K incorporan una matriz de importancia (imatrix) calculada y publicada por bartowski, usada sin cambios; Q8_0 se genero sin imatrix. La plantilla de chat viaja dentro de los ficheros GGUF. No se documentan innovaciones de decodificacion especulativa, atencion lineal ni otras optimizaciones propias de la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat incluida en los ficheros GGUF y opcion `--jinja` en llama.cpp.
- Razonamiento: el modelo base se presenta con capacidades de razonamiento y las etiquetas de la ficha incluyen "reasoning"; la model card del cuantizador remite a la ficha original para las opciones de razonamiento y los ajustes de muestreo recomendados.
- Programacion agentica: evaluaciones publicadas por NVIDIA en SWE Verified, SWE Multilingual, SWE Pro V1/V2, DeepSWE v1.1 y LiveCodeBench v6.
- Uso de herramientas y function calling: etiqueta "tool-use"; el formato de tool calling se documenta en la ficha del modelo original.
- Agentes multi-paso: resultados en Terminal Bench 2.1/4.0/4.1, NL2Repo, BrowseComp, Tau3 y CyberGym.
- Matematicas y conocimiento cientifico: AIME26, GPQA-Diamond y HLE (sin tool) en la tabla de benchmarks del modelo original.
- Multilingue: solo ingles declarado en el campo `language`; existe una metrica SWE Multilingual en los benchmarks, pero no implica soporte conversacional multilingue declarado.
- Sin capacidades de vision: el modelo es solo texto, sin proyector de vision.
- Sin capacidades de audio declaradas.

## Casos de uso

- Agente de programacion en repositorios: integrado en un flujo tipo SWE-agent, el modelo puede leer issues, localizar ficheros, editar codigo y ejecutar tests con llama-server como backend local; sus puntuaciones de 75,7 en SWE Verified (75,7) y 73,1 en SWE Multilingual en el modelo original son el dato que respalda este escenario, aunque no se han medido sobre los GGUF.
- Automatizacion de terminal y operaciones: con resultados del modelo original de 85,3 en Terminal Bench 2.1 y 19,1 en Terminal Bench 4.0, puede emplearse en agentes que ejecutan comandos y corrige errores iterativamente con una ventana de contexto configurable en llama.cpp (por ejemplo `-c 32768`).
- Asistente de tool calling en backends locales: gracias al formato GGUF y a la plantilla de chat embebida, se puede servir con `llama-server ... --jinja` y exponer una API compatible con OpenAI para conectar herramientas propias (busqueda, ejecucion de codigo, bases de datos).
- Generacion de codigo en pipelines de CI: el modelo base obtiene 84,2 en LiveCodeBench v6; una cuantizacion Q4_K_M de 24,5 GB puede ejecutarse en una RTX 5090 para tareas de revision, generacion de parches o test generation dentro de un runner.
- Agente de investigacion con navegacion: el resultado de 70,5 en BrowseComp del modelo original lo hace adecuado para un agente que combina busqueda web y sintesis; en local, encaja en una GPU de 48 GB con Q6_K o Q8_0 y permite mas margen de contexto.
- Analisis de seguridad y auditoria de codigo: con 74,5 en CyberGym (modelo original), puede usarse en triaje de vulnerabilidades y generacion de pruebas de concepto en entornos controlados, desplegado en un nodo con dos RTX 3090/4090 y reparto de capas.
- Prototipado en estaciones de trabajo sin GPU grande: con Q2_K (17,9 GB) o Q3_K_M (19,8 GB) cabe en una RTX 4090/3090 de 24 GB, o incluso en CPU con 16 GB de RAM mediante memory mapping (unico caso probado realmente por el cuantizador).

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el modelo original, no medidos sobre estos ficheros GGUF. Los guiones indican que la model card no proporciona puntuacion.

| Benchmark | Cascade-3-30B-A3B | Qwen3.6 35B-A3B | Qwen3.8 27B | Muse Glimmer-30B | Inkling2 Mini 26B-A5B | Qwen4 35B-A3B |
|---|---:|---:|---:|---:|---:|---:|
| SWE Verified | 75,7 | 73,4 | — | 76,0 | 79,2 | — |
| SWE Multilingual | 73,1 | 67,2 | — | 66,9 | 73,7 | — |
| SWE Pro V1 | 59,4 | 49,5 | 61,7 | 51,2 | — | — |
| SWE Pro V2 | 95,3 | — | — | — | — | — |
| SWE Pro V2 (Hard) | 79,2 | — | — | — | 77,9 | — |
| DeepSWE v1.1 | 55,4 | — | 42,2 | — | 48,2 | 61,8 |
| FrontierCode-AA 2.0 | 15,7 | — | 14,9 | — | 15,1 | 16,1 |
| Terminal Bench 2.1 | 85,3 | 44,9 | 73,0 | 51,7 | 71,6 | 85,7 |
| Terminal Bench 4.0 | 19,1 | 0 | 3,3 | — | 5,6 | 19,9 |
| Terminal Bench 4.1 | 18,5 | 0 | — | — | — | 21,2 |
| NL2Repo | 55,6 | 29,4 | 42,3 | — | — | 51,7 |
| CyberGym | 74,5 | 38,5 | 73,6 | — | — | — |
| BrowseComp | 70,5 | 66,0 | 70,5 | — | — | — |
| Tau3 | 72,9 | 67,2 | 75,5 | — | — | — |
| AIME26 | 93,8 | 92,7 | — | 94,7 | — | — |
| LiveCodeBench v6 | 84,2 | 80,4 | 90,3 | — | — | — |
| GPQA-Diamond | 84,8 | 86,0 | 89,2 | 83,5 | — | — |
| HLE (no tool) | 15,4 | 21,4 | 30,0 | 22,0 | — | — |

No se han publicado mediciones de calidad, velocidad ni perplejidad sobre los ficheros GGUF concretos de esta cuantizacion.

## Requisitos de hardware

La tabla de ajuste a GPU esta calculada por el autor a partir de las cabeceras de los ficheros con todas las capas en GPU (`-ngl 99`), no medida en esas tarjetas.

| Fichero | Pesos en GPU | Tarjeta minima | Espacio libre para contexto |
|---|---:|---|---:|
| Q2_K | 16,5 GiB | 24 GB (RTX 3090/4090, RX 7900 XTX) | 7,5 GiB |
| Q3_K_M | 18,3 GiB | 24 GB (RTX 3090/4090, RX 7900 XTX) | 5,7 GiB |
| Q4_K_M | 22,6 GiB | 32 GB (RTX 5090) | 9,4 GiB |
| Q5_K_M | 24,0 GiB | 32 GB (RTX 5090) | 8,0 GiB |
| Q6_K | 30,9 GiB | 48 GB (RTX 6000 Ada, 2x RTX 3090/4090) | 17,1 GiB |
| Q8_0 | 30,9 GiB | 48 GB (RTX 6000 Ada, 2x RTX 3090/4090) | 17,1 GiB |

- VRAM estimada de inferencia: entre 16,5 GiB (Q2_K) y 30,9 GiB (Q6_K/Q8_0) solo para pesos, mas overhead de contexto y buffers (la tabla asume al menos 2 GiB libres para el ajuste minimo).
- GPU recomendadas: RTX 3090/4090 o RX 7900 XTX para Q2_K y Q3_K_M; RTX 5090 (32 GB) para Q4_K_M y Q5_K_M; RTX 6000 Ada o dos RTX 3090/4090 para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, con Q2_K en 24 GB y hasta Q5_K_M en 32 GB. En tarjetas mas pequenas, `--n-cpu-moe N` mantiene los expertos de N capas en RAM del sistema, con penalizacion de velocidad.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli` y cualquier programa compatible), con descarga directa via `llama-server -hf webmp3/Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF:Q4_K_M --jinja -c 32768` o mediante `hf download`. La ficha se declara compatible con endpoints. Comandos de ejemplo:

```sh
llama-server -hf webmp3/Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF:Q4_K_M --jinja -c 32768
```

```sh
hf download webmp3/Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M.gguf --local-dir .
llama-cli -m Nemotron-Labs-Cascade-3-30B-A3B-Q4_K_M.gguf --jinja -c 32768 -cnv
```

- Latencia y throughput: no medidos por el autor de la cuantizacion. El unico test real documentado es en CPU (sin GPU), solo con 16 GB de RAM, leyendo Q2_K por memory mapping y respondiendo "Paris" a la pregunta "What is the capital of France?".
- Recomendacion de version: usar una build reciente de llama.cpp (los ficheros se generaron con la release indicada en la seccion de verificacion de la model card original).

## Comparativa con modelos similares

Los terminos de comparacion disponibles provienen de la tabla de benchmarks del modelo original: Qwen3.6 35B-A3B, Qwen3.8 27B, Muse Glimmer-30B, Inkling2 Mini 26B-A5B y Qwen4 35B-A3B. No se dispone de datos de contexto, licencia ni cuantizaciones de esos modelos en la informacion proporcionada, por lo que solo se comparan las metricas publicadas.

| Modelo | Parametros | SWE Verified | SWE Multilingual | Terminal Bench 2.1 | NL2Repo | AIME26 | GPQA-Diamond | Licencia | Disponibilidad en la informacion |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B | 30B totales / 3B activos | 75,7 | 73,1 | 85,3 | 55,6 | 93,8 | 84,8 | OpenMDW-1.1 | GGUF comunitario (esta ficha) |
| Qwen3.6 35B-A3B | no disponible | 73,4 | 67,2 | 44,9 | 29,4 | 92,7 | 86,0 | no disponible | no disponible |
| Qwen3.8 27B | no disponible | — | — | 73,0 | 42,3 | — | 89,2 | no disponible | no disponible |
| Inkling2 Mini 26B-A5B | no disponible | 79,2 | 73,7 | 71,6 | — | — | — | no disponible | no disponible |
| Qwen4 35B-A3B | no disponible | — | — | 85,7 | 51,7 | — | — | no disponible | no disponible |

Lectura de la tabla: Cascade-3-30B-A3B destaca en SWE Pro V1 (59,4), SWE Pro V2 (95,3), CyberGym (74,5) y NL2Repo (55,6) frente a Qwen3.6 35B-A3B, mientras que queda por detras de Qwen3.8 27B en LiveCodeBench v6 (84,2 frente a 90,3) y GPQA-Diamond (84,8 frente a 89,2), y muy por detras de Qwen3.8 27B y Qwen4 35B-A3B en HLE sin herramienta (15,4). El contexto y la licencia de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: es una publicacion comunitaria de webmp3 (etiqueta "Sakura"), no una release de NVIDIA. Las incidencias de calidad de los ficheros deben contrastarse con el modelo base.
- Sin medicion de calidad ni velocidad: el autor declara explicitamente que no ha medido la calidad de ninguno de los ficheros y que cuanto menor es el fichero, mayor es la perdida de calidad; Q2_K (17,9 GB) es 2 bits y tiene perdida clara esperada, Q3_K_M (19,8 GB) tambien presenta perdida respecto a Q4_K_M.
- Pruebas reales limitadas: solo se probo Q2_K en CPU con 16 GB de RAM y un prompt de una linea; el resto de ficheros (Q3_K_M a Q8_0) no fueron ejecutados por el autor.
- Solo texto: el modelo no tiene proyector de vision, por lo que no procesa imagenes ni audio.
- Idioma: solo ingles declarado. El uso en castellano no esta respaldado por datos de idioma del modelo, y no se han publicado benchmarks multilingues conversacionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de calibracion sobre los GGUF. Los resultados bajos del modelo original en HLE sin herramienta (15,4) indican que las tareas de conocimiento profundo sin apoyo de herramientas son un punto debil.
- Sesgos, explicabilidad, privacidad y seguridad: la model card remite a las notas de NVIDIA en el repositorio original; no se detallan en la ficha del cuantizador.
- Contexto no confirmado: el ejemplo de `llama-server` usa 32768 tokens, pero no se confirma cual es la longitud de contexto nativa del modelo; para contextos largos hace falta mas VRAM que la indicada en la tabla de ajuste a GPU.
- Licencia: OpenMDW-1.1 heredada del modelo original, con la etiqueta `license:other` en el Hub. Las condiciones de uso comercial deben revisarse en el texto de la licencia enlazada; no se resumen aqui.
- Formato de los pesos: solo GGUF para llama.cpp; no se ofrecen safetensors ni versiones para vLLM o TGI en esta ficha. Con el resto de ficheros del repositorio (155,4 GB) hay que vigilar el espacio en disco antes de descargar.
- Dependencia de la build de llama.cpp: al ser una cuantizacion generada con una release concreta, se recomienda usar una build reciente para evitar incompatibilidades de metadatos o plantilla de chat.

## Enlaces

- Repositorio de la cuantizacion (Hugging Face): https://huggingface.co/webmp3/Sakura-Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Resultados de benchmarks del modelo original: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B#benchmark-results
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Imatrix de bartowski para este modelo: https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/c7f1d2f6a84bee199e8f31f2d7ae92b308beb1f5/Nemotron-Labs-Cascade-3-30B-A3B-imatrix.gguf
- Repositorio GGUF de bartowski (referencia de la imatrix): https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
