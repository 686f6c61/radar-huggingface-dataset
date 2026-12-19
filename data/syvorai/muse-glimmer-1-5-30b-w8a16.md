# syvorai/Muse-Glimmer-1.5-30B-W8A16

## Resumen

Muse-Glimmer-1.5-30B-W8A16 es una publicacion de pesos cuantizados de tipo W8A16 del modelo base Muse-Glimmer-1.5-30B, elaborada por el usuario syvorai. El modelo base pertenece a la familia Muse Glimmer 1.5 de meta-models y es un modelo de generacion de texto de 30B de parametros con torre de vision y adaptador multimodal, aunque esta release concreta se distribuye y valida exclusivamente para inferencia de texto.

El valor diferencial de esta publicacion no esta en el modelo en si, sino en el paquete de cuantizacion y despliegue para hardware AMD RDNA3 (gfx1100). Se han cuantizado a INT8 simetrico por canal de salida las 416 matrices lineales de atencion y MLP de las 52 capas del lenguaje, manteniendo activaciones en BF16, embeddings, lm_head, normas y torre de vision sin tocar. El formato es `compressed-tensors` en modo `pack-quantized`, compatible con vLLM.

La release incluye scripts de compilacion y servicio para ROCm 10.2.0, un perfil Triton especifico para gfx1100 y una configuracion validada de pipeline parallelism 2 sobre una Radeon RX 7900 XTX (24 GB) y una RX 7900 XT (20 GB). Es relevante para quienes necesitan servir un modelo de 30B en GPUs de consumo AMD sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (no se detalla en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 9.216 tokens en perfil corto; preset de 32.768 tokens para secuencia unica incluido |
| Tipos de cuantizacion | W8A16: pesos INT8 simetrico por canal de salida (416 matrices), activaciones BF16; formato `compressed-tensors` `pack-quantized`, `strategy: channel`, `group_size: null` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (12 shards, 32,03 GiB / 34.396.262.320 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas en el bloque de lenguaje, con proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`) en cada capa, mas una torre de vision de aproximadamente 1,8B de parametros, un adaptador de vision y una proyeccion de vision. La publicacion no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base, que no esta incluida en la informacion proporcionada.

La innovacion tecnica de esta release es el pipeline de cuantizacion y el ajuste de kernels para gfx1100. Cada proyeccion `[N, K]` se cuantiza con `scale = bf16(max(abs(row)) / 127)` y `q = clamp(round(w / scale), -127, 127)`, empaquetando cuatro valores INT8 por int32 con escalas por canal de salida `[N, 1]`. Se valido byte a byte contra `compressed_tensors.compressors.pack_quantized.helpers.pack_to_int32`. Ademas, se incluye un perfil Triton especifico para gfx1100: `RDNAW8A16LinearKernel` despacha lotes pequenos al GEMM HIP `wvSplitK_int8` y lotes mayores al kernel Triton `_w8a16_kernel`, con buckets ajustados para las formas de `lm_head` de Muse Glimmer.

## Capacidades

- Generacion de texto conversacional y de proposito general en modo solo texto (`--language-model-only`).
- Razonamiento: el lanzador activa `--reasoning-parser muse_glimmer` y se ha medido con `reasoning_effort=low`; el modelo base usa etiquetas think.
- Tool calling / function calling: el lanzador activa `--tool-call-parser muse_glimmer`.
- Capacidades multimodal: la torre de vision, adaptador y proyeccion se conservan en BF16 en el checkpoint, pero la inferencia multimodal no se valido en esta release.
- Capacidades multilingues: no disponible.
- Modo de agente y razonamiento multi-paso: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Servicio de chat de texto en estaciones de trabajo AMD: el modelo puede desplegarse en vLLM sobre una pareja RX 7900 XTX + RX 7900 XT con pipeline parallelism 2, ofreciendo un servicio de 30B en GPUs de consumo con ROCm 10.2.
- Asistentes con ventana de contexto media: con 9.216 tokens en el perfil corto y un preset de 32.768 tokens para secuencia unica, es adecuado para conversaciones multi-turno y analisis de documentos de longitud moderada.
- Pipelines de tool calling: gracias al parser `muse_glimmer` de tool calls integrado en el lanzador, puede usarse como backend de agentes que invocan funciones o APIs externas.
- Evaluacion de cuantizacion W8A16 en RDNA3: sirve como referencia reproducible para medir el impacto de INT8 por canal frente a BF16 en gfx1100, con scripts de build y benchmark incluidos.
- Prototipado de inferencia de bajo coste en investigacion: al requerir solo dos GPUs de consumo AMD, permite experimentar con un modelo de 30B sin acceso a A100/H100.
- Despliegue con prefix caching desactivado y decodificacion greedy para tareas deterministas de generacion de texto (resumen, extraccion, clasificacion) en entornos internos.
- Base para futuras releases multimodales: el checkpoint conserva la torre de vision en BF16, por lo que puede servir de punto de partida para validar inferencia multimodal en ROCm cuando se documente.

## Benchmarks y rendimiento

La release publica mediciones de rendimiento de inferencia (no de benchmarks de calidad tipo MMLU o HumanEval) en la pareja RX 7900 XTX + RX 7900 XT con ROCm 10.2.0, 128 tokens de salida, prefix caching desactivado, decodificacion greedy y `reasoning_effort=low`:

| Tokens de entrada | Peticiones concurrentes | Output tok/s | TTFT p50 | TTFT p95 |
|---:|---:|---:|---:|---:|
| 1.024 | 1 | 9,29 | 1,115 s | 1,119 s |
| 1.024 | 4 | 31,36 | 2,838 s | 2,954 s |
| 8.192 | 1 | 7,44 | 4,446 s | 4,453 s |
| 8.192 | 4 | 17,71 | 12,856 s | 15,584 s |

Comparativa del perfil W8A16 ajustado frente a vLLM estandar (`MUSE_W8A16_UNTUNED=1`):

| Tokens de entrada | Concurrentes | Stock tok/s | Tuned tok/s | Delta | Stock TTFT p95 | Tuned TTFT p95 |
|---:|---:|---:|---:|---:|---:|---:|
| 1.024 | 1 | 9,60 | 9,29 | -3,2% | 1,142 s | 1,119 s |
| 1.024 | 4 | 30,78 | 31,36 | +1,9% | 2,941 s | 2,954 s |
| 8.192 | 1 | 7,62 | 7,44 | -2,3% | 4,385 s | 4,453 s |
| 8.192 | 4 | 17,86 | 17,71 | -0,8% | 15,653 s | 15,584 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 32,03 GiB en disco y la huella de carga medida es de 17,05 GiB por rango en la configuracion validada (pipeline parallelism 2). Se reserva un pool de KV cache de 1,00 GiB por GPU en BF16/auto, con 55.724 tokens KV en el perfil corto.
- GPUs recomendadas: configuracion validada con una AMD Radeon RX 7900 XTX (24 GB, 96 CU) y una RX 7900 XT (20 GB, 84 CU), ambas gfx1100 (RDNA3).
- GPU de consumo: si, la pareja XTX + XT es hardware de consumo; no se documenta una configuracion de GPU unica.
- Software: ROCm Core SDK 10.2.0, HIP 7.17.26434, PyTorch 2.14.0+rocm10.2.0, Triton 3.9.0 y vLLM 0.35.0rc1.dev342+gc0e35334b.rocm102 con parches W8A16 y de transporte Gloo PP2.
- Despliegue: vLLM con `--quantization compressed-tensors`, `--language-model-only`, `--reasoning-parser muse_glimmer` y `--tool-call-parser muse_glimmer`. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; entre 7,44 y 31,36 tokens/s agregados segun carga, con TTFT p50 de 1,115 s a 12,856 s.
- Transporte: pipeline parallelism 2 con etapa 0 = `embed_tokens` + capas 0-25 y etapa 1 = capas 26-51 + norm + `lm_head`, usando transporte Gloo con staging en CPU (no RCCL) para el enlace entre etapas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el unico punto de comparacion documentado es el propio modelo base Muse-Glimmer-1.5-30B en BF16, frente al cual esta release reduce el peso en disco a 32,03 GiB y permite servir en dos GPUs AMD de consumo mediante cuantizacion W8A16, a costa de no validar la inferencia multimodal.

## Limitaciones y advertencias

- La inferencia multimodal no esta validada en esta release: la torre de vision se conserva en el checkpoint pero el lanzador usa `--language-model-only`.
- El contexto operativo del perfil corto es de 9.216 tokens; el preset de 32.768 tokens es para secuencia unica y no se han publicado mediciones de rendimiento para el.
- El recuento de 30B parametros proviene del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos o VRAM.
- La cuantizacion W8A16 puede degradar la calidad respecto al modelo base en BF16; no se han publicado evaluaciones de calidad que cuantifiquen esa perdida.
- El perfil Triton ajustado no mejora de forma consistente al vLLM estandar: en tres de las cuatro celdas medidas el rendimiento es entre un 0,8% y un 3,2% inferior, y solo mejora un 1,9% con 4 peticiones concurrentes y 1.024 tokens de entrada.
- La configuracion depende de una version concreta de vLLM (commit `c0e35334b8c4c904f45bd41eea3035a6634377d4`) con parches propios; actualizar vLLM puede romper la compatibilidad.
- El enlace entre etapas usa Gloo con staging en CPU en lugar de RCCL; el README indica que hay una razon documentada en `runtime/README.md` no incluida en la informacion disponible.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos; al ser una cuantizacion de un modelo base, hereda los del modelo original.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Muse-Glimmer-1.5-30B.
- La release tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/syvorai/Muse-Glimmer-1.5-30B-W8A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se ha verificado su disponibilidad)
- Documentacion interna referenciada en la model card: `runtime/README.md`, `benchmarks/README.md`, `tuning/README.md` (dentro del repositorio de Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
