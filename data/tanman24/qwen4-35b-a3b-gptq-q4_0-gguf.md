# tanman24/Qwen4-35B-A3B-GPTQ-Q4_0-GGUF

## Resumen

Qwen4-35B-A3B-GPTQ-Q4_0-GGUF es una cuantizacion GGUF en formato Q4_0 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario tanman24. Se trata de un modelo de generacion de texto con arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, cuantizado mediante GPTQ de segundo orden (Cholesky FP32) en lugar del metodo RTN estandar, lo que reduce la perplejidad y la divergencia KL respecto al modelo base en BF16.

El objetivo de esta publicacion es ofrecer un unico fichero GGUF de 31,95 GB que quepa en una GPU de 32 GB (en concreto, AMD Radeon Instinct MI50, arquitectura gfx906) y que funcione sin modificaciones en llama.cpp estandar (CUDA, ROCm, Vulkan, Metal, CPU), ademas de incluir recetas y un motor de inferencia optimizados para gfx906. La relevancia actual reside en que permite ejecutar un modelo MoE de 35B en hardware de gama profesional antigua o de segunda mano con alto ancho de banda de memoria (HBM2), alcanzando velocidades de generacion superiores a 100 tokens por segundo en una sola tarjeta.

La cuantizacion preserva la capa de prediccion multi-token (MTP) `blk.40`, lo que habilita decodificacion especulativa con llama.cpp (`--spec-type draft-mtp`) y mejora el throughput en un 24,2 % adicional en el benchmark de codigo con contexto de 16.384 tokens. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capa MTP (`blk.40`); detalles de atencion y capas no disponibles |
| Parametros totales | 35.000 millones (segun nombre del modelo base) |
| Parametros activos | 3.000 millones (segun nombre del modelo base) |
| Longitud de contexto | Hasta 32.768 tokens en los benchmarks citados (d32768); contexto nativo maximo no disponible |
| Tipos de cuantizacion | Q4_0 (4,50 bpw) en 340 tensores lineales y de expertos MoE; `output.weight` en Q6_K; capa MTP `blk.40` en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 31,95 GB / 29,76 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. Cada capa MoE dispone de 256 expertos enrutados, segun se desprende del proceso de cuantizacion descrito en la model card, que menciona haber cuantizado "los 256 expertos enrutados por capa MoE". La capa `blk.40` implementa prediccion multi-token (MTP), lo que permite decodificacion especulativa en llama.cpp.

La cuantizacion se realizo con GPTQ de segundo orden en FP32 (descomposicion de Cholesky por capas), con `act-order`, amortiguacion del 1 %, busqueda de recorte por MSE y Hessianos por experto sobre ventanas de calibracion mixtas de 64 x 2048. El resultado son bloques `GGML_TYPE_Q4_0` estandar. Segun la model card, estos datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en espanol e ingles (idiomas confirmados en los benchmarks: WikiText-2 y texto no-Wiki; el resto de idiomas no disponible).
- Razonamiento y generacion de prosa y codigo (la model card reporta benchmarks de prosa y codigo a contexto de 16.384 tokens).
- Decodificacion especulativa mediante la capa MTP incluida (`--spec-type draft-mtp`), con precision de aceptacion del 72,3 % en codigo con `draft-max 3`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponible.
- Contexto largo: se han medido ejecuciones estables hasta `d32768` (32.768 tokens) en prompt processing.
- Ejecucion multiplataforma: llama.cpp estandar en CUDA, ROCm, Vulkan, Metal y CPU.

## Casos de uso

- Inferencia local en GPU AMD MI50 32 GB: este fichero es un "turnkey" para propietarios de MI50, con recetas de instalacion de ROCm (TheRock ROCm 10.3), ajuste de energia (200 W / -50 mV) y scripts de servicio en `tannerbruhn/mi50-llm-recipes`. Permite ejecutar un MoE de 35B en una sola tarjeta.
- Servidor de codigo asistido de baja latencia: con `llama-server -c 16384 --spec-type draft-mtp --draft-max 3` se alcanzan 130,88 t/s en generacion de codigo (frente a 104,76 t/s sin MTP), apto para autocompletado en IDE o integracion en pipelines de revision.
- Generacion de prosa a alta velocidad: 105,37 t/s con contexto de 16.384 tokens en un solo MI50, adecuado para redaccion masiva, resumenes o generacion de contenido donde el coste por token importa.
- Atencion al cliente automatizada multi-turno: el soporte de contexto hasta 32.768 tokens y el throughput sostenido (>86 t/s en `d32768`) permiten mantener historiales largos en conversaciones de soporte.
- Despliegue en entornos con hardware heterogeneo: al ser un GGUF Q4_0 estandar, el mismo fichero corre en CUDA (RTX/A100/H100), ROCm, Vulkan, Metal y CPU sin recompilar pesos, lo que simplifica pipelines de CI/CD y despliegues híbridos.
- Evaluacion e investigación sobre cuantizacion GPTQ vs RTN: el repositorio documenta metricas comparativas (perplejidad, KLD, top-1) entre Q4_0 RTN y Q4_0 GPTQ sobre el mismo modelo, util como referencia reproducible.
- Benchmarking de motores de inferencia: la model card compara llama.cpp estandar, `sixvolts/furnace` y `t24-llama` sobre el mismo fichero, sirviendo como caso de estudio para evaluar kernels ROCm gfx906.

## Benchmarks y rendimiento

