# yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8

## Resumen

Qwen4-35B-A3B-Dflash2-FP8 es un checkpoint borrador (*draft model*) cuantizado en FP8 E4M3, publicado por el usuario yhfgyyf, que sirve como acelerador de decodificación especulativa para los modelos completos Qwen4-35B-A3B en sus variantes NVFP4 y FP8 dentro del motor de inferencia SGLang. No es un modelo generativo autónomo, sino un componente auxiliar del pipeline de *speculative decoding*: propone tokens candidatos que el modelo principal valida, reduciendo el coste por token generado.

El modelo deriva del checkpoint BF16 RadixArk/Qwen4-35B-A3B-Dflash2, del que conserva la arquitectura DFlash2 (selector de candidatos con *codebooks*, proyecciones convolucionales y RMSNorms en BF16) mientras cuantiza las capas lineales a FP8 con `compressed-tensors`. El resultado ocupa 533,8 MB frente a los 790,3 MB del original, un 32,5 % menos de VRAM, con una similitud coseno de 0,99966 por capa respecto a los pesos BF16.

Su relevancia práctica es que permite ejecutar decodificación especulativa de alta tasa de aceptación (hasta 8 de 8 tokens por bloque) sobre una única RTX 4090 de 48 GB, un escenario de hardware de consumo que normalmente queda fuera del alcance de modelos de 35B parámetros totales. La licencia es Apache 2.0 y el repo pesa 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model de decodificacion especulativa sobre Qwen4-35B-A3B) |
| Parametros totales | 395.158.784 (segun safetensors) |
| Parametros activos | no disponible (aplica al modelo principal A3B, no al draft) |
| Longitud de contexto | sliding_window de 2048 (configurado en el draft); contexto del modelo principal no disponible |
| Tipos de cuantizacion | FP8 E4M3 per-channel con activaciones FP8 dinamicas per-token; capas sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Libreria | sglang |
| Tamano del repo | 0,5 GB (533,8 MB cuantizado) |
| Modelo base | RadixArk/Qwen4-35B-A3B-Dflash2 (BF16) |
| Block size | 8 |

## Arquitectura y entrenamiento

El checkpoint es un borrador de decodificación especulativa basado en la arquitectura DFlash2, que incorpora un mecanismo de *candidate_selector* con codebooks y proyecciones, junto con capas `attention_conv.kernel_projection` y `mlp_conv.kernel_projection`. Estas capas sensibles, junto con los RMSNorms, se mantienen en BF16 para preservar la precisión, mientras que el resto de capas lineales se cuantizan a FP8 E4M3 con escalas per-channel optimizadas por MSE y activaciones FP8 dinámicas per-token mediante la librería `compressed-tensors`.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable es la preservación de la longitud de aceptación del DFlash2 (block_size=8, sliding_window=2048) tras la cuantización: cada capa cuantizada mantiene una similitud coseno de 0,99966 frente a los pesos BF16 originales, lo que permite tasas de aceptación de hasta el 96-97 % en decodificación especulativa.

## Capacidades

- Aceleración de decodificación especulativa para Qwen4-35B-A3B en variantes NVFP4 y FP8 dentro de SGLang.
- Propuesta de hasta 8 tokens candidatos por bloque (`block_size=8`) con ventana deslizante de 2048 tokens.
- Tasas de aceptación medidas del 96-97 % (7,92-8 de 8 tokens aceptados) en cargas de alta especulación.
- Compatibilidad con KV cache en bfloat16 (`--speculative-draft-kv-cache-dtype bfloat16`).
- Integración con el algoritmo `DFLASH` de SGLang mediante `--speculative-algorithm DFLASH`.
- Soporte de prefix caching y HiCache en el servidor SGLang que lo aloja.
- No es un modelo generativo autónomo: no produce respuestas por sí mismo, solo tokens candidatos para validación.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en una única RTX 4090 de 48 GB: el draft FP8 reduce la huella de VRAM en 256,5 MB respecto al BF16, permitiendo mantener el modelo principal NVFP4 con 2,29M tokens de KV cache pura en VRAM y concurrencia B=32.
- Servicio de chat de baja latencia: con decodificación especulativa de alta aceptación se alcanzan 673,4 tok/s de mediana y 690,1 tok/s de pico en B=1, adecuado para asistentes interactivos.
- Generación de código en producción: en cargas de coding a B=10 se miden 993,1 tok/s de pared y 1.145,2 tok/s de pico, útil para autocompletado y generación de tests en pipelines de CI/CD.
- Razonamiento matemático interactivo: 590,8 tok/s de mediana en B=1 con alta especulación, apropiado para tutoring o verificación paso a paso.
- Atención al cliente multi-turno: el prefix cache TTFT de 47,5-63,8 ms en L1 y 70,1 ms en L2 con ventanas de 37K-48,5K tokens permite conversaciones largas con respuesta casi inmediata.
- Procesamiento por lotes de documentos largos: cold prefill de 23.344-25.233 tok/s en rangos de 31K-78,5K tokens, adecuado para resumen y extracción sobre corpus extensos.
- Despliegue de alta concurrencia en NVFP4: hasta 7.880,1 tok/s de pico a B=32 con 97 % de especulación, para endpoints con muchos usuarios simultáneos.

