# tmiland/Qwen4-35B-A3B-REAP-GGUF

## Resumen

Qwen4-35B-A3B-REAP-GGUF es una version podada del modelo multimodal Qwen4-35B-A3B de Qwen, distribuida en formato GGUF por el usuario tmiland para su uso con llama.cpp. La poda se ha realizado con la tecnica REAP (CerebrasResearch/reap) a nivel de capa, eliminando el 50 % de los expertos: se retienen 128 de los 256 expertos en cada una de las 40 capas MoE, manteniendo el enrutamiento top-8 original. Ademas, se conserva la cabeza MTP (multi-token prediction) para decodificacion especulativa y se reincorpora el codificador visual del modelo base como proyector `mmproj` en BF16, F16 y F32.

El modelo mantiene el pipeline image-text-to-text del original, por lo que acepta entradas de texto e imagen, y se distribuye en 23 variantes de cuantizacion (desde BF16 de 79,75 GB hasta UD-IQ1_S de 17,46 GB), cada una dividida en dos ficheros: pesos + MTP y tabla n-grama por capa (engram). La licencia es Apache-2.0, heredada del modelo base. Es relevante porque permite ejecutar un MoE multimodal de aproximadamente 40 000 millones de parametros totales en GPUs de consumo de 16-24 GB mediante cuantizacion agresiva y decodificacion especulativa con MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas MoE, enrutamiento top-8) con torre de vision y cabeza MTP |
| Parametros totales | 39 857 162 112 (~39,9 B) en el modelo base; el podado retiene 128 de 256 expertos por capa |
| Parametros activos | No disponible (el modelo base se denomina 35B-A3B, pero no se detalla el numero exacto de parametros activos tras la poda) |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona una medicion con contexto de 128k) |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q8_K_XL, UD-Q6_K_XL, UD-Q6_K, UD-Q5_K_XL, UD-Q5_K_M, UD-Q5_K_S, UD-Q4_K_XL, UD-Q4_K_M, UD-Q4_K_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-IQ3_S, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_M, UD-IQ2_S, UD-IQ2_XS, UD-IQ2_XXS, UD-IQ1_M, UD-IQ1_S |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por variante: pesos + MTP y tabla engram); proyector visual `mmproj-BF16.gguf`, `mmproj-F16.gguf`, `mmproj-F32.gguf`; cabeza MTP separada opcional en `MTP/` |

## Arquitectura y entrenamiento

El modelo es una version podada del Qwen4-35B-A3B original. La poda se aplico con REAP a nivel de capa con una tasa de esparsidad del 50 %: las 40 capas MoE se redujeron de 256 a 128 expertos, manteniendo el enrutamiento top-8 sin cambios. La calibracion se realizo con una mezcla compuesta de 1280 muestras (256 de `theblackcat102/evol-codealpaca-v1`, 256 de `open-r1/Mixture-of-Thoughts` y 256 de `SWE-bench/SWE-smith-trajectories`, con 2048 tokens maximos, semilla 42 y renormaliacion del router activada). La cabeza MTP original de 31 tensores se conserva, con su propio MoE de 256 expertos recortado a 128 mediante el subconjunto top-128 por norma de fila del router, lo que permite decodificacion especulativa con `--spec-type draft-mtp`.

La torre de vision del modelo base (333 tensores `model.visual.*`) se reincorpora y se exporta como proyector `mmproj` en tres precisiones. La tabla engram (n-grama por capa) no se ve afectada por la poda y se incluye en el segundo shard de cada cuantizacion, con versiones alternativas en el directorio `engram/`. Las variantes `UD-*` son mezclas dinamicas por tensor construidas con el fichero `imatrix_reap.gguf_file` (400 fragmentos de calibracion de 512 tokens) y una receta de mayor precision para atencion, router, expertos compartidos, bloque MTP, embeddings y salida; siguen la nomenclatura de Unsloth pero no son identicas byte a byte a sus mezclas UD.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento, codigo y matematicas (la calibracion de poda incluye code-alpaca, Mixture-of-Thoughts y trayectorias SWE-bench).
- Capacidades multimodales de imagen a texto mediante la torre de vision reincorporada y el proyector `mmproj`.
- Decodificacion especulativa mediante la cabeza MTP integrada (`--spec-type draft-mtp`).
- Uso de tabla engram por capa para modelado n-grama, con posibilidad de mantenerla en RAM del sistema (`-ot per_layer_token_embd=CPU`).
- Compatible con endpoints de llama.cpp (`llama-server -hf`).
- Soporte de tool calling y agentes: no se detalla explicitamente en la informacion disponible, aunque la calibracion incluye trayectorias de herramientas de SWE-bench.

## Casos de uso

