# Xylolabs/Pine-1-Preview-MLX-4bit

## Resumen

Pine-1-Preview-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Pine-1-Preview de Xylolabs, un modelo multimodal de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, afinado a partir de Qwen/Qwen4-35B-A3B para razonamiento, programacion y uso de herramientas en coreano e ingles. Esta variante concreta esta pensada para ejecutarse en Apple Silicon mediante la libreria MLX y conserva el codificador visual en BF16 sin perdida, las tablas PLE de n-gramas y un drafter MTP nativo para decodificacion especulativa.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de 35B en equipos con memoria unificada de 48-64 GB o superior, algo inviable con los pesos en BF16 o en 8 bits (61,15 GB). El checkpoint ocupa 36,15 GB en disco y el autor publica metricas de degradacion frente a la version BF16 (KL de 0,035871 en WikiText-2 y 92,10 % de acuerdo top-1), lo que permite evaluar el compromiso entre tamano y fidelidad antes de desplegarlo.

La arquitectura combina capas Gated DeltaNet con atencion dispersa y una ventana de contexto maxima de 1.048.576 posiciones, lo que la hace adecuada para tareas de contexto largo. La licencia es Apache 2.0 y el modelo base es Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE (Gated DeltaNet + Sparse Attention) + Vision Encoder + Native MTP |
| Parametros totales | 35B (+ 20B de embedding n-grama PLE) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (max position embeddings) |
| Tipos de cuantizacion | 4-bit affine (group_size=64) con OBS en expertos enrutados (gate_proj/up_proj en 4 bits, down_proj en 5 bits); 8-bit en atencion, DeltaNet, expertos compartidos, embeddings y lm_head; BF16/FP32 en normas, routers, tensores de control y vision; 4-bit en tablas PLE |
| Idiomas soportados | Coreano e ingles (segun la model card del modelo base); no se detalla lista completa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX affine), con ficheros separados para vision (`model-vision.safetensors`, 893,2 MB), MTP (`model-mtp.safetensors`, 912,9 MB) y shards PLE (`shards.0..127`) |

## Arquitectura y entrenamiento

El modelo base Pine-1-Preview es un Mixture-of-Experts hibrido de 40 capas organizadas como 10 bloques de `3 x Gated DeltaNet + 1 x Sparse Attention`. La dimension oculta es 2.048; Gated DeltaNet usa 32 cabezas V y 16 QK con dimension de cabeza 128, mientras que la atencion dispersa usa 16 cabezas Q y 2 KV con dimension de cabeza 256. El MoE tiene 256 expertos enrutados (8 enrutados + 1 compartido activos, dimension 512) y un vocabulario de 248.320 tokens con lm_head no atado. Incluye un encoder de vision y un drafter MTP nativo de 31 tensores para decodificacion especulativa.

El modelo se afino desde Qwen/Qwen4-35B-A3B para razonamiento, codigo y uso de herramientas en coreano e ingles. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion a 4 bits se realizo con cuantizacion affine MLX y OBS (Optimal Brain Surgery) sobre los expertos enrutados, manteniendo en 8 bits las partes sensibles (atencion, DeltaNet, expertos compartidos, embeddings, lm_head) y en BF16/FP32 las normas, routers y pesos de vision. Las tablas PLE n-grama se cuantizaron a 4 bits affine.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y resolucion de problemas en coreano e ingles.
- Generacion y edicion de codigo.
- Uso de herramientas (tool calling / function calling), segun la descripcion del modelo base.
- Capacidades multimodales de vision mediante el encoder BF16 incluido.
- Decodificacion especulativa nativa mediante el drafter MTP (`model-mtp.safetensors`), activable con `mtp_enabled = true` en oMLX.
- Offload de tablas PLE a SSD (`qwen4_ple_ssd_offload`) en Macs donde el checkpoint supera el 70 % de la memoria unificada.
- Ventana de contexto de hasta 1.048.576 tokens, adecuada para documentos largos y conversaciones extensas.

## Casos de uso

