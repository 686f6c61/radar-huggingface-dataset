# voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-INT8-PoC-2.52bpw

## Resumen

DeepSeek-V4.1-Flash-1214 BVT HYB-INT8 (PoC) 2.52 bpw es una cuantizacion experimental, publicada por el usuario voipmonitor, del checkpoint multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo nuevo: es una prueba de concepto (PoC) que empaqueta los pesos del modelo base a una tasa efectiva de 2,52 bits por peso (bpw) mediante un esquema propio denominado BVT HYB-INT8 (`bvt_pair_int8_v1`), con tablas de busqueda INT8 de 8 KiB, activaciones INT8 por token en las capas MoE y una permutacion SwiGLU dentro de TP2.

La relevancia de esta publicacion es de infraestructura mas que de modelado: demuestra que se puede mantener la calidad del modelo original (con un KL de 0,01097 frente a la referencia en el conjunto `ref_1214_clean` y un 96,57 % de Top-1) reduciendo la huella residente de las capas MoE a 79,73 GiB por GPU con tensor parallelism de 2, lo que en dos RTX PRO 6000 de 96 GB permite cargar el modelo y reservar 8,2 GiB para cache KV en VRAM pura (9.815.808 tokens).

El checkpoint se distribuye en safetensors, con licencia MIT heredada del modelo base, y esta orientado a despliegues sobre GPU Blackwell (SM120) con kernels CuTeDSL y el loader FLARE. Su naturaleza PoC, el tamano del repositorio (402 GB) y la falta de datos de idiomas o benchmarks estandar publicados obligan a tratarlo como material de investigacion reproducible, no como un artefacto listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el modelo base es DeepSeek-V4.1 y el checkpoint emplea capas MoE con cuantizacion hibrida INT8 (HYB-INT8, `hash_msb_d2`, `rate_s_bits = [11, 11, 11, 10, 9, 8]`) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible (arquitectura MoE confirmada, pero sin cifra publicada) |
| Longitud de contexto | No disponible como limite nominal; en la configuracion de prueba FLARE `gb202-tp2-dcp2` se reservaron 9.815.808 tokens de cache KV en 8,2 GiB |
| Tipos de cuantizacion | HYB-INT8 a 2,5200 bpw con LUT canonica unica de 8 KiB (`P1_INT8_8K_D2`, `b_k` en [0..127], RMS 33,41075522), activaciones INT8 por token en MoE, escalas de fila `unit_rms_fp16` y `lm_head` en FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tasa de bits residente | 2,5200 bpw exactos (0,00 bytes extra frente a BVT v4 HYB-E4M3 2.52) |
| Huella MoE residente | 79,734 GiB por GPU con TP=2 (159,47 GiB en total); 90,30 GiB por GPU cargados en vivo |
| Modo de pipeline | image-text-to-text (multimodal) |
| Hardware objetivo | SM120 (RTX PRO 6000 Blackwell), con kernels `dp4a.s32.s32` y `mma.sync.aligned.m16n8k32.s8` |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y lo somete a una cuantizacion post-entrenamiento hibrida. El esquema BVT HYB-INT8 sustituye la representacion E4M3 del lineal anterior por una unica tabla de busqueda INT8 canonica de 8 KiB compartida, combinada con activaciones INT8 por token en las capas MoE. Segun la model card, esta combinacion aporta +9,67 dB de SQNR en activaciones respecto a MXFP8 sin anadir bytes adicionales, y se ejecuta de forma nativa en SM120 mediante instrucciones `dp4a` y `mma.sync` con negacion SWAR segura y escalas de fila en FP16.

Sobre esa base se aplican dos optimizaciones sin coste en bytes ni en tiempo de ejecucion: una permutacion round-robin de SwiGLU en 9 bloques dentro de TP2 (`I_tp2 = 1152 = 9 x 128`) y una ponderacion en anillo con `h_per_row=1` basada en Output-Fisher. El proceso de cuantizacion incluye un ajuste de 1024 pasos (268,44 M de tokens) con el metodo QAD v2.1-Hybrid, ejecutado sobre 32 RTX PRO 6000 Blackwell con DP=2 y EP=16, planificacion WSD, `hmse` de 4,0 a 1,0/1,2, `source_norm_lr = 2e-6`, una Wave-2 en el paso 550 y un cooldown en BF16 en el paso 860, con una brecha de cuantizacion de escalas FP16 de 0,00000.