- Asistente multimodal en local: el modelo acepta texto e imagen mediante `mmproj-BF16.gguf`, por lo que puede responder preguntas sobre capturas, diagramas o documentos escaneados en un entorno sin conexion con llama.cpp.
- Generacion de codigo asistida en estaciones de trabajo: con la variante UD-Q4_K_XL (24,07 GB) y decodificacion especulativa MTP, se obtienen velocidades de decodificacion de ~114 t/s en dos RX 9070 XT, adecuadas para autocompletado y revision de codigo interactiva.
- Agentes de resolucion de incidencias: la calibracion con trayectorias SWE-bench sugiere capacidad para seguir pasos de herramientas; se puede integrar en pipelines de CI/CD con `llama-server` como backend compatible con la API de chat.
- Razonamiento matematico y cientifico: la inclusion de `Mixture-of-Thoughts` en la calibracion preserva el comportamiento en tareas de matematicas y ciencia, util para tutoria o generacion de explicaciones paso a paso.
- Despliegue en GPU de consumo de 16 GB: con UD-Q5_K_M (29,63 GB) en una RX 6900 XT de 16 GB se midieron ~84 t/s de decodificacion y ~1 900 t/s de prefill, lo que permite prototipado y demos locales.
- Procesamiento de documentos con contexto largo: las mediciones de referencia usan 128k de contexto con ~3 000 t/s de prefill a 16k tokens, adecuado para resumen y extraccion sobre documentos extensos.
- Evaluacion comparativa de poda MoE: el repositorio sirve como referencia reproducible (semilla 42, mezcla de calibracion documentada, `imatrix_reap.gguf_file` incluido) para estudiar el impacto de REAP en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas mediciones proporcionadas son de rendimiento de inferencia en hardware de referencia:

| Escenario | Hardware | Variante | Decodificacion | Prefill |
|---|---|---|---|---|
| Contexto 128k, MTP n=3 | 2x RX 9070 XT (32 GiB) + Ryzen 9 9950X3D | Q8_0 | ~114 t/s texto largo nuevo; ~190 t/s prompts cortos en caliente | ~3 000 t/s a 16k tokens |
| Contexto no especificado | 1x RX 6900 XT (16 GiB) | UD-Q5_K_M | ~84 t/s | ~1 900 t/s |

Tasa de aceptacion del borrador MTP: 0,90 en prompts cortos y 0,40 en texto nuevo.

## Requisitos de hardware

- VRAM estimada segun variante: BF16 79,75 GB; Q8_0 y UD-Q8_K_XL 42,29 GB; UD-Q6_K 37,85 GB; UD-Q5_K_M 29,63 GB; UD-Q4_K_XL 24,07 GB; UD-Q3_K_XL 21,95 GB; UD-IQ2_M 19,49 GB; UD-IQ1_S 17,46 GB. A estos tamanos hay que sumar el proyector `mmproj` (BF16/F16/F32) y el contexto KV.
- GPU recomendadas: para BF16 o Q8_0, A100/H100 de 80 GB o dos GPUs de 24 GB; para UD-Q4_K_XL, RTX 4090/5090 de 24 GB; para UD-Q5_K_M, se midio en una RX 6900 XT de 16 GB.
- Cabe en GPU de consumo: si, desde 16 GB con cuantizaciones UD-Q5_K_M o inferiores; en tarjetas de 16 GiB se recomienda mover la tabla engram a RAM del sistema con `-ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp (`llama-server -hf tmiland/Qwen4-35B-A3B-REAP-GGUF:VARIANTE`), llama.cpp Studio; descarga automatica del proyector visual con `-hf`; cabeza MTP separada opcional en `MTP/`.
- Latencia y throughput: ~114 t/s de decodificacion y ~3 000 t/s de prefill a 16k tokens en 2x RX 9070 XT con Q8_0 y MTP n=3; ~84 t/s y ~1 900 t/s en una RX 6900 XT con UD-Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tmiland/Qwen4-35B-A3B-REAP-GGUF | ~39,9 B totales, 128/256 expertos por capa | No disponible (medido a 128k) | Apache-2.0 | GGUF (23 variantes) | Poda REAP 50 %, MTP y vision reincorporados |
| Qwen/Qwen4-35B-A3B | No disponible en la informacion | No disponible | Apache-2.0 | Pesos originales | Modelo base sin podar; 256 expertos por capa |
| unsloth/Qwen4-35B-A3B-GGUF | Igual que el base | No disponible | Apache-2.0 | GGUF | Misma convencion de empaquetado y nomenclatura UD, pero sin poda REAP |

## Limitaciones y advertencias

- La poda del 50 % de expertos puede degradar el rendimiento respecto al modelo base; no se publican benchmarks que cuantifiquen esa perdida.
- Las variantes UD-* siguen la nomenclatura de Unsloth pero son recetas propias del autor; no son intercambiables byte a byte con las de Unsloth.
- La tabla engram se incluye en el segundo shard de cada variante; usar una precision distinta requiere consultar `engram/README.md` y puede afectar al rendimiento o a la memoria.
- En GPUs de 16 GiB es necesario mover la tabla engram a RAM del sistema para evitar problemas de memoria.
- La tasa de aceptacion del borrador MTP cae a 0,40 en texto nuevo, por lo que la ganancia de la decodificacion especulativa es menor en generacion creativa que en prompts repetitivos.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion especifico de esta variante podada.
- El repositorio ocupa 604,7 GB en total por las 23 variantes; conviene descargar solo la variante necesaria.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y de las herramientas de poda (REAP); revisar las condiciones de los modelos de calibracion empleados si se requiere trazabilidad completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tmiland/Qwen4-35B-A3B-REAP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de REAP: https://github.com/CerebrasResearch/reap
- Repositorio de referencia de empaquetado GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla engram (instrucciones): `engram/README.md` dentro del repositorio
- Fichero de calibracion imatrix: `imatrix_reap.gguf_file` dentro del repositorio
