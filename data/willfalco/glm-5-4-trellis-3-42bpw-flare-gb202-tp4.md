# willfalco/GLM-5.4-Trellis-3.42bpw-FLARE-gb202-tp4

## Resumen

GLM-5.4-Trellis-3.42bpw-FLARE-gb202-tp4 es una compilación cuantizada del modelo multimodal `zai-org/GLM-5.4-BF16` (arquitectura `GlmLoopForConditionalGeneration`), publicada por el usuario willfalco. Se trata de un paquete de despliegue precompilado para el motor Rust Flare (`flare run`) de `NVIDIA/hyperflare-inference`, con cuantización TrellisMX P8 híbrida a 3,42 bits por peso (bpw) sobre los expertos enrutados del bloque MoE y con la torre de visión de 24 capas conservada íntegramente en BF16.

El modelo físico declara 744.000 millones de parámetros y 78 capas físicas que, mediante bucle iterativo, producen 106 pasos efectivos. El objetivo concreto de esta compilación es ejecutar el modelo completo residente en VRAM sobre cuatro GPU Blackwell de 96 GiB (SM120, gb202), usando tensor parallelism de grado 4, junto con decodificación especulativa mediante la capa MTP 78 y caché KV en FP8 con RoPE en BF16.

Su relevancia radica en que todo el artefacto (cubins CuTeDSL de SM120 y 65 grafos CUDA autotuneados) queda sellado dentro del núcleo exportado, de modo que el modelo se sirve sobre el binario estándar de Flare sin parches de Python, FlashInfer o Rust. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (`GlmLoopForConditionalGeneration`): 78 capas fisicas, 106 pasos efectivos; MoE enrutado en `L3..L77`, 21 capas DSA con IndexShare y SWA-128 de doble banco |
| Parametros totales | 744.000 millones (fisicos), segun la model card |
| Parametros activos | No disponible |
| Longitud de contexto | 185.408 tokens de KV puramente en VRAM (FP8 + RoPE BF16) mas cache de prefijo en RAM anfitriona de 56,0 GiB (~251.000 tokens adicionales); maximo nativo no especificado |
| Tipos de cuantizacion | TrellisMX P8 hibrido `{k3=E2M1 pg=1,40, k4=E4M3}` a 3,421875 bpw, mas escalas UE8M0 sin perdida a 0,039 bpw (3,461 bpw efectivos); MTP L78 en k4; vision en BF16; proyecciones densas y `lm_head` en MXFP8 en linea; `embed_tokens` en RAM anfitriona |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | Nucleo de despliegue Flare precompilado (cubins CuTeDSL SM120 y grafos CUDA); no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia GLM-5.4 y usa una arquitectura de capas recurrentes en bucle: 78 capas fisicas procesadas de tal forma que generan 106 pasos efectivos, con SwiGLU sin tope (`uncapped silu`), 21 capas de atencion dispersa (DSA) con `IndexShare` y una ventana deslizante de 128 tokens implementada como doble banco (SWA-128). La capa MoE se despliega entre `L3` y `L77`. Los datos de entrenamiento del modelo original (tokens, composicion del dataset, uso de RLHF o DPO) no aparecen en la informacion disponible.

La cuantizacion de esta build aplica asignacion de bits por uso y matriz de Fisher (11.100 expertos/bloques en `k3` y 8.100 en `k4`) y GPTQ secuencial conjunto con doble ciclo de Hessiano sobre las capas loopadas `L26..L53`. La torre visual de 24 capas (`model.visual.*`) se conserva literalmente en BF16, con 1,22 GiB por GPU. La hoja de ruta de despliegue usa decodificacion especulativa con MTP capa 78, prefill por trozos de 4.096 tokens y concurrencia maxima de 12.

## Capacidades

- Generacion de texto multimodal: entrada de imagen y texto, salida de texto (`pipeline_tag: image-text-to-text`).
- Razonamiento en camadas en bucle: 106 pasos efectivos frente a 78 fisicos, lo que extiende la profundidad de computo sin aumentar el numero de pesos.
- Atencion de contexto largo con 21 capas DSA y ventana deslizante de 128 tokens, validada en suites de 8.192 y 32.768 posiciones.
- Decodificacion especulativa integrada (MTP capa 78) para reducir la latencia por token generado.
- Soporte de tool calling y function calling: la model card reporta una comprobacion funcional de herramientas con latencia de 0,37 s.
- Comprension de imagenes: la torre visual BF16 de 24 capas permite tareas de imagen a texto; la comprobacion de vision reporta 1,06 s.
- Modo de pensamiento (reasoning): la model card reporta una puerta funcional de razonamiento con 0,92 s.
- Capacidad de recuperacion de aguja en contexto: 10,65 s en la prueba de needle a 32K.

