# samcharles93/Qwen4-35B-A3B-MCF

## Resumen

Qwen4-35B-A3B-MCF es una build cuantificada en formato MCF (Model Container Format) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario samcharles93 el 9 de diciembre de 2026 y actualizada el 27 de diciembre del mismo ano. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, y el repo deriva directamente de los pesos originales en BF16 (106 GiB) mediante un probe de calibracion CUDA en una sola pasada con estadisticos de Hessian e importancia de activaciones sobre 2.413 tokens y 471 proyecciones.

El objetivo de esta build es hacer viable la inferencia de un MoE de 35B en GPUs de consumo de 12, 16 y 24 GB, algo inalcanzable con el checkpoint BF16. Mantle reduce el almacenamiento a tres packs concretos (16,74, 22,99 y 30,87 GiB) y emplea streaming zero-copy mediante mmap/NVMe para los 128 shards de embeddings n-grama por capa (PLE), de modo que solo el tronco transformer, los expertos MoE enrutados y la cache KV ocupan VRAM.

La relevancia actual es doble: por un lado, demuestra que un modelo MoE multimodelo (pipeline image-text-to-text) puede ejecutarse a 72-81 tok/s en una RTX 3060 con el pack de 2 bits y a 254,8 tok/s en una H200 con el pack de 4 bits; por otro, introduce un formato propietario (MCF v1.4/v1.5) con integridad BLAKE3 por contenedor, ligado al runtime Mantle, que todavia no cuenta con soporte en vLLM, llama.cpp ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con embeddings n-grama por capa (PLE) y atencion DeltaNet; multimodal image-text-to-text |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 131.072 tokens (probado con `-c 131072` y auto-QSA SpeCache) |
| Tipos de cuantizacion | MCF mixed-precision: `compact-tc2-64` (expertos 2 bits RHT-64, atencion/DeltaNet/lm_head q8), `compact-tc3-64` (expertos 3 bits RHT-64, resto q8), `nq4-32-q8-plenq4` (expertos 4 bits, atencion q8, PLE q4) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF (Model Container Format v1.4 `aligned64` y v1.5 `aligned64`) con Merkle root BLAKE3 embebido (`integrity.v1`) |
| Tamano del repo | 111,6 GB (tres contenedores: 16,74 / 22,99 / 30,87 GiB) |
| Contenedor BF16 base | 106 GiB (punto de partida de la cuantizacion) |
| Biblioteca / runtime | Mantle v1.6.0 |
| Commit base | `c93e56b88723044caa5fb44d752795e41f7a0cc8` de Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts con 35B parametros totales y 3B activos por token. La model card de la build cuantificada menciona explicitamente atencion tipo DeltaNet (capa lineal) ademas de atencion estandar, y 128 shards de embeddings n-grama por capa (PLE, per-layer n-gram embeddings) que aportan entre 5 y 11 GiB segun el nivel de cuantizacion. La build MCF no reentrena el modelo: toma pesos, config y chat template del checkpoint upstream y aplica unicamente cuantizacion.

La cuantizacion se realizo con `mantle probe`, un probe calibrado sobre CUDA en una sola pasada que calcula estadisticos de Hessian e importancia de activaciones sobre 2.413 tokens de corpus mixto y 471 proyecciones. Los expertos MoE se empaquetan con cuantizacion RHT-64 (rotacion Hadamard de 64 puntos) en los packs `compact-tc2-64` y `compact-tc3-64`, mientras que atencion, capas DeltaNet y `lm_head` se mantienen en q8. El pack `nq4-32-q8-plenq4` usa expertos de 4 bits y PLE en q4, con un `rel_mse` mediano en expertos MoE de 0,004. El pack `compact-tc3-64` reporta un MSE 3,3 veces menor que `compact-tc2-64`. No se documentan detalles de los datos de entrenamiento upstream (numero de tokens, composicion del corpus, uso de RLHF o DPO) en la informacion proporcionada.

