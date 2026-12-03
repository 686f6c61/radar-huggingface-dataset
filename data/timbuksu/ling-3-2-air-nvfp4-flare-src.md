# timbuksu/Ling-3.2-Air-NVFP4-FLARE-src

## Resumen

Ling-3.2-Air-NVFP4-FLARE-src es una cuantizacion calibrada de tipo ModelOpt MIXED_PRECISION (NVFP4 combinado con MXFP8) del modelo inclusionAI/Ling-3.2-Air, publicada por el usuario timbuksu en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint de pesos cuantizados pensado para servir el modelo base en una unica GPU NVIDIA Blackwell (arquitectura SM120) con 96 GiB de VRAM mediante el runtime Flare de NVIDIA. El modelo base es un Mixture-of-Experts (MoE) multimodal de aproximadamente 127.920 millones de parametros totales, con arquitectura bailing_moe_v3_vl, que combina atencion KDA y MLA con 512 expertos enrutados por capa.

El objetivo de esta publicacion es reducir el peso en disco y en VRAM del modelo base, que en su version upstream block-128 FP8 ocupa 120,39 GiB, hasta 70,12 GiB (75.290.852.960 bytes en 19 shards de safetensors), manteniendo una calidad muy cercana a la referencia. Para ello se aplica NVFP4 con group_size=16 a los expertos MoE enrutados (capas 2-41 mas la capa MTP 42, con 512 expertos por capa) y MXFP8 con group_size=32 a las proyecciones KDA, MLA, MLPs densas y expertos compartidos, mientras que ciertos tensores criticos (kv_b_proj, g_proj, embeddings, lm_head, routers, normas y pesos de vision) se preservan en BF16 o FP32.

La relevancia actual del checkpoint reside en que demuestra que un MoE de ~128B con capacidades multimodales puede servirse en una sola GPU Blackwell de 96 GiB con perdida de perplejidad de apenas el 1,02% frente a la referencia FP8 en WikiText-2, y con throughput de decodificacion sostenido medido hasta concurrencia 16. Es, por tanto, un artefacto de interes para quienes necesitan desplegar modelos grandes en hardware de una sola GPU sin recurrir a sharding multi-nodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE multimodal con atencion KDA y MLA, 42 capas objetivo mas capa MTP 42) |
| Parametros totales | 127.920.654.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el checkpoint declara 2.787.072 tokens de KV en el runtime Flare) |
| Tipos de cuantizacion | NVFP4 (group_size=16) en expertos enrutados; MXFP8 (group_size=32) en KDA, MLA, MLPs densas y expertos compartidos; BF16/FP32 en tensores preservados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (19 shards, custom_code) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-Air emplea una arquitectura MoE multimodal denominada bailing_moe_v3_vl, con 42 capas objetivo y una capa adicional de prediccion multi-token (MTP) en la posicion 42. Cada capa contiene 512 expertos enrutados, ademas de expertos compartidos, y combina dos mecanismos de atencion: KDA (con proyecciones q/k/v/f/g/o) y MLA (con proyecciones q/kv_a/dense y kv_b_proj). La parte de vision se conserva en el checkpoint cuantizado. Esta publicacion no entrena el modelo: parte de los pesos upstream en block-128 FP8 (revision 1613b1a4dcc6aa0d8f346606628cd9a92061a525, sin cambios en ff099487f6f57165e6fa9386ad61fddfafc78b76) y aplica cuantizacion post-entrenamiento.

