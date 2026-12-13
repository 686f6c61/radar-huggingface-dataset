# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable es una cuantizacion y empaquetado del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token. El trabajo lo publica el usuario shinmegamiboson bajo el paraguas del proyecto LookAtMyQuant, una herramienta de compresion y streaming de pesos orientada a ejecutar modelos grandes con un consumo de memoria RAM muy reducido. El checkpoint no entrena un modelo nuevo: reorganiza los pesos del modelo base para que la inferencia pueda hacerse con un pico de 5,3 GB de RAM y 51,6 GB en disco, manteniendo las tablas dispersas en BF16 de 16 bits.

La propuesta tecnica es un split checkpoint con streaming desde disco: las capas densas, la cabeza de salida, los routers conmutables y los 1.956 expertos enrutados mas calientes permanecen residentes en memoria (4,59 GB de pesos calientes, una cache LRU de 256 MB para expertos frios y unos 0,45 GB de cache KV y overhead), mientras que los 8.284 expertos frios restantes viven en ficheros `layer_XX_cold.bin` alineados a 4.096 bytes. El modelo expone tres modos de router (stock, balanced y fast) que intercambian tasa de acierto en cache por velocidad de decodificacion.

Es relevante ahora porque demuestra que un MoE de 35B puede servirse en hardware con poca VRAM o incluso en Apple Silicon mediante MLX, a costa de throughput bajo (3,4 a 3,7 tokens por segundo en H100) y de lecturas de disco por token de entre 79 y 145 MB. La libreria de ejecucion es trellis/lookatmyquant, no vLLM ni llama.cpp, lo que limita su adopcion en pipelines convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con tablas dispersas y routers conmutables |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Split checkpoint con pesos calientes residentes, expertos frios en disco, tablas dispersas en BF16 16-bit; variantes 14.0GB, 5.3-17.5GB y 5.3-51.6GB |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (steering.safetensors) y ficheros `.bin` alineados a 4.096 bytes para expertos frios |
| Tamano del repo | 15,2 GB (checkpoint); 56,18 GB totales en disco incluyendo tabla n-gram compartida |
| Pico de RAM | 5,30 GB (4,59 GB pesos calientes + 256 MB cache LRU + ~0,45 GB KV y runtime) |
| VRAM en H100 | 5,19-5,20 GB asignados |
| Libreria de ejecucion | lookatmyquant >= 0.6.2 (trellis), con soporte MLX y CUDA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos. Esta ficha no entrena pesos nuevos: parte de la cuantizacion verificada LookAtMyQuant v4 14.0 GB FullTable y reorganiza el checkpoint en un formato de streaming desde disco. La innovacion principal es la separacion entre pesos calientes residentes (capas densas, cabeza de salida, routers y 1.956 expertos mas usados) y expertos frios almacenados en disco, servidos bajo demanda con una cache LRU de 256 MB. Las dos tablas dispersas se mantienen intactas en BF16: el embedding de tokens de entrada (1,02 GB) se streamea con 0 MB de RAM y la tabla n-gram compartida de capa 1 (40,96 GB) se descarga una vez y se cachea sin consumo adicional de memoria.

El checkpoint incorpora tres modos de router dentro de `steering.safetensors`: `stock` (por defecto, identico en pesos al checkpoint de 14.0 GB), `balanced` y `fast`. Los tres intercambian tasa de acierto en cache por velocidad: `stock` acierta un 62,9% con 144,7 MB de lectura de disco por token, `balanced` un 68,7% con 121,8 MB y `fast` un 80,1% con 79,0 MB. Ademas, el sistema soporta decodificacion especulativa nativa mediante un companero MTP (Multi-Token Prediction) de 3 bits y 373,6 MB, que alcanza 3,054 tokens por paso de verificacion y se activa con `--mtp` en lookatmyquant >= 0.7.0. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento matematico y factual: el autor reporta 84,19% en promedio agrupado a 2 extracciones en AIME 2025, GPQA Diamond (87,71%) y LiveCodeBench v6.
- Razonamiento de codigo, medido mediante LiveCodeBench v6.
- Vision multimodal opcional: se activa con `--image <path-or-url>` usando el repositorio compartido Qwen4-35B-A3B-LookAtMyQuant-vision, con tiers de precision 2.5bpw, 4.0bpw, 5.5bpw y bf16 (por defecto bf16, 893,1 MB).
- Decodificacion especulativa nativa mediante MTP (3,054 tokens por paso de verificacion, greedy y muestreo con temperatura sin perdida).
- Routers conmutables (stock, balanced, fast) que permiten ajustar el equilibrio entre fidelidad y velocidad.
- Capacidades multilingues: limitadas a ingles segun la model card.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Inferencia de un MoE de 35B en equipos con poca memoria: el checkpoint permite ejecutar el modelo con 5,3 GB de RAM y 51,6 GB de disco, adecuado para estaciones de trabajo con GPU de 8 GB o Apple Silicon, a cambio de throughput bajo.
- Despliegue en Apple Silicon con MLX: la libreria lookatmyquant soporta el backend MLX y permite generar con `lamq generate` en Macs, usando el modo `fast` para reducir lecturas de disco por token (79,0 MB frente a 144,7 MB en `stock`).
- Razonamiento matematico asistido: con los resultados reportados en AIME 2025 y GPQA Diamond, el modelo sirve para resolver problemas de matematicas y ciencia de nivel avanzado en entornos con recursos limitados, aceptando latencias de 3-4 tokens por segundo.
- Generacion y revision de codigo: el rendimiento en LiveCodeBench v6 lo hace util para tareas de programacion en local, integrado en editores o scripts de CI mediante la CLI de lookatmyquant.
- Analisis de imagenes y graficos: con `--image` y el tier bf16 de vision (893,1 MB) o tiers cuantizados, se pueden hacer preguntas sobre graficos, capturas o documentos escaneados sin cargar el modelo de vision de forma permanente (`offload` y `stream` usan 0 MB residentes durante la decodificacion de texto).
- Experimentacion e investigacion en cuantizacion: el checkpoint es un banco de pruebas para estudiar el efecto de la cache LRU de expertos, los modos de router y la decodificacion especulativa MTP sobre la calidad factual (KL de cola larga de 0,4839 en modo stock).
- Servicio de baja concurrencia con presupuesto de VRAM estricto: en H100 el checkpoint ocupa 5,19 GB de VRAM, lo que deja el resto libre para otros procesos, aunque el throughput de 3,4-3,7 tokens por segundo limita su uso a cargas no interactivas o por lotes.