## Casos de uso

- Analisis de documentos extensos con imagen y texto: gracias a los 185.408 tokens de KV residentes en VRAM y la cache de prefijo en RAM (unos 251.000 tokens adicionales), el modelo puede ingerir manuales, informes o expedientes completos antes de responder, sin recortes agresivos de contexto.
- Extraccion estructurada de informacion de capturas y escaneos: la torre visual BF16 sin cuantizar evita perdida en la codificacion de imagenes y permite tareas de lectura de tablas, facturas y formularios en un flujo de texto a texto.
- Asistentes de programacion con orquestacion de herramientas: la comprobacion de herramientas con 0,37 s de latencia encaja en bucles agente-herramienta interactivos; la decodificacion especulativa reduce el tiempo de generacion en iteraciones de agente.
- Razonamiento sobre repositorios y documentos tecnicos largos: las 21 capas DSA con `IndexShare` mantienen recall alto en posiciones alejadas (92,38 % de recall Top-2048 en la suite de 32K), util para revision de codigo y busqueda semantica sobre ventanas amplias.
- Sistemas de QA sobre corpus academicos o legales: la combinacion de contexto largo y referencia de retencion de aguja a 32K permite responder preguntas que requieren localizar un fragmento concreto enterrado en un documento extenso.
- Inferencia de razonamiento intensivo en lotes servidos: el bucle de 106 pasos efectivos eleva la profundidad de computo por token, adecuado para tareas matematicas y de razonamiento encadenado que aceptan mayor coste por salida a cambio de calidad.
- Despliegue en infraestructura Blackwell SM120: el nucleo precompilado se instala en el binario Flare sin tocar codigo Python ni FlashInfer, lo que simplifica la operacion de un cluster de cuatro GPU de 96 GiB.

## Benchmarks y rendimiento

Los datos publicados no son benchmarks de tareas (MMLU, HumanEval, GSM8K) sino evaluaciones de fidelidad de cuantizacion: divergencia KL en FP64 frente al modelo base exacto `zai-org/GLM-5.4-BF16`, con `--online-mxfp8` activado.

| Suite | Tokens | KLD FP64 | Top-1 | Top-5 | Recall DSA-21 Top-2048 | Router Top-8 |
|---|---:|---:|---:|---:|---:|---:|
| `S0_quick` (12 x 2048) | 24.576 | 0,064420 | 92,82 % | 99,74 % | no disponible | 87,92 % |
| `S1_multi48` (48 x 2048) | 98.304 | 0,050349 | 93,57 % | 99,81 % | no disponible | 87,50 % |
| `S2_longctx_8k` (8 x 8192) | 65.536 | 0,038762 | 94,43 % | 99,84 % | 96,42 % | 85,32 % |
| `S2_longctx_32k` (4 x 32768) | 8.192 | 0,027962 | 95,81 % | 99,87 % | 92,38 % | 80,33 % |

Prestaciones funcionales medidas en `4x RTX PRO 6000 Blackwell Max-Q 96 GiB` con el arnes `qualify_glm54_serving.py`: reasoning 0,92 s, tools 0,37 s, vision 1,06 s y needle a 32K 10,65 s; arranque en frio de 51,6 s con `PREFILL_CHUNK=4096` y `MAX_CONCURRENCY=12`.

## Requisitos de hardware

- VRAM: 84,62 GiB por GPU cargados, distribuidos en cuatro GPU (TP=4), con 9,54 GiB por GPU dedicados a KV en FP8 y RoPE en BF16. Huella en disco de 335 GiB.
- GPU compatibles: cuatro `RTX PRO 6000 Blackwell 96 GiB` (SM120 / gb202), que segun la model card es el unico target compilado; los cubins CuTeDSL estan sellados para SM120, por lo que no ejecutan en arquitecturas anteriores sin recompilacion.
- RAM anfitriona: 7,1 GiB reservados para `embed_tokens` (opcion `--host-embedding`) y 56,0 GiB para la cache de prefijo.
- Cabe en GPU de consumo: no, por el tamano de 744B fisicos y la exigencia de cuatro GPU de 96 GiB.
- Despliegue: motor Rust `NVIDIA/hyperflare-inference` (`flare >= a303b23f`, comando `flare run`) con el nucleo ya compilado; se menciona `trellismx` como libreria. No se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill en frio de 8K con tres iteraciones (valores completos truncados en la model card); latencias funcionales de 0,37 s en tool calling, 0,92 s en razonamiento, 1,06 s en vision y 10,65 s en needle a 32K. No se publica throughput sostenido de tokens por segundo.

