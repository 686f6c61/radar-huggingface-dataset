# sdworld/Qwen4-35B-A3B-H32-SF4D64

## Resumen

Qwen4-35B-A3B-H32-SF4D64 es una cuantizacion de tipo routed-MoE del modelo RadixArk/Qwen4-35B-A3B-NVFP4, publicada por el usuario sdworld bajo el identificador `sdworld/Qwen4-35B-A3B-H32-SF4D64`. No se trata de un modelo entrenado desde cero, sino de una compresion agresiva a 2.625 bits por peso que aplica una transformada de Walsh-Hadamard de 32 puntos (H_32) seguida de una cuantizacion vectorial 4D con factorizacion de signo (SF4D-64) y escalas FP8 E4M3 por grupo de 64. El objetivo es reducir la huella de memoria del MoE en GPUs Blackwell manteniendo una calidad casi sin perdidas respecto al modelo base NVFP4.

La relevancia de esta ficha radica en que el modelo esta disenado especificamente para el motor propietario `ferrite-qwen4` (implementado en Rust) y para el hardware NVIDIA Blackwell, en concreto la RTX 5090 (`sm_120a`) y la DGX Spark GB10 (`sm_121a`). No es un modelo generico compatible con vLLM, llama.cpp o transformers; requiere el runtime del autor y los scripts de despliegue incluidos en su repositorio. La model card reporta una SNR media de salida de 17.34 dB y una reduccion del 41.7% en el trafico DRAM del MoE frente a NVFP4.