Calidad de la cuantizacion (modelo base Qwen4-35B-A3B):

| Cuantizacion | WikiText-2 PPL | Non-Wiki PPL | Torch Mean KLD vs BF16 | Same Top-1 vs BF16 |
|---|---:|---:|---:|---:|
| Stock RTN Q4_0 | 7,780 | — | 0,1348 | — |
| Qwen4-35B-A3B-gptq-q4_0.gguf | 7,399 (-0,381) | 4,388 | 0,0881 (-35 %) | 87,82 % |

Velocidad en una MI50 32 GB (`gfx906`, 200 W / -50 mV, ROCm 10.3, `-fa on -ctk q4_0 -ctv q4_0`):

| Benchmark | llama.cpp estandar | furnace | t24-llama | Ganancia vs estandar |
|---|---:|---:|---:|---:|
| tg128 @ d0 | 59,52 t/s | 34,89 t/s* | 100,87 ± 1,33 t/s | +69,5 % |
| tg128 @ d8192 | 58,92 t/s | 67,77 t/s | 92,32 ± 0,29 t/s | +56,7 % |
| tg128 @ d32768 | — | — | 86,34 ± 0,12 t/s | — |
| pp512 @ d0 | 637,3 t/s | 521,5 t/s | 775–879 t/s | +22–38 % |
| pp512 @ d8192 | 759,7 t/s | 804,1 t/s | 778,7 t/s | — |
| pp512 @ d32768 | — | — | 703,8 t/s | — |
| llama-server -c 16384 prosa (raw) | — | — | 105,37 t/s | — |
| llama-server -c 16384 codigo (raw) | — | — | 104,76 t/s | — |
| llama-server -c 16384 codigo (MTP d3) | — | — | 130,88 t/s (72,3 % acc) | — |

\* El resultado de `furnace` a `d0` se atribuye a una anomalia de cache fria / lanzamiento; `d8192` (67,77 t/s) es la comparacion justa en regimen estable.

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 31,95 GB (29,76 GiB), por lo que requiere al menos 32 GB de VRAM o memoria unificada con margen para el contexto KV (cuantizado Q4_0 en `-ctk` y `-ctv`, segun el ejemplo de uso).
- GPU recomendadas: AMD Radeon Instinct MI50 32 GB (`gfx906`), con kernels optimizados en `t24-llama`; cualquier GPU con >=32 GB y soporte de llama.cpp (CUDA, ROCm, Vulkan, Metal).
- No cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090) sin descargar capas a CPU (`-ngl` parcial), lo que reduciria drásticamente el throughput. No se especifican resultados para GPU de consumo.
- Despliegue: llama-server de llama.cpp (comando de ejemplo en la model card), o `tannerbruhn/t24-llama` para gfx906. En sistemas con 16–32 GB de RAM del host se recomienda `--no-mmap` para evitar thrashing de page-cache.
- Latencia y throughput: 100,87 t/s en generacion a d0 y 703–879 t/s en prompt processing a d32768 en MI50 con `t24-llama`; con llama.cpp estandar en la misma GPU, 59,52 t/s y 637,3 t/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-Q4_0-GGUF (este) | 35B totales / 3B activos (MoE) | hasta 32.768 tokens medidos | PPL WikiText-2 7,399; KLD 0,0881; 100,87 t/s en MI50 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (BF16 base) | 35B totales / 3B activos (MoE) | no disponible | Referencia de calidad (KLD 0) | Apache 2.0 | BF16 en HF |
| Qwen4-35B-A3B stock RTN Q4_0 | 35B totales / 3B activos | no disponible | PPL WikiText-2 7,780; KLD 0,1348 | Apache 2.0 | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; las tres filas anteriores son variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (26/12/2026): es una publicacion nueva sin validacion comunitaria.
- La cuantizacion Q4_0 introduce perdida de calidad frente a BF16: solo el 87,82 % de tokens conserva el mismo top-1 que BF16 segun la model card, con KLD medio de 0,0881. No recomendada para tareas sensibles a precision.
- El modelo base Qwen4-35B-A3B no dispone de informacion de idiomas en esta ficha; no se puede garantizar calidad multilingue.
- No hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K) ni de alineacion (RLHF/DPO) del modelo base; el riesgo de alucinacion no esta cuantificado.
- Sesgos conocidos: no disponibles.
- Requiere un minimo de 32 GB de VRAM/memoria unificada; en GPUs de 24 GB o menos habra descarga de capas a CPU y perdida notable de rendimiento.
- Los datos de velocidad se midieron en una MI50 con undervolt y ROCm 10.3; en otras GPU o configuraciones de contexto los numeros seran distintos.
- La capa MTP y las velocidades superiores de `t24-llama` solo aplican si se usa ese motor o llama.cpp con soporte `draft-mtp`; llama.cpp estandar puede no aprovechar la decodificacion especulativa en versiones antiguas.
- Licencia Apache 2.0: uso comercial permitido, pero debe conservarse el aviso de licencia y documentarse la modificacion (cuantizacion GPTQ).
- No se especifica el numero maximo de tokens de contexto nativo del modelo base; solo se han validado ejecuciones hasta 32.768 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/tanman24/Qwen4-35B-A3B-GPTQ-Q4_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia gfx906: https://github.com/tannerbruhn/t24-llama
- Recetas MI50: https://github.com/tannerbruhn/mi50-llm-recipes
- Actualizaciones: https://x.com/t24_lab