## Benchmarks y rendimiento

Rendimiento medido en una única RTX 4090 48 GB con el repositorio sglang-Qwen4-35B-A3B-4090, comparando el draft FP8 frente al uso con Qwen4-35B-A3B-NVFP4 como modelo principal:

| Carga | Qwen4-35B-A3B-FP8 | Qwen4-35B-A3B-NVFP4 |
|---|---:|---:|
| KV cache pura en VRAM / concurrencia | 665K GPU (2,66M HiCache) / B=10 | 2,29M / B=32 |
| Cold prefill (31K-78,5K) | 23.344-25.233 tok/s | 22.858-24.673 tok/s |
| Prefix cache TTFT (37K / 48,5K / 434K) | 47,5-63,8 ms L1 / 70,1 ms L2 / 212,9 ms | 56,7 ms B=1 / 135,8 ms B=10 |
| Decode B=1 estandar (Math / CN+Code / EN) | 489,3 / 409,0 / 205,8 tok/s | 541-601,6 / 466,6 / 249,0 tok/s |
| Decode B=1 alta especulacion | 590,8 mediana / 601,0 pico | 673,4 mediana / 690,1 pico |
| Decode B=10 sin compartir (EN / Coding) | 930,2 / 993,1 pared (1.145,2 pico) | 1.157 / 1.284,5 pared (1.366,6 pico) |
| Decode B=10 alta especulacion | 3.494 puro / 3.713,6 pico | 4.148 puro / 4.264,4 pico |
| Decode alta concurrencia (B=24 / B=32) | limitado por VRAM a B=10 | 2.034-2.336 EN / 2.561,4 Coding (2.995,9 pico) |
| Decode alta concurrencia especulacion 97 % | no aplica | B=24 pico 6.999,4; B=32 pico 7.880,1 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de throughput y latencia.

## Requisitos de hardware

- VRAM del draft: 533,8 MB en FP8 (frente a 790,3 MB en BF16), un 32,5 % menos.
- VRAM total: depende del modelo principal Qwen4-35B-A3B; el escenario medido es una RTX 4090 de 48 GB.
- GPU recomendadas: RTX 4090 48 GB (escenario de referencia); A100 y H100 no documentadas en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 4090 de 48 GB, segun las mediciones del autor.
- Opciones de despliegue: SGLang con `--speculative-algorithm DFLASH`; el repositorio sglang-Qwen4-35B-A3B-4090 ofrece lanzamiento en un clic y autodeteccion de NVFP4 o FP8.
- Latencia: 7,97-8 ms por paso en alta especulacion B=1; 18,20-20,2 ms por paso en B=10.
- Throughput: hasta 7.880,1 tok/s de pico en B=32 con NVFP4 y 97 % de especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso |
|---|---:|---|---|---|---|
| yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8 | 395,2 M | sliding_window 2048 | safetensors FP8 | Apache 2.0 | Draft de speculative decoding |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | sliding_window 2048 | safetensors BF16 | no disponible | Draft de speculative decoding (origen) |
| Qwen4-35B-A3B-FP8 | 35B (A3B) | no disponible | FP8 | no disponible | Modelo principal |
| Qwen4-35B-A3B-NVFP4 | 35B (A3B) | no disponible | NVFP4 | no disponible | Modelo principal |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros drafts de decodificación especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse de forma autónoma, requiere un modelo principal Qwen4-35B-A3B compatible.
- Dependencia estricta de SGLang y del algoritmo DFLASH; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio.
- La ventana deslizante del draft es de 2048 tokens; contextos mas largos dependen del modelo principal.
- Idiomas soportados no documentados.
- Las mediciones de rendimiento provienen del autor y de un unico escenario de hardware (RTX 4090 48 GB); no se han verificado de forma independiente.
- No hay benchmarks de calidad publicados; la similitud coseno de 0,99966 es una metrica de fidelidad de pesos, no de capacidad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; heredados en su caso del modelo principal.
- Uso comercial permitido por Apache 2.0, pero sujeto a las condiciones del modelo principal y del codigo SGLang.
- Modelo con 128 descargas y 0 likes en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8
- ModelScope: https://modelscope.cn/models/yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8
- Modelo base en Hugging Face: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base en ModelScope: https://modelscope.cn/models/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de despliegue: https://github.com/yhfgyyf/sglang-Qwen4-35B-A3B-4090
