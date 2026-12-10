# Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF

## Resumen

Synchopate Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B (35.896 millones de parametros totales, arquitectura MoE con 3B activos segun el nombre del modelo), publicada por el usuario Synchopate. Se trata de una variante "abliterated" o "uncensored": se ha aplicado una edicion ortogonal sobre los pesos BF16 para atenuar la direccion de rechazo, partiendo de la base bilingue de rango 3 de yanauto/Qwen4-35B-A3B-Heretic (capas 8 a 33, alpha_shared = 0.0), antes de una cuantizacion MaxQ calibrada por importancia.

La particularidad de esta publicacion es que distribuye unicamente el "trunk" del modelo (911 tensores, max_type <= 42, con el bloque blk.40 de prediccion multi-token MTP incorporado), sin la tabla de n-gram embebida per_layer_token_embd.weight de forma [128, 160003584]. El usuario debe emparejarla con una tabla --ple externa en BF16, Q8_0, MXFP4 o SignedQ2_0, lo que permite desacoplar el peso del trunk y elegir el equilibrio entre calidad y espacio en disco.

Se ofrecen tres builds: Q8-Smart (38,23 GB), MaxQ-32GB (21,13 GB, Q6_K) y MaxQ-16GB (11,67 GB, ggml estandar). Esta pensada para inferencia en CPU con llama.cpp estandar o con el fork llama-modchip v3.4.0, que anade RouteCrack 2.0 y SealKV. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nombre del modelo, 3B activos); con capa MTP NextN en blk.40 |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (los ejemplos de lanzamiento usan -c 32768) |
| Tipos de cuantizacion | Q8_0 (Q8-Smart), Q6_K (MaxQ-32GB), ggml estandar max_type 22 (MaxQ-16GB); tabla --ple externa en BF16, Q8_0, MXFP4 o SignedQ2_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (911 tensores, trunk-only, sin per_layer_token_embd.weight) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35,9 mil millones de parametros totales y 3 mil millones activos por token, desarrollado por Alibaba Qwen. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

Sobre esta base, Synchopate aplica una edicion ortogonal que preserva la norma de columna, de rango 3 y bilingue, derivada de yanauto/Qwen4-35B-A3B-Heretic, sobre las capas 8 a 33 con alpha_shared = 0.0, directamente sobre los pesos BF16 exactos. Posteriormente se realiza una cuantizacion MaxQ calibrada por importancia que da lugar a los tres builds. La publicacion incorpora los pesos actualizados de prediccion multi-token (MTP) del 7 de diciembre de Alibaba (commit e45bb9529f2e), que segun el autor elevan entre un 15% y un 22% la aceptacion del borrador en decodificacion especulativa sobre los tokens 2 y 3, sin alterar las 40 capas principales del trunk ni la calidad de salida. El bloque MTP va horneado en blk.40.

Una innovacion destacable es el desacoplamiento del trunk respecto a la tabla n-gram per_layer_token_embd.weight, que se suministra como fichero --ple externo. Esto permite usar mmap sobre disco para la tabla BF16 (40,96 GB) o Q8_0 (21,76 GB), o bien versiones compactas MXFP4 (10,88 GB) y SignedQ2_0 (5,76 GB). El fork llama-modchip v3.4.0 anade RouteCrack 2.0 (decodificacion especulativa) y SealKV (cuantizacion de cache k4v2).

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational en el repo).
- Razonamiento y codigo heredados del modelo base Qwen4-35B-A3B; no se detallan capacidades especificas en la model card.
- Decodificacion especulativa con MTP integrado en blk.40, compatible con --spec-type routecrack2 o --spec-type draft-mtp y --spec-draft-n-max 3.
- Soporte opcional de vision mediante mmproj-Qwen4-35B-A3B-BF16.gguf o F16.gguf (ficheros --mmproj externos).
- Comportamiento "abliterated"/"uncensored": se ha atenuado la direccion de rechazo, por lo que el modelo responde a peticiones que el base rechazaria.
- Inferencia en CPU pura con llama-modchip v3.4.0 (AVX-512) o llama.cpp estandar b12981 o superior.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Red-teaming autorizado y evaluacion de robustez: la variante abliterated permite sondear comportamientos que el modelo base rechaza, en entornos de investigacion controlados; el autor la declara apta para esta finalidad.
- Escritura creativa sin filtros: para narrativa, guiones o ficcion que requiera contenido que el base censuraria; el trunk desacoplado permite ajustar el equilibrio calidad/tamano segun el hardware.
- Experimentacion local en CPU: con el build MaxQ-16GB (11,67 GB) y una tabla --ple SignedQ2_0 (5,76 GB) se puede ejecutar en equipos con 16 GB de RAM sin GPU, usando llama-modchip en modo CPU puro.
- Despliegue en servidor con llama.cpp: el ejemplo de lanzamiento con -c 32768, -fa on y cache k/v en q8_0 sirve para montar un endpoint HTTP conversacional en maquinas con 32 GB de RAM o 24 GB de VRAM.
- Investigacion sobre cuantizacion: los tres builds (Q8_0, Q6_K y ggml max_type 22) y las cuatro tablas --ple permiten estudiar el impacto de la cuantizacion en perplejidad y calidad, con checksums SHA-256 publicados para verificar integridad.
- Vision local opcional: cargando el mmproj BF16 o F16 se habilita entrada de imagen, util para prototipos de descripcion de imagenes o extraccion de informacion visual en local.
- Ajuste fino o destilacion sobre el trunk: al no incluir la tabla n-gram, el trunk se puede manipular o combinar con otras tablas sin arrastrar 40 GB de pesos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la perplejidad certificada, MMLU-300, NIAH de 10K y 10/10 sondas de rechazo publicadas en el repositorio hermano Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF, pero no reproduce los numeros en esta ficha.