Los kernels de inferencia se implementaron en CuTeDSL puro para SM120 (34 de 34 cubins sin spill, 0 errores de memcheck, decodificacion persistente conectada) y se distribuyen en ramas especificas de flashinfer y flare-recipes. El paquete de investigacion, los recibos JSON y los scripts estan en el repositorio `eidonix-ai/bvt`, rama `feat/hyb-int8-poc`.

## Capacidades

- Generacion de texto conversacional multiturno, heredada del modelo base DeepSeek-V4.1-Flash-1214.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no verificadas de forma independiente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no declara idiomas soportados.
- Decodificacion especulativa o modos de pensamiento: no disponible.
- Ejecucion con tensor parallelism TP=2, expert parallelism EP=16 y data parallelism DP=2 segun la configuracion de referencia.
- Cache KV en VRAM pura de hasta 9.815.808 tokens en la configuracion de dos RTX PRO 6000 de 96 GB.

## Casos de uso

- Despliegue de inferencia multimodal de gran contexto en dos GPU: el checkpoint permite cargar el modelo completo en un nodo de 2x RTX PRO 6000 con 90,30 GiB por GPU y reservar 8,2 GiB para cache KV, habilitando sesiones de hasta casi 10 millones de tokens de cache en VRAM pura sin offload a CPU.
- Servicio de chat de larga duracion: con decodificacion concurrente verificada de 275,3 tok/s con C=1 hasta 1.440,5 tok/s con C=16 a 0K de contexto, el modelo es adecuado para backends de atencion conversacional con muchas sesiones simultaneas.
- Procesamiento de documentos extensos con imagen y texto: la ventana de cache KV verificada y el pipeline image-text-to-text permiten analizar informes, expedientes o manuales tecnicos con figuras en una sola pasada, sin fragmentar el contexto.
- Investigacion en cuantizacion de bajo bitrate: el paquete incluye recibos JSON, scripts y comparativas iso-bpw frente a BVT v4 HYB-E4M3 y BVT v3.3 PAIR8K, lo que lo convierte en una referencia reproducible para estudiar el impacto de HYB-INT8 con QAD v2.1 en calidad KL y Top-1.
- Evaluacion de kernels SM120 en produccion: las ramas de flashinfer y flare-recipes con 34 cubins sin spill y 0 errores de memcheck sirven para validar pipelines de inferencia Blackwell antes de adoptar el esquema en modelos mas grandes.
- Benchmarking de latencia de prefill y decode: los datos de prefill frio a 64K y 128K (33.072 a 33.391 tok/s) y de concurrencia a 32K permiten calibrar planificadores de carga y estimar costes por token en clusters con tensor parallelism.
- Base para destilacion o ajuste fino posterior: al conservar la relacion con deepseek-ai/DeepSeek-V4.1-Flash-1214 y una licencia MIT, el checkpoint puede servir como punto de partida para experimentos de recuperacion de calidad o para comparar tecnicas de cuantizacion sobre el mismo modelo.

## Benchmarks y rendimiento

La model card publica comparativas de calidad en FP64 con vocabulario completo (129.280) sobre los conjuntos `ref_1214_clean` (98K tokens, 47.578 tokens de asistente) y `ood_val_16_clean` (32.752 tokens de texto bruto), con `lm_head` en FP32 y `self-KL == 0.0` verificado. Las metricas son KL y DAG-KL (menor es mejor) y Top-1 (mayor es mejor).

