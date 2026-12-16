# timbuksu/Hy4-flash-NVFP4-FLARE

## Resumen

Hy4-flash-NVFP4-FLARE es un runtime core nativo de Flare para el modelo multimodal `tencent/Hy4-flash`, exportado por el usuario `timbuksu` a partir de su propio repositorio intermedio `timbuksu/Hy4-flash-NVFP4-FLARE-src`. Se trata de una cuantizacion agresiva (NVFP4 para expertos enrutados, MXFP8 para proyecciones densas y tablas Engram en 4 bits) empaquetada en un formato ejecutable por el motor Flare, pensada para servir el modelo en una unica GPU NVIDIA Blackwell de 96 GiB (SM120 / gb202) con TP=1.

El modelo subyacente es un transformer MoE multimodal (pipeline `image-text-to-text`) con codificador de vision SigLIP2 en BF16, capacidad de contexto largo (el core declara 1.022.976 tokens de KV en cache) y soporte de razonamiento con etiquetas think y tool calling estructurado. La relevancia practica es que demuestra que un modelo de esta escala puede ejecutarse en una sola GPU de escritorio profesional manteniendo una divergencia KL frente al BF16 original del orden de 0,01-0,03 en cinco suites de evaluacion.

El repo ocupa 686,6 GB e incluye tanto el core exportado como los pesos calibrados. La licencia es `tencent-hy-license`, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con codificador de vision SigLIP2 (BF16) y tablas Engram; runtime core Flare |
| Parametros totales | no disponible |
| Parametros activos | no disponible (es MoE, pero el numero de parametros activos no se especifica) |
| Longitud de contexto | Hasta 1.022.976 tokens de KV en cache segun la medicion del autor (3.996 paginas de 8,07 GiB); el contexto nominal del modelo base no se indica |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, W4A16), MXFP8 (proyecciones densas, W8A16; `lm_head` en MXFP8 A16), BF16 exacto para proyecciones sensibles (`q_a_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`, `routed_expert_{down,up}_proj`, 12 `o_proj`), Engram en 4 bits `NVFP4_E4M3_GLOBAL`, compresion de escalas CSF |
| Idiomas soportados | no disponible (la calibracion cubre chat en ingles, codigo en seis idiomas, razonamiento STEM, uso de herramientas, prosa legal de contexto largo y chino) |
| Licencia | `tencent-hy-license` (etiqueta `other`) |
| Formato de pesos | Runtime core propietario de Flare (`timbuksu/Hy4-flash-NVFP4-FLARE`), exportado desde `timbuksu/Hy4-flash-NVFP4-FLARE-src`; existe una variante para vLLM/SGLang en `timbuksu/Hy4-flash-NVFP4` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y torre de vision SigLIP2. La exportacion de `timbuksu` no reentrena el modelo: parte de `Hy4-flash-NVFP4-FLARE-src` (`compact-1m`), calibrado sobre 528.759 tokens distribuidos entre chat en ingles, codigo en seis idiomas, razonamiento STEM, uso de herramientas, prosa legal de contexto largo y chino. Sobre esa calibracion se aplica cuantizacion post-entrenamiento con preservacion en BF16 de las proyecciones mas sensibles a la cuantizacion (las de atencion y las de los expertos enrutados) y compresion de escalas mediante CSF.

La exportacion usa `--online-mxfp8 --online-mxfp8-scope draft-head`, lo que mantiene en MXFP8 las proyecciones densas y la cabeza de borrador de la decodificacion especulativa. El core incorpora grafos de prefill separados para tokens no terminales y terminales (permitiendo pipelining de prefill no terminal en dos tramas entre chunks), enrutado MoE acotado por `num_valid_tokens` para saltar filas de relleno, `PreparedSampling` nativo, analisis de razonamiento parametrizado con etiquetas think y analisis de llamadas a herramientas mediante `HY_ARGUMENT_TAGS`.