El modelo base declarado es `RadixArk/Qwen4-35B-A3B-NVFP4`, del que no se aportan en la informacion disponible datos sobre arquitectura original, numero de tokens de entrenamiento, licencia ni idiomas. El tamano del repositorio es de 39.4 GB, aunque el autor indica que los pesos vivos en DGX Spark son de 34.18 GiB y en RTX 5090 de aproximadamente 15.1 GiB en GPU con `FERRITE_PLE_GPU=0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con cuantizacion routed-MoE; transformada Walsh-Hadamard H_32 + cuantizacion vectorial 4D SF4D-64 + escalas FP8 E4M3 por grupo de 64 |
| Parametros totales | no disponible (el identificador sugiere 35B, pero el recuento no esta verificado) |
| Parametros activos | no disponible (el identificador sugiere A3B, no verificado) |
| Longitud de contexto | no disponible (la model card menciona configuracion de `4x128k` en RTX 5090, sin especificar el contexto por secuencia del modelo) |
| Tipos de cuantizacion | 2.625 bits/peso (H32-SF4D64); modelo base en NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 39.4 GB); runtime propietario `ferrite-qwen4` |
| Bits por peso | 2.625 bpw |
| Calibracion | Block-LDLQ Hessiano amortiguado (damp=0.50), 32.768 tokens diversos, SNR media 17.34 dB |
| Capas / matrices cuantizadas | 40 capas, 30.720 matrices de expertos routed |
| Hardware objetivo | NVIDIA Blackwell: RTX 5090 (`sm_120a`), DGX Spark GB10 (`sm_121a`) |
| Modelo base | RadixArk/Qwen4-35B-A3B-NVFP4 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) de un MoE ya cuantizado en NVFP4. La innovacion tecnica principal es el esquema H32-SF4D64: primero se aplica una transformada de Walsh-Hadamard de 32 puntos sobre las activaciones o pesos para dispersar la energia, y despues se codifica cada bloque de 4 dimensiones con un codebook gaussiano universal Q2.6 de 4 bits de signo mas 6 bits de indice, implementado con dos tablas LUT en registros de warp mediante `__shfl_sync` y sin uso de memoria compartida (zero SMEM). Las escalas se almacenan en FP8 E4M3 por grupo de 64, lo que da el ratio global de 2.625 bits por peso.

La calibracion emplea compensacion Hessiana Block-LDLQ amortiguada con `damp = 0.50` sobre 32.768 tokens de calibracion diversos, alcanzando una SNR media de salida de 17.34 dB. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el numero de tokens, ni si hubo RLHF o DPO. Tampoco se documenta en la informacion proporcionada si el modelo base emplea decodificacion especulativa nativa; la model card menciona `DFlash2` como componente del runtime de inferencia, no del modelo.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B (no verificadas de forma independiente en esta cuantizacion).
- Razonamiento matematico: la model card reporta 96.00% en GSM8K-150 con `effort=off` y 96.67% con `effort=medium`.
- Respuesta a preguntas de formato largo (`long_qsa`): 63/64 con error absoluto medio de 0.024.
- Evaluacion tipo oracle (`q4-oracle`): 626/708 (88.42%) frente a 634/708 (89.55%) del base NVFP4.
- Soporte de multiples flujos concurrentes: el runtime reporta mejoras de throughput en configuraciones de 4 y 8 streams.
- Determinismo: `test-rowseq` PASS con 0 flips en K=2..31 y `test-prefilldet` con 0/5 diferencias.
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito.

## Casos de uso

- Despliegue en RTX 5090 de un MoE de gran tamano: con `FERRITE_PLE_GPU=0` los pesos en GPU ocupan aproximadamente 15.1 GiB, lo que permite ejecutar el modelo en una GPU de consumo de 32 GiB junto con contexto de 4x128k y DFlash2, algo inviable con el base NVFP4 en ese hardware.
- Inferencia en DGX Spark GB10: con `FERRITE_PLE_GPU=1` los pesos vivos son de 34.18 GiB, 7.03 GiB menos que el base NVFP4, lo que libera memoria para contextos largos y multiples sesiones en un unico nodo.
- Servicio de chat multi-turno con contexto largo: la configuracion de 4x128k en RTX 5090 permite atender varias conversaciones simultaneas con ventanas de contexto extensas, adecuado para asistentes tecnicos o de documentacion.
- Procesamiento por lotes de edicion de texto: la model card reporta 256.9 tokens/s en tareas de edicion de 1k frente a 234.2 del base (+9.7%), lo que lo hace util para pipelines de reescritura, correccion o resumen a gran escala.
- Razonamiento matematico en produccion: con 96.00-96.67% en GSM8K-150, es apto para tutoria automatica, verificacion de calculos o generacion de problemas resueltos donde se requiere precision aritmetica.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de esquemas sub-3-bit (H32-SF4D64) frente a NVFP4 en calidad y throughput, gracias a los tests de determinismo y a las metricas de SNR publicadas.
- Investigacion en compresion de MoE: el uso de Walsh-Hadamard y codebooks gaussianos 4D con LUTs en registros de warp es un caso de estudio reproducible para tecnicas de cuantizacion vectorial en GPUs Blackwell.

## Benchmarks y rendimiento

| Benchmark | Este modelo (H32-SF4D64) | Base NVFP4 |
|---|---|---|
| q4-oracle | 626/708 (88.42%) | 634/708 (89.55%) |
| long_qsa | 63/64 (mean\|dlp\|=0.024) | no disponible |
| GSM8K-150 (effort=off) | 96.00% | no disponible |
| GSM8K-150 (effort=medium) | 96.67% | 98.00% |
| Throughput 1k prosa | 112.0 tok/s (+7.1%) | 104.6 tok/s |
| Throughput 1k edicion | 256.9 tok/s (+9.7%) | 234.2 tok/s |
| Throughput 4-stream | 222.8 tok/s (+13.4%) | 196.4 tok/s |
| Throughput 8-stream | 332.0 tok/s (+17.6%) | 282.3 tok/s |
| Determinismo rowseq | PASS (0 flips, K=2..31) | no disponible |
| Determinismo prefilldet | 0/5 diffs | no disponible |

Mediciones realizadas en una unica DGX Spark GB10 con `ferrite-qwen4` y `DFlash2 B=8`. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en RTX 5090 (32 GiB) con `FERRITE_PLE_GPU=0`: aproximadamente 15.1 GiB de pesos en GPU y 26.5 GiB de VRAM total con contexto 4x128k y DFlash2; arranque en frio de 6.6 s.
- VRAM estimada en DGX Spark GB10 (121.6 GiB) con `FERRITE_PLE_GPU=1`: 34.18 GiB de pesos vivos; arranque en frio de 11.3 s.
- GPU soportadas: exclusivamente NVIDIA Blackwell `sm_120a` (RTX 5090) y `sm_121a` (DGX Spark GB10). No se documenta soporte para A100, H100, RTX 4090 ni arquitecturas anteriores.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GiB, con la configuracion indicada.
- Opciones de despliegue: unicamente el runtime `ferrite-qwen4` (Rust) mediante `./scripts/deploy.sh nvfp2-5090` o `./scripts/deploy.sh nvfp2-spark`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: reportados en la tabla de benchmarks (112.0 tok/s en prosa 1k, 332.0 tok/s en 8-stream en DGX Spark GB10).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-H32-SF4D64 | no disponible (35B nominal) | no disponible | 2.625 bpw H32-SF4D64 | q4-oracle 88.42%, GSM8K 96.00-96.67% | no disponible | Hugging Face + runtime ferrite-qwen4 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible (35B nominal) | no disponible | NVFP4 | q4-oracle 89.55%, GSM8K 98.00% (medium) | no disponible | Hugging Face |
| Qwen4-35B-A3B (original, si existe) | no disponible | no disponible | BF16/FP16 presumiblemente | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base NVFP4 del que deriva, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial.
- El modelo solo funciona con el runtime propietario `ferrite-qwen4` y exclusivamente en GPUs NVIDIA Blackwell (`sm_120a` y `sm_121a`); no es portable a otras arquitecturas ni a frameworks estandar.
- Es una cuantizacion a 2.625 bits/peso: aunque la model card la describe como "near-lossless", la calidad cae respecto al base NVFP4 (88.42% vs 89.55% en q4-oracle y 96.67% vs 98.00% en GSM8K con effort=medium).
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- El recuento de parametros (35B, A3B) no esta verificado y no debe inferirse de los pesos ni de la VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado el mismo dia (2026-12-14), lo que indica ausencia de validacion comunitaria.
- La reproducibilidad depende de los scripts y binarios del repositorio del autor; no se documentan versiones fijadas ni hashes de los pesos.
- No se documenta soporte de tool calling, agentes, vision ni audio, por lo que no debe asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdworld/Qwen4-35B-A3B-H32-SF4D64
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Runtime ferrite-qwen4: https://github.com/deathbyorderfill/Qwen4_SD_RUST_Engine
