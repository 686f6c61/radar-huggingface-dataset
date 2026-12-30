# voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw-Step0-PTQ

## Resumen

DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw-Step0-PTQ es un checkpoint cuantizado de forma independiente ("standalone") del modelo base DeepSeek-V4.1-Flash-1214, publicado por el usuario voipmonitor. Se trata de una cuantizacion post-entrenamiento (PTQ) en su paso 0, previa a la etapa de adaptacion cuantizada (QAD), con una tasa efectiva de 2,45 bits por peso y un formato propietario llamado BVT v4 (variante HYB-E4M3, layout híbrido n32k64 con escalas FP8 E4M3).

El proposito del checkpoint es servir de punto de partida "FLARE-ready": incluye contratos de codec, tablas de consulta canonicas y recibos de auditoria en FP64 para verificar la fidelidad respecto al modelo original. El autor publica tambien un checkpoint acompanante tras 1024 pasos de QAD para comparar.

Su relevancia es tecnica: documenta de forma exhaustiva la reproducibilidad de una cuantizacion agresiva de 2,45 bpw sobre un modelo de la familia DeepSeek V4.1, con una ocupacion declarada de 77,52 GiB por GPU en configuracion TP=2 para la parte MoE enrutada. El repositorio ocupa 388,0 GB y no dispone aun de descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la referencia a "routed MoE" TP=2 en la model card); el modelo base es deepseek_v41 |
| Parametros totales | No disponible (la model card indica que el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BVT v4 HYB-E4M3 a 2,4500 bpw efectivos; menu de tasas {R200, R250, R300, R350, R400}, con 0% en R150 |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | safetensors (repo de 388,0 GB) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo DeepSeek-V4.1-Flash-1214 y aplica un esquema de cuantizacion denominado BVT v4 con formato interno `bvt_v4_n32k64` y layout de tiles `hyb_n32k64`, empleando un codec de pares E4M3 (`bvt_pair_e4m3_v1`), modo de signo `hash_msb_d2` y factor de escala `sfb=127`. La tabla de consulta canonica es `P1_8K_D2`, con 4096 entradas e4m3x2 (8 KiB de SMEM) y SHA-256 `40a28527...`. El calendario de tasas por capa es `rate_s_bits=[11, 11, 11, 10, 9, 8]`, lo que da lugar a los 2,4500 bpw medios.

La calibracion se realizo con el corpus `EidoCal-PTQ v1.1.1+` (commit `44214fd6f54c`), con mezcla `mix_E` de proporcion 55/20/25 y 1.046.313 tokens no de pad. Este checkpoint es el paso 0 (solo PTQ); el autor publica aparte el checkpoint tras 1024 pasos de QAD. En la etapa QAD se desconecto el gradiente de `compress_kv` (`compress_kv_grad: false`). El stack compatible verificado es `eidonix-ai/flashinfer@6472259b` (dev/v4, v33) junto con `eidonix-ai/flare-recipes@fcb26b4` (dev/v4, con `detect_bvt_checkpoint` PASS).

## Capacidades

- Generacion de texto en el modelo base (DeepSeek-V4.1-Flash-1214), sujeta a la fidelidad de la cuantizacion.
- Modo de razonamiento: los recibos de auditoria incluyen el split `ASST_THINK`, lo que indica existencia de contenido de "thinking" (etiquetas think) en el modelo base.
- Capacidad multimodal visual: el split `ASST_VIS` sugiere entradas o respuestas visuales, con KL Top-1 de 0,01036 en Step-0 PTQ.
- Los recibos cubren tambien `ALL_ASSISTANT`, `ref_1214` con ventanas 16x2K y 8x8K, y un conjunto OOD (`ood_val_16x2K` de texto crudo).
- Tool calling, agentes, capacidades multilingues y otras funciones especiales: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de fidelidad de cuantizacion: usar los recibos de KL y FlipRegret incluidos para medir la degradacion frente al modelo original antes de integrar el checkpoint en produccion.
- Servicio de inferencia a bajo coste en GPU: el formato de 2,45 bpw permite desplegar el modelo en menos memoria que el checkpoint original, con una ocupacion declarada de 77,52 GiB por GPU en TP=2 para la parte MoE enrutada.
- Preparacion de pipelines QAD: este checkpoint de Step-0 PTQ sirve como punto de partida para continuar el entrenamiento cuantizado y comparar contra el checkpoint post-QAD de 1024 pasos.
- Integracion con FlashInfer: el stack compatible verificado (`eidonix-ai/flashinfer@6472259b`) permite emplear kernels optimizados del ecosistema FLARE para servir el modelo en entornos de investigacion.
- Auditoria reproducible de cuantizaciones: los contratos de codec, LUT y corpus de calibracion permiten reproducir la linea base y verificar hashes.
- Analisis de robustez OOD: el split `ood_val_16x2K` con KL 0,04383 y Top-1 94,78% sirve para estudiar el comportamiento del modelo cuantizado sobre texto fuera de distribucion.
- Experimentacion con razonamiento y contenido visual: los splits `ASST_THINK` y `ASST_VIS` permiten comparar la calidad de la cuantizacion en tareas de razonamiento y vision.

## Benchmarks y rendimiento

Los recibos de auditoria en FP64 (`audit_diag_runA_245_noR150.json`, vocabulario de 129.280) comparan la fidelidad frente al modelo de referencia:

| Split | Step-0 PTQ KL (Top-1) | Post-QAD s1024 KL (Top-1) | Post-QAD KL_rev / FlipRegret |
|---|---:|---:|---:|
| ref_1214 16x2K (all) | 0,13141 (88,07%) | 0,09556 (89,15%) | 0,10593 / 0,09778 |
| ref_1214 8x8K (all) | 0,12083 (89,08%) | 0,08376 (90,01%) | 0,09610 / 0,09020 |
| ref_1214 ALL_ASSISTANT | 0,01544 (95,66%) | 0,01092 (96,49%) | 0,01114 / 0,00935 |
| ref_1214 ASST_THINK | 0,01645 (95,24%) | 0,01155 (96,20%) | 0,01173 / 0,00966 |
| ref_1214 ASST_VIS | 0,01036 (97,73%) | 0,00775 (97,96%) | 0,00817 / 0,00781 |
| ood_val_16x2K (raw text) | 0,04383 (94,78%) | 0,03511 (95,55%) | 0,03848 / 0,03011 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores corresponden a la fidelidad de la cuantizacion respecto al modelo de referencia, no a tareas de evaluacion.

## Requisitos de hardware

- VRAM estimada: no se puede calcular a partir del dato de parametros porque no esta verificado. La model card indica 77,52 GiB por GPU en TP=2 para la parte MoE enrutada.
- El repositorio completo ocupa 388,0 GB, por lo que el almacenamiento necesario para descargarlo supera esa cifra.
- GPUs recomendadas: no disponibles. Con 77,52 GiB por GPU en TP=2 se requiere hardware de centro de datos con suficiente memoria (A100 80 GB, H100 80 GB o superior), pero no se confirma en la informacion.
- GPU de consumo (RTX 4090 y similares): no disponibles datos de encaje.
- Opciones de despliegue: el stack compatible verificado es eidonix-ai/flashinfer con el formato BVT v4; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tasa de cuantizacion | Estado de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw-Step0-PTQ (este) | 2,4500 bpw | Step-0 PTQ (pre-QAD) | other | HF, safetensors, 388 GB, 0 descargas |
| DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw | 2,4500 bpw | Post-QAD (paso 1024) | other | HF, checkpoint acompanante |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | Modelo base sin cuantizar | No disponible | HF |

No se dispone de datos para comparar parametros, contexto ni rendimiento entre estas variantes mas alla de los recibos de KL ya mostrados.

## Limitaciones y advertencias

- La cuantizacion a 2,45 bpw introduce degradacion respecto al modelo original: en Step-0 PTQ se observa KL Top-1 de 0,13141 en 16x2K y 0,12083 en 8x8K, con Top-1 de 88,07% y 89,08% respectivamente, frente a 95,66% en `ALL_ASSISTANT`.
- El checkpoint es solo PTQ (Step-0); el propio autor publica una version post-QAD con mejores cifras, por lo que este paso puede ser insuficiente para produccion sin continuar el entrenamiento QAD.
- Licencia `other`: no se especifican los terminos de uso comercial; hay que revisar el documento de licencia del autor.
- Modelo base de terceros (deepseek-ai): pueden aplicar restricciones adicionales de la licencia original.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de pesos; afecta a la planificacion de memoria y costes.
- No se documentan idiomas soportados ni limitacion de contexto.
- No se proporcionan benchmarks de tareas; los recibos son metricas de fidelidad de cuantizacion, no de calidad funcional.
- Riesgo de alucinacion, sesgos conocidos y caveats de produccion: no disponibles en la informacion proporcionada.
- Requiere un stack especifico de kernels (FlashInfer dev/v4 y FLARE) que puede no estar soportado por herramientas de inferencia estandar.
- Repositorio sin descargas ni likes: puede no estar validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw-Step0-PTQ
- Checkpoint acompanante (Post-QAD): https://huggingface.co/voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-E4M3-2.45bpw
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214
- Stack de inferencia compatible: eidonix-ai/flashinfer (commit 6472259b), eidonix-ai/flare-recipes (commit fcb26b4)