## Comparativa con modelos similares

| Criterio | TrellisMX P8 3,42 bpw (esta build) | eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw |
|---|---|---|
| Bitrate enrutado | 3,421875 bpw (3,461 con CSF), FlashInfer P8 {k3, k4} | 3,30 bpw, BVT v3.3 e4m3_pair8k |
| VRAM por GPU (TP=4) | 84,62 GiB (vision BF16 24 capas + MTP k4) | 77,72 GiB, segun su model card |
| Tokens KV en VRAM | 185.408 | 306.880 con MTP-5, segun su model card |
| Profesor de evaluacion | `zai-org/GLM-5.4-BF16` exacto + `--online-mxfp8` | `zai-org/GLM-5.4` FP8, segun su model card |
| KLD multi-dominio (Top-1) | 0,05035 (93,57 %) en `S1_multi48` | 0,07067 (93,24 %) en `eval_confirm_1152`; 0,07374 (93,30 %) en `eval_dev_384` |
| KLD contexto largo (Top-1) | 0,02796 (95,81 %, DSA-21 92,38 %) en `S2_32k`; 0,03876 (94,43 %, DSA-21 96,42 %) en `S2_8k` | 0,02860 (95,83 %) en `OOD-15` |
| Licencia | MIT | no disponible |

Advertencia de comparacion: segun la propia model card, los valores de KLD proceden de suites y profesores distintos (BF16 exacto aqui frente a FP8 en la otra build), por lo que deben leerse como referencia y no como una prueba A/B sobre las mismas peticiones. Tambien se reporta un piso de divergencia de 0,015926 KLD (97,02 % Top-1) incluso comparando pesos BF16 identicos bajo `EP=2` frente a `EP=1`, atribuido al orden de suma de expertos en FP32 propagado por 106 capas en bucle. No se proporcionan comparaciones con modelos de otra familia.

## Limitaciones y advertencias

- La build esta compilada exclusivamente para SM120 (gb202): no es portable a GPU Ampere, Ada o Hopper sin recompilacion de los cubins.
- La comparacion de calidad no es A/B estricta: KLD se mide frente a un profesor BF16 exacto con MXFP8 en linea, frente a un profesor FP8 en la build de referencia.
- Existe un piso de divergencia entre ejecuciones BF16 identicas en distinto reparto de expertos (0,015926 KLD, 97,02 % Top-1), atribuido a la suma FP32 de expertos en 106 capas en bucle; conviene tenerlo en cuenta al interpretar diferencias pequenas.
- El recall del router Top-8 cae de 87,92 % en `S0_quick` a 80,33 % en `S2_longctx_32k`, lo que sugiere degradacion de la seleccion de expertos en contextos muy largos.
- El recall DSA-21 en la suite de 32K cae al 84,39 % en la capa `L66` (minimo por capa), frente a 92,66 % en `L62` en la suite de 8K.
- No se publican idiomas soportados, parametros activos del MoE, benchmarks de tareas ni licencias de los modelos comparados.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay datos de sesgos.
- La licencia MIT solo se aplica a esta compilacion; los derechos de redistribucion del modelo base `zai-org/GLM-5.4-BF16` deben verificarse por separado antes de uso comercial.
- El despliegue exige cuatro GPU de 96 GiB y 335 GiB de disco: el coste de infraestructura es alto.
- La model card menciona etiquetas think como parte de la arquitectura; no se detalla el comportamiento del modo de razonamiento ni su configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willfalco/GLM-5.4-Trellis-3.42bpw-FLARE-gb202-tp4
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Build comparable: https://huggingface.co/eidonix/GLM-5.4-BVT-PAIR8K-3.30bpw
- Repositorio del motor de inferencia citado en la model card: `NVIDIA/hyperflare-inference` (comando `flare`, version >= a303b23f)
