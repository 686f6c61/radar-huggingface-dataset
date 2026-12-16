# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw es una cuantizacion extrema de 1,00 bit por peso del modelo multimodal DeepSeek-V4.1-Flash-1214, desarrollada por TensorFold con su formato propietario TFQ v6 (TFP6). El modelo base es un transformer MoE de DeepSeek con torre de vision, atencion CSA2/SWA, Hyper-Connections y un modulo MTP denominado DSpark. La cuantizacion reduce los pesos enrutados del MoE a 63,99 GiB en disco y en RAM, manteniendo intactos los componentes no-MoE (atencion, expertos compartidos en FP8, embeddings, LM head, torre de vision y drafter).

La relevancia de esta ficha radica en que demuestra una compresion de 1,0000 bpw (1,0111 bpw en disco incluyendo escalas FP16) con perdida de calidad medida mediante KL sobre 49.104 tokens retenidos: KL global de 0,4080 en modo FP8 dense y 0,4278 en modo Metal 4 Serve Turbo, con Top-1 del 82,74 % y 82,33 % respectivamente. El objetivo declarado es ejecutar el modelo completamente residente en RAM unificada de portatiles Apple Silicon de 96 GB y 128 GB, con aproximadamente 85,2 GiB cableados en el runtime TensorFold Metal 4.