El proceso de cuantizacion combina dos tecnicas. Para los 20.992 expertos enrutados (incluida la capa MTP) se usa GPTQ por bloques de 16 con descomposicion de Cholesky por lotes en 19.376 expertos, y un fallback de MSE ponderado por activaciones en los 1.616 restantes, con escalas compartidas entre gate_proj y up_proj y margen Four-Over-Six (1,5x). Para KDA, MLA, MLPs densas y expertos compartidos se aplica MXFP8 con busqueda optima de escala de bloque de doble exponente (F8_E4M3 mas F8_E8M0). Los tensores kv_b_proj y g_proj se de-cuantizan a BF16 para permitir absorcion exacta de latentes y gating por cabeza. La calibracion se realizo sobre 196.608 tokens (384 x 512) que abarcan codigo, matematicas, razonamiento, XML de tool-calling, prosa en ingles y texto tecnico en chino.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y cadenas de pensamiento mediante la capa MTP de especulacion adaptativa.
- Capacidades multimodales de vision: el checkpoint preserva los tensores de vision y el runtime Flare exportado habilita vision multimodal.
- Soporte de tool calling, evidenciado por la presencia de XML de tool-calling en el corpus de calibracion.
- Razonamiento multi-paso y uso como agente, segun el mismo corpus de calibracion (reasoning y tool-calling XML).
- Capacidades multilingues: el corpus de calibracion incluye prosa en ingles y texto tecnico en chino, aunque no se declaran idiomas oficiales.
- Decodificacion especulativa mediante la capa MTP 42, con especulacion adaptativa en el runtime Flare.
- Generacion de codigo y matematicas, presentes en el corpus de calibracion.

## Casos de uso

- Servicio de un MoE de ~128B en una sola GPU Blackwell de 96 GiB: el checkpoint reduce el peso a 70,12 GiB en disco y 69,11 GiB cargados en VRAM, lo que permite desplegar el modelo completo sin sharding multi-nodo usando el runtime Flare.
- Asistente conversacional de contexto largo: el runtime declara 2.787.072 tokens de KV y el benchmark cubre contextos de 0k a 128k, lo que lo hace adecuado para conversaciones multi-turno con historial extenso.
- Generacion de codigo en pipelines de desarrollo: el corpus de calibracion incluye codigo y el modelo soporta tool calling, por lo que puede integrarse en flujos de autocompletado, revision o generacion de parches con llamadas a herramientas.
- Razonamiento matematico y analisis tecnico: la calibracion incluye matematicas y razonamiento, y la capa MTP acelera la decodificacion en tareas de cadena de pensamiento.
- Procesamiento de documentos con vision: al preservar los tensores de vision y habilitar vision multimodal en el runtime, puede emplearse para extraccion de informacion de imagenes y documentos combinados con texto.
- Atencion al cliente automatizada en produccion: con concurrencia medida hasta C=16 y throughput agregado documentado, es viable para servir varias conversaciones simultaneas en una sola GPU.
- Agentes autonomos con tool calling: el soporte de XML de tool-calling en calibracion y la especulacion MTP encajan con flujos de agente multi-paso que requieren baja latencia por token.

## Benchmarks y rendimiento

Calidad frente a la referencia upstream block-128 FP8 (WikiText-2, 309.248 tokens, W4A16):

| Ambito | Posiciones | KL (FP8 \|\| NVFP4) | Top-1 | Top-5 | PPL FP8 | PPL NVFP4 | Ratio PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Modelo objetivo 42 capas | 309.097 | 0,10010 | 89,03% | 99,43% | 6,231 | 6,294 | 1,0102x (+0,063) |
| Predictor MTP capa 42 | 308.946 | 0,07677 | 88,32% | 99,49% | 8,471 | 8,616 | 1,0172x (+0,145) |

Verificacion en sonda multi-dominio (2.048 tokens de evaluacion):

| Ambito | KL | Top-1 | Top-5 | Perplejidad cuant. vs ref. |
|---|---:|---:|---:|---:|
| Modelo objetivo 42 capas | 0,05782 | 95,21% | 99,56% | 2,934 vs 2,864 (1,0245x) |
| Predictor MTP capa 42 | 0,06165 | 93,77% | 99,66% | no disponible |

Rendimiento de prefill medido (RTX PRO 6000 Blackwell Server Edition, 96 GiB, N=1):

| Contexto | Tokens de prompt | TTFT | Throughput prefill |
|---|---:|---:|---:|
| 8k | 8.197 | 0,60 s | 13.752 tok/s |
| 16k | 16.210 | 1,62 s | 10.013 tok/s |
| 32k | 32.255 | 4,63 s | 6.971 tok/s |
| 64k | 64.344 | 14,50 s | 4.439 tok/s |
| 128k | 128.495 | 60,33 s | 2.130 tok/s |

