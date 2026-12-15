# Xylolabs/Pine-1-Preview-MLX-8bit

## Resumen

Pine-1-Preview-MLX-8bit es una cuantizacion en formato MLX de 8 bits del modelo multimodal Pine-1-Preview de Xylolabs, un Mixture-of-Experts (MoE) de 35B parametros totales con 3B activos por token, derivado mediante fine-tuning de Qwen/Qwen4-35B-A3B. La ficha corresponde al checkpoint cuantizado para Apple Silicon, que incluye el codificador de vision en BF16 sin perdida, las tablas PLE n-gram de 20B parametros y un drafter MTP nativo de 31 tensores para decodificacion especulativa.

El modelo combina una arquitectura hibrida de Gated DeltaNet y atencion dispersa con un vocabulario de 248.320 tokens y una ventana de contexto de hasta 1.048.576 posiciones. Su relevancia actual reside en que permite ejecutar un modelo MoE multimodal de 35B en Macs con memoria unificada de 96 GB o superior, manteniendo una fidelidad de cuantizacion muy alta (KL de 0,0211 en WikiText-2 y 93,76 % de coincidencia top-1 frente a BF16). La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (Gated DeltaNet + Sparse Attention) + codificador de vision + MTP nativo |
| Parametros totales | 35B (+ 20B de embeddings n-gram PLE) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | 8-bit affine (group_size=64) con OBS; vision en BF16; normas, routers y tensores de control en BF16/FP32 |
| Idiomas soportados | Coreano e ingles (fine-tuning post-entrenamiento); el modelo base Qwen4-35B-A3B no especifica idiomas en la informacion disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 61,15 GB totales: 59,35 GB LM+PLE, 893,2 MB vision, 912,9 MB MTP |

## Arquitectura y entrenamiento

Pine-1-Preview parte de Qwen/Qwen4-35B-A3B y conserva su arquitectura hibrida: 40 capas organizadas como 10 bloques de (3 x Gated DeltaNet + 1 x Sparse Attention), con dimension oculta de 2.048, 32 cabezas V / 16 QK en DeltaNet (head dim 128) y 16 Q / 2 KV en atencion dispersa (head dim 256). El MoE tiene 256 expertos enrutados de dimension 512, de los que se activan 8 enrutados y 1 compartido por token. El vocabulario es de 248.320 tokens con LM head sin atar (untied).

El post-entrenamiento consistio en supervised fine-tuning y reinforcement learning verificable en coreano e ingles. Incluye un cabezal MTP nativo de 31 tensores (K=1..3) entrenado con los pesos base congelados, que habilita decodificacion especulativa Lightning. Las tablas PLE n-gram (shards 0..127) aportan 20B parametros de embedding adicionales. La cuantizacion MLX 8-bit usa layout affine con group_size=64 y OBS, manteniendo en BF16/FP32 las normas, routers, tensores de control y todo el codificador de vision (333 tensores, 893,2 MB).

## Capacidades

- Generacion de texto multimodal: el codificador de vision se mantiene en BF16 sin perdida, por lo que el checkpoint conserva capacidad de entrada de imagenes.
- Razonamiento y codigo: el modelo base Qwen4-35B-A3B y el fine-tuning de Xylolabs apuntan a razonamiento, programacion y uso de herramientas.
- Tool calling / function calling: orientado explicitamente al uso de herramientas segun la descripcion del fine-tuning.
- Agentes y razonamiento multi-paso: soportado por el contexto de 1.048.576 tokens y el drafter MTP.
- Capacidades multilingues: coreano e ingles; no hay datos de otros idiomas.
- Decodificacion especulativa MTP nativa: drafter de 31 tensores integrado en `model-mtp.safetensors`.
- PLE n-gram embedding: 20B parametros de embedding adicionales con offload a SSD opcional en oMLX.

## Casos de uso

- Inferencia local en Mac: el checkpoint esta pensado para Apple Silicon con 96 GB o mas de memoria unificada, permitiendo ejecutar un MoE multimodal de 35B en local con `mlx-lm` u `oMLX` sin GPU dedicada.
- Asistente de codigo con contexto largo: la ventana de 1.048.576 tokens permite cargar repositorios completos y mantener conversaciones multi-turno sobre bases de codigo extensas.
- Atencion al cliente en coreano e ingles: el fine-tuning en ambos idiomas y el soporte de tool calling permiten integrar el modelo en flujos de soporte con llamadas a APIs internas.
- Analisis de imagenes con razonamiento: el codificador de vision en BF16 permite procesar capturas, diagramas o documentos escaneados y razonar sobre ellos en el mismo contexto de texto.
- Agentes automatizados multi-paso: el drafter MTP y el contexto largo son adecuados para tareas que requieren varias llamadas a herramientas y planificacion encadenada.
- Generacion de codigo en pipelines: con tool calling y razonamiento verificado mediante RL, puede integrarse en tareas de generacion y revision de codigo en CI/CD.
- Procesamiento de documentos largos: la ventana de un millon de tokens permite resumir o extraer informacion de libros y expedientes completos sin troceado.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion medidos en `mlx-lm` frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 61,15 GB | 0,021141 | 93,76 % | 0,027666 | 0,020919 | 94,16 % | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 61,15 GB de checkpoint; el autor recomienda Apple Silicon con 96 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 96 GB o superior; no se documentan GPU NVIDIA/AMD para este checkpoint MLX.
- Cabe en consumer GPU: no en GPU de consumo convencionales por el tamano de 61,15 GB; si en Macs de gama alta con memoria unificada.
- Opciones de despliegue: `mlx-lm` (>= 0.32.3 con soporte Qwen4) para texto; `oMLX` (>= 0.8.6rc1) para vision multimodal, offload PLE a SSD y decodificacion especulativa MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Offload: en Macs donde el checkpoint supera el 70 % de la memoria unificada, el autor recomienda activar `qwen4_ple_ssd_offload`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Preview-MLX-8bit | 35B totales / 3B activos (+20B PLE) | 1.048.576 | Apache-2.0 | Hugging Face (MLX) |
| Pine-1-Preview (BF16) | 35B totales / 3B activos (+20B PLE) | 1.048.576 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |

No hay datos de rendimiento comparativo entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: el fine-tuning se limita a coreano e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar los avisos de atribucion en `NOTICE`.
- Hardware: el checkpoint MLX esta orientado a Apple Silicon; no es directamente ejecutable en CUDA sin conversion.
- Dependencias: requiere `mlx >= 0.32.5` y `mlx-lm >= 0.32.3` (PR #2140) o `oMLX >= 0.8.6rc1`; versiones anteriores no soportan Qwen4.
- Memoria: con 61,15 GB de pesos, el offload PLE a SSD puede ser necesario en equipos con memoria unificada ajustada, con impacto en latencia.
- El checkpoint es una cuantizacion; puede haber degradacion menor frente a BF16 (KL ~0,02 en WikiText-2).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Organizacion en Hugging Face: https://huggingface.co/Xylolabs
- GitHub: https://github.com/XylolabsInc
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit/blob/main/accuracy-by-size.csv
