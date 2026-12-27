# qmint-ai/Ornith-1.5-35B-A3B-MLX-3bit

## Resumen

Ornith-1.5-35B-A3B-MLX-3bit es una cuantizacion en formato MLX de 3 bits del modelo ornith-ai/Ornith-1.5-35B-A3B, realizada por qmint-ai para ejecucion nativa en Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) hibrido de 40 capas que combina 30 capas de Gated DeltaNet (atencion lineal) con 10 capas de atencion GQA, mas una capa MoE con 256 expertos, con 35B de parametros totales y 3B activos por token. La cuantizacion se ha disenado especificamente para caber en Macs de 24 GB de memoria unificada dentro del limite Metal por defecto de 17,76 GiB, algo que la version oficial MLX-4bit (18,17 GiB) no consigue.

El repo pesa 15,5 GB y los pesos ocupan 14,37 GiB, con cuatro shards safetensors. La estrategia de cuantizacion es mixta: la "espina activa" (proyecciones Gated DeltaNet, atencion, expertos compartidos y routers) se mantiene a 8 bits, embed_tokens y lm_head a 6 bits, y solo las 120 proyecciones de los 256 expertos enrutados se comprimen a 3 bits. Segun el autor, esta aproximacion reduce el tamano en 3,80 GiB y obtiene un Wiki KLD de 0,1221 frente al 0,1503 de la version oficial de 4 bits, es decir, un 18,8 % menor, con un pico de Metal de 15,34-15,68 GiB.

Es relevante para desarrolladores con hardware Apple que quieran ejecutar un MoE de 35B con contexto de 32K en un portatil de 24 GB sin infraestructura de nube, usando mlx-lm sin modificaciones, LM Studio o servidores compatibles con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet + 10 capas GQA attention + MoE de 256 expertos |
| Parametros totales | 35B (segun el ID del modelo) |
| Parametros activos | 3B (A3B, segun el ID del modelo) |
| Longitud de contexto | 32.768 tokens (32K, verificado con NIAH 5/5) |
| Tipos de cuantizacion | 3 bits (g=128, affine) en proyecciones de expertos enrutados; 8 bits (g=64) en espina activa; 6 bits (g=64) en embed_tokens y lm_head |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 4 shards, 15.434.652.984 bytes totales |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B emplea una arquitectura hibrida de 40 capas: 30 capas de Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y 10 capas de atencion con GQA (Grouped Query Attention), combinadas con una capa MoE de 256 expertos. El tamano del repo indica un modelo de 35B de parametros totales con 3B activos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La ficha corresponde a una cuantizacion, no a un entrenamiento. El autor, qmint-ai, aplica cuantizacion post-entrenamiento con calibracion de logits en una unica GPU RTX 5090, diferenciando por tipo de proyeccion: las 390 proyecciones de la espina activa (150 de Gated DeltaNet, 40 de atencion, 160 de expertos compartidos y 40 routers) permanecen a 8 bits, embed_tokens y lm_head a 6 bits, y las 120 proyecciones switch_mlp de los 256 expertos enrutados pasan a 3 bits. El resultado verificado es un 18,8 % menos de Wiki KLD que la version oficial MLX-4bit, con Wiki PPL de 7,549 (PyTorch) o 7,535 (Metal) frente a 7,363 del profesor Q8_0, sin sobreajuste de calibracion.

## Capacidades

