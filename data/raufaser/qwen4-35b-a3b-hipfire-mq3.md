# Raufaser/Qwen4-35B-A3B-hipfire-MQ3

## Resumen

Qwen4-35B-A3B-hipfire-MQ3 es una cuantizacion del modelo Qwen4-35B-A3B publicada por el usuario Raufaser. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales de Qwen a un formato propietario de 3 bits (denominado MQ3-I4) disenado para el motor de inferencia hipfire, orientado especificamente a GPUs AMD con arquitectura RDNA. El modelo base Qwen4-35B-A3B es un modelo MoE (Mixture of Experts) de la familia Qwen4, con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, segun se deduce de la nomenclatura A3B.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 35B en GPUs de consumo AMD de 24 GiB de VRAM, como la RX 7900 XTX, gracias a una cuantizacion agresiva a 3 bits con rotacion FWHT (Fast Walsh-Hadamard Transform) y escalas por bloque de 128 elementos. El artefacto empaqueta 12,1 GiB de expertos enrutados y 3,2 GiB de pesos no-expertos, con un contexto de trabajo de hasta 512k tokens.

El modelo solo es utilizable mediante el motor hipfire (rama `feat/qwen4-35b-a3b-capacity-tiers`, PR #1309), que admite el slab en gfx1100. No es compatible con llama.cpp ni con el ecosistema GGUF estandar, lo que limita su adopcion a usuarios de AMD con el stack ROCm y el runtime hipfire compilado desde esa rama concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); cuantizacion MQ3-I4 (3 bits planares, escalas f16 por bloque de 128, rotacion FWHT R256/R128) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 512k tokens (256k recomendado con KV Q4 en 24 GiB) |
| Tipos de cuantizacion | MQ3-I4 (3 bits) para expertos; pesos no-expertos incluidos en el slab; KV cache Q4 o Q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hfq` (formato propietario de hipfire), no compatible con GGUF ni safetensors |
| Tamano del repo | 38,2 GB (fichero principal: 38.206.976.024 bytes) |
| Hash SHA-256 | `49d98fb0306413dcb6b89a3f8112e534c3aafa924c3e96240418` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts de 35B parametros totales y aproximadamente 3B activos. La model card de esta cuantizacion no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO); esa informacion corresponderia a la model card original de Qwen/Qwen4-35B-A3B, que no se incluye en la informacion disponible.

La innovacion tecnica de este artefacto es el esquema de cuantizacion MQ3-I4: codigos de 3 bits planares con escalas f16 por cada 128 elementos, aplicados bajo una rotacion FWHT (R256/R128) para redistribuir la energia de los pesos y reducir el error de cuantizacion. Los expertos enrutados ocupan 12,1 GiB y los pesos no-expertos 3,2 GiB. El autor reporta que, tras corregir un bug de enrutamiento agrupado en el codigo de serving, la divergencia KL respecto a la referencia MQ4 baja de 3,66 a 0,903 y la coincidencia top-1 sube de 0,30 a 0,714; el gap residual se atribuye al propio formato de 3 bits, no al enrutamiento. No se aporta una comparacion absoluta contra WT2 o BF16.

## Capacidades

- Generacion de texto y razonamiento: el autor evalua tareas de QA estilo ARC, suites de razonamiento, codigo y operaciones, con puntuaciones de 72-76 sobre 80 en QA, dentro del ruido respecto a MQ4.
- Codigo: incluido en las suites evaluadas por el autor (code suites), aunque sin resultados desglosados publicados.
- Contexto largo: recuperacion de codigo plantado (planted-code retrieval) verificada con exito a 205k tokens (4201 tok/s de prefill) y a 411.532 tokens (3073 tok/s).
- Procesamiento por lotes paralelo: admite lanes paralelas (2x512k, 1x512k + 2x256k) con `--continuous-batch-size 2` o `3`; los prefills largos se ejecutan de uno en uno a velocidad individual.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilinguismo: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona "thinking effort low" en la configuracion de benchmark, lo que sugiere un modo de razonamiento configurable, pero no se detalla su funcionamiento.

## Casos de uso

- Inferencia local de un modelo 35B en GPU AMD de consumo: con 15,3 GiB de pesos en el slab y KV Q4, cabe en una RX 7900 XTX de 24 GiB, permitiendo ejecutar un MoE de 35B en hardware de gamer sin depender de CUDA.
- Analisis de documentos largos y recuperacion de informacion: el contexto de hasta 512k tokens con recuperacion verificada a 411k permite procesar libros completos, bases de codigo o expedientes extensos en una sola pasada.
- Generacion de codigo asistida en local: las suites de codigo evaluadas por el autor y el contexto largo lo hacen adecuado para autocompletado y refactorizacion sobre repositorios grandes, siempre dentro del runtime hipfire.
- Procesamiento por lotes de prompts largos: el modo de batching continuo (2 o 3 lanes) permite atender varias sesiones concurrentes de contexto largo, util para servicios internos de resumen o extraccion.
- Experimentacion en investigacion de cuantizacion: el artefacto incluye un receipt de empaquetado con hashes por experto, lo que facilita reproducir y auditar el proceso de cuantizacion MQ3-I4.
- Evaluacion de la viabilidad de AMD RDNA para serving de LLM: sirve como banco de pruebas para medir throughput de prefill y decode (87-88 tok/s decode, ~3,5k tok/s prefill en 32k) en gfx1100 con ROCm 10.2.
- Despliegue de un asistente tecnico con contexto de conversacion muy largo: 256k tokens de contexto de trabajo con KV Q4 permiten mantener historiales extensos sin truncamiento.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una sola GPU gfx1100 (RX 7900 XTX, ROCm 10.2), especulacion desactivada, thinking effort low. Decode en tok/s sobre un ensayo de 400-600 tokens (segunda pasada en caliente); prefill en tok/s por token sobre prompts de palabras aleatorias.

| Configuracion | Decode (tok/s) | Prefill (tok/s) |
|---|---|---|
| W3-Q4, contexto 32k | 87-88 | ~3.500 |
| W3-Q4, contexto 512k | 87,9 | ~3.000-3.500 |
| W3-Q8, contexto 32k | 83 | ~3.200-3.700 |
| W3-Q8, contexto 512k | 69 | ~1.400 (spills; requiere Q4 por encima de 256k en 24 GiB) |
| exl3 3.65bpw con cache Q4, contexto 32k | 67 | ~3.000-3.200 |

Calidad: QA 72-76/80 tanto para MQ3 como para MQ4. Divergencia KL del slab W3 frente a la referencia MQ4: 0,903 (tras el fix del router agrupado); coincidencia top-1: 0,714. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 15,3 GiB de pesos (12,1 GiB expertos + 3,2 GiB no-expertos) mas KV cache. Con KV Q4 y 256k de contexto cabe en 24 GiB; con KV Q8 a 512k se produce spilling en tarjetas de 24 GiB.
- GPU recomendadas: AMD RX 7900 XTX (gfx1100) es la plataforma validada. Otras GPU RDNA con suficiente VRAM podrian funcionar, pero solo gfx1100 esta admitida por la rama del PR #1309.
- GPU de consumo: si, en RX 7900 XTX de 24 GiB. No hay soporte documentado para GPUs NVIDIA ni para el stack CUDA.
- Despliegue: exclusivamente mediante el motor hipfire, rama `feat/qwen4-35b-a3b-capacity-tiers` (PR #1309), con ROCm 10.2. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Parametros de serving: `--kv-mode q4 --max-seq 262144` (256k) o `--max-seq 524288` (512k); `--continuous-batch-size 2` o `3` para sesiones paralelas.
- Latencia y throughput: decode de 87-88 tok/s y prefill de ~3,5k tok/s en 32k con KV Q4; prefill de 4201 tok/s a 205k tokens y 3073 tok/s a 411k en pruebas de recuperacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-hipfire-MQ3 | 35B (3B activos) | Hasta 512k | `.hfq` / hipfire (AMD RDNA) | Apache-2.0 | Hugging Face, requiere build de rama |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | safetensors / ecosistema estandar | Apache-2.0 | Hugging Face |
| Cuantizacion exl3 3.65bpw (referencia del autor) | 35B (3B activos) | 32k medido | exl3 / runtime exl3 | No disponible | No disponible |
| Slab MQ4 (referencia interna del autor) | 35B (3B activos) | 32k-512k | `.hfq` / hipfire | Apache-2.0 | Referenciado en el PR, no publicado como artefacto separado |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamano similar en el ecosistema GGUF) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo se leen en hipfire; llama.cpp y el resto del ecosistema no pueden cargarlos. Requiere compilar una rama concreta (PR #1309) y no es upstream.
- Plataforma unica: solo gfx1100 (RX 7900 XTX) esta admitida; no hay soporte documentado para NVIDIA, otras AMD ni CPU.
- Cuantizacion a 3 bits: el propio autor reconoce un gap residual de distribucion frente a MQ4 atribuible al formato de 3 bits; la coincidencia top-1 es de 0,714, lo que implica divergencia respecto al modelo de referencia.
- Sin ancla absoluta de calidad: no se reclama una comparacion contra WT2/BF16, por lo que la fidelidad respecto al modelo original no esta cuantificada.
- KV Q8 con contexto largo: a 512k en 24 GiB se produce spilling y el decode cae a 69 tok/s; se recomienda Q4 por encima de 256k.
- Prefills largos en serie: los prefills largos se ejecutan de uno en uno a velocidad individual, lo que limita el throughput agregado en cargas concurrentes de contexto muy largo.
- Idiomas, sesgos y alucinacion: no hay informacion en la model card sobre sesgos, idiomas soportados ni tasas de alucinacion; deben evaluarse empiricamente antes de produccion.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto recien publicado y sin validacion comunitaria.
- Licencia: Apache-2.0 en los pesos derivados, sin reclamacion de derechos sobre los pesos originales; el uso comercial esta permitido por la licencia, pero la dependencia de una rama no upstream de hipfire anade riesgo operativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raufaser/Qwen4-35B-A3B-hipfire-MQ3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de hipfire con codigo de serving y receipts: https://github.com/warpfront/hipfire/pull/1309
- Documento de prior art de hipfire: https://github.com/warpfront/hipfire/blob/master/PRIOR-ART.md
