# yumenoandy/Qwen4-35B-A3B-HINT8-4-YAQA

## Resumen

Qwen4-35B-A3B-HINT8-4-YAQA es una cuantizacion del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario yumenoandy y esta optimizada exclusivamente para Apple Silicon mediante la libreria qwen4-mlx. El modelo conserva el tronco denso en 8 bits y cuantiza los 40 x 256 expertos enrutados del MoE a 4,375 bits por peso, empleando un formato propio denominado I4-H256-G16 con rotacion de Walsh-Hadamard de 256 puntos y micro-escalas int4 de 16 elementos.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino una receta de cuantizacion calibrada con 524.288 tokens (YAQA v3) que busca minimizar la divergencia KL respecto al modelo BF16 de referencia en hardware Apple. El autor reporta mejoras del 30-36% en divergencia KL frente a una cuantizacion afín de 4 bits (oQ4e-mtp) y velocidades de prefill de hasta 17.763 tok/s en un chip M5 Ultra, ademas de conservar los pesos nativos de decodificacion especulativa MTP (49 tensores mtp.*).

El modelo base Qwen4-35B-A3B tiene 35.000 millones de parametros totales con 3.000 millones activos por token, lo que lo situa en la categoria de MoE eficiente. La ficha cubre tanto las especificaciones de la cuantizacion como las capacidades heredadas del modelo base, advirtiendo que el motor de inferencia personalizado de mlx aun no esta publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con tronco denso y 40 capas de expertos enrutados; pesos MTP nativos para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B, segun nombre del modelo base) |
| Parametros activos | 3.000 millones (3B, segun nombre del modelo base) |
| Longitud de contexto | Hasta 524K tokens reportados en pruebas de prefill; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | HINT8 (tronco denso, torre de vision, tabla PLE y cabeza MTP en 8 bits) + HINT4 I4-H256-G16 (expertos MoE a 4,375 bits/peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria qwen4-mlx) |
| Tamano del repositorio | 63,8 GB |
| Calibracion | YAQA v3, 524.288 tokens (67,2% general / 32,8% agente) |
| Hardware objetivo | Apple Silicon (M5 Ultra en las pruebas) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, organizado en 40 capas de expertos enrutados con 256 expertos cada una. Esta cuantizacion no modifica la arquitectura: mantiene el tronco denso, la torre de vision, la tabla de n-gramas PLE (con posibilidad de mmap-offload) y la cabeza MTP en 8 bits, y solo cuantiza los expertos enrutados (gate_up_proj y down_proj) al formato I4-H256-G16.

La innovacion tecnica principal es la receta de calibracion YAQA v3, que emplea un solver LDLQ bidimensional de Kronecker en FP32 exacto (L ⊗ R) sobre 524.288 tokens estratificados, con un peso de tokens no-asistente de 0,35 y alineacion de token predicho mrow[1:]. El formato I4-H256-G16 aplica rotacion de Walsh-Hadamard de 256 puntos, micro-escalas int4 de 16 elementos (m entre 1 y 16) y una escala de bloque FP16, resultando en 4,375 bits por peso. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, con modo de razonamiento segun las pruebas de decodificacion en el dominio "reason".
- Generacion de codigo: el autor evalua explicitamente el rendimiento en el dominio "code" y en tareas de agente.
- Capacidades de agente multi-paso: la calibracion incluye un 32,8% de tokens de agente y se evalua con el conjunto agent_val_v2 de 16 x 1024 tokens.
- Recuperacion en contexto largo: 16/16 aciertos exactos en pruebas NIAH (passkey) a 4K, 16K, 32K y 40K tokens.
- Decodificacion especulativa nativa: conserva los 49 tensores mtp.* para decodificacion MTP con K=2 sin memoria adicional.
- Soporte de decodificacion especulativa externa: compatible con el drafter RadixArk/Qwen4-35B-A3B-Dflash2 (Q8).
- Capacidades de vision: la torre de vision se mantiene en 8 bits, aunque no se detallan las tareas de vision soportadas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta disenado para ejecutarse en chips Apple (M5 Ultra en las pruebas) mediante qwen4-mlx, aprovechando el prefill de 15.990-17.763 tok/s para cargas interactivas en estaciones de trabajo Mac.
- Procesamiento de documentos largos: con contexto de hasta 256K-524K tokens y recuperacion NIAH perfecta a 40K, es adecuado para analisis de contratos, expedientes o bases de codigo extensas en una sola pasada.
- Asistentes de codigo en local: el rendimiento de decodificacion de 188,3 tok/s con MTP K=2 en el dominio "code" permite autocompletado y generacion de codigo con baja latencia sin conexion a la nube.
- Pipelines de agentes: la calibracion con un 32,8% de datos de agente y la evaluacion en agent_val_v2 lo orientan a tareas de razonamiento multi-paso y uso de herramientas, siempre que se implemente el motor de inferencia.
- Investigacion sobre cuantizacion: la receta YAQA v3 y las metricas de divergencia KL publicadas sirven como referencia para estudiar el impacto de la cuantizacion mixta 8/4 bits en modelos MoE.
- Despliegue con memoria limitada: el formato de 4,375 bits en los expertos reduce el peso del repositorio a 63,8 GB, lo que facilita su carga en equipos con memoria unificada de gama alta frente al BF16.
- Evaluacion comparativa de cuantizaciones: las tablas de KLD y throughput permiten contrastar esta receta con oQ4e-mtp, HINT8 y variantes legacy en entornos de investigacion.

## Benchmarks y rendimiento

Calidad de cuantizacion (divergencia KL forzada, referencia BF16 Fast, bootstrap pareado B=2000):