- Asistente de programacion en local para desarrolladores en macOS: el modelo puede generar y revisar codigo en un Mac con 48-64 GB de memoria unificada usando MLX, sin depender de la nube, gracias a sus 3B parametros activos y a la decodificacion especulativa MTP.
- Analisis de documentos largos: con 1.048.576 tokens de contexto, permite resumir, extraer informacion y responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada.
- Atencion al cliente en coreano e ingles: la ventana de contexto amplia y el soporte conversacional permiten gestionar conversaciones multi-turno con historial extenso.
- Procesamiento de imagenes con texto (vision): el encoder visual BF16 permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en flujos locales.
- Agentes de uso de herramientas: el soporte de tool calling y la ventana larga permiten construir agentes que encadenan llamadas a APIs y razonamiento multi-paso.
- Prototipado de investigacion en Apple Silicon: investigadores pueden evaluar un MoE de 35B en un portatil o Mac Studio con memoria unificada, comparando la fidelidad de la cuantizacion 4-bit frente a la 8-bit con las metricas publicadas.
- Despliegue con offload a SSD: en equipos con memoria unificada limitada, el offload de tablas PLE permite cargar el modelo aunque el checkpoint supere el 70 % de la RAM disponible.

## Benchmarks y rendimiento

La model card del checkpoint cuantizado publica metricas de fidelidad frente a BF16 en WikiText-2, chat y texto reservado, medidas con `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | 7-Q check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX-8bit | 61,15 GB | 0,021141 | 93,76 % | 0,027666 | 0,020919 | 94,16 % | 7/7 | multimodal + PLE + MTP |
| Xylolabs MLX-4bit | 36,15 GB | 0,035871 | 92,10 % | 0,041362 | 0,043594 | 92,02 % | 7/7 | multimodal + PLE + MTP |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor referencia `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio para comparativas completas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 36,15 GB en disco (34,34 GB de LM y shards PLE, 893,2 MB de vision, 912,9 MB de MTP). El autor recomienda Apple Silicon con 48-64 GB o mas de memoria unificada para la version 4-bit; para la 8-bit (61,15 GB) recomienda 96 GB o mas.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (chips M-series). No se mencionan GPU NVIDIA/AMD en la informacion disponible.
- Cabe en consumer GPU: no aplica directamente, ya que MLX requiere Apple Silicon; en Macs con 48-64 GB de memoria unificada es ejecutable.
- Opciones de despliegue: `mlx-lm` (>= 0.32.3 con soporte Qwen4) para inferencia de texto; `oMLX` (>= 0.8.6rc1) para vision multimodal, offload PLE a SSD y decodificacion especulativa MTP. Requiere `mlx >= 0.32.5`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pine-1-Preview-MLX-4bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) | Version 4-bit para Apple Silicon; incluye vision, PLE y MTP |
| Pine-1-Preview-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face (MLX) | Version 8-bit, 61,15 GB; mayor fidelidad (KL 0,021141) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base del que deriva Pine-1-Preview |
| Xylolabs/Pine-1-Preview | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face | Version original en BF16 (referencia de fidelidad) |

No se dispone de datos de benchmarks estandar para comparar el rendimiento absoluto frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo esta afinado principalmente para coreano e ingles, por lo que el rendimiento en otros idiomas (incluido el castellano) no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; como cualquier LLM, puede generar contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto o idioma: la ventana de 1.048.576 tokens es amplia, pero el soporte linguistico documentado se limita a coreano e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el repositorio incluye `LICENSE` y `NOTICE`.
- Caveats para produccion: el checkpoint esta en formato MLX y requiere Apple Silicon y versiones concretas de `mlx` (>= 0.32.5) y `mlx-lm` (>= 0.32.3) u `oMLX` (>= 0.8.6rc1); no es directamente portable a vLLM, llama.cpp o TGI. La cuantizacion 4-bit introduce una degradacion medible (KL 0,035871 frente a BF16), por lo que conviene validar la calidad en la tarea concreta. En Macs con menos de 48 GB de memoria unificada puede requerir offload PLE a SSD, con impacto en latencia no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face (checkpoint 4-bit): https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Version 8-bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Qwen4-35B-A3B (base original): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Perfil de Hugging Face: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit/blob/main/accuracy-by-size.csv
