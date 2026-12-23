# Xylolabs/Pine-1-Preview-MLX-4bit

## Resumen

Pine-1-Preview-MLX-4bit es una cuantización en 4 bits para Apple MLX del modelo multimodal Pine-1-Preview, desarrollado por Xylolabs. Pine-1-Preview es un modelo MoE (mixture of experts) de 35.000 millones de parámetros totales con 3.000 millones activos (35B-A3B), afinado a partir de Qwen4-35B-A3B para razonamiento, programación y uso de herramientas, con soporte nativo de visión y de coreano.

La versión MLX-4bit ocupa 36,15 GB en disco e incluye el codificador de visión en BF16 (893 MB), fragmentos n-gram PLE de capa 2 y un drafter MTP en 8 bits (913 MB). Está pensada para ejecutarse en Macs con Apple Silicon de 48-64 GB o más, ofreciendo una alternativa de menor huella de memoria frente a la versión MLX-8bit (61,15 GB).

Su relevancia radica en que permite ejecutar localmente un modelo MoE multimodal de 35B con decodificación especulativa (MTP) y razonamiento avanzado en hardware de consumo de Apple, con una licencia permisiva Apache-2.0 y una degradación de precisión medida y documentada frente a BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas Gated DeltaNet + Sparse Attention, 256 expertos |
| Parámetros totales | 35B (modelo base Pine-1-Preview); la cuantización MLX-4bit ocupa 36,15 GB |
| Parámetros activos | 3B (35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 4-bit: expertos enroutados 4/5-bit affine (group_size=64), PLE 4-bit, atención/DeltaNet/embeddings/lm_head 8-bit, normas/routers/visión BF16/FP32; MTP drafter 8-bit |
| Idiomas soportados | no disponible (la model card del base menciona soporte de coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); incluye model-vision.safetensors, model-mtp.safetensors y shards PLE |

## Arquitectura y entrenamiento

Pine-1-Preview es un modelo MoE multimodal derivado de Qwen4-35B-A3B mediante fine-tuning. Su arquitectura combina 40 capas híbridas de Gated DeltaNet (atención lineal de estado) y Sparse Attention, con 256 expertos y un total de 35.000 millones de parámetros de los cuales 3.000 millones están activos por token. Incorpora una tabla n-gram de 20B parámetros (PLE, capa 2) para decodificación especulativa, un codificador de visión y un drafter MTP nativo.

La cuantización MLX-4bit aplica precisión diferenciada: los expertos enroutados usan 4/5-bit affine con group_size=64, el PLE 4-bit, y las capas críticas (atención, DeltaNet, embeddings y lm_head) se mantienen en 8-bit, mientras que normas, routers y visión permanecen en BF16/FP32. El drafter MTP se cuantiza a 8-bit. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto multimodal (texto e imagen) con pipeline de text-generation.
- Razonamiento avanzado, demostrado en benchmarks como AIME 2026 y GPQA Diamond.
- Generación de código y resolución de problemas de programación (LiveCodeBench, HumanEval+).
- Uso de herramientas y function calling, con resultados en AutomationBench y IFEval.
- Razonamiento multi-paso y agentes, con soporte de MTP para decodificación especulativa.
- Capacidades multilingües con énfasis en coreano (KMMLU-Pro, KoBALT) y bajo leakage CJK (8,7%).
- Modo de visión mediante codificador BF16 incluido en el repositorio.
- Decodificación especulativa nativa mediante drafter MTP en 8-bit.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código en entornos de desarrollo sin conexión, aprovechando su rendimiento en LiveCodeBench v6 (57,7%) y HumanEval+ (78,7%) y su integración con mlx-lm.
- Automatización de flujos de trabajo con herramientas: su capacidad de function calling y agentes (AutomationBench 26,7% en Zapier 60Q) permite orquestar tareas multi-paso en aplicaciones de escritorio.
- Análisis de documentos con imágenes: el codificador de visión BF16 permite procesar capturas, diagramas o documentos escaneados junto con texto en un mismo flujo.
- Razonamiento matemático y científico: con un 83,3% en AIME 2026 y 86,4% en GPQA Diamond, es adecuado para tutoría o resolución de problemas técnicos en local.
- Atención al cliente multilingüe con énfasis en coreano: su buen desempeño en KMMLU-Pro (70,2%) y KoBALT (55,1%) lo hace útil para aplicaciones en ese idioma.
- Investigación y prototipado en Apple Silicon: al ocupar 36,15 GB, permite experimentar con un MoE de 35B en Macs de 48-64 GB sin depender de GPUs dedicadas.
- Evaluación de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a BF16, útil para estudios de degradación por cuantización en MLX.

## Benchmarks y rendimiento

Datos de benchmarks del modelo base Pine-1-Preview (no específicos de la cuantización MLX-4bit):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parámetros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3% / 86,4% | 90,0% / 86,9% | 93,3% / 80,3% | 93,3% / 85,1% |
| MMLU-Pro / SuperGPQA | 83,6% / 64,8% | 82,7% / 59,8% | 80,4% / 59,8% | 84,6% / 66,5% |
| LiveCodeBench v6 / HumanEval+ | 57,7% / 78,7% | 66,3% / 80,5% | 55,4% / 78,7% | 56,6% / 91,8% |
| IFEval (EN) / IFBench | 90,4% / 50,9% | 96,3% / 86,9% | 86,7% / 81,1% | 89,6% / 45,9% |
| CLIcK / KMMLU-Pro / KoBALT | 79,8% / 70,2% / 55,1% | 90,8% / 75,6% / 65,4% | 84,9% / 72,5% / 58,9% | 82,7% / 72,2% / 60,1% |
| AutomationBench (Zapier 60Q) | 26,7% | 13,3% | 1,7% | 46,7% |
| KoBALT-700 CJK Leak ↓ | 8,7% | 13,7% | 28,1% | 59,4% |

Métricas de precisión de la cuantización MLX-4bit frente a BF16 (medidas en mlx-lm):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,021141 | 93,76% | 0,027666 | 0,020919 | 94,16% | 7/7 |
| MLX-4bit | 36,15 GB | 0,035871 | 92,10% | 0,041362 | 0,043594 | 92,02% | 7/7 |

## Requisitos de hardware

- VRAM/almacenamiento: 36,15 GB de pesos en disco para la cuantización MLX-4bit; requiere Macs con Apple Silicon de 48-64 GB o más (la versión MLX-8bit está recomendada para 96 GB o más).
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada de 48 GB o superior; no está orientado a GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de 48-64 GB; no aplica a RTX/A100/H100 por el formato MLX.
- Opciones de despliegue: mlx-lm (>= 0.32.3) para texto; oMLX (>= 0.8.6rc1) para visión, offload SSD de PLE y decodificación MTP; el modelo base soporta vLLM 0.36.0 o nightly y Transformers 5.27.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pine-1-Preview-MLX-4bit | 35B-A3B | no disponible | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Hugging Face |
| Solar Mini 4.5 | 34B-A3B | no disponible | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | no disponible | no disponible |

En benchmarks, Pine-1-Preview supera a Solar Mini 4.5 y Mi:dm K 3.0 Pro en MMLU-Pro (83,6% frente a 82,7% y 80,4%), pero queda por detrás en AIME 2026 y en tareas de código e instrucciones. Frente a Qwen4-35B-A3B, Pine-1-Preview mejora en AutomationBench (26,7% frente a 46,7% de Qwen4, aunque Qwen4 es superior) y reduce drásticamente el leakage CJK (8,7% frente a 59,4%).

## Limitaciones y advertencias

- La cuantización 4-bit introduce degradación medible: KL de 0,035871 en WikiText-2 y top-1 del 92,10% frente a BF16, superior a la de MLX-8bit.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas específicas.
- Longitud de contexto no disponible, lo que limita la planificación de aplicaciones con ventanas largas.
- Idiomas soportados no disponibles; el soporte de coreano se menciona en el modelo base, pero no se detalla la cobertura completa.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE.
- Requiere hardware Apple Silicon; no es desplegable en GPUs NVIDIA con MLX.
- La model card advierte de correcciones en benchmarks (límites de tokens y fallos de evaluación) que pueden afectar a comparaciones con otros modelos.
- El modelo es una versión "Preview", sin garantía de estabilidad para producción.

## Enlaces

- Hugging Face (MLX-4bit): https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Versión GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Versión MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit/blob/main/accuracy-by-size.csv