| Modelo | 4-Dom KLD (top-1) | Agent ALL KLD | Agent ASST KLD (top-1) | Agent ASST libre |
|---|---:|---:|---:|---:|
| BF16 Fast (referencia) | 0,00000 (100%) | 0,00000 | 0,00000 (100%) | 0,00000 |
| HINT8 (techo 8 bits) | 0,00214 (98,34%) | 0,00778 | 0,00263 (97,10%) | 0,02721 |
| oQ4e-mtp (afín 4 bits) | 0,01708 | 0,04535 | 0,01941 (93,02%) | 0,05523 |
| HINT8-4 v1 (65K legacy) | 0,01352 (96,48%) | 0,04755 | 0,02021 (93,36%) | 0,05450 |
| HINT8-4 v2 (131K legacy) | 0,01281 (96,38%) | 0,03769 | 0,01508 (94,15%) | 0,04630 |
| HINT8-4 W1-H5 | 0,01074 (96,87%) | 0,03546 | 0,01337 (94,36%) | 0,04367 |
| HINT8-4-YAQA (este modelo) | 0,01097 (96,62%) | 0,03199 | 0,01306 (94,59%) | 0,04313 |

Throughput en Apple M5 Ultra (prefill, 256 tokens de decodificacion greedy):

| Contexto | oQ4e-mtp (TTFT) | HINT8 | HINT8-4-YAQA (TTFT) | Mejora vs oQ4e-mtp |
|---|---:|---:|---:|---:|
| 1K | 9.343/s (0,110 s) | 8.320/s | 8.344/s (0,123 s) | -10,7% |
| 8K | 11.179/s (0,733 s) | 16.634/s | 16.883/s (0,485 s) | +51,0% |
| 32K | 11.190/s (2,929 s) | 17.724/s | 17.763/s (1,845 s) | +58,7% |
| 64K | 11.071/s (5,920 s) | 17.534/s | 17.499/s (3,745 s) | +58,1% |
| 128K | 10.785/s (12,154 s) | 16.965/s | 16.999/s (7,711 s) | +57,6% |
| 256K | 10.392/s (25,226 s) | 15.917/s | 15.990/s (16,394 s) | +53,9% |

Decodificacion (M5 Ultra): 127,6 tok/s en modo simple K=0; 188,3 tok/s con MTP K=2 en "code" (τ=2,67); 195,2 tok/s en "reason" (τ=2,77); 146,7 tok/s en "prose" K=1. Con drafter externo Dflash2 (Q8): 201,0 tok/s en "code", 148,3 tok/s a 8K y 144,7 tok/s a 32K. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 63,8 GB; la inferencia requiere memoria unificada de Apple Silicon suficiente para cargar los pesos, aunque la tabla PLE puede descargarse via mmap.
- GPU recomendadas: exclusivamente Apple Silicon; el autor reporta pruebas en Apple M5 Ultra. No hay soporte documentado para NVIDIA (A100, H100, RTX 4090) en esta cuantizacion.
- Cabe en consumer GPU: no aplica; el formato y la libreria qwen4-mlx estan orientados a Mac. En Apple Silicon de gama alta (memoria unificada de 64 GB o mas) seria viable.
- Opciones de despliegue: qwen4-mlx (motor de inferencia personalizado aun no publicado), con soporte de decodificacion especulativa MTP nativa y del drafter externo Dflash2. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 15.990-17.763 tok/s y decodificacion de 127,6-201,0 tok/s segun modo y dominio en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD 4-Dom) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HINT8-4-YAQA | 35B totales / 3B activos | hasta 524K | 0,01097 | Apache 2.0 | Hugging Face (motor mlx pendiente) |
| HINT8 (misma familia) | 35B / 3B | hasta 524K | 0,00214 | Apache 2.0 | Referencia de techo 8 bits |
| oQ4e-mtp | 35B / 3B | hasta 256K probado | 0,01708 | Apache 2.0 | Cuantizacion afín 4 bits |
| HINT8-4 v2 (legacy) | 35B / 3B | hasta 256K probado | 0,01281 | Apache 2.0 | Version anterior de la receta |

Las alternativas comparadas son variantes de cuantizacion del mismo modelo base, ya que no se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada. La comparativa con modelos de la misma categoria (otros MoE de 30-40B con 3B activos) no esta disponible.

## Limitaciones y advertencias

- El motor de inferencia personalizado de mlx (HINT8 + HINT4) aun no esta publicado, por lo que el modelo no es ejecutable de forma directa con las herramientas actuales.
- La cuantizacion introduce divergencia respecto al BF16: la KLD forzada en 4-Dom es de 0,01097 y en Agent ALL de 0,03199, con un top-1 del 94,59% en Agent ASST, lo que implica perdida de fidelidad en tareas de agente.
- Exclusivo para Apple Silicon: no hay soporte documentado para CUDA ni para otros backends, lo que limita su uso en infraestructura de servidores convencional.
- Los datos de benchmarks estandar (MMLU, HumanEval, GSM8K) no estan disponibles; las metricas publicadas son de divergencia KL y throughput, no de capacidad absoluta.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial en produccion.
- El contexto probado llega a 524K tokens en prefill, pero la recuperacion NIAH solo se valido hasta 40K; el rendimiento mas alla de ese umbral no esta confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/yumenoandy/Qwen4-35B-A3B-HINT8-4-YAQA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter externo Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Imagen de comparacion de calidad: https://huggingface.co/yumenoandy/Qwen4-35B-A3B-HINT8-4-YAQA/resolve/main/assets/quality_comparison-light.png
- Imagen de comparacion de throughput: https://huggingface.co/yumenoandy/Qwen4-35B-A3B-HINT8-4-YAQA/resolve/main/assets/throughput_comparison-light.png