| Checkpoint | bpw residente (MoE/GPU) | ALL_ASST KL / DAG (Top-1, fugas) | ASST_VIS KL / DAG (Top-1, fugas) | 2K KL (Top-1) | 8K KL (Top-1) | OOD-16 sin BOS (p64+) | OOD-16 BOS=0 vs MXFP4 nativo (Top-1) |
|---|---:|---|---|---|---|---|---|
| BVT HYB-INT8 (PoC) 2.52, QAD v2.1 S1024 (este repo) | 2,5200 (79,73 GiB) | 0,01097 / 0,02009 (96,57 %, 2 fugas) | 0,00798 / 0,01517 (98,05 %, 1 fuga) | 0,09482 (89,81 %) | 0,08972 (90,54 %) | 0,03590 (0,03182) | 0,03467 (95,90 %) |
| BVT HYB-INT8 (PoC) 2.52, prod600 S450 | 2,5200 (79,73 GiB) | 0,01133 / 0,02072 (96,51 %, 2 fugas) | 0,00836 / 0,01540 (98,12 %, 0 fugas) | 0,09968 (89,46 %) | 0,08911 (90,39 %) | 0,03665 (0,03239) | 0,03539 (95,79 %) |
| BVT HYB-INT8 (PoC) 2.52, Step-0 PTQ | 2,5200 (79,73 GiB) | 0,01357 / 0,02554 (96,14 %, 5 fugas) | 0,00993 / 0,01930 (97,95 %, 1 fuga) | 0,12395 (88,34 %) | 0,11496 (89,22 %) | 0,04206 (0,03699) | 0,03938 (95,61 %) |
| BVT v4 HYB-E4M3 2.52, Step-0 PTQ (base iso-bpw) | 2,5200 (79,73 GiB) | 0,01419 / 0,02638 (96,01 %, 6 fugas) | 0,01048 / 0,02174 (97,62 %, 1 fuga) | 0,12186 (88,68 %) | 0,11076 (89,60 %) | 0,04237 (0,03719) | 0,03878 (95,62 %) |
| BVT v4 HYB-E4M3 2.45, Run A (No-R150) QAD v1 S1024 | 2,4500 (77,52 GiB) | 0,01092 / 0,02027 (96,49 %, 3 fugas) | 0,00775 / 0,01557 (97,96 %, 2 fugas) | 0,09556 (89,15 %) | 0,08376 (90,01 %) | 0,03511 (0,03110) | 0,03325 (95,90 %) |
| BVT v3.3 PAIR8K 2.60, QAD S1024 (release en HF) | 2,6000 (82,27 GiB) | No publicado | No publicado | 0,09224 (89,12 %) | 0,08708 (89,44 %) | 0,03126 (calibracion sin BOS) | No disponible |

Rendimiento en vivo con FLARE `gb202-tp2-dcp2` (2x RTX PRO 6000 96 GB, mismas flags, 0 errores de servidor):

| Metrica | HF BVT v3.3 2.60 bpw | BVT HYB-INT8 (PoC) 2.52 bpw | Diferencia |
|---|---:|---:|---:|
| Pool de cache KV en VRAM pura | 4.310.784 tok (3,7 GiB) | 9.815.808 tok (8,2 GiB) | 2,28x (+5,50M KV) |
| Prefill frio 64K / 128K (tok/s cliente/servidor) | 31.770 / 31.944 · 31.676 / 31.805 | 33.195 / 33.391 · 33.072 / 33.219 | +4,4 % a +4,5 % |
| Tetris (testri.py R1/R2) AVG / MAX | 408,1 / 403,9 AVG · 603,1 / 580,4 MAX | 409,6 / 417,7 AVG · 586,9 / 595,5 MAX | +1,9 % AVG (-2,5 % con w=8 ms) |
| Decode concurrente C=1/4/8/16 a 0K | 269,8 / 600,6 / 975,5 / 1.428,5 | 275,3 / 624,5 / 1.011,6 / 1.440,5 | +0,8 % a +4,0 % |
| Decode concurrente C=1/4/8/16 a 32K | 252,5 / 822,1 / 992,2 / 1.439,7 | 259,5 / 638,8 / 1.154,0 / 1.457,1 | +1,2 % a +16,3 % |
| OOD-15 en vivo / ref_1214 8k_decode1 | 0,02582 (93,12 %) / 0,10360 | 0,02851 (93,65 %) / 0,09293 | +0,53 % Top-1 / -10,3 % KL |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: con TP=2, las capas MoE residentes ocupan 79,734 GiB por GPU (159,47 GiB totales); en ejecucion real con FLARE la carga medida es de 90,30 GiB por GPU sobre tarjetas de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB en configuracion de 2 unidades para TP=2 (arquitectura objetivo SM120). No hay datos de despliegue en A100, H100 u otras generaciones.
- Consumer GPU: no cabe en tarjetas de consumo actuales; el propio esquema de referencia requiere dos GPU de 96 GB para el modelo mas la cache KV.
- Opciones de despliegue: FLARE loader con las ramas `voipmonitor/flare-recipes@feat/hyb-int8-poc` y `voipmonitor/flashinfer@feat/hyb-int8-poc` (kernels CuTeDSL SM120, 34/34 cubins sin spill, 0 errores de memcheck, decodificacion persistente). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible; el formato BVT no es GGUF y depende de kernels especificos de SM120.
- Latencia y throughput: prefill frio de 33.072 a 33.391 tok/s a 128K y 64K respectivamente; decode de 275,3 tok/s con C=1 hasta 1.440,5 tok/s con C=16 a 0K, y de 259,5 a 1.457,1 tok/s a 32K, medidos en 2x RTX PRO 6000 con TP=2.
- Almacenamiento: el repositorio ocupa 402,0 GB, por lo que se necesita espacio en disco acorde al peso descargado, ademas de la distribucion entre GPU.