La decodificacion especulativa usa DFly2 con 5 tokens de borrador y capacidad de 48 tokens especulativos (`--mtp-draft-tokens 5`, `--speculative-token-capacity 48`). El prefill se trocea en chunks de 4096 tokens y la concurrencia maxima configurada es 8, con concurrencia de imagen limitada a 2 solicitudes multimodales sin cache.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (etiquetas think parametrizadas, con soporte de `<think:opensource>`).
- Modo `no_think` para respuestas explicativas directas sin cadena de razonamiento.
- Comprension de imagenes mediante el codificador SigLIP2 en BF16 (entrada image-text-to-text).
- Uso de herramientas y function calling estructurado en formato OpenAI (validado con esquema `run_shell`, `finish_reason=tool_calls`).
- Razonamiento multi-paso y agentes, con capacidad de mantener llamadas a herramientas encadenadas.
- Contexto largo con recuperacion precisa: el autor reporta recall exacto de cuatro entidades y cifras embebidas en un prompt de 8.112 tokens que cruza el limite de atencion dispersa (>2048) y dos fronteras de chunk de 4096.
- Codigo y matematicas: la calibracion cubre codigo en seis idiomas y razonamiento STEM.
- Multilingue: la calibracion incluye chino ademas de ingles y codigo multilingue; el conjunto completo de idiomas soportados no se detalla.
- Decodificacion especulativa integrada (DFly2, 5 tokens de borrador) para acelerar la generacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a la cache de KV de hasta 1.022.976 tokens y al prefix cache compartido (2.025 slots en RAM, 405 slots de snapshot en GPU), lo que permite reutilizar prefijos de sistema y politicas sin recomputar.
- Analisis de documentos legales de gran extension: el autor valida recall exacto sobre prompts de 8.112 tokens con atencion dispersa y multiples chunks; es adecuado para extraccion de clausulas, entidades y cifras en contratos extensos.
- Agentes con tool calling en produccion: el core soporta function calling estructurado y `HY_ARGUMENT_TAGS`, por lo que puede integrarse en pipelines de agentes que ejecuten comandos (shell, Python) y encadenen llamadas multi-paso.
- Asistente de codigo multilingue: la calibracion cubre seis lenguajes de programacion; el modelo puede usarse para generacion, explicacion y refactorizacion en un entorno de desarrollo integrado.
- Procesamiento de imagenes con texto asociado: el pipeline image-text-to-text y el codificador SigLIP2 permiten tareas de descripcion, extraccion de informacion y respuesta a preguntas sobre imagenes, con hasta 2 solicitudes multimodales concurrentes.
- Servicio de inferencia de baja latencia en una sola GPU: con 86,27 GiB de huella residente, 1.022.976 tokens de KV y throughput medido de 184,5 tok/s en modo thinking y 254,4 tok/s agregados con batch B=4, es viable como endpoint dedicado en una RTX PRO 6000 Blackwell.
- Razonamiento STEM y matematicas: el modo thinking con cadena de razonamiento y el soporte de contexto largo permiten resolver problemas que requieren pasos intermedios extensos.

## Benchmarks y rendimiento

El autor publica una evaluacion de calidad comparando el core cuantizado con el BF16 original `tencent/Hy4-flash` en cinco suites retenidas, usando divergencia KL media por token del asistente (`KL(BF16 || Quant)`, menor es mejor), en evaluacion lockstep de 42 capas:

| Modelo | `legal_long` | `eng_chat` | `hermes_tools` | `code_multi` | `public_mix` |
|---|---:|---:|---:|---:|---:|
| `timbuksu/Hy4-flash-NVFP4-FLARE` (`gb202`) | 0.01278 | 0.03483 | 0.00976 | 0.02277 | 0.03234 |
| Upstream `FP8` (W8A8 simulado) | 0.01694 | 0.03259 | 0.01078 | 0.02378 | 0.03124 |

Rendimiento medido en una RTX PRO 6000 Blackwell (97.887 MiB de VRAM):

