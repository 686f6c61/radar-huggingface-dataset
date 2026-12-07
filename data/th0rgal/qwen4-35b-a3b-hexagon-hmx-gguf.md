# th0rgal/Qwen4-35B-A3B-Hexagon-HMX-GGUF

## Resumen

Qwen4-35B-A3B-Hexagon-HMX-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba, al que el autor th0rgal ha incorporado una tabla de n-gramas Engram de 20B parametros. El resultado es un modelo de 56.376.690.560 parametros totales con aproximadamente 3B parametros activos por token, empaquetado especificamente para ejecutarse de forma simultanea sobre la NPU Hexagon (unidad HMX), la GPU Adreno (Vulkan) y la CPU Oryon de dispositivos Snapdragon con entre 16 y 64 GB de RAM.

El problema que resuelve esta variante es concreto: las cuantizaciones GGUF de baja precision habituales (como `UD-IQ1_S`) incluyen 72 tensores MoE en formatos (`IQ1_S`, `IQ1_M`, `IQ2_XS`) que el backend `ggml-hexagon` no acepta en la unidad HMX, lo que obliga a 80 sincronizaciones FastRPC CPU-NPU por token. El autor reemplaza unicamente esos 72 tensores por formatos nativos de HMX (`IQ2_XXS`, `Q2_K`, `Q1_0`), manteniendo intacto el esqueleto denso de alta precision y la tabla Engram, con lo que elimina esas barreras de sincronizacion.

La relevancia actual esta en que demuestra inferencia local de un MoE de 56B parametros en un telefono Android de 16 GB (Motorola Razr 60 Ultra, Snapdragon 8 Elite) a 102,98 tok/s en prefill con un consumo de aproximadamente 1,7 W (0,25 J/token), mejorando ademas la perplejidad sobre la cuantizacion estandar de referencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion Gated DeltaNet y tabla Engram de n-gramas (20B) |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `IQ2_XXS`, `Q2_K`, `Q1_0`, `Q4_K`, `Q5_K`, `Q8_0`, `IQ4_NL`, `BF16`, `F32` |
| Idiomas soportados | en, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 2 ficheros por variante) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con enrutamiento por token (aproximadamente 3B parametros activos sobre 35B en el modelo base). Esta variante anade una tabla Engram de n-gramas de 20B parametros, almacenada en `per_layer_tok_embd.weight` y cuantizada en `IQ4_NL` (10,73 GiB), que se mapea mediante `mmap` en lugar de fijarse en RAM. La arquitectura incluye proyecciones de atencion, pesos de estado y convolucion de Gated DeltaNet, router gate, expertos compartidos, normas y cabeza de salida, todos ellos conservados en precision alta (`Q4_K`, `Q5_K`, `Q8_0`, `IQ4_NL`, `BF16`, `F32`, 2,19 GiB en total). El bloque `blk.40` corresponde a un modulo MTP (multi-token prediction).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica de esta ficha es el reempaquetado selectivo: el autor descarga solo los 72 tensores MoE incompatibles desde el shard `Q8_0` mediante peticiones HTTP Range, los recuantiza contra `imatrix_unsloth.gguf` y los inserta de nuevo con alineacion GGUF de 32 bytes (`scripts/build_full40_local.py`). Se ofrecen dos variantes: `Full40-HMX-IQ2XXS` (20,79 GiB, todos los tensores MoE en `IQ2_XXS`/`Q2_K`, perplejidad WikiText-2 de 5,2988) y `Full40-HMX-Compact` (19,61 GiB, capas externas en `IQ2_XXS`/`Q2_K` y `gate/up` intermedios en `Q1_0`, para telefonos de 16 GB).

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles, frances y chino.
- Soporte de decodificacion multi-token (MTP) mediante el bloque `blk.40`.
- Ejecucion hibrida tri-procesador: NPU Hexagon HMX, GPU Adreno via Vulkan y CPU Oryon.
- Compatibilidad con backends estandar de `ggml` (`Metal`, `Vulkan`, `CUDA`, `CPU`), ademas de Hexagon.
- Aprovechamiento de la tabla Engram de n-gramas de 20B para modelado de lenguaje.
- Soporte de `mmap` con `--no-repack` para la tabla Engram, reduciendo presion de RAM.
- Parche opcional `tri-v2.patch` con `LLAMA_MMAP_RANDOM=1`, `LLAMA_SCHED_ASYNC_OVERLAP=1` y solapamiento de expertos compartidos `qwen4exp`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en telefonos Android de gama alta: la variante `Full40-HMX-Compact` encaja 36-40 capas en NPU + GPU en un dispositivo de 16 GB, permitiendo ejecutar un MoE de 56B en el bolsillo con unos 2,7 GiB de margen de `MemAvailable`.
- Asistentes conversacionales sin conexion: el modelo mantiene el esqueleto denso en alta precision y la tabla Engram, lo que permite respuestas coherentes en ingles, frances y chino sin depender de la nube.
- Portatiles Snapdragon X Elite / X2 con 24-64 GB: la variante `Full40-HMX-IQ2XXS` aprovecha la NPU Hexagon V73 para prefill rapido y bajo consumo, adecuada para entornos de desarrollo sobre Windows on Arm o Linux.
- Procesamiento por lotes en movilidad: el rendimiento de prefill (102,98 tok/s en `pp512` sobre Snapdragon 8 Elite) hace viable la clasificacion o resumen de documentos cortos en dispositivos alimentados por bateria.
- Investigacion en cuantizacion y despliegue heterogeneo: los scripts `build_full40_local.py` y `hmx_pack.py` permiten reproducir el proceso de recuantizacion selectiva sin descargar el shard `Q8_0` completo de 38 GB.
- Prototipado de agentes locales en chino y frances: el soporte trilingue y la ejecucion sobre CPU/GPU/NPU permiten desplegar asistentes de dominio especifico en dispositivos sin GPU dedicada.
- Evaluacion de backends `llama.cpp`: al usar exclusivamente tipos `ggml` estandar, sirve como banco de pruebas para comparar rendimiento entre Hexagon, Vulkan, Metal y CUDA con el mismo artefacto.

