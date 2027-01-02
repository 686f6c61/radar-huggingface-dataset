# Scientist42/Qwen3.8-27B-DFlash2-OPD-Q4_0-GGUF

## Resumen

Qwen3.8-27B-DFlash2-OPD-Q4_0-GGUF es un *drafter* especulativo en formato GGUF publicado por Scientist42 para el modelo objetivo Qwen/Qwen3.8-27B. No es un modelo de generacion autonomo: se trata de una red auxiliar de 5 capas, cuantizada en Q4_0 y de 1,043.65 MiB en disco, que predice bloques de hasta 8 tokens candidatos que el modelo objetivo de 27B verifica en una sola pasada. El mecanismo de rechazo por muestreo garantiza que la distribucion final coincida exactamente con la del modelo objetivo (TVD = 0), de modo que no hay perdida de calidad frente a la decodificacion convencional.

El archivo se apoya en dos antecedentes: el modelo base Qwen/Qwen3.8-27B y el drafter previo incoai/Qwen3.8-27B-DFlash2, del que se parte mediante *warm start*. La aportacion relevante es la destilacion con reconocimiento de cuantizacion (Q4_0-STE) sobre trayectorias on-policy del modelo congelado, con un 50 % de ejecuciones con modo *thinking* activado y un 50 % desactivado, seguida de una fusion estatica en FP32 (diferencia maxima de fusion de 9,54e-6, sin tensores colapsados). El resultado se integra en `llama.cpp` upstream con `--spec-type draft-dflash2`.

