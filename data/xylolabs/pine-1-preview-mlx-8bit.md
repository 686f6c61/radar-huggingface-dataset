# Xylolabs/Pine-1-Preview-MLX-8bit

## Resumen

Pine-1-Preview-MLX-8bit es una cuantizacion en formato MLX de 8 bits del modelo multimodal Pine-1-Preview de Xylolabs, un MoE de 35B de parametros totales con 3B activos (35B-A3B) afinado a partir de Qwen/Qwen4-35B-A3B para razonamiento, programacion y uso de herramientas, con soporte de coreano. El checkpoint original combina 40 capas hibridas Gated DeltaNet + Sparse Attention, 256 expertos, una tabla de n-gramas PLE de 20B, un codificador de vision y un drafter MTP nativo.

Esta variante redistribuye los pesos en el layout afine de MLX (`group_size=64`) con cuantizacion OBS en expertos enrutados, atencion densa, DeltaNet, expertos compartidos, tablas PLE, embeddings y `lm_head`, mientras mantiene en BF16/FP32 las normas, routers, tensores de control y los pesos de vision. El resultado ocupa 61,15 GB en disco e incluye el codificador de vision sin perdida (893,2 MB) y el drafter MTP (912,9 MB) empaquetados para decodificacion especulativa Lightning.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 35B-A3B en Apple Silicon con `mlx-lm` u `oMLX`, con una perdida de fidelidad medida frente a BF16 muy baja (KL de 0,021 en WikiText-2 y 93,76% de acuerdo top-1), algo critico para modelos MoE cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas Gated DeltaNet + Sparse Attention, 256 expertos, tabla PLE de n-gramas de 20B, codificador de vision |
| Parametros totales | 35B (modelo base); cuantizacion de 61,15 GB en disco |
| Parametros activos | 3B (designacion 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con `group_size=64` y OBS (MLX); vision, normas, routers y tensores de control en BF16/FP32 |
| Idiomas soportados | no disponible (la model card del modelo base menciona soporte de coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (`model-vision.safetensors`, `model-mtp.safetensors`, `shards.0..127`) |

## Arquitectura y entrenamiento

El modelo base Pine-1-Preview es un MoE multimodal derivado de Qwen/Qwen4-35B-A3B mediante fine-tuning orientado a razonamiento, codigo y tool use. Su columna vertebral combina 40 capas hibridas en las que se alternan Gated DeltaNet (atencion lineal con estado recurrente) y Sparse Attention, con 256 expertos por capa y un mecanismo PLE (n-gram tables) de 20B parametros almacenado en 128 shards. Incorpora ademas un codificador de vision y un drafter MTP (multi-token prediction) nativo de 31 tensores entrenado para decodificacion especulativa.

La cuantizacion de esta variante aplica cuantizacion afine de 8 bits con optimizacion OBS (Optimal Brain Surgeon) sobre los expertos enrutados, atencion densa, DeltaNet, expertos compartidos, tablas PLE, embeddings y `lm_head`, preservando en BF16/FP32 las normas, routers, tensores de control y el codificador de vision. El drafter MTP se empaqueta en layout `oMLX` de 8 bits (912,9 MB, 76 tensores) para habilitar decodificacion especulativa Lightning. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) en el modelo base.
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench, HumanEval+).
- Matematicas de competicion y razonamiento cientifico (AIME, GPQA Diamond).
- Capacidades multimodales de vision: el checkpoint incluye el codificador de vision sin perdida y el pipeline `oMLX` permite inferencia con imagenes.
- Soporte de tool calling, function calling y agentes, con resultados en AutomationBench.
- Capacidades multilingues con soporte destacado de coreano (CLIcK, KMMLU-Pro, KoBALT) y bajo leakage CJK (8,7% en KoBALT-700).
- Decodificacion especulativa nativa mediante drafter MTP integrado.
- Offload de tablas PLE a SSD en `oMLX` para equipos con memoria unificada limitada.

## Casos de uso