Decodificacion sostenida: 25 de 25 celdas C=1..16 completadas sin errores ni bucles detectados, sobre 30,0 s por celda, con potencia media de 305 W y maxima de 435 W. Los valores agregados por contexto y concurrencia no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM: 69,11 GiB cargados en el runtime Flare exportado; el checkpoint en disco ocupa 70,12 GiB (75.290.852.960 bytes en 19 shards).
- GPU objetivo: NVIDIA Blackwell SM120 con 96 GiB, concretamente RTX PRO 6000 Blackwell Server Edition (97.887 MiB de VRAM) en la medicion publicada.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GiB, etc.) por el tamano del checkpoint; requiere una GPU de 96 GiB o sharding multi-GPU.
- Despliegue: runtime Flare de NVIDIA (github.com/NVIDIA/hyperflare-inference), con paquete firmado exportado en timbuksu/Ling-3.2-Air-NVFP4-FLARE (gb202, TP=1, concurrencia 16, vision habilitada).
- Requisitos del host en la medicion: driver 580.82.07, CUDA 13.0, 176 GiB de RAM, 48 vCPUs.
- Throughput: prefill de 13.752 tok/s a 8k y 2.130 tok/s a 128k; decodificacion agregada medida hasta C=16 (valores por celda no disponibles en la informacion proporcionada).
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint; el tag custom_code y la dependencia de bailing_moe_v3_vl apuntan a un runtime especifico.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Ling-3.2-Air-NVFP4-FLARE-src (este) | 127.920.654.544 | no disponible | NVFP4 + MXFP8 + BF16/FP32 | MIT | Hugging Face, runtime Flare |
| inclusionAI/Ling-3.2-Air (base upstream) | no disponible | no disponible | block-128 FP8 (120,39 GiB) | no disponible en la informacion | Hugging Face |
| timbuksu/Ling-3.2-Air-NVFP4-FLARE (runtime exportado) | no disponible | no disponible | paquete Flare firmado (69,11 GiB VRAM) | MIT (segun repo fuente) | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa de rendimiento se limita a la referencia upstream FP8 incluida en la seccion de benchmarks.

## Limitaciones y advertencias

- Es un checkpoint cuantizado, no un modelo entrenado: la calidad depende del modelo base inclusionAI/Ling-3.2-Air y de la calibracion realizada; la perdida medida es de +0,063 en perplejidad WikiText-2 (ratio 1,0102x) y de +0,145 en el predictor MTP.
- La calibracion se hizo sobre 196.608 tokens con dominios concretos (codigo, matematicas, razonamiento, XML de tool-calling, prosa inglesa y texto tecnico chino); el rendimiento fuera de esos dominios no esta verificado.
- El checkpoint esta disenado para Blackwell SM120 de 96 GiB; no es portable a GPUs de consumo ni a arquitecturas anteriores sin re-cuantizacion o sharding.
- Depende del runtime Flare y del tag custom_code bailing_moe_v3_vl; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez en la informacion disponible.
- Idiomas oficialmente soportados: no disponibles; solo se infiere presencia de ingles y chino por el corpus de calibracion.
- Longitud de contexto oficial del modelo: no disponible; el dato de 2.787.072 tokens de KV corresponde a la configuracion del runtime, no a la ventana de contexto del modelo.
- Licencia MIT declarada, lo que permite uso comercial, pero conviene verificar la licencia del modelo base upstream antes de produccion.
- El paquete de runtime firmado se distribuye por separado; el checkpoint -src no incluye el binario flare, que debe extraerse y verificarse por SHA-256 desde la imagen de contenedor indicada.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/timbuksu/Ling-3.2-Air-NVFP4-FLARE-src
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-Air
- Runtime exportado firmado: https://huggingface.co/timbuksu/Ling-3.2-Air-NVFP4-FLARE
- Repositorio Flare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- Herramienta de benchmark: https://github.com/local-inference-lab/llm-inference-bench
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
