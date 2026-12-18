# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-3.00bpw es una cuantizacion de 3 bits por peso (3.00 bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun. La tecnica empleada, denominada EXL3-KFC (Kronecker-Fisher Calibrated EXL3), combina un BlockLDLQ de dos lados basado en Kronecker-Fisher, asignacion global optima de bits fraccionarios por experto (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}, con `mul1`), calibracion logit-KL `svh` de coste cero, una tabla PLE `ng8` sin perdida residente en RAM de host y una cabeza de borrador especulativo MTP destilada on-policy (`254 MiB`).

El checkpoint esta pensado para inferencia con motores EXL3 que soporten mezcla de K por experto y expertos MoE con bits medios (2.5 y 3.5), como `buun-llama-cpp`, `llamAmpere` o `REXL3`. Segun el autor, ocupa 12.72 GiB de VRAM de GPU para el decodificador de texto y `lm_head`, y 14.74 GiB en total incluyendo embeddings, codificador de vision y la cabeza MTP.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B parametros totales con calidad cercana a cuantizaciones de 4 bits en GPUs de 16 GB, con una licencia Apache 2.0 y soporte de vision y decodificacion especulativa integrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP de decodificacion especulativa; decodificador de texto de 40 capas, codificador de vision y tabla PLE `ng8` |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 `mul1` trellis con mezcla de K por experto (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}), 3.00 bpw de media; `lm_head` en K=8 (`hK8`); `embed_tokens` y `model.visual` en BF16; tabla PLE `ng8` sin perdida en RAM de host |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con aproximadamente 35B parametros totales y unos 3B activos, 40 capas en el decodificador de texto, un codificador de vision (`model.visual`) y una tabla de embeddings PLE (per-layer embeddings) `ng8`. Esta cuantizacion no reentrena el modelo base: aplica una calibracion Kronecker-Fisher con BlockLDLQ de dos lados, asignacion global de bits fraccionarios por experto y calibracion logit-KL `svh` de coste cero. El `lm_head` se mantiene en K=8 para preservar la fidelidad de la distribucion de salida, y los embeddings y el codificador de vision permanecen en BF16.

La innovacion principal es la asignacion mixta de K por experto, que combina expertos de 2.0, 2.5, 3.0, 3.5, 4.0 y 5.0 bits segun su sensibilidad, junto con una cabeza MTP (`c93e56`) destilada on-policy de 254 MiB para decodificacion especulativa. La tabla PLE `ng8` (20.80 GB) reside en RAM de host con coste cero de VRAM. Segun el autor, la evaluacion se realizo sobre `sealed_v3_140` (140 documentos retenidos x 2.048 tokens = 286.580 tokens en 7 dominios), comparando 33 modelos de 10 familias.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: heredadas del modelo base Qwen4-35B-A3B, sin datos especificos de la cuantizacion.
- Generacion de codigo: capacidad del modelo base; no hay benchmarks de codigo en la informacion disponible.
- Vision: el codificador `model.visual` se conserva en BF16, por lo que el checkpoint mantiene capacidades multimodales de imagen.
- Decodificacion especulativa mediante cabeza MTP destilada (`--spec-type draft-mtp` en `buun-llama-cpp`), que acelera la generacion.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible; depende del modelo base.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- Modo de razonamiento (`thinking`): no confirmado en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de 16 GB: con 12.72 GiB de VRAM para el decodificador y 14.74 GiB en total, el modelo cabe en tarjetas como RTX 4080/4090 de 16-24 GB, permitiendo ejecutar un MoE de 35B en equipos de consumo con calidad cercana a cuantizaciones de 4 bits.
- Servidor de chat conversacional: el checkpoint esta etiquetado como `conversational` y soporta el pipeline `text-generation`; con `buun-llama-cpp` y `llama-server` se expone una API compatible con OpenAI en el puerto 8080.
- Asistente multimodal: al conservar `model.visual` en BF16, puede procesar imagenes ademas de texto en tareas de descripcion, extraccion de informacion o pregunta-respuesta sobre documentos escaneados.
- Generacion acelerada con decodificacion especulativa: la cabeza MTP destilada de 254 MiB permite activar `--spec-type draft-mtp` para reducir la latencia por token en produccion sin coste adicional de VRAM relevante.
- Despliegue con offload de embeddings: la tabla PLE `ng8` de 20.80 GB permanece en RAM de host (~21 GiB), lo que permite servir el modelo en maquinas con 32 GB de RAM y GPU de 16 GB, util para entornos de desarrollo y prototipado.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar EXL3-KFC frente a EXLR8, REXL3, FITQ y GGUF dinamico de Unsloth en tareas de fidelidad de distribucion (KLD y flips de alta confianza).

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor sobre `sealed_v3_140` (140 documentos x 2.048 tokens = 286.580 tokens, 7 dominios). Las metricas son KLD mediana, KLD media y porcentaje de flips con p >= 0.90, junto con la VRAM de GPU del nucleo.

