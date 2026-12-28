# shima-ai/Tamaki-3B-Preview-INT4

## Resumen

Tamaki-3B v1.0 INT4 es la variante cuantizada en 4 bits (NF4 con double quantization y computo en BF16 mediante `bitsandbytes`) del modelo de razonamiento de pesos abiertos Tamaki-3B v1.0, desarrollado por Shima AI. Se construye a partir de Nanbeige/Nanbeige4.3-3B y su aportacion principal es una compresion de 4,4x de la cache KV: pasa de 24,75 GiB a 5,68 GiB en `q4_0` con 512K de contexto, mediante atencion con ventana deslizante hibrida (W=4096, S=256), comparticion de KV entre bucles y destilacion on-policy anti-colapso.

El modelo esta pensado para cargas de razonamiento y contexto largo en hardware de consumo: segun el autor, la inferencia completa en BF16 a 128K cabe en una unica RTX 5060 Ti de 16 GB con un pico de 13,26 GiB de VRAM. La variante INT4 ocupa 3,43 GiB en disco y unos 3,47 GiB en VRAM, por lo que reduce aun mas la barrera de entrada para despliegue local, a costa de una degradacion apreciable en benchmarks de razonamiento respecto al modelo base.

La ficha corresponde a la version Preview-INT4 (actualizada el 28 de diciembre de 2026), con licencia Apache-2.0 y soporte declarado para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas logicas en bucle (44 capas logicas), atencion con ventana deslizante hibrida (W=4096, S=256) y comparticion de KV entre bucles (`10G_loopshare_8KV`) |
| Parametros totales | 3B (etiqueta de parametros sin verificar; el modelo base es de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512K segun la configuracion de cache KV; evaluado en RULER a 32K, 64K y 128K; AIME re-testado a 128K |
| Tipos de cuantizacion | INT4 / NF4 double-quant con computo BF16 (`bitsandbytes`) |
| Idiomas soportados | Ingles y chino (tags de la model card: en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con codigo personalizado (`trust_remote_code=True`); variantes adicionales BF16, FP8 y NVFP4 en repositorios separados |

## Arquitectura y entrenamiento

La arquitectura parte de Nanbeige4.3-3B, un transformer de 44 capas logicas con 8 cabezas de KV, y aplica una compresion agresiva de la cache KV denominada `10G_loopshare_8KV`: 10 ranuras globales unicas (indices `[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`), 23 ranuras deslizantes (W=4096, S=256) y 11 ranuras compartidas entre bucles (Loop 1 toma prestadas las de Loop 0: 24<-2, 26<-4, 27<-5, 28<-6, 29<-7, 30<-8, 31<-9, 32<-10, 33<-11, 34<-12, 35<-13). El resultado es una cache de 5,68 GiB a 512K en `q4_0` frente a los 24,75 GiB del modelo base, una reduccion de 4,4x.

El entrenamiento se organizo en tres fases: destilacion offline y online desde un profesor Top-32 (etapas 1-2, produciendo S2v2 con 91,7% en RULER y formato JSON/XML valido 50/50); destilacion on-policy anti-colapso con 15M de tokens totales (Stage 3A v2, con Teacher Top-K Local Support Matching K=64, combinacion hibrida rKL/fKL con `fkl_weight=0.20`, `unclosed_weight=0.25` y Muon sin momento); y un ajuste final mediante LoRA-GRPO en BF16 sobre una unica RTX 5060 Ti de 16 GB (144 pasos, 6,01M de tokens de rollout, LoRA r=32 con alpha=64 y 47,9M de parametros entrenables, beta=0.03, G=8, B=4, longitud de secuencia 8208, pico de 14,1/16,3 GiB de VRAM).

## Capacidades

- Generacion de texto con modo de razonamiento extendido (thinking mode), con parametros recomendados `T=0.6`, `top_p=0.95`, `top_k=20`.
- Razonamiento de multiples pasos y trazas largas, orientado a problemas de estilo AIME y GPQA.
- Contexto largo real: evaluado con RULER en `multi_needle`, `var_tracking` y `frequent_key` hasta 128K.
- Salida estructurada en JSON y XML (validacion reportada del 50% en la etapa S2v2).
- Capacidad multilingue limitada a ingles y chino; el prompt de ejemplo de la model card esta en ingles.
- Atencion con ventana deslizante y comparticion de KV entre bucles para reducir el coste de memoria en contextos largos.
- No hay evidencia en la informacion disponible de tool calling, function calling, soporte de agentes, vision o audio.

## Casos de uso

- Analisis de documentos extensos: el modelo sostiene 128K de contexto con un 95,6% global en RULER (43/45), adecuado para extraer y relacionar informacion en contratos, informes o codigo de gran tamano.
- Razonamiento matematico asistido: el modo thinking con presupuesto de hasta 48K tokens permite resolver problemas competitivos, aunque con truncamiento frecuente si el limite de salida es bajo.
- Inferencia local en GPU de consumo: con 3,47 GiB de VRAM en INT4 entra en tarjetas de 8 GB o menos, util para laboratorios, docencia y prototipos sin acceso a cluster.
- Servicio de chat multi-turno en ingles o chino: el chat template y la ventana larga permiten conversaciones persistentes con historial extenso sin reentrenar.
- Generacion estructurada de datos en JSON/XML: util en pipelines internos que requieran respuestas con esquema fijo, siempre verificando la validacion.
- Investigacion sobre compresion de cache KV: el modelo sirve como referencia reproducible de atencion deslizante hibrida y comparticion de KV entre bucles.
- Despliegue en servidores con limite de memoria: la reduccion 4,4x de la cache frente al modelo base permite servir lotes mayores en la misma GPU.

## Benchmarks y rendimiento

Datos publicados para Tamaki-3B v1.0 con think mode (`T=0.6`, `top_p=0.95`, `top_k=20`), con limites estrictos de generacion (GPQA-198 a 16K, AIME-30 a 48K). Las cifras de la variante INT4 como tal no se publican de forma separada en la informacion disponible.

| Modelo | Parametros | KV a 512K (`q4_0`) | GPQA-Diamond | AIME 2026 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| Spark X2.6-4B | 4B | no disponible | 77,10% | 89,30% |
| MiniCPM5-2B | 2B | no disponible | 70,20% | 86,50% |
| Qwen3-4B-Thinking-2507 | 4B | no disponible | 65,80% | 81,30% (AIME25) |
| LFM3-1.7B | 1,7B | no disponible | 63,37% | 68,33% |
| Tamaki-3B v1.0 (raw, capped) | 3B | 5,68 GiB (10G) | 57,07% (113/198 a 16K) | 33,33% (10/30 a 48K) |
| Tamaki-3B v1.0 (finished only) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc.) | 66,67% (10/15; 50,0% trunc.) |

Progresion RULER (multi_needle, var_tracking, frequent_key), con error estandar binomial:

| Version | 32K | 64K | 128K | Global |
|---|---:|---:|---:|---:|
| Preview (S1 step_1600) | no disponible | no disponible | 58,3% +/- 14,2% (7/12) | 58,3% +/- 14,2% |
| S2v2 (online distill) | 100,0% +/- 0,0% (6/6) | 83,3% +/- 15,2% (5/6) | 100,0% +/- 0,0% (6/6) | 94,4% +/- 5,4% |
| S3v2 12M (step_0000458) | 100,0% +/- 0,0% (15/15) | 80,0% +/- 10,3% (12/15) | no disponible | 90,0% +/- 5,5% |
| Tamaki-3B v1.0 | 100,0% +/- 0,0% (15/15) | 86,7% +/- 8,8% (13/15) | 100,0% +/- 0,0% (15/15) | 95,6% +/- 3,1% |

Nota del autor sobre AIME a 128K: de 7 elementos truncados re-testados, 1 (indice 5) se resuelve en 4.001 tokens (11/30 = 36,67%); 0/6 trazas mas alla de 48K recuperaron la respuesta correcta.

Velocidad de decodificacion local en BF16 sobre RTX 5060 Ti 16 GB (512 prompt + 256 generados):

| Batch | Tokens/s | VRAM |
|---|---:|---:|
| B=1 | 26,8 | 8,37 GiB |
| B=4 | 93,7 | 10,08 GiB |
| B=8 | 163,6 | 12,39 GiB |

## Requisitos de hardware

- VRAM en INT4: 3,47 GiB segun el autor (3,43 GiB en disco); cabe en GPUs de consumo de 4 GB o mas, aunque el contexto largo anade memoria adicional de cache.
- VRAM en BF16: pico de 13,26 GiB a 128K con batch 1; 8,37 GiB a B=1 con 512+256 tokens, 10,08 GiB a B=4 y 12,39 GiB a B=8.
- GPU recomendadas: RTX 5060 Ti de 16 GB para la variante BF16 completa; cualquier GPU consumer de 8 GB o mas para INT4 con contextos moderados; A100/H100 para servir en lotes grandes o con contextos muy largos.
- Despliegue: paquete `transformers` mas `bitsandbytes` y `accelerate`, con `trust_remote_code=True`. No se mencionan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Entrenamiento: LoRA-GRPO en BF16 cabe en una unica RTX 5060 Ti de 16 GB (pico de 14,1/16,3 GiB), con rank 32 y 47,9M de parametros entrenables.
- Latencia y throughput: solo documentados en BF16 sobre RTX 5060 Ti; no hay cifras para INT4 en la informacion disponible.

## Comparativa con modelos similares

| Aspecto | Tamaki-3B v1.0 | Nanbeige4.3-3B | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| Parametros | 3B | 3B | 4B |
| Cache KV a 512K (`q4_0`) | 5,68 GiB | 24,75 GiB | no disponible |
| GPQA-Diamond | 57,07% raw / 69,53% finished only | 89,40% | 65,80% |
| AIME 2026 | 33,33% (48K) | 95,08% | 81,30% (AIME25) |
| Licencia | Apache-2.0 | no disponible en la informacion | no disponible en la informacion |
| Variantes cuantizadas | BF16, FP8, INT4, NVFP4 | no disponible | no disponible |

Frente al modelo base Nanbeige4.3-3B, Tamaki sacrifica puntuacion en GPQA y AIME a cambio de una cache KV 4,4x menor y de un modo de contexto largo verificado con RULER. Frente a Qwen3-4B-Thinking-2507 (4B), las cifras de GPQA finished-only son competitivas, pero las de AIME quedan por debajo.

## Limitaciones y advertencias

- Degradacion notable en razonamiento frente a la base: GPQA-Diamond cae de 89,40% a 57,07% en modo raw con caps estrictos, y AIME 2026 de 95,08% a 33,33%.
- Truncamiento frecuente de trazas de razonamiento: 35,4% de truncamiento en GPQA y 50,0% en AIME con los limites publicados; las cifras finished-only excluyen esos casos y no deben compararse directamente con las del modelo base.
- Los benchmarks publicados corresponden a la variante BF16 de Tamaki-3B v1.0, no a esta cuantizacion INT4; no hay datos de evaluacion especificos de la version NF4.
- La cuantizacion en 4 bits con `bitsandbytes` puede introducir errores adicionales respecto a BF16, especialmente en contexto largo y salidas estructuradas.
- Idiomas limitados a ingles y chino; no hay soporte verificado en castellano ni en otras lenguas.
- Riesgo de alucinacion y trazas incompletas en problemas de razonamiento complejo, con dependencia fuerte del presupuesto de generacion.
- Requiere `bitsandbytes` y `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- La licencia Apache-2.0 permite uso comercial, pero procede revisar las condiciones del modelo base Nanbeige4.3-3B, cuyo regimen de licencia no figura en la informacion disponible.
- Modelo en estado Preview con muy baja traccion (11 descargas, 0 me gusta) en el momento del analisis; es esperable que cambie sin aviso.

## Enlaces

- Hugging Face (INT4): https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Modelo base BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Referencia comparativa: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