## Benchmarks y rendimiento

Datos reportados por el autor del checkpoint (modo `stock`, identico en pesos al checkpoint de 14.0 GB):

| Metrica | Resultado |
|---|---|
| Precision factual held-out (PopQA + SimpleQA) | 29,00% (87/300) |
| KL factual de cola larga | 0,4839 |
| AIME 2025 + GPQA Diamond + LiveCodeBench v6 (promedio agrupado a 2 extracciones, `xhigh`) | 84,19% |
| GPQA Diamond | 87,71% |
| Tokens por paso de verificacion MTP | 3,054 |

Rendimiento por modo de router (verificado en H100 CUDA con lookatmyquant v0.6.2):

| Modo | Tasa de acierto RAM+LRU | Lectura de disco por token (MB) | KL de thinking held-out (nats/tok) | VRAM H100 (GB) | Decodificacion en caliente (tok/s) |
|---|---:|---:|---:|---:|---:|
| stock | 62,9% | 144,7 | 0,0128 | 5,19 | 3,4 |
| balanced | 68,7% | 121,8 | 0,0372 | 5,19 | 3,5 |
| fast | 80,1% | 79,0 | 0,0386 | 5,20 | 3,7 |

No se han publicado resultados de benchmarks del modelo base Qwen4-35B-A3B en la informacion disponible.

## Requisitos de hardware

- RAM: 5,30 GB de pico (4,59 GB de pesos calientes, 256 MB de cache LRU de expertos frios y ~0,45 GB de cache KV y overhead).
- Disco: 51,6 GB para el checkpoint y 56,18 GB totales incluyendo la tabla n-gram compartida de 40,96 GB (se descarga una vez y se cachea con 0 MB de RAM extra).
- VRAM en H100: 5,19-5,20 GB asignados en los tres modos de router.
- GPU recomendadas: NVIDIA H100 para el rendimiento verificado; el checkpoint cabe en GPUs consumer con 6-8 GB de VRAM, aunque no se han publicado mediciones en esas tarjetas.
- Apple Silicon: soportado via MLX con lookatmyquant >= 0.6.2.
- Opciones de despliegue: CLI `lamq generate` de lookatmyquant (MLX y CUDA); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,4 tok/s en modo `stock`, 3,5 tok/s en `balanced` y 3,7 tok/s en `fast` sobre H100 en decodificacion en caliente. La decodificacion especulativa MTP (opcional, lookatmyquant >= 0.7.0) alcanza 3,054 tokens por paso de verificacion.
- Vision: tier bf16 de 893,1 MB; modos `offload` y `stream` usan 0 MB residentes durante la decodificacion de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable | 35B | 3B | no disponible | 84,19% promedio AIME 2025/GPQA/LiveCodeBench v6; 3,4-3,7 tok/s en H100 | no disponible | safetensors + `.bin` split |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible en esta ficha | no disponible | safetensors |
| Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable | 35B | 3B | no disponible | identico en pesos al modo `stock` de este checkpoint | no disponible | safetensors |
| Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB | 35B | 3B | no disponible | no disponible | no disponible | safetensors + `.bin` split |

No se dispone de datos de benchmarks ni de especificaciones de licencia y contexto de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y resultados del propio checkpoint.

## Limitaciones y advertencias

- Throughput muy bajo: 3,4-3,7 tokens por segundo en H100, insuficiente para interaccion en tiempo real o alta concurrencia.
- Dependencia de disco: la decodificacion lee entre 79,0 y 144,7 MB por token desde disco; un almacenamiento lento degrada aun mas la latencia.
- Requiere la libreria lookatmyquant >= 0.6.2 (y >= 0.7.0 para MTP), no compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Idiomas: solo ingles declarado en la model card; no se garantiza calidad en castellano ni otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse con el autor y con la licencia del modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion: la precision factual held-out es del 29,00% (87/300) en PopQA + SimpleQA, lo que indica una fiabilidad limitada en preguntas factuales de cola larga.
- El modo `fast` degrada la fidelidad (KL de thinking de 0,0386 frente a 0,0128 en `stock`); usar `stock` cuando la calidad sea prioritaria.
- La vision es opcional y depende de un repositorio separado; los tiers cuantizados (2.5bpw, 4.0bpw, 5.5bpw) pueden degradar la calidad frente a bf16.
- El autor no documenta sesgos conocidos ni datos de entrenamiento del modelo base; no hay informacion sobre contexto maximo soportado.
- El checkpoint tiene 0 likes y 862 descargas en el momento de la consulta; es un artefacto de investigacion sin validacion independiente.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-51.6GB-FullTable
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia 14.0GB FullTable: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Variante compacta 5.3-17.5GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-5.3-17.5GB
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Companero MTP 3-bit: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-mtp
- Repositorio de vision: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-vision
- Repositorio de la libreria lookatmyquant: https://github.com/ShinMegamiBoson/lookatmyquant