| Modelo | VRAM nucleo (GiB) | KLD mediana | KLD media | Flips p>=0.90 |
|---|---:|---:|---:|---:|
| EXL3-KFC-3.00 (este repo) | 12.72 | 0.014517 | 0.05495 | 0.141% |
| EXL3-KFC-3.25 | 13.86 | 0.011656 | 0.04449 | 0.109% |
| EXL3-KFC-3.50 | 14.86 | 0.009935 | 0.03819 | 0.065% |
| EXLR8-3.00 | 13.71 | no disponible | no disponible | no disponible |
| EXLR8-3.50 | 15.58 | 0.014483 | no disponible | no disponible |
| EXLR8-4.00 | 17.46 | 0.010372 | no disponible | 0.062% |
| TurboDerp-3.65 | 15.46 | no disponible | no disponible | no disponible |
| TurboDerp-4.17 | 17.50 | 0.011315 | 0.03948 | no disponible |
| Morrowmake-FITQ-3.20 | 13.46 | no disponible | no disponible | no disponible |
| aktor-FITQ-3.50 | 14.66 | no disponible | no disponible | no disponible |
| aktor-FITQ-4.00 | 16.54 | 0.011141 | no disponible | 0.095% |
| UD-IQ4_XS (Unsloth GGUF) | 18.22 | no disponible | no disponible | no disponible |

Segun el autor, EXL3-KFC-3.00 supera a EXLR8-3.00 en 1.40x en KLD mediana y 1.87x en flips p>=0.90, iguala a EXLR8-3.50 usando 2.86 GiB menos de VRAM y empata con UD-IQ4_XS usando 5.50 GiB menos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12.72 GiB para el nucleo (decodificador de 40 capas + `lm_head`), 14.74 GiB en total incluyendo embeddings BF16, codificador de vision BF16 y cabeza MTP de 254 MiB.
- RAM de host: aproximadamente 21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20.80 GB) descargada a RAM.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para el checkpoint completo; A100/H100 para mayor throughput y contexto; GPUs de 16 GB son el minimo practico.
- Cabe en GPU de consumo: si, en RTX 4080/4090 de 16-24 GB, siempre que se disponga de ~21 GiB de RAM de host para la tabla PLE.
- Opciones de despliegue: `buun-llama-cpp` (recomendado, con `llama-server` y `--spec-type draft-mtp`), `llamAmpere`, `REXL3`; ExLlamaV3 v1.7.4 requiere anadir despacho `MultiLinear` con mezcla de K por experto en `BlockSparseMLP` para cargar a velocidad completa. No compatible con llama.cpp, Ollama ni TGI en formato nativo sin conversion.
- Latencia y throughput: no disponibles; el autor indica que la cabeza MTP acelera la generacion mediante decodificacion especulativa, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | VRAM nucleo (GiB) | KLD mediana | Licencia |
|---|---|---:|---:|---:|---|
| EXL3-KFC-3.00 (este repo) | 35B (3B activos) | EXL3 safetensors | 12.72 | 0.014517 | apache-2.0 |
| EXL3-KFC-3.50 (mismo autor) | 35B (3B activos) | EXL3 safetensors | 14.86 | 0.009935 | apache-2.0 |
| EXLR8-3.00 | 35B (3B activos) | EXL3 safetensors | 13.71 | no disponible | no disponible |
| aktor-FITQ-3.50 | 35B (3B activos) | FITQ | 14.66 | no disponible | no disponible |
| UD-IQ4_XS (Unsloth) | 35B (3B activos) | GGUF | 18.22 | no disponible | apache-2.0 (heredada) |

La comparativa se basa en las cifras del autor; los datos de licencia y arquitectura de los modelos de terceros no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida de motores: requiere motores EXL3 con soporte de mezcla de K por experto y expertos MoE con bits medios (2.5 y 3.5); ExLlamaV3 estandar (v1.7.4) necesita parchear el despacho `MultiLinear` en `BlockSparseMLP`.
- La cuantizacion a 3.00 bpw introduce perdida de fidelidad medible: KLD mediana de 0.014517 y 0.141% de flips p>=0.90; para tareas sensibles puede ser preferible la variante de 3.50 bpw.
- Recuento de parametros sin verificar: el tamano de 35B totales y 3B activos proviene del nombre del modelo, no de un recuento confirmado.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto no disponible: el contexto efectivo depende del modelo base y de la configuracion del motor.
- Licencia Apache 2.0 heredada del modelo base; se debe verificar el cumplimiento de la licencia del modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion y sesgos: propios del modelo base; no hay evaluaciones de sesgo publicadas en la informacion disponible.
- Requiere aproximadamente 21 GiB de RAM de host adicionales para la tabla PLE, lo que puede limitar el despliegue en maquinas con poca memoria del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Variante 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