## Benchmarks y rendimiento

| Metrica | Full40-HMX-IQ2XXS | Full40-HMX-Compact | UD-IQ1_S (referencia) |
|---|---|---|---|
| Perplejidad WikiText-2 | 5,2988 | no disponible | 5,3945 |
| Prefill `pp512` (Snapdragon 8 Elite, HMX) | no disponible | 102,98 tok/s | 6,90 tok/s (CPU plegada) |
| Consumo en prefill | no disponible | ~1,7 W (0,25 J/token) | no disponible |
| Tamano shard 1 | 10,06 GiB | 8,89 GiB | no disponible |
| Tamano shard 2 (Engram) | 10,73 GiB | 10,73 GiB | no disponible |
| RAM recomendada | 24 GB+ | 16 GB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 20,79 GiB para `Full40-HMX-IQ2XXS` y 19,61 GiB para `Full40-HMX-Compact`, repartidos en dos shards; el shard Engram de 10,73 GiB se mapea con `mmap` y no se fija en RAM.
- SoCs compatibles: Snapdragon 8 Elite (SM8750, Hexagon V79), Snapdragon 8 Elite Gen 5, Snapdragon 8 Gen 3 (SM8650, V75), Snapdragon G3 Gen 3, Snapdragon X Elite / X Plus (X1E/X1P, V73) y Snapdragon X2 Elite.
- GPU de escritorio y Apple Silicon: cualquier backend `ggml` estandar (`Metal`, `Vulkan`, `CUDA`, `CPU`) ejecuta ambas variantes sin modificaciones.
- Cabe en GPU de consumo: si, siempre que se disponga de al menos ~21 GiB de VRAM o de RAM unificada; en GPUs de 24 GB (RTX 4090, RTX 3090) es viable con offload parcial.
- Opciones de despliegue: `llama.cpp` con `GGML_HEXAGON=ON` para NPU Hexagon, y los backends estandar `Vulkan`, `Metal`, `CUDA` y CPU. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: prefill `pp512` de 102,98 tok/s en Snapdragon 8 Elite con HMX; no se proporcionan datos de generacion (decode) ni de latencia por token.
- Parche opcional `tri-v2.patch` recomendado en dispositivos Android de 16 GB, junto con `safe_run.sh` (watchdog anti-OOM con `oom_score_adj=900`).

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hexagon-HMX (esta ficha) | 56,38B (con Engram 20B) | ~3B | no disponible | 5,2988 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | no disponible | Apache 2.0 | HF |
| `UD-IQ1_S` de Qwen4-35B-A3B | 35B (sin Engram) | ~3B | no disponible | 5,3945 | Apache 2.0 | GGUF en HF |
| `Qwen4-35B-A3B-GGUF` (unsloth) | 35B | ~3B | no disponible | no disponible | Apache 2.0 | GGUF en HF |

## Limitaciones y advertencias

- La cuantizacion `IQ2_XXS`/`Q1_0` en los tensores MoE introduce perdida de precision respecto al `Q8_0` original; la perplejidad de 5,2988 solo es comparable con la referencia `UD-IQ1_S`, no con el modelo en alta precision.
- La tabla Engram de 20B en `IQ4_NL` requiere `mmap` con `--no-repack`; un mal uso puede provocar OOM en dispositivos de 16 GB.
- El rendimiento medido corresponde a un unico dispositivo (Motorola Razr 60 Ultra, Snapdragon 8 Elite, 16 GB); no hay datos para otras plataformas.
- Solo se declaran idiomas en, fr y zh; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- El modelo base Qwen4-35B-A3B no documenta en esta ficha su longitud de contexto ni sus datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.
- Los scripts incluidos (`build_full40_local.py`, `hmx_pack.py`, `run-tri-v2.sh`) estan pensados para Android y Snapdragon; su portabilidad a otras plataformas no esta verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th0rgal/Qwen4-35B-A3B-Hexagon-HMX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio llama.cpp (backend Hexagon): https://github.com/ggml-org/llama.cpp
- Documentacion de `ggml-hexagon`: no disponible en la informacion proporcionada.
- Paper del modelo base: no disponible en la informacion proporcionada.
- Demo o espacio asociado: no disponible en la informacion proporcionada.
