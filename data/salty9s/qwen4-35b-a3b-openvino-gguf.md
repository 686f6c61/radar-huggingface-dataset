# salty9s/Qwen4-35B-A3B-OpenVINO-GGUF

## Resumen

Qwen4-35B-A3B-OpenVINO-GGUF es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B publicada por el usuario salty9s. Su proposito es ofrecer un fichero que el cargador GGUF de OpenVINO pueda leer de forma exacta, sin re-cuantizar en tiempo de carga, orientado a GPUs integradas de Intel (iGPU) en equipos como el Core Ultra 7 366H (Panther Lake) con 64 GB de RAM compartida.

El modelo base es un transformer MoE (Qwen4-35B-A3B) con 41 capas, atencion dispersa con indexador, delta-net, shared experts, hyper-connections y una tabla de n-gramas dispersa por capa (`per_layer_token_embd`, 20,5 G valores). La cuantizacion conserva esa tabla en BF16 sin cuantizar y usa Q4_0 y Q8_0 para los pesos, de modo que OpenVINO lee cada tensor como `i4`/`i8`/BF16 sin conversiones intermedias. El paquete ocupa 72,8 GB en dos shards.

Es relevante para desarrolladores que quieran ejecutar Qwen4-35B-A3B en estaciones con iGPU Intel y memoria compartida, ya que evita el re-quantizado K-quant que el cargador de OpenVINO aplica al cargar ficheros `UD-Q4_K_XL`, a la vez que mantiene una calidad medida practicamente equivalente (KLD medio 0,0247 frente a 0,0241).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (indexador), delta-net, shared experts y hyper-connections (base: Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3B (segun el nombre A3B del modelo base; no se detalla el reparto exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (expertos gate/up capas 0-23), Q8_0 (expertos capas 24-40, expertos down, atencion, delta-net, shared experts, hyper-connections, embedding, cabeza de salida), BF16 (tabla de n-gramas y proyecciones del indexador `indexer.k_proj`/`indexer.q_proj`), F16/F32 sin cambios para normas, routers y tensores pequenos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos shards (`00001-of-00002.gguf` de 31,8 GB y `00002-of-00002.gguf` de 41,0 GB) |

## Arquitectura y entrenamiento

El fichero es una cuantizacion de Qwen/Qwen4-35B-A3B (base MoE con 56,376 M de parametros totales y 3B activos segun nomenclatura). El layout sigue las decisiones de Unsloth: las capas tempranas (0-23) de expertos gate/up se cuantizan a 4 bits (Q4_0) con su matriz de importancia, las capas 24-40 y todos los expertos down pasan a Q8_0, y atencion, delta-net, shared experts y hyper-connections se mantienen en Q8_0. La tabla de n-gramas (`per_layer_token_embd`, 20,5 G valores) se conserva en BF16 byte a byte y las proyecciones del indexador en BF16 como vista del fichero. Las normas, routers y tensores pequenos mantienen F32/F16.

No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones tecnicas mas alla de las implicitas en la arquitectura descrita en la model card. La cuantizacion se genero con `llama-quantize` (build b12986) con `--allow-requantize --keep-split --imatrix` a partir de Unsloth Q8_0, con un `--dry-run` para forzar que la tabla BF16 no se convirtiera a Q8_0. No se incluye ni prueba el proyector de vision del modelo base: el paquete es solo texto.

## Capacidades

- Generacion de texto conversacional (`conversational`, `text-generation` en los metadatos).
- Razonamiento, codigo y matematicas heredados del modelo base, segun el pipeline de evaluacion usado (fuente C `ggml.c` y prosa tecnica en ingles).
- Uso de la tabla de n-gramas dispersa en BF16 para lookup por capa, mantenida intacta frente a la version cuantizada a 4 bits.
- Compatible con llama.cpp (`library_name: gguf`) ademas del cargador GGUF de OpenVINO.
- Soporte de vision: no incluido (solo texto).
- Tool calling / function calling: no disponible en la informacion.
- Idiomas: no disponible.

## Casos de uso

- Ejecucion local en portatiles Intel con iGPU (p. ej. Core Ultra 7 366H, Panther Lake) y 64 GB de RAM compartida: el fichero esta pensado para ese escenario, con carga directa a traves de OpenVINO sin re-cuantizar.
- Despliegue en llama.cpp de escritorio: al ser GGUF, se puede cargar con el runtime estandar en CPU/iGPU, usando los dos shards `00001/00002` sin reempaquetar.
- Comparacion de calidad de cuantizaciones de Qwen4-35B-A3B: la model card documenta KLD y coincidencia del token top frente a Unsloth Q8_0 y `UD-Q4_K_XL`, lo que sirve como referencia reproducible en 38.912 tokens.
- Evaluacion de codigo en C y prosa tecnica en ingles: el conjunto de prueba usado (ggml.c + prosa tecnica) indica que el fichero esta orientado a tareas de razonamiento tecnico y generacion de codigo en esos dominios.
- Investigacion de cargadores GGUF: la estructura por tipos de tensor (Q4_0, Q8_0, BF16, F16/F32) es util para probar el cargador de OpenVINO (PR openvinotoolkit/openvino#40683) con un fichero nativo.
- Inferencia de texto en entornos sin GPU dedicada: el fichero usa memoria compartida y evita el desembalaje de K-quants a 32 GB en RAM al cargar.
- Baseline en pipelines internos de cuantizacion: `types.txt` y los parametros de `llama-quantize` publicados permiten reproducir o variar el reparto de bits (se documenta una variante con down experts a 4 bits en capas 0-15 que no se distribuye).

## Benchmarks y rendimiento

La model card publica una evaluacion de calidad del propio fichero frente a Unsloth Q8_0 con tabla BF16 como referencia, sobre 38.912 tokens (19 chunks de 2.048) de fuente C (`ggml.c`) y prosa tecnica en ingles, ejecutada en iGPU:

| Fichero | KLD medio | KLD mediano | KLD 99% | Mismo token top | RMS Δp | PPL / PPL(ref) |
|---|---|---|---|---|---|---|
| Unsloth `UD-Q4_K_XL` + tabla BF16 | 0,0241 ± 0,0006 | 0,00240 | 0,284 | 94,43 ± 0,16% | 4,42% | 1,0028 ± 0,0020 |
| Este fichero | 0,0247 ± 0,0006 | 0,00229 | 0,293 | 94,49 ± 0,16% | 4,55% | 0,9988 ± 0,0021 |
| Unsloth `UD-Q4_K_XL` + tabla 4 bits original | 0,0262 ± 0,0006 | 0,00258 | 0,314 | 94,09 ± 0,17% | 4,66% | 1,0041 ± 0,0022 |
| Variante con down experts a 4 bits en capas 0-15 (no distribuida) | 0,0282 ± 0,0007 | 0,00256 | 0,352 | 94,06 ± 0,17% | 4,86% | 0,9991 ± 0,0023 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: 72,8 GB para los dos shards (31,8 GB + 41,0 GB).
- VRAM/RAM: el fichero fue probado en un equipo con 64 GB de RAM compartida e iGPU Intel (Core Ultra 7 366H, Panther Lake). No se indica una cifra minima de VRAM.
- GPU recomendadas: iGPU Intel con soporte de OpenVINO (caso documentado: Panther Lake); llama.cpp permite ejecucion alternativa en CPU/iGPU.
- GPU de consumo: no se especifica soporte en GPU NVIDIA/AMD; el objetivo declarado es iGPU Intel.
- Despliegue: cargador GGUF de OpenVINO (openvinotoolkit/openvino#40683) y llama.cpp; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD medio vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenVINO-GGUF (este) | 56,4B totales / 3B activos | no disponible | 0,0247 ± 0,0006 | Apache 2.0 | Hugging Face (salty9s) |
| Unsloth `Qwen4-35B-A3B-GGUF` `UD-Q4_K_XL` + tabla BF16 | mismo modelo base | no disponible | 0,0241 ± 0,0006 | Apache 2.0 (base) | Hugging Face (unsloth) |
| Unsloth `Qwen4-35B-A3B-GGUF` `UD-Q4_K_XL` + tabla 4 bits | mismo modelo base | no disponible | 0,0262 ± 0,0006 | Apache 2.0 (base) | Hugging Face (unsloth) |
| Release OpenVINO de Intel (Qwen4 35B-A3B) | mismo modelo base | no disponible | no disponible (todos los pesos en 4 bits, tabla en 8 bits) | no disponible | OpenVINO |

La diferencia clave frente a Unsloth es la compatibilidad exacta con el cargador GGUF de OpenVINO: `UD-Q4_K_XL` usa Q4_K/Q5_K/Q6_K e IQ4_NL, que OpenVINO re-cuantiza o rechaza (`IQ4_NL` en el embedding), con un desembalaje de 24,7 GB a unos 32 GB en memoria.

## Limitaciones y advertencias

- Solo texto: la model card indica explicitamente que el proyector de vision del modelo base no se incluye ni se ha probado.
- La tabla de n-gramas ocupa 41,0 GB en BF16 dentro del segundo shard; el ahorro de memoria es menor que en cuantizaciones de la tabla a 4 bits.
- Fichero publicado por un usuario particular (salty9s), con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni mantenimiento garantizado.
- Licencia Apache 2.0 heredada del modelo base; la model card no detalla restricciones adicionales de uso comercial.
- No se documentan idiomas soportados; la evaluacion de calidad se hizo solo con fuente C y prosa tecnica en ingles.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Compatibilidad: el fichero depende de un cargador de OpenVINO que empezo a soportar GGUF de Qwen4 en diciembre de 2026 (PR #40683); en versiones anteriores no es utilizable.
- Reproducibilidad: se publican SHA-256 de ambos shards; el metodo de cuantizacion esta documentado con `types.txt` y la orden de `llama-quantize` (b12986).

## Enlaces

- Hugging Face: https://huggingface.co/salty9s/Qwen4-35B-A3B-OpenVINO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizaciones Unsloth usadas como fuente: `unsloth/Qwen4-35B-A3B-GGUF` (commit `3260a77d6f`)
- Cargador GGUF de OpenVINO para Qwen4: https://github.com/openvinotoolkit/openvino/pull/40683
- Herramienta de cuantizacion: `llama-quantize` de llama.cpp, build b12986
- SHA-256 de los shards: `39520fc5f323dc9d6d12a6d2c9a3833a7a4311ef1439ba2afa55687cce9eed3d` / `7acac59cc1bc60d702b85cb99bee81f9912a011b91e6051f836af5d45f70ad49`