Su interes practico es alto porque ataca el cuello de botella dominante en modelos densos de 27B a batch size 1: el ancho de banda de memoria. Con una ventana de contexto declarada de 262.144 tokens y atencion de ventana deslizante de 2.048 tokens en las cinco capas, la memoria KV del drafter queda acotada en torno a 42,5 MiB. En una RTX 3090 de 24 GB, las mediciones del autor reportan entre 2,33x y 4,06x de aceleracion sobre decodificacion plana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas con atencion de ventana deslizante (SWA) de 2.048 tokens; drafter especulativo DFlash2 de bloques paralelos (block_size = 8) |
| Parametros totales | 1.924.404.480 (metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 262.144 tokens (metadato `dflash.context_length`), con SWA de 2.048 en las 5 capas |
| Tipos de cuantizacion | Q4_0 (unica publicada en este repo); el modelo objetivo asociado admite UD-Q4_K_XL |
| Idiomas soportados | Ingles (en) y aleman (de), segun los metadatos de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (81 tensores, fichero de 1,043.65 MiB) |

Detalles adicionales de la configuracion del drafter: `d_model = 5.120`, `ffn = 17.408`, atencion GQA con relacion 32:8 y patron de ventana deslizante `[true, true, true, true, true]`. Las capas se extraen (*tap*) de las capas 6, 20, 34, 48 y 62 del modelo objetivo. Los tokens especiales declarados en la cabecera GGUF son `bos = 248044`, `eos = 248046` y `mask = 248070`.

## Arquitectura y entrenamiento

La arquitectura no es un transformer autonomo al uso, sino un predictor auxiliar de 5 capas que consume estados intermedios del modelo objetivo en cinco puntos concretos de su pila (capas 6, 20, 34, 48 y 62) y produce predicciones de bloque de 8 tokens en paralelo. Cada capa emplea atencion de ventana deslizante de 2.048 tokens, lo que evita que el coste de KV del drafter crezca con el contexto: el autor mide unos 42,5 MiB independientemente de la longitud de secuencia. El proceso de entrenamiento combina tres ideas. Primero, *warm start* desde incoai/Qwen3.8-27B-DFlash2. Segundo, destilacion con reconocimiento de cuantizacion mediante estimacion de gradiente directo (*straight-through estimator*) sobre Q4_0, que permite entrenar directamente en el dominio de cuantizacion que se distribuye. Tercero, rollouts on-policy multi-bloque generados por el modelo Qwen/Qwen3.8-27B congelado, con un 50 % de ejecuciones con modo *thinking* activado y un 50 % desactivado, para cubrir ambos regimenes de decodificacion.

El conjunto de entrenamiento esta compuesto por 1.002 trayectorias reales greedy on-policy (484 con *thinking* activado y 518 con *thinking* desactivado). Durante el entrenamiento se aplica recorte espectral por tensor, con un valor medio de alpha de 0,9829 y 0/36 tensores colapsados. Posteriormente, los adaptadores se fusionan de forma estatica en FP32, con una diferencia maxima de fusion de 9,54e-6 y sin sobrecoste de LoRA en tiempo de ejecucion. La verificacion se realiza con muestreo de rechazo exacto, lo que garantiza TVD = 0 respecto al modelo objetivo: el drafter acelera pero no altera la distribucion generada. La cabecera GGUF se valida con paridad respecto al objetivo (context_length de 262.144 y 5/5 capas con SWA de 2.048).

## Capacidades

- Generacion de texto como *drafter* especulativo: acelera la decodificacion de Qwen3.8-27B en regimen de muestreo greedy y con muestreo por defecto.
- Prediccion de bloques de 8 tokens candidatos por paso de verificacion, reduciendo de forma efectiva las lecturas de pesos del modelo de 27B.
- Cobertura de ocho dominios evaluados con ganancias de aceptacion: prosa en ingles y aleman, JSON para agentes, refactorizacion de codigo, matematicas, RAG de contexto largo, ciencia STEM y parches `git diff`; empate en `git_diff_patch` y caida de -0,070 en `chat_markdown`.
- Soporte de dos regimenes de razonamiento: la destilacion incluye trayectorias con etiquetas think activadas y desactivadas.
- Integracion con herramientas de la pila de agentes a traves de la salida de tipo JSON, con una tasa de aceptacion media de 4,143 frente a 3,607 en el drafter base.
- No es un modelo de proposito general: no genera respuestas por si mismo ni sustituye al objetivo; requiere Qwen3.8-27B como verificador.
- Multilingue limitado a ingles y aleman segun los metadatos declarados.
- Compatible con `llama.cpp` upstream (>= b12416) mediante `llama-server` y `--spec-type draft-dflash2`, con soporte de `--jinja`.

## Casos de uso

- Aceleracion de un servicio de chat en produccion: ejecutando `llama-server` con el modelo objetivo en Q4_K_XL y este drafter como `-md`, las peticiones de prosa greedy pasan de 48,83 a 133,05 tok/s en una RTX 3090, con la garantia de que la salida es indistinguible de la decodificacion convencional.
- Generacion de codigo en pipelines interactivos: sobre prompts de codigo greedy se mide 199,70 tok/s frente a 49,16 tok/s de base (4,06x), con una longitud media de aceptacion por bloque de 4,923 tokens; adecuado para asistentes de autocompletado y revisión de PR que necesitan baja latencia.
- Agentes con salidas JSON estructuradas: la aceptacion media en el dominio `json_agent` es de 4,143 frente a 3,607 del drafter base, por lo que encaja en flujos de *function calling* y orquestacion de herramientas con respuestas de esquema fijo.
- Procesamiento de contexto largo (hasta 256K) en tareas RAG: la KV del drafter queda acotada a unos 42,5 MiB por la SWA de 2.048, de modo que se puede mantener la ventana larga en una GPU consumer sin que el drafter consuma la memoria que necesita el modelo objetivo.
- Documentacion tecnica y traduccion en o aus dem aleman: es el dominio con mayor ganancia de aceptacion (+0,889; de 3,556 a 4,444), util para generacion de prosa en aleman con baja latencia.
- Analisis de parches y diffs en herramientas de revision de codigo: el dominio `git_diff_patch` mantiene una aceptacion de 5,314 sin regresion, y `code_refactor` mejora de 5,183 a 5,383.
- Investigacion sobre decodificacion especulativa sin perdida: al ser una implementacion de referencia de DFlash2 con verificacion exacta (TVD = 0) y metadatos auditables en la cabecera GGUF, sirve como caso de estudio reproducible en `llama.cpp`.
- Despliegue mixto en entra en GPUs con 24 GB: al combinarse con el objetivo UD-Q4_K_XL en una RTX 3090 con `VmSwap = 0 kB`, permite servir un modelo de 27B cuantizado y su drafter en una unica tarjeta.

## Benchmarks y rendimiento

Aceptacion media de bloques (E[tau]) en 156 shards de rollouts OOD no vistos, K = 7, comparando el drafter base de incoai con este:

| Dominio no visto | incoai DFlash2 E[tau] | Este drafter E[tau] | Delta |
|---|---:|---:|---:|
| `de_prose` | 3,556 | 4,444 | +0,889 |
| `json_agent` | 3,607 | 4,143 | +0,536 |
| `biomedical_clinical` | 3,883 | 4,100 | +0,217 |
| `code_refactor` | 5,183 | 5,383 | +0,200 |
| `math` | 5,550 | 5,733 | +0,183 |
| `long_ctx_rag` | 6,667 | 6,833 | +0,167 |
| `en_prose` | 4,317 | 4,450 | +0,133 |
| `stem_science` | 5,417 | 5,500 | +0,083 |
| `git_diff_patch` | 5,314 | 5,314 | 0,000 |
| `chat_markdown` | 4,333 | 4,263 | -0,070 |
| **Media 10 dominios (1 bloque)** | **4,783** | **5,016** | **+0,234** |
| **Media 10 dominios (cadena de 2 bloques)** | **5,280** | **5,956** | **+0,676** |

Rendimiento en una RTX 3090 (24 GB, sm_86, `VmSwap = 0 kB`) con `Qwen3.8-27B-UD-Q4_K_XL.gguf` como objetivo:

| Conjunto de prompts | Muestreo | Decodificacion plana (tok/s) | DFlash2 v4 previo (tok/s / E[tau]) | Este drafter (tok/s / E[tau]) | Aceleracion |
|---|---|---:|---|---|---:|
| Prosa | Greedy (temp=0) | 48,83 | 119,09 (3,097) | 133,05 (3,491) | 2,72x (+11,72 % frente al previo) |
| Prosa | Muestreo por defecto | 48,81 | 115,34 (2,866) | 113,78 (2,824) | 2,33x |
| Codigo | Greedy (temp=0) | 49,16 | 199,65 (4,923) | 199,70 (4,923) | 4,06x |

Nota de alcance del propio autor: la seccion de rendimiento en vivo se midio con una compilacion de `llama.cpp` optimizada para CUDA por el autor, no con la compilacion upstream estandar. No se publican resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden aceptacion y velocidad del drafter, no la calidad de Qwen3.8-27B.

## Requisitos de hardware

- VRAM estimada para el drafter: 1.043,65 MiB de pesos en Q4_0 (aprox. 1,02 GiB) mas en torno a 42,5 MiB de KV del drafter con la ventana de 2.048 tokens, independientemente de la longitud de contexto.
- Presupuesto total de inferencia: la medicion de referencia usa el objetivo Qwen3.8-27B en UD-Q4_K_XL, que el autor cifra en unos 17 GiB para el modelo denso de 27B; la combinacion completa cabe en 24 GB.
- GPU recomendadas: RTX 3090 (24 GB, configuracion medida y validada con `VmSwap = 0 kB`); por encima, A100, H100 o RTX 4090 permiten margen adicional de contexto y de capas en GPU. No se han publicado mediciones especificas para A100, H100 ni RTX 4090 en esta informacion.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 3090, siempre que se acepte el compromiso de cuantizacion del modelo objetivo (UD-Q4_K_XL). Con menos de 24 GB no hay datos publicados sobre si la combinacion completa cabe sin swap.
- Opciones de despliegue: `llama.cpp` upstream >= b12416 con `llama-server` y `--spec-type draft-dflash2`, `--spec-draft-n-max 7`, `-ngl 99 -ngld 99`, `-fa on` y cache de KV cuantizada (`-ctk/ctv/ctkd/ctvd q8_0`). No se menciona soporte para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: 133,05 tok/s (prosa greedy), 113,78 tok/s (prosa con muestreo por defecto) y 199,70 tok/s (codigo greedy) en RTX 3090 con la compilacion CUDA del autor; los datos de latencia p50/p99 no estan disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (E[tau], 10 dominios) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Este drafter (OPD-Q4_0-GGUF) | Drafter especulativo DFlash2 | 1.924.404.480 | 262.144 (SWA 2.048) | 5,016 (1 bloque) / 5,956 (2 bloques) | Apache 2.0 | GGUF para `llama.cpp` |
| incoai/Qwen3.8-27B-DFlash2 | Drafter especulativo DFlash2 (origen) | No disponible | No disponible | 4,783 (1 bloque) / 5,280 (2 bloques) | No disponible | HF |
| Qwen/Qwen3.8-27B | Modelo objetivo denso | 27B (denominacion) | No disponible | No disponible (es el verificador) | No disponible | HF |
| DFlash2 v4 (referencia del autor) | Drafter especulativo anterior | No disponible | No disponible | 3,097 / 2,866 / 4,923 (prosa greedy, prosa muestreo, codigo) | No disponible | No disponible |

La comparacion justa para este fichero es frente al drafter del que deriva: mejora la aceptacion media un +0,234 en un bloque y +0,676 encadenando dos, con 8 de 10 dominios al alza, un empate y una unica perdida de 0,070 en `chat_markdown`. Frente a la generacion sin drafter, la aceleracion en vivo es de 2,33x a 4,06x. No hay modelos de otra familia comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo es utilizable como drafter: necesita el modelo objetivo Qwen3.8-27B y una version de `llama.cpp` con soporte DFlash2 (`>= b12416`). No es un modelo de generacion independiente.
- Los ficheros estan cuantizados a Q4_0, con todos los efectos de precision que ello implica, aunque fueron entrenados con reconocimiento de cuantizacion.
- Idiomas declarados: solo ingles y aleman. El comportamiento en castellano u otros idiomas no esta documentado; los resultados de aceptacion en aleman no son extrapolables.
- Un dominio empeora con respecto al drafter base: `chat_markdown` cae de 4,333 a 4,263 (-0,070). El autor lo declara explicitamente como una regresion menor pero real.
- La ganancia de velocidad se ha medido en una unica configuracion (RTX 3090, 24 GB, objetivo UD-Q4_K_XL, `VmSwap = 0 kB`). Con otros objetivos, otras cuantizaciones o con *offloading* a CPU, las cifras podrian empeorar de forma sustancial.
- Las metricas de la seccion 3.2 se obtuvieron con una compilacion de `llama.cpp` optimizada para CUDA por el autor; el propio autor no ha verificado el rendimiento absoluto con `llama.cpp` upstream estandar.
- Riesgo de alucinacion: nulo por diseno del lado del drafter (el muestreo de rechazo garantiza TVD = 0), pero el modelo objetivo conserva los riesgos propios de cualquier LLM de 27B.
- Licencia Apache 2.0 para el drafter; no se documenta la licencia de los modelos base ni del drafter de origen en esta informacion, por lo que conviene verificarla antes de un uso comercial en produccion.
- Repositorio muy reciente (creado y actualizado el 1 de enero de 2027) con 0 descargas y 0 likes: no existe evidencia externa de uso en produccion, y los resultados provienen exclusivamente de la evaluacion del autor.
- El soporte de la funcion depende de la cabecera GGUF de `llama.cpp` (tokens especiales `bos`, `eos` y `mask` fijados a 248044/248046/248070); un desajuste de version puede invalidar la verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Scientist42/Qwen3.8-27B-DFlash2-OPD-Q4_0-GGUF
- Fichero principal: https://huggingface.co/Scientist42/Qwen3.8-27B-DFlash2-OPD-Q4_0-GGUF/blob/main/Qwen3.8-27B-DFlash2-Q4_0.gguf
- Manifest de sumas: https://huggingface.co/Scientist42/Qwen3.8-27B-DFlash2-OPD-Q4_0-GGUF/blob/main/SHA256SUMS.txt
- Modelo base (objetivo): https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter de origen: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- GGUF recomendado del modelo objetivo: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Paper, blog y repositorio de `llama.cpp`: no disponibles en la informacion proporcionada.