Una innovacion tecnica relevante del runtime Mantle es el streaming zero-copy de las filas PLE desde mmap/NVMe: los 128 shards PLE no residen en VRAM, liberando 5-11 GiB para pesos activos del tronco. Tambien se mencionan kernels CUDA sin spill y un LUT de trellis en memoria compartida de 2 KiB que aloja el codebook `tc2`/`tc3` (`LDS.U16`). Existe soporte opcional de decodificacion especulativa (`--mtp`) con una tasa de aceptacion del 87,3 % en preset `chat-2k`, 1,87 tokens por paso y hasta +65,6 % de decode frente a la linea base `35.8`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (`chat-2k`) y contextos largos de hasta 131.072 tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con entrada multimodal combinada.
- Razonamiento y generacion de codigo propios del modelo base Qwen4-35B-A3B (no se detalla lista de tareas cubiertas).
- MoE con 3B parametros activos por token, pensado para inferencia rapida y de bajo coste por token.
- Ejecucion bajo runtime Mantle con auto-placement de capas en GPU, cache KV `q8`, auto-QSA SpeCache para contextos de 131k y decodificacion especulativa opcional (`--mtp`).
- Integridad verificable por contenedor: Merkle root BLAKE3 (`integrity.v1`) sobre metadatos y chunks tensoriales.
- No se documenta soporte de tool calling, function calling, agentes, thinking mode ni audio en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multi-turno en una GPU de 12 GB: con `compact-tc2-64` y el preset `chat-2k`, la RTX 3060 alcanza 486,7 tok/s de prompt y 81,3 tok/s de decode con TTFT de 180,8 ms, lo que permite sesiones conversacionales fluidas en hardware de consumo.
- Asistente multimodal en estacion de trabajo de 24 GB: el pack `nq4-32-q8-plenq4` ocupa 20,19 GiB de VRAM con los 40/40 expertos en GPU y ofrece la mayor fidelidad (rel_mse 0,004) para tareas image-text-to-text con contexto amplio.
- Inferencia de larga duracion con ventanas de 131k: Mantle aplica auto-QSA SpeCache y mantiene 71,4 tok/s en una RTX 3060 con `compact-tc2-64`, adecuado para analisis de documentos extensos o resumen de historiales.
- Servicio de generacion en centro de datos: en una H200 SXM (141 GiB HBM3e), `nq4-32-q8-plenq4` entrega 505,9 tok/s de prompt y 254,8 tok/s de decode con los 40/40 expertos en GPU, valido para endpoints de alto throughput.
- Prototipado y evaluacion local de un MoE de 35B: el formato MCF permite probar en una RTX 3060 o 4070 funciones de un modelo grande sin depender de servidores remotos ni de APIs.
- Flujos con decodificacion especulativa: activando `--mtp` sobre `compact-tc2-64` se obtiene 1,87 tokens por paso y un 87,3 % de aceptacion en `chat-2k`, util en generaciones largas con latencia sensible.
- Distribucion reproducible con verificacion de integridad: cada contenedor MCF embebe un root BLAKE3 que permite validar que el archivo descargado coincide bit a bit con el publicado antes de desplegarlo.

## Benchmarks y rendimiento

Resultados de velocidad medidos con `mantle benchmark --backend cuda --cache-type q8 -n 128` en Mantle v1.6.0, con auto-placement por capa sin flags manuales.

### RTX 3060 12 GiB + Intel Core i7-6700K (PCIe 3.0 x16, NVMe)

| Pack | Modo / contexto | MoE en GPU | VRAM usada | Prompt (tok/s) | Decode (tok/s) | Notas |
|---|---|---|---:|---:|---:|---|
| `compact-tc2-64` | Default (`-n 128`) | 40/40 | 11,18 / 11,65 GiB | 289,2 | 72,0 | +77,0 % prompt y +35,1 % decode vs v1.5.0 |
| `compact-tc2-64` | `chat-2k` (`-c 4096`) | 40/40 | 11,19 / 11,65 GiB | 486,7 | 81,3 | TTFT 180,8 ms, pico 82,0 tok/s |
| `compact-tc2-64` | `-c 131072` (auto-QSA SpeCache) | 40/40 | 11,27 / 11,65 GiB | 288,1 | 71,4 | +77,3 % prompt, +54,5 % decode vs v1.5.0 |
| `compact-tc2-64` | `--mtp` (`-n 128` / `chat-2k`) | 40/40 | 11,34 / 11,65 GiB | 283,7 / 473,0 | 58,0 / 59,3 | 1,87 tok/step, 87,3 % aceptacion en `chat-2k` |
| `compact-tc3-64` | Default (`-n 128` / `chat-2k`) | 28/40 | 11,28 / 11,65 GiB | 91,3 / 160,2 | 29,3 / 32,1 | 7,9x prompt (11,5 -> 91,3) |
| `compact-tc3-64` | `-c 131072` (auto-QSA SpeCache) | 28/40 | 11,41 / 11,65 GiB | 89,9 | 28,9 | 7,55x prompt |
| `nq4-32-q8-plenq4` | Default (`-n 128` / `chat-2k`) | 20/40 | 11,31 / 11,65 GiB | 91,7 / 150,9 | 35,2 / 38,1 | 2,09x prompt |
| `nq4-32-q8-plenq4` | `-c 131072` (auto-QSA SpeCache) | 20/40 | 11,45 / 11,65 GiB | 92,3 | 36,7 | 2,13x prompt |

### H200 SXM (141 GiB HBM3e)