## Comparativa con modelos similares

| Modelo | Tipo | bpw / huella | Contexto de cache KV | Calidad de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BVT HYB-INT8 (PoC) 2.52 (este repo) | Cuantizacion del base | 2,5200 bpw, 79,73 GiB/GPU (TP=2) | 9.815.808 tokens en 8,2 GiB | ALL_ASST KL 0,01097, Top-1 96,57 % | MIT | HF, 0 descargas, 0 likes |
| BVT v4 HYB-E4M3 2.52 Step-0 PTQ | Cuantizacion iso-bpw | 2,5200 bpw, 79,73 GiB/GPU | No disponible | ALL_ASST KL 0,01419, Top-1 96,01 % | No disponible | Referencia interna del informe |
| BVT v4 HYB-E4M3 2.45 Run A QAD v1 S1024 | Cuantizacion a menor bpw | 2,4500 bpw, 77,52 GiB/GPU | No disponible | ALL_ASST KL 0,01092, Top-1 96,49 % | No disponible | Referencia interna del informe |
| BVT v3.3 PAIR8K 2.60 QAD S1024 | Release previa en HF | 2,6000 bpw, 82,27 GiB/GPU | 4.310.784 tokens en 3,7 GiB | 2K KL 0,09224, 8K KL 0,08708 | No disponible | Publicado en HF |

Frente al modelo base sin cuantizar (deepseek-ai/DeepSeek-V4.1-Flash-1214) no hay en la informacion proporcionada una comparativa directa de calidad en las mismas suites, por lo que la referencia de fidelidad es `ref_1214_clean`, usada como conjunto de referencia en las mediciones KL.

## Limitaciones y advertencias

- Naturaleza PoC: el propio autor lo etiqueta como prueba de concepto standalone; no hay garantia de estabilidad, soporte ni continuidad del formato de pesos BVT.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de terceros.
- Dependencia de hardware: los kernels CuTeDSL estan escritos para SM120 (Blackwell) y dependen de `dp4a` y `mma.sync.aligned.m16n8k32.s8`; no hay datos de compatibilidad con otras arquitecturas.
- Despliegue no estandar: no se documenta soporte en vLLM, llama.cpp, Ollama o TGI; usar FLARE y las ramas de flashinfer y flare-recipes es obligatorio segun la model card.
- Idiomas no declarados: no hay lista de idiomas soportados, por lo que la cobertura multilingue debe validarse antes de usarlo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion para esta cuantizacion; como toda cuantizacion de bajo bitrate, la fidelidad puede degradarse fuera de los conjuntos evaluados.
- Sesgos: no hay informacion sobre sesgos del checkpoint ni del modelo base en la documentacion disponible.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion, pero hereda cualquier condicion del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, que debe revisarse por separado.
- Modo QAD: la comparativa muestra que el checkpoint TIENE mejor desempeno que el esquema QAD v1 en Top-1 y DAG-KL en las suites publicadas, pero el texto de notas honestas de la model card queda truncado en la informacion disponible, por lo que puede haber caveats adicionales no recogidos aqui.
- Recalentamiento de metricas: los resultados KL se midieron con vocabulario completo y FP32 `lm_head` en un entorno de 16 GPU DP=1; los resultados en vivo con FLARE son de un nodo DP=2, TP=2 y no son extrapolables a otras configuraciones.
- Tamano de descarga: 402 GB de repositorio y 90,30 GiB por GPU cargados en vivo exigen una infraestructura que descarta su uso en estaciones de trabajo de una sola GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voipmonitor/DeepSeek-V4.1-Flash-1214-BVT-HYB-INT8-PoC-2.52bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Informe tecnico completo (HTML): https://www.voipmonitor.org/ds41-1214-bvt-hyb-int8-poc-report.html
- Paquete de investigacion y scripts (rama `feat/hyb-int8-poc`): https://github.com/eidonix-ai/bvt/tree/feat/hyb-int8-poc/experiments/hyb_int8_poc_ds41_252bpw
- Kernels SM120 y loader (flashinfer): https://github.com/voipmonitor/flashinfer/tree/feat/hyb-int8-poc
- Recetas de despliegue (flare-recipes): https://github.com/voipmonitor/flare-recipes/tree/feat/hyb-int8-poc
- Rama base de flashinfer (referencia): https://github.com/eidonix-ai/flashinfer/tree/dev/v4
- Rama base de flare-recipes (referencia): https://github.com/eidonix-ai/flare-recipes/tree/dev/v4