El modelo se publica bajo licencia MIT, con pipeline image-text-to-text, y soporta CUDA y Apple Silicon segun las etiquetas del repositorio. No se dispone de informacion sobre longitud de contexto, numero de parametros del modelo base ni idiomas soportados en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion CSA2/SWA, Hyper-Connections, torre de vision y MTP DSpark (segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se indica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ v6 (TFP6), 1,0000 bpw en pesos MoE enrutados (1,0111 bpw en disco con escalas FP16 y su/sv); componentes no-MoE en FP8 o empaquetados Q4a/Q5; expertos compartidos en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y shards propietarios .tffp6 (40 shards con checksum XXH64 embebido) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos (MoE) con atencion CSA2/SWA, Hyper-Connections, expertos compartidos en FP8, torre de vision y un modulo de prediccion multi-token (MTP) llamado DSpark (mtp.0 a mtp.2). Incluye ademas tablas Engram de 189,12 GiB en las capas L01 y L14, que se transmiten desde NVMe sin ocupar RAM de pesos. La cuantizacion TFQ v6 aplica un trellis gaussiano IH-4 sin LUT (L=18) extendido a 0,50 y 1,00 bpw, con calibracion secuencial de 40 capas en dos etapas mediante LDLQ-H (hessianos por experto sobre 196.608 tokens de cuatro dominios), transformada 2D FWHT-128, equilibrado su/sv y ajuste de escalas por descenso de coordenadas.

La asignacion de bits por capa se realiza con un MCKP templado basado en el jacobiano de SwiGLU: las capas de borde (L00, L01, L38, L39) usan 1,25 bpw y las capas intermedias (L02 a L37) usan 0,97 bpw, lo que da una media exacta de 1,0000 bpw. Los componentes no-MoE (atencion CSA2/SWA, expertos compartidos FP8, Hyper-Connections, embeddings, LM head, torre de vision, DSpark MTP y Engram) permanecen sin tocar. No se proporciona informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes y texto combinados gracias a la torre de vision preservada sin cuantizar.
- Razonamiento y generacion de codigo: la evaluacion held-out incluye dominios de prosa, codigo, matematicas y chat, con Top-1 del 91,01 % en codigo y 92,77 % en matematicas en modo FP8 dense.
- Prediccion multi-token mediante el drafter DSpark (mtp.0 a mtp.2), con tasa de aceptacion de borradores de 126/162 en la prueba de decodificacion Metal 4 Wave 17.
- Capacidades de mezcla de expertos con enrutamiento disperso, lo que permite un footprint de pesos MoE de 63,99 GiB.
- Soporte de ejecucion en CUDA y Apple Silicon segun las etiquetas del repositorio.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo thinking en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles Apple Silicon de 96 GB o 128 GB: el modelo cabe completamente en RAM unificada (aproximadamente 73,5 GiB empaquetado o 81,2 GiB con dense FP8), lo que permite ejecutar un MoE multimodal de gran tamano sin GPU dedicada y con mas de 40 GiB de margen en equipos de 128 GB.
- Despliegue en estaciones de trabajo con GPU de 96 GB o 128 GB: el runtime TensorFold Metal 4 reporta 85,2 GiB cableados y 134,2 tok/s en un M5 Ultra, adecuado para prototipado y evaluacion de modelos multimodales en local.
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio incluye evaluacion KL determinista sobre 49.104 tokens con vocabulario completo de 129.280 entradas en FP64, util para investigar limites de rate-distortion en modelos MoE.
- Procesamiento imagen-texto en entornos con restricciones de memoria: la torre de vision se mantiene intacta y el modelo acepta entradas image-text-to-text, apropiado para tareas de descripcion de imagenes o VQA en local.
- Generacion de codigo y matematicas en local: los modos FP8 dense alcanzan Top-1 del 91,01 % en codigo y 92,77 % en matematicas sobre el conjunto held-out, lo que lo hace viable para asistencia de programacion offline.
- Servicio de chat conversacional con streaming desde NVMe: las tablas Engram de 189,12 GiB se transmiten desde disco sin ocupar RAM de pesos, lo que permite servir conversaciones con contexto extendido en equipos con almacenamiento NVMe rapido.
- Investigacion en decodificacion especulativa: el drafter DSpark integrado (mtp.0 a mtp.2) con tasa de aceptacion 126/162 sirve como banco de pruebas para tecnicas de speculative decoding en modelos MoE cuantizados.

## Benchmarks y rendimiento

Evaluacion determinista contra deepseek-ai/DeepSeek-V4.1-Flash-1214 sobre 49.104 tokens retenidos (48x1024 tokens: 12 de prosa, 12 de codigo, 12 de matematicas, 12 de chat), con KL en FP64 sobre el vocabulario completo de 129.280 entradas:

| Modo de evaluacion | KL global | Rev-KL | Top-1 | Top-5 | PPL (Gold 2,8082) | KL codigo / Top-1 | KL matematicas / Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pure Checkpoint A16 (FP8 Dense + BF16 Head) | 0,4080 | 0,7551 | 82,74 % | 96,30 % | 3,5824 (+27,57 %) | 0,1516 / 91,01 % | 0,1534 / 92,77 % |
| Pure Checkpoint A8 (FP8 Dense + BF16 Head) | 0,4086 | 0,7540 | 82,82 % | 96,27 % | 3,5826 (+27,58 %) | 0,1519 / 91,04 % | 0,1504 / 92,82 % |
| Metal 4 Serve Turbo (Q4a/Q5 Dense + Q5 Head) | 0,4278 | 0,8068 | 82,33 % | 96,09 % | 3,6412 (+29,66 %) | 0,1543 / 91,01 % | 0,1753 / 92,38 % |

Datos adicionales de calibracion y ejecucion:

- SNR de calibracion MoE en 40 capas: minimo 11,11 dB, mediana 25,66 dB, media 24,88 dB, maximo 43,60 dB.
- 40/40 shards verificados con checksum XXH64 mediante tfq3-inspect.
- Prueba de decodificacion Metal 4 Wave 17 en M5 Ultra: 85,2 GiB cableados totales, 134,2 tok/s, aceptacion de borradores DSpark 126/162.
- Distancia a la cota de rate-distortion gaussiana de Shannon: +0,29 a 0,45 dB.

## Requisitos de hardware

- VRAM/RAM unificada para inferencia: aproximadamente 73,5 GiB con dense empaquetado Q4a/Q5 o 81,16 GiB con dense FP8; 85,2 GiB cableados totales en TensorFold Metal 4 incluyendo tablas de escalas Engram y drafter DSpark.
- GPU recomendadas: Apple Silicon de 96 GB y 128 GB (M5 Ultra reportado en la prueba de decodificacion); el repositorio etiqueta soporte CUDA, pero no se especifican modelos de GPU NVIDIA concretos.
- Cabe en consumer GPU: no en GPUs de consumo de 24 GB o 48 GB; requiere al menos 96 GB de memoria unificada o dedicada.
- Opciones de despliegue: runtime TensorFold Metal 4 (Apple Silicon), runtime CUDA y runtime CPU segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repositorio ocupa 290,2 GB; las tablas Engram (189,12 GiB) se transmiten desde NVMe, por lo que se recomienda almacenamiento NVMe rapido.
- Latencia y throughput: 134,2 tok/s en decodificacion Metal 4 Wave 17 sobre M5 Ultra (prueba no disputada segun la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw (este) | no disponible (MoE, 63,99 GiB pesos enrutados) | no disponible | KL 0,4080-0,4278; Top-1 82,33-82,82 % sobre held-out | MIT | Hugging Face, 0 descargas, 0 likes |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Referencia gold (PPL 2,8082) | no disponible | Hugging Face |
| Otras cuantizaciones TFQ del mismo base (p. ej. 1,15 bpw) | no disponible | no disponible | no disponible (build en curso segun la model card) | MIT | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,00 bpw introduce degradacion medible: PPL de 3,5824 frente a 2,8082 del modelo gold (+27,57 %) en el mejor modo, y +29,66 % en Metal 4 Serve Turbo.
- El SNR minimo de calibracion MoE es de 11,11 dB en alguna capa, lo que indica que ciertas capas pueden sufrir perdida de calidad notable.
- No se dispone de informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto del modelo base; estos datos deben verificarse en la model card del modelo original antes de usarlo en produccion.
- La licencia MIT se aplica a esta cuantizacion, pero la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 no se indica en la informacion proporcionada; es necesario comprobar las restricciones del modelo base para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y la model card indica inference: false; no hay validacion comunitaria ni pruebas independientes de calidad.
- Requiere hardware de al menos 96 GB de memoria unificada o dedicada, lo que excluye GPUs de consumo habituales.
- El repositorio ocupa 290,2 GB y depende de transmision desde NVMe para las tablas Engram; el rendimiento puede degradarse si el almacenamiento no es suficientemente rapido.
- El formato .tffp6 es propietario de TensorFold y requiere sus runtimes especificos (Metal 4, CUDA o CPU); no es compatible con vLLM, llama.cpp ni otras herramientas estandar.
- La model card indica que la tabla completa de velocidad y QA esta pendiente de finalizar el build companion de 1,15 bpw, por lo que algunos datos de rendimiento son preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia MIT: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Ultra-1.00bpw/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
