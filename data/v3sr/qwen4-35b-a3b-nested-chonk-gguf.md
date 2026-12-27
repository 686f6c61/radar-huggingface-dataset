# V3sr/Qwen4-35B-A3B-Nested-chonk-GGUF

## Resumen

Qwen4-35B-A3B-Nested-chonk-GGUF es una coleccion de cuantizaciones GGUF del modelo Nested-MoE derivado de Qwen4-35B-A3B, publicada por el usuario V3sr (proyecto chonk.cpp). El modelo base es un Mixture-of-Experts de aproximadamente 39.400 millones de parametros totales con 3.000 millones activos por token, y la variante "Nested" reorganiza el enrutamiento de expertos en dos presupuestos, M64 (64 de 256 expertos) y M128 (128 de 256), ambos activando 8 expertos por token. El problema que resuelve es la implantacion en GPU de consumo: el repo ofrece ficheros de 29,11 a 34,91 GiB que, segun el autor, permiten ejecutar el modelo en GPUs de 12 a 16 GB (M64) o de 16 a 24 GB (M128), manteniendo en RAM del sistema una tabla Engram de 18,1 GiB en Q8_0.

Cada GGUF incorpora un imatrix y pesos en precision mixta (sufijo F16p), con dos niveles de cuantizacion (Q4_K_M y Q5_K_M). El repo ocupa 137,0 GB en total y contiene los cuatro ficheros principales con sus sumas SHA-256 verificadas. Su relevancia actual reside en que permite ejecutar un MoE de 35B con calidad medida frente a BF16 (KLD media entre 0,0115 y 0,0208; concordancia top-1 entre 91,62 % y 94,85 %) en hardware domestico, usando llama.cpp o chonk.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts anidado (Nested MoE) sobre transformer, con tabla Engram Q8_0 |
| Parametros totales | 39.401.452.672 (segun metadatos del Hub) |
| Parametros activos | 3.000 millones (8 expertos por token, heredado de Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (ejemplos de despliegue con --ctx 16384) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M con imatrix y precision mixta (etiqueta F16p); tabla Engram en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y chonk.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen4-35B-A3B, un MoE de 35B con 3B activos, al que se aplica el enfoque "Nested-MoE" de Transl, descrito en el paper arXiv:2612.37744. En este esquema, el espacio de 256 expertos se particiona en presupuestos de menor capacidad: M64 usa 64 de los 256 expertos y M128 usa 128 de los 256, y ambos activan 8 expertos por token. De esta forma, el mismo modelo permite elegir un equilibrio distinto entre memoria y calidad sin reentrenar, y el export BF16 de referencia pesa 59,21 GiB (M64) o 74,22 GiB (M128).

Adicionalmente, el modelo incorpora una tabla Engram de 18,1 GiB en Q8_0 incluida en cada GGUF, que el autor recomienda alojar en RAM del sistema mediante la variable de entorno `CHONK_QWEN4_HOST_PLE=1`. La cuantizacion de V3sr usa imatrix y precision mixta (F16p) sobre los pesos, con dos niveles Q4_K_M y Q5_K_M. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens vistos ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados de la familia Qwen4 (no se detallan capacidades especificas en la model card).
- Ejecucion de MoE con activacion selectiva de 8 expertos por token, lo que reduce el coste computacional por token.
- Compatibilidad con servidor llama.cpp (`llama-server`) con plantilla de chat Jinja (`--jinja`), lo que habilita el uso conversacional via API HTTP.
- Soporte de atencion flash (`-fa on`) y cuantizacion de cache KV (`-ctk q8_0 -ctv q8_0`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de vision, audio, tool calling o agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de 16 GB: la variante M128 Q4_K_M (33,99 GiB) se carga en GPU de 16 a 24 GB con la tabla Engram en RAM del sistema, permitiendo ejecutar un MoE de ~35B en una estacion de trabajo domestica.
- Inferencia en GPU de 12 GB: la variante M64 Q4_K_M (29,11 GiB) esta disenada para GPUs de 12 a 16 GB, lo que la hace adecuada para portatiles con RTX 4070 o superiores.
- Servidor de chat privado via llama.cpp: el ejemplo de la model card levanta `llama-server` en `127.0.0.1:8080` con contexto de 16384 tokens y plantilla Jinja, util para desplegar un asistente conversacional interno sin salida a la nube.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar KLD, PPL y concordancia top-1 frente a BF16, los ficheros sirven como referencia reproducible para validar cuantizaciones propias de Qwen4-35B-A3B.
- Despliegue con cache KV reducida: el uso de `-ctk q8_0 -ctv q8_0` junto con `-fa on` permite ampliar el contexto efectivo en GPUs con memoria limitada.
- Integracion en pipelines de investigacion sobre MoE anidado: el repo incluye cuatro presupuestos (M64/M128 x Q4_K_M/Q5_K_M) que permiten medir el compromiso tamano-calidad en un mismo modelo.
- Verificacion de integridad de artefactos: los checksums SHA-256 publicados permiten automatizar la validacion de descargas en entornos de produccion.

## Benchmarks y rendimiento

Datos publicados en la model card frente al export BF16 (evaluacion WikiText 2 sobre 8 x 512 tokens):

| Fichero | Presupuesto | Tamano | KLD media vs BF16 | PPL | Concordancia top-1 |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Nested-M64-Q4_K_M-F16p.gguf | M64 (64/256) | 29,11 GiB | 0,017744 +/- 0,000501 | 21,6974 (base 21,3984) | 91,62 % |
| Qwen4-35B-A3B-Nested-M64-Q5_K_M-F16p.gguf | M64 (64/256) | 29,57 GiB | 0,011495 +/- 0,000319 | 21,5080 (base 21,3984) | 93,87 % |
| Qwen4-35B-A3B-Nested-M128-Q4_K_M-F16p.gguf | M128 (128/256) | 33,99 GiB | 0,020788 +/- 0,000856 | 11,3032 (base 11,2197) | 91,62 % |
| Qwen4-35B-A3B-Nested-M128-Q5_K_M-F16p.gguf | M128 (128/256) | 34,91 GiB | 0,013869 +/- 0,000670 | 11,2829 (base 11,2197) | 94,85 % |

Puntuacion media en nueve tareas de los exports BF16 segun el paper de Transl: M64 (59,21 GiB) = 63,04; M128 (74,22 GiB) = 74,66, equivalente al 97,3 % de la puntuacion del modelo teacher. Todos los ficheros superaron la prueba de generacion greedy en ingles y el umbral KLD <= 0,050. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: M64 Q4_K_M (29,11 GiB) para GPU de 12 a 16 GB; M128 Q4_K_M (33,99 GiB) para GPU de 16 a 24 GB.
- RAM adicional: 18,1 GiB para la tabla Engram Q8_0 alojada en memoria del sistema (`CHONK_QWEN4_HOST_PLE=1`).
- GPUs recomendadas por el autor: rangos de 12-16 GB y 16-24 GB, sin modelos concretos listados; no se mencionan A100, H100 ni RTX 4090 de forma explicita.
- Caben en GPU de consumo segun las etiquetas del repo (12gb-gpu, 16gb-gpu, 24gb-gpu), supeditado a disponer de 18,1 GiB de RAM libre.
- Opciones de despliegue: llama.cpp (`llama-server` documentado) y chonk.cpp (`chonk_launch.py`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El ejemplo de la model card configura `-ngl 99` (todos los capas en GPU), `-fa on` y cache KV en q8_0 con `--ctx 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache-2.0 | Hugging Face | Export BF16 completo; no optimizado para 12-24 GB de VRAM |
| Transl/Nested-MoE-Qwen4-35B-A3B | 39,4B | no disponible | no disponible | Hugging Face | Exports BF16 de 59,21 GiB (M64) y 74,22 GiB (M128) |
| V3sr Qwen4-35B-A3B-Nested-chonk-GGUF | 39.401.452.672 / 3B activos | no disponible | Apache-2.0 | Hugging Face | 29,11-34,91 GiB, compatible con llama.cpp y chonk.cpp |

No se dispone de modelos comparables adicionales de la misma categoria con datos de contexto y rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue de calidad fuera del ingles (las pruebas publicadas se limitan a generacion greedy en ingles).
- Riesgo de alucinacion: no se documenta; como todo modelo de texto sin guardarrailes, es aplicable en produccion.
- La cuantizacion introduce perdida medible: KLD media de 0,0115 a 0,0208 y concordancia top-1 del 91,62 % al 94,85 % frente a BF16.
- El presupuesto M64 rinde notablemente peor que M128 en las nueve tareas del paper (63,04 frente a 74,66): la eleccion M64 debe considerarse una concesion de calidad por memoria.
- Requiere 18,1 GiB de RAM libre adicional para la tabla Engram alojada en el sistema, aparte de la VRAM.
- La inferencia depende de llama.cpp/chonk.cpp con soporte para el formato Nested-MoE; no hay garantia de compatibilidad con otros runners (vLLM, TGI, Ollama) segun la documentacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero las obligaciones concretas del modelo base deben verificarse en su repositorio original.
- Contexto maximo no documentado; el ejemplo usa 16384 tokens, pero no se confirma si es el limite del modelo.
- Datos de eficiencia (latencia, throughput) ausentes; la idoneidad para produccion de alta concurrencia no esta demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/V3sr/Qwen4-35B-A3B-Nested-chonk-GGUF
- Paper Nested-MoE: https://arxiv.org/abs/2612.37744
- Repositorio chonk.cpp: https://github.com/V3sr/chonk.cpp
- Discusiones: https://github.com/V3sr/chonk.cpp/discussions/18
- Contacto del autor: andy@v3sr.ca
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio (Transl): https://huggingface.co/Transl/Nested-MoE-Qwen4-35B-A3B
