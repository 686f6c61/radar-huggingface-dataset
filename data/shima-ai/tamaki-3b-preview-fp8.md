# shima-ai/Tamaki-3B-Preview-FP8

## Resumen

Tamaki-3B v1.0 es un modelo de razonamiento de pesos abiertos desarrollado por Shima AI, derivado de `Nanbeige/Nanbeige4.3-3B`. Su principal aportacion tecnica es la compresion de la cache KV de un modelo con 44 capas logicas en bucle: pasa de 24,75 GiB a 5,68 GiB en `q4_0` con contexto de 512K, una reduccion de 4,4x, mediante atencion hibrida de ventana deslizante (`W=4096, S=256`), comparticion de KV entre bucles y destilacion on-policy anti-colapso combinada con LoRA-GRPO.

La variante documentada aqui, `Tamaki-3B-Preview-FP8`, es un cuantizado solo de pesos en FP8 E4M3FN por fila mediante `torchao` (`Float8WeightOnlyConfig`), con 4,85 GiB en disco y aproximadamente 5,23 GiB de VRAM. Requiere `torchao` y `trust_remote_code`. El modelo base en BF16 y las evaluaciones completas viven en `shima-ai/Tamaki-3B`.

Es relevante ahora porque habilita inferencia de contexto largo (128K en BF16 completo) y entrenamiento con GRPO en una unica GPU de consumo de 16 GB, lo que reduce de forma sustancial la barrera de hardware para modelos de razonamiento con ventanas de contexto extensas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 44 capas logicas en bucle, atencion hibrida de ventana deslizante (`W=4096, S=256`), comparticion de KV entre bucles y 10 slots globales (`10G_loopshare_8KV`) |
| Parametros totales | 4.170.589.184 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512K en la configuracion de cache KV documentada; evaluaciones RULER exactas hasta 128K |
| Tipos de cuantizacion | FP8 E4M3FN solo de pesos por fila (`torchao`); variantes adicionales del proyecto: BF16, INT4, NVFP4; cache KV en `q4_0` |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo de 10,4 GB), con `custom_code` y `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo parte de `Nanbeige/Nanbeige4.3-3B` y reorganiza su cache KV. Mantiene 8 cabezas de KV y reduce los slots globales de 44 a 10 (indices `[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`), anade 23 slots de ventana deslizante con `W=4096, S=256` y comparte 11 slots entre bucles (`Loop 1 <- Loop 0`: 24<-2, 26<-4, 27<-5, 28<-6, 29<-7, 30<-8, 31<-9, 32<-10, 33<-11, 34<-12, 35<-13). El resultado es una cache de 5,68 GiB a 512K frente a los 24,75 GiB del modelo base.

El entrenamiento se estructuro en tres fases. Las etapas 1-2 combinan destilacion offline con cache de profesor Top-32 y destilacion online en A100, produciendo `S2v2` (RULER 91,7%). La etapa 3A v2 aplica destilacion on-policy sobre 15M de tokens con receta anti-colapso: coincidencia de soporte local Top-K del profesor (`K=64`), combinacion de rKL/fKL (`fkl_weight=0.20`), `trunc_weight=0.0`, `unclosed_weight=0.25`, enmascarado de cola por repeticion y Muon sin momento (`adjust_lr_fn="match_rms_adamw"`). La fase 3B ejecuta LoRA-GRPO en BF16 sobre una RTX 5060 Ti de 16 GB durante 144 pasos y 6,01M de tokens de rollout, con LoRA de rango 32 (`r=32, alpha=64`, 47,9M parametros entrenables, `beta=0.03`, `G=8`, `B=4`, longitud de secuencia 8208), con pico de 14,1/16,3 GiB de VRAM.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento habilitado mediante etiquetas think.
- Razonamiento matemático y de dominio cientifico (evaluado en GPQA-Diamond y AIME 2026).
- Contexto largo: evaluaciones RULER exactas en 32K, 64K y 128K sobre `multi_needle`, `var_tracking` y `frequent_key`.
- Capacidad de seguir trayectorias de razonamiento extensas con presupuestos de tokens variables (hasta 48K y 128K en las pruebas publicadas).
- Generacion multilingue limitada a ingles y chino.
- Compatibilidad con el pipeline `text-generation` de `transformers`, con `apply_chat_template` y parametros de muestreo recomendados (`temperature=0.6`, `top_p=0.95`, `top_k=20`).
- No se documentan capacidades de vision, audio, tool calling ni uso como agente en la informacion disponible.

## Casos de uso

- Inferencia de contexto largo en GPU de consumo: con 5,68 GiB de cache KV a 512K y FP8, el modelo permite procesar documentos extensos (analisis de contratos, resumenes de libros tecnicos) en tarjetas de 16 GB, algo inviable con la cache original de 24,75 GiB.
- Razonamiento cientifico en entornos de investigacion con presupuesto de hardware limitado: el modelo puede ejecutar tareas tipo GPQA con cadenas de razonamiento de hasta 16K tokens en una unica RTX 5060 Ti.
- Evaluacion de tecnicas de compresion de cache KV: serve como referencia reproducible para estudiar atencion de ventana deslizante, comparticion entre bucles y destilacion on-policy, dado que publica progresiones RULER por etapa.
- Generacion de texto en ingles y chino en aplicaciones chat: el modelo soporta el template de chat de `transformers` y responde a mensajes multi-turno; es util en asistentes bilingues internos.
- Prototipado de entrenamiento con RL en hardware de consumo: la receta LoRA-GRPO documentada (rango 32, pico 14,1 GiB) sirve como plantilla para ajustar modelos de 3-4B en una sola GPU.
- Investigacion sobre truncamiento y colapso en razonamiento largo: los datos de GPQA (35,4% de truncamiento) y AIME (50,0% de truncamiento) permiten estudiar fallos de presupuesto de tokens y recuperacion a 128K.
- Despliegue de bajo coste para evaluaciones internas: con 12 descargas registradas y licencia Apache-2.0, encaja en entornos de pruebas donde se necesita un modelo de razonamiento pequeno y cuantizado sin coste de licencia.

## Benchmarks y rendimiento

Datos de la model card del autor. Las puntuaciones base provienen de las model cards oficiales de `Nanbeige/Nanbeige4.3-3B` y `Qwen/Qwen3-4B-Thinking-2507`, con presupuestos completos de thinking; Tamaki usa `T=0.6`, `top_p=0.95`, `top_k=20` y topes estrictos (GPQA-198 a 16K, AIME-30 a 48K).

| Modelo | Parametros | KV @ 512K (`q4_0`) | GPQA-Diamond | AIME 2026 |
|---|---:|---:|---:|---:|
| `Nanbeige4.3-3B` (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| `Spark X2.6-4B` | 4B | no disponible | 77,10% | 89,30% |
| `MiniCPM5-2B` | 2B | no disponible | 70,20% | 86,50% |
| `Qwen3-4B-Thinking-2507` | 4B | no disponible | 65,80% | 81,30% (AIME25) |
| `LFM3-1.7B` | 1,7B | no disponible | 63,37% | 68,33% |
| `Tamaki-3B v1.0` (raw, con topes) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) |
| `Tamaki-3B v1.0` (solo completados) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc.) | 66,67% (10/15; 50,0% trunc.) |

Nota del autor: en un seguimiento parcial de AIME a 128K sobre 7 elementos truncados, 1 elemento (`idx=5`) se resolvio en 4001 tokens (11/30 = 36,67%); ninguno de los 6 restantes con trazas por encima de 48K recupero la respuesta correcta.

RULER exacto (tres tareas: `multi_needle`, `var_tracking`, `frequent_key`; error estandar binomial indicado como `± std`):

| Version | 32K | 64K | 128K | Global |
|---|---:|---:|---:|---:|
| Preview (`S1 step_1600`) | no disponible | no disponible | 58,3% ± 14,2% (7/12) | 58,3% ± 14,2% (7/12) |
| `S2v2` (destilacion online) | 100,0% ± 0,0% (6/6) | 83,3% ± 15,2% (5/6) | 100,0% ± 0,0% (6/6) | 94,4% ± 5,4% (17/18) |
| `S3v2 12M` (`step_0000458`) | 100,0% ± 0,0% (15/15) | 80,0% ± 10,3% (12/15) | no disponible | 90,0% ± 5,5% (27/30) |
| `Tamaki-3B v1.0` | 100,0% ± 0,0% (15/15) | 86,7% ± 8,8% (13/15) | 100,0% ± 0,0% (15/15) | 95,6% ± 3,1% (43/45) |

Velocidad de decodificacion local en RTX 5060 Ti 16 GB en BF16 (`512p+256g`):

| Batch | Velocidad | VRAM |
|---:|---:|---:|
| B=1 | 26,8 tok/s | 8,37 GiB |
| B=4 | 93,7 tok/s | 10,08 GiB |
| B=8 | 163,6 tok/s | 12,39 GiB |

## Requisitos de hardware

- Variante FP8: 4,85 GiB en disco y 5,23 GiB de VRAM para los pesos cuantizados con `detached torchao Float8WeightOnlyConfig`; a esto hay que anadir la cache KV (5,68 GiB en `q4_0` a 512K) y el acti­vado de inferencia, por lo que un contexto de 128K-512K requiere margen adicional.
- BF16 a 128K: pico de 13,26 GiB en una RTX 5060 Ti de 16 GB con B=1.
- Entrenamiento LoRA-GRPO documentado: pico de 14,1/16,3 GiB en una unica RTX 5060 Ti de 16 GB (144 pasos, `r=32, alpha=64`).
- GPU recomendadas: RTX 5060 Ti 16 GB u otras consumer con 16 GB o mas de VRAM para inferencia de contexto largo; A100 se uso en la etapa 2 de destilacion online.
- Opciones de despliegue: `transformers` con `torchao` (`trust_remote_code=True`) es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento medido en BF16 con RTX 5060 Ti: 26,8 tok/s a B=1, 93,7 tok/s a B=4 y 163,6 tok/s a B=8. No hay datos de latencia para la variante FP8 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV @ 512K (`q4_0`) | GPQA-Diamond | AIME 2026 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| `Nanbeige4.3-3B` (base) | 3B | no disponible | 24,75 GiB | 89,40% | 95,08% | no disponible en la info | Hugging Face |
| `Tamaki-3B v1.0` (raw, con topes) | 3B | Hasta 512K en diseno; RULER a 128K | 5,68 GiB | 57,07% | 33,33% | Apache-2.0 | Hugging Face (BF16, FP8, INT4, NVFP4) |
| `Qwen3-4B-Thinking-2507` | 4B | no disponible | no disponible | 65,80% | 81,30% (AIME25) | no disponible en la info | Hugging Face |
| `Spark X2.6-4B` | 4B | no disponible | no disponible | 77,10% | 89,30% | no disponible en la info | no disponible |
| `MiniCPM5-2B` | 2B | no disponible | no disponible | 70,20% | 86,50% | no disponible en la info | no disponible |

La comparativa esta limitada a los datos de la model card: solo se conoce la cache KV del modelo base y de Tamaki, y los presupuestos de razonamiento no son equivalentes entre filas (Tamaki usa topes estrictos y el modelo base, presupuesto completo).

## Limitaciones y advertencias

- Caida de rendimiento de razonamiento: con topes estrictos, Tamaki obtiene 57,07% en GPQA-Diamond y 33,33% en AIME 2026, muy por debajo del modelo base (89,40% y 95,08%). Incluso considerando solo las respuestas completadas, la brecha es notable (69,53% y 66,67%).
- Truncamiento frecuente: 35,4% en GPQA-198 a 16K y 50,0% en AIME-30 a 48K, lo que indica que el modelo suele agotar el presupuesto de tokens antes de cerrar la respuesta.
- Recuperacion a 128K limitada en AIME: solo 1 de 7 elementos truncados se resolvio al ampliar el contexto, y ninguno de los 6 con trazas superiores a 48K.
- Idiomas: solo ingles y chino; no se documenta rendimiento en castellano ni en otras lenguas.
- Dependencias de ejecucion: requiere `torchao` para la variante FP8 y `trust_remote_code=True`, con `custom_code` en el repo, lo que implica revisar el codigo remoto antes de ejecutarlo en produccion.
- Licencia Apache-2.0: permite uso comercial sin restricciones documentadas en la informacion disponible, pero debe conservarse el aviso de licencia y el modelo base tiene su propia licencia no indicada en la informacion recibida.
- Riesgo de alucinacion no cuantificado: no se publican tasas de error factual ni evaluaciones de seguridad, por lo que conviene validar salidas antes de usarlas en produccion.
- Adopcion minima: 12 descargas y 0 likes en el Hub en el momento de la consulta, lo que limita la evidencia de terceros sobre robustez y mantenimiento.
- Longitud de contexto: los 512K de la cache KV son una propiedad de diseno; no se ha evaluado RULER a 512K, solo hasta 128K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-Preview-FP8
- Modelo base BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo origen (Nanbeige): https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Comparativo Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada.