- Generacion de texto conversacional y tareas de codigo, con benchmarks propios de WikiText-2, codigo y matematicas.
- Modo thinking activado por defecto: la plantilla de chat habilita razonamiento interno; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` para respuestas rapidas.
- Tool calling / function calling: 99/100 en la prueba de tool-call reportada por el autor.
- Comprension de contexto largo: 5/5 en NIAH a 32K tokens, con recomendacion de usar `--kv-bits 8 --prefill-step-size 512` en contextos muy largos.
- Encaje de agentes y CLI de programacion: configuracion verificada con OpenCode 2.6.7 mediante endpoint compatible con OpenAI.
- Capacidades multilingues: no disponibles (los idiomas soportados no se indican en la informacion proporcionada).
- Sin capacidades de vision ni audio indicadas.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede servir de backend para CLI tipo OpenCode o LM Studio via `mlx_lm.server`, con 32K de contexto para incluir varios ficheros en la ventana y tool calling para ejecutar comandos o editar codigo.
- Atencion al cliente en local con datos sensibles: al ejecutarse en un Mac de 24 GB sin conexion a la nube, permite desplegar un chatbot conversacional multi-turno con 32K de contexto en entornos con requisitos de privacidad.
- Generacion y revision de codigo en pipelines de desarrollo: con 74,3 t/s de generacion en M5 Pro y soporte de function calling, puede integrarse como servidor compatible con OpenAI en herramientas de CI o revision de PRs.
- Razonamiento matematico asistido: el modelo base muestra PPL de 1,954 en Q8_0 y 2,090 en esta cuantizacion en datos de matematicas, lo que permite consultas de resolucion de problemas paso a paso en modo thinking.
- Resumen y analisis de documentos largos: gracias a los 32K de contexto y a los 5/5 en NIAH, puede procesar informes, contratos o documentacion tecnica extensa dividida en chunks grandes.
- Prototipado de agentes multi-paso en portatil: su combinacion de tool calling (99/100) y modo thinking permite construir prototipos de agentes que encadenan varias llamadas a herramientas sin servidor dedicado.
- Inferencia en entornos educativos o de investigacion: con licencia MIT y ejecucion en Apple Silicon, es adecuado para experimentacion local de arquitecturas hibridas DeltaNet+MoE.

## Benchmarks y rendimiento

Calidad de logits frente a la version oficial MLX-4bit (KL top-128+cola sobre WikiText-2, 50x512, `add_special_tokens=False`):

| Modelo (MLX nativo) | Pesos | Cabe en Mac de 24 GB | Wiki KLD (Q8_0) | Wiki PPL | Code PPL | Math PPL |
|---|---:|---|---:|---:|---:|---:|
| Q8_0 Teacher ref | 35,22 GiB | No | 0,0000 | 7,363 | 2,099 | 1,954 |
| ornith-ai Official MLX-4bit | 18,17 GiB | No (>17,76 GiB) | 0,1503 | 7,706 | 2,145 | 2,043 |
| qmint-ai MLX-3bit (este repo) | 14,37 GiB | Si (pico 15,34 GiB) | 0,1221 (-18,8 %) | 7,549 (7,535 Metal) | 2,128 | 2,090 |

Resumen de rendimiento en Apple M5 Pro 24 GB (Metal):

| Build | Pesos | Pico Metal | Velocidad pp512 / tg128 | Wiki KLD (Q8_0) | 3-Bench (/740) | Tool-Call | 32K NIAH |
|---|---:|---:|---:|---:|---:|---:|---:|
| QM-MLX-3bit (este repo) | 14,37 GiB | 15,34-15,68 GiB | 2.170,4 / 74,3 t/s | 0,1221 (-18,8 %) | 533/740 (72,0 %) | 99/100 | 5/5 |
| ornith-ai Official MLX-4bit | 18,17 GiB | Supera el limite de 17,76 GiB en 24 GB | - | 0,1503 | - | - | - |

El autor no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible; solo PPL, KLD, una prueba de 3-Bench parcial (533/740) y pruebas de tool-call y NIAH. Para los GGUF homonimos se reporta QM-IQ2_S con 817/1240 en 4-Bench.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,37 GiB de pesos y pico Metal de 15,34-15,68 GiB en 24 GB; el repositorio completo ocupa 15,5 GB. Requiere un Mac de 24 GB o mas para operar dentro del limite Metal por defecto (17,76 GiB).
- GPU recomendadas: Apple M5 Pro 24 GB verificado a 2.170,4 t/s en prefill pp512 y 74,3 t/s en generacion tg128; no hay datos de otras GPU porque MLX es especifico de Apple Silicon. La calibracion de la cuantizacion se hizo en una RTX 5090, pero la inferencia es para Metal.
- Cabin en consumer GPU: en Apple Silicon cabe en Mac de 24 GB; en GPU NVIDIA consumer (12-16 GB) no aplica MLX; el autor redirige a sus GGUF (QM-IQ2_XXS de 9,54 GiB, 36,3 t/s y 10,11 GiB RSS en M4 16 GB a 32K).
- Opciones de despliegue: `mlx-lm >= 0.31.0` (verificado con mlx 0.33.0 y mlx-lm 0.32.2), `mlx_lm.generate`, `mlx_lm.server` (servidor compatible con OpenAI en el puerto 8080), LM Studio, OpenCode 2.6.7 con proveedor compatible con OpenAI. Requiere `--kv-bits 8 --prefill-step-size 512` para contextos muy largos.
- Latencia y throughput: 2.170,4 t/s de prefill (pp512) y 74,3 t/s de generacion (tg128) en M5 Pro 24 GB, con carga en 4,2 s y mas de 2,0 GiB de margen bajo el limite Metal por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Encaje en 24 GB Mac |
|---|---|---|---:|---|---|
| qmint-ai Ornith-1.5-35B-A3B-MLX-3bit (este repo) | 35B totales / 3B activos | 32K | MLX 3-bit mixto, 14,37 GiB | MIT | Si (pico 15,34 GiB) |
| ornith-ai Ornith-1.5-35B-A3B-MLX-4bit | 35B totales / 3B activos | 32K | MLX 4-bit, 18,17 GiB | MIT (modelo base) | No (>17,76 GiB) |
| ornith-ai Ornith-1.5-35B-A3B Q8_0 | 35B totales / 3B activos | 32K | Q8_0, 35,22 GiB | MIT (modelo base) | No |
| qmint-ai Ornith-1.5-35B-A3B-GGUF QM-IQ2_XXS | 35B totales / 3B activos | 32K | GGUF 2-bit, 9,54 GiB | MIT | Si en 16 GB (10,11 GiB RSS) |

## Limitaciones y advertencias

- Cuantizacion agresiva en los expertos enrutados: los 3 bits pueden degradar tareas que dependan intensamente de conocimiento en los expertos; la Math PPL empeora respecto a la version oficial de 4 bits (2,090 frente a 2,043).
- Requisito de plataforma: al ser MLX, solo funciona en Apple Silicon; no es ejecutable en GPU NVIDIA ni en CPU x86 mediante mlx-lm.
- Limite de memoria: en Macs de 16 GB no cabe; el autor recomienda las variantes GGUF para 12-16 GB.
- Contexto util de 32K: aunque el modo thinking y algunos parametros de KV pueden extenderse, la prueba NIAH solo se ha verificado a 32K y no hay datos mas alla.
- Modo thinking activo por defecto: puede aumentar la latencia y el consumo de tokens si no se desactiva explicitamente mediante la configuracion de la plantilla de chat.
- Idiomas: no se ha declarado la cobertura linguistica del modelo base; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion: no hay evaluaciones de seguridad, sesgo o factualidad publicadas para esta cuantizacion; el autor solo reporta pruebas de calidad de logits y pruebas funcionales propias.
- Trazabilidad de benchmarks: los datos de KLD, PPL y velocidad son del autor y con metodologia propia (WikiText-2 50x512 con KLD top-128+cola); no son comparables directamente con benchmarks publicos estandar.
- Licencia MIT: permite uso comercial, pero al ser una cuantizacion de un modelo base de terceros conviene conservar las atribuciones y comprobar la licencia del modelo base ornith-ai/Ornith-1.5-35B-A3B.

## Enlaces

- Pagina en Hugging Face: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Version oficial MLX-4bit citada: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX-4bit
- Variantes GGUF para 12-16 GB: https://huggingface.co/qmint-ai/Ornith-1.5-35B-A3B-GGUF
- Configuracion de OpenCode: https://opencode.ai/config.json
- No se han proporcionado enlaces a papers, blogs, repositorios de codigo ni demos en la informacion disponible.