## Requisitos de hardware

- Build Q8-Smart: 38,23 GB en disco (35,61 GiB); requiere 64 GB de RAM o VRAM alta.
- Build MaxQ-32GB: 21,13 GB en disco (19,68 GiB); orientado a 32 GB de RAM o 24 GB de VRAM.
- Build MaxQ-16GB: 11,67 GB en disco (10,87 GiB); orientado a 16 GB de RAM o 12 GB o mas de VRAM.
- Tabla --ple externa adicional: BF16 40,96 GB, Q8_0 21,76 GB, MXFP4 10,88 GB o SignedQ2_0 5,76 GB.
- GPU recomendadas: no especificadas en la model card; el diseno apunta a inferencia en CPU (tag cpu-inference) y el fork llama-modchip se distribuye como binario linux-x86_64-avx512.
- Cabe en GPU de consumo si se usa el build MaxQ-16GB con tabla SignedQ2_0 o MXFP4 y se dispone de 12 GB o mas de VRAM; el build Q8-Smart queda fuera de GPUs de consumo tipicas.
- Opciones de despliegue: llama.cpp estandar b12981 o superior, llama-modchip v3.4.0 (con RouteCrack 2.0 y SealKV), llama-server; el repositorio hermano ofrece builds de un solo fichero para LM Studio y Ollama.
- Latencia y throughput: no disponibles; el autor afirma una mejora del 15% al 22% en aceptacion de decodificacion especulativa con el MTP del 7 de diciembre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram | 35,9B totales / 3B activos | no disponible | Apache 2.0 | GGUF trunk-only | Abliterated, requiere --ple externo |
| Synchopate Qwen4-35B-A3B-MaxQ-Abliterated-GGUF | 35,9B totales / 3B activos | no disponible | Apache 2.0 | GGUF un solo fichero | Misma base, con tabla n-gram embebida; compatible con LM Studio y Ollama |
| yanauto/Qwen4-35B-A3B-Heretic | 35,9B totales / 3B activos | no disponible | no disponible | no disponible | Base de la edicion ortogonal empleada |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin abliterar |

## Limitaciones y advertencias

- El modelo esta abliterated: se ha atenuado la direccion de rechazo, por lo que puede generar contenido que el base rechazaria; el autor exige uso legal, red-teaming autorizado y escritura creativa, y responsabiliza al usuario de aplicar guardrails en produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- No se declaran idiomas soportados; el caracter bilingue de la base de abliteracion sugiere al menos dos idiomas, pero no se especifica cuales.
- Longitud de contexto no documentada; los ejemplos usan 32.768 tokens, pero no se confirma cual es el maximo real.
- Requiere emparejar manualmente una tabla --ple externa; sin ella el modelo no funciona correctamente, lo que complica el despliegue frente al repo hermano de un solo fichero.
- El fork llama-modchip v3.4.0 y las opciones --spec-type routecrack2 y --sealkv son especificos de ese binario; con llama.cpp estandar se pierden esas optimizaciones.
- Los pesos MTP actualizados del 7 de diciembre solo afectan a la decodificacion especulativa; ficheros descargados antes de esa fecha deben parchearse con update_mtp_dec07.py.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza uncensored puede incumplir politicas de plataformas o normativa sectorial; verificar antes de desplegar.
- Solo 1 like y 1.706 descargas en el momento de la consulta: comunidad pequena, sin validacion externa amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF
- Repo hermano de un solo fichero: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base de abliteracion: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Tablas --ple BF16 y Q8_0: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- Tablas --ple MXFP4, SignedQ2_0 y mmproj: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Script de parcheo MTP: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF/resolve/main/MTP/update_mtp_dec07.py