| Pack | MoE en GPU | VRAM usada | Prompt (tok/s) | Decode (tok/s) | Notas |
|---|---|---:|---:|---:|---|
| `nq4-32-q8-plenq4` | 40/40 | 20,19 GiB | 505,9 | 254,8 | 2,48x sobre la linea base inicial `e4ffa62` |
| `compact-tc2-64` | 40/40 | 11,64 GiB | 234,4 | 162,5 | El decode RHT-64 queda limitado por computo a 4,8 TB/s HBM |
| `compact-tc3-64` | 40/40 | 15,41 GiB | 230,9 | 145,5 | Mismo perfil compute-bound por RHT-64 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de calidad son las metricas internas de cuantizacion: `rel_mse` mediano de 0,004 en expertos MoE para `nq4-32-q8-plenq4` y un MSE 3,3 veces menor en `compact-tc3-64` frente a `compact-tc2-64`.

## Requisitos de hardware

- VRAM para inferencia: 11,18-11,45 GiB en GPU de 12 GB segun pack y contexto; 15,41 GiB en pack `compact-tc3-64` con 40/40 expertos; 20,19 GiB en pack `nq4-32-q8-plenq4` con 40/40 expertos.
- GPU de consumo: encaja en RTX 3060 12 GiB, RTX 4070 12 GB (recomendado `compact-tc2-64`), y en RTX 4080 / 3090 / 4090 de 16-24 GB (recomendado `compact-tc3-64`). En GPUs de 12 GB con `compact-tc3-64` solo caben 28/40 expertos; con `nq4-32-q8-plenq4`, 20/40.
- GPU de centro de datos: A100, H100 y H200 con `nq4-32-q8-plenq4`. En H200 SXM se midio 254,8 tok/s de decode.
- CPU y almacenamiento: el rendimiento depende de mmap/NVMe para el streaming de los 128 shards PLE; la medicion de 12 GB uso PCIe 3.0 x16 y disco NVMe.
- Opciones de despliegue: exclusivamente el runtime Mantle v1.6.0 con backend CUDA. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, porque el formato MCF no es compatible con safetensors ni GGUF.
- Latencia y throughput estimados: TTFT de 180,8 ms y 82,0 tok/s de pico en RTX 3060 con `chat-2k`; 72,0 tok/s en default y 71,4 tok/s a 131k de contexto.

## Comparativa con modelos similares

No hay modelos comparables con datos verificables en la informacion proporcionada. La comparacion mas directa es frente al propio checkpoint upstream:

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (upstream BF16) | 35B totales / 3B activos | no disponible en la ficha | BF16 | 106 GiB | Apache 2.0 | ecosistema generico (safetensors) |
| Qwen4-35B-A3B-MCF `compact-tc2-64` | 35B / 3B | 131.072 tokens | MCF v1.5 | 16,74 GiB | Apache 2.0 | Mantle v1.6.0 |
| Qwen4-35B-A3B-MCF `compact-tc3-64` | 35B / 3B | 131.072 tokens | MCF v1.5 | 22,99 GiB | Apache 2.0 | Mantle v1.6.0 |
| Qwen4-35B-A3B-MCF `nq4-32-q8-plenq4` | 35B / 3B | 131.072 tokens | MCF v1.4 | 30,87 GiB | Apache 2.0 | Mantle v1.6.0 |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, cuantizaciones GGUF o AWQ/Q4 del mismo base) en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de runtime propietario: los contenedores MCF solo se ejecutan en Mantle; no son importables en vLLM, llama.cpp, Ollama ni TGI sin una conversion previa a safetensors o GGUF.
- Calidad de cuantizacion: `compact-tc2-64` usa expertos en 2 bits, con un MSE notablemente superior a `compact-tc3-64` (3,3 veces mayor). En tareas sensibles a la precision conviene usar `compact-tc3-64` o `nq4-32-q8-plenq4`.
- Expertos fuera de GPU: en GPUs de 12 GB, los packs mas grandes dejan expertos en CPU o en otros dispositivos (28/40 o 20/40), lo que degrada el decode a 29-38 tok/s.
- Streaming desde disco: el rendimiento depende del ancho de banda de mmap/NVMe para los shards PLE; un almacenamiento lento penalizara la generacion.
- Dependencia de Mantle v1.6.0: los incrementos reportados (+77 % de prompt, +54,5 % de decode) son relativos a v1.5.0 y no se replican en otras versiones.
- Idiomas: la ficha no declara idiomas soportados; no se puede asumir cobertura multilingue.
- Sesgos y alucinacion: no hay informacion sobre sesgos ni sobre evaluacion de alucinacion para esta build ni para el modelo base.
- Rendimiento RHT-64 limitado por computo en HBM de alta velocidad: en H200, `compact-tc2-64` y `compact-tc3-64` rinden 145-162 tok/s frente a 254,8 tok/s de `nq4-32-q8-plenq4`.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la build es un usuario individual (samcharles93) y no el equipo upstream de Qwen; la trazabilidad depende del commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`.
- Verificacion de integridad: cada contenedor tiene un root BLAKE3 publicado; se recomienda comprovarlo antes de desplegarlo.
- No se documentan capacidades de tool calling, agentes ni function calling, por lo que no conviene asumirlas en produccion sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/Qwen4-35B-A3B-MCF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Mantle: https://github.com/samcharles93/mantle
- Especificacion MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