| Metrica | Valor |
|---|---|
| Huella GPU residente | 86,27 GiB cargados (84,1 GiB de pesos, 117 grafos CUDA capturados, 8.302 kernels residentes) |
| VRAM activa con KV cache | 97.167 / 97.887 MiB |
| Capacidad de KV cache | 8,07 GiB, 3.996 paginas, 1.022.976 tokens, 405 slots de snapshot a concurrencia 8 |
| RAM de host | 33,19 GiB para tablas Engram NVFP4 + 4,1 GiB de prefix cache (2.025 slots) |
| Consistencia de prefix cache | 5/5 claves top-5 compartidas en prefijo de 1.573 tokens, diferencia maxima de logprob 0,0 entre frio (259,3 ms) y caliente (2,9 ms) |
| Vision SigLIP2 | Correcto, TTFT de 61,2 ms |
| Tool calling estructurado | Correcto (`finish_reason=tool_calls`) |
| Recall en contexto largo | Exacto en prompt de 8.112 tokens, TTFT de 961,9 ms, 184,5 tok/s en decodificacion thinking (590 tokens) |
| Decodificacion `no_think` | 112,0 tok/s, TTFT de 49,1 ms (320 tokens) |
| Batch concurrente B=4 | Correcto, 254,4 tok/s agregados (1.004 tokens) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 86,27 GiB residentes segun el autor, con 97.167 MiB activos incluyendo KV cache en una GPU de 97.887 MiB.
- GPU recomendada: una unica NVIDIA Blackwell SM120 / gb202 de 96 GiB, como la RTX PRO 6000 Blackwell. No se soportan GPUs no SM120 ni TP>1.
- Memoria de host: 64 GiB o mas de RAM (33,19 GiB para tablas Engram NVFP4 mas 4,1 GiB de prefix cache).
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) por el requisito de 96 GiB de VRAM y de arquitectura SM120.
- Opciones de despliegue: runtime Flare v0.5.3+ (imagen `ghcr.io/timothysu/hyperflare-inference:hy4-flash`) con el comando `flare run timbuksu/Hy4-flash-NVFP4-FLARE --gpus 0 --embedding-table-storage ram --prefix-cache-memory 4G`. Para vLLM o SGLang existe la variante `timbuksu/Hy4-flash-NVFP4` con los mismos pesos calibrados.
- Latencia y throughput: TTFT de 49,1 ms en `no_think` y 961,9 ms en prompt de 8.112 tokens; 112,0 tok/s en `no_think`, 184,5 tok/s en thinking y 254,4 tok/s agregados con batch B=4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `timbuksu/Hy4-flash-NVFP4-FLARE` | no disponible | 1.022.976 tokens de KV en cache | KL 0,00976-0,03483 frente a BF16 en cinco suites | `tencent-hy-license` | Hugging Face, runtime Flare SM120 |
| `tencent/Hy4-flash` (BF16 upstream) | no disponible | no disponible | Referencia BF16 | `tencent-hy-license` | Hugging Face |
| `timbuksu/Hy4-flash-NVFP4` (vLLM/SGLang) | no disponible | no disponible | Mismos pesos calibrados que la variante FLARE | `tencent-hy-license` | Hugging Face |
| Upstream FP8 (W8A8 simulado) | no disponible | no disponible | KL 0,01078-0,03259 frente a BF16 | `tencent-hy-license` | Referencia de comparacion del autor |

No se dispone de comparativas con modelos de otras familias (por ejemplo, otros MoE multimodales de contexto largo) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta una unica GPU gb202 (SM120) con TP=1; GPUs no SM120 y TP>1 no estan soportados.
- El frontend rechaza entradas de video y limita la concurrencia multimodal a 2 solicitudes sin cache.
- No se han ejecutado benchmarks de codigo end-to-end (como Aider Polyglot) contra este core exportado.
- La divergencia KL frente al BF16 es pequena pero no nula; en tareas sensibles a la precision numerica conviene validar con datos propios.
- La licencia `tencent-hy-license` es "other" y no es una licencia permisiva estandar; es necesario revisar sus terminos antes de uso comercial.
- El repo ocupa 686,6 GB, lo que exige almacenamiento considerable y tiempo de descarga elevado.
- El modelo puede alucinar, como cualquier LLM; no se documentan sesgos especificos en la informacion disponible.
- El conjunto completo de idiomas soportados no esta documentado; la calibracion solo cubre ingles, chino, codigo multilingue y prosa legal.
- El modo thinking incrementa la latencia y el consumo de tokens; para respuestas directas debe usarse `no_think`.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/Hy4-flash-NVFP4-FLARE
- Repositorio fuente de la exportacion: https://huggingface.co/timbuksu/Hy4-flash-NVFP4-FLARE-src
- Variante para vLLM/SGLang: https://huggingface.co/timbuksu/Hy4-flash-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Imagen de runtime Flare: ghcr.io/timothysu/hyperflare-inference:hy4-flash