- Asistente de programacion en local para Apple Silicon: el modelo puede generar y revisar codigo con tool calling, integrarse en flujos de edicion asistida y aprovechar el drafter MTP para reducir latencia en respuestas largas.
- Razonamiento matematico y cientifico en entornos privados: con 83,3% en AIME 2026 y 86,4% en GPQA Diamond, es adecuado para tutoria o resolucion de problemas donde no se puede enviar datos a la nube.
- Analisis de documentos e imagenes: el codificador de vision permite extraer informacion de capturas, diagramas o formularios y combinarla con texto en una misma conversacion.
- Agentes de automatizacion con herramientas: su soporte de function calling y agentes multi-paso lo hace util para orquestar APIs y tareas encadenadas, aunque AutomationBench (26,7%) queda por debajo de Qwen4-35B-A3B (46,7%).
- Atencion al cliente en coreano y otros idiomas: los resultados en KMMLU-Pro (70,2%) y KoBALT (55,1%) lo sitúan como opcion para despliegues multilingues con enfasis en coreano.
- Prototipado de investigacion en MLX: sirve como banco de pruebas para estudiar cuantizacion OBS, decodificacion especulativa MTP y offload PLE en hardware Apple.
- Generacion de codigo en pipelines de CI/CD: puede integrarse via `mlx-lm` u `oMLX` para revisiones automatizadas o generacion de tests, siempre que el entorno sea Apple Silicon.

## Benchmarks y rendimiento

Resultados del modelo base Pine-1-Preview frente a alternativas (la cuantizacion MLX-8bit no publica benchmarks de tareas, solo fidelidad frente a BF16):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 57,7% / 78,7% | 66,3% / 80,5% | 55,4% / 78,7% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| KoBALT-700 CJK Leak | 8,7% | 13,7% | 28,1% | 59,4% |

Fidelidad de la cuantizacion MLX-8bit frente a BF16 (medida en `mlx-lm`):

| Metrica | Valor |
|---|---:|
| Tamano | 61,15 GB |
| WikiText-2 KL / top-1 | 0,021141 / 93,76% |
| Chat KL | 0,027666 |
| Held-out KL / top-1 | 0,020919 / 94,16% |
| 7-Q check | 7/7 |

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 61,15 GB en disco; en Apple Silicon se recomienda al menos 80-96 GB de memoria unificada para cargarlo completo, o activar `qwen4_ple_ssd_offload` cuando supere el 70% de la memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M2/M3/M4 Ultra con 96 GB o mas). No esta pensado para GPU NVIDIA, ya que usa el formato MLX.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) ni en Macs con menos de 64 GB de memoria unificada sin offload agresivo.
- Opciones de despliegue: `mlx-lm` >= 0.32.3 con soporte Qwen4 (PR #2140) para texto; `oMLX` >= 0.8.6rc1 para vision multimodal, offload PLE a SSD y decodificacion especulativa MTP; requiere `mlx` >= 0.32.5.
- Latencia y throughput: no disponibles; el drafter MTP y el offload PLE estan orientados a mejorar el rendimiento en memoria limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-Preview-MLX-8bit | 35B-A3B | no disponible | Fidelidad KL 0,021 vs BF16; base con AIME 83,3%, MMLU-Pro 83,6% | Apache 2.0 | Hugging Face (MLX) |
| Solar Mini 4.5 | 34B-A3B | no disponible | AIME 90,0%, IFEval 96,3%, AutomationBench 13,3% | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | AIME 93,3%, AutomationBench 1,7% | no disponible | no disponible |
| Qwen4-35B-A3B | 35B-A3B | no disponible | AIME 93,3%, HumanEval+ 91,8%, AutomationBench 46,7% | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion de 8 bits introduce divergencia frente a BF16 (KL de 0,021-0,028), aceptable pero no nula; para tareas sensibles conviene validar con el checkpoint BF16.
- El modelo esta limitado a Apple Silicon por el formato MLX; no puede desplegarse en GPU NVIDIA ni en entornos CUDA sin reconvertir.
- El modelo base es un preview y la model card reporta correcciones de evaluacion (limites de tokens en Qwen4, fallos de grading en HumanEval+, BFCL, HLE y MBPP+), por lo que los benchmarks deben tomarse con cautela.
- AutomationBench bajo (26,7%) frente a Qwen4 (46,7%): el uso agente de herramientas puede requerir supervision adicional.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto no esta especificada; no planificar despliegues con ventanas largas sin verificarla.
- El offload PLE a SSD puede degradar la latencia en equipos con memoria unificada justa.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar `NOTICE` y atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/pine-1-preview-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Web de Xylolabs: https://xylolabs.com/en/
- Modelo origen Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
