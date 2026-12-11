# SWE-Radar/Qwen3.5-9B-SWE-Silin-SFT

## Resumen

Qwen3.5-9B-SWE-Silin-SFT es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base Qwen3.5-9B, desarrollado por SWE-Radar. El objetivo es especializar el modelo en tareas de reparación de repositorios de software, es decir, resolver problemas reales de ingeniería de software a partir de una descripción de PR y un conjunto de herramientas XML para inspeccionar y modificar el código. El modelo parte de una arquitectura multimodal image-text-to-text de Qwen, con aproximadamente 9.400 millones de parámetros totales (9.409.813.744 según safetensors).

El ajuste se realizó sobre 2.316 trayectorias de entrenamiento y 257 de validación del conjunto SWE-Silin, con repositorios disjuntos entre splits y sin solapamiento de IDs con la evaluación fija Verified 100. El resultado principal es una mejora de +19,8 puntos porcentuales en SWE-bench Verified (500 tareas) respecto al modelo base: del 43,2% al 63,0% de pass@1. Es relevante ahora porque demuestra que un SFT de parámetros completos sobre trayectorias de agente de código puede llevar un modelo de 9B a un rendimiento competitivo en una de las evaluaciones de referencia para agentes de software.

La model card documenta con detalle el protocolo de entrenamiento (ms-swift 4.4.2, FSDP2, BF16, Liger kernels), la curva de pérdida de validación y desgloses por dificultad, tipo de error y dominio de repositorio, lo que facilita la reproducibilidad y la evaluación crítica del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; vision encoder y aligner congelados durante el SFT |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (la model card solo publica pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), librería transformers |
| Modelo base | Qwen/Qwen3.5-9B |
| Checkpoint | optimizer step 290 (2 épocas) |
| Tamaño del repo | 36,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text. Durante el SFT se congelaron el codificador de visión y el aligner, de modo que el ajuste afectó únicamente a los parámetros del modelo de lenguaje. El entrenamiento se ejecutó con ms-swift 4.4.2, FSDP2, precisión BF16, atención SDPA, kernels de Liger y activation checkpointing. La longitud máxima de secuencia fue de 65.536 tokens con packing desactivado; cuatro dispositivos procesaron una trayectoria por microbatch y acumularon cuatro microbatches por actualización, resultando en un batch global de 16. El dataloader barajó el conjunto de entrenamiento en cada época con semilla 42.

El optimizador fue AdamW con betas (0,9, 0,95), weight decay 0,1 y clipping de gradiente en 1,0. La tasa de aprendizaje máxima fue 1e-5 con un 5% de warmup seguido de decaimiento coseno durante dos épocas y 290 actualizaciones. La plantilla de Qwen3.5 preservó el modo de razonamiento (etiquetas think) y usó la pérdida nativa default+ignore_empty_think. Los datos consisten en 2.316 trayectorias de entrenamiento y 257 de validación del split limpio de SWE-Silin, con repositorios disjuntos y descripciones de PR delimitadas por etiquetas pr_description y respuestas de herramientas en XML. La pérdida de validación evolucionó de 1,4897 (paso 0) a 0,9440 (paso 290), con un mínimo intermedio de 0,9457 en la época 1.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) preservado por la plantilla de Qwen3.5.
- Reparación de repositorios de software: localización de fallos, edición de código y generación de parches a partir de una descripción de PR.
- Uso de herramientas en formato XML (tool calling) para inspeccionar ficheros, ejecutar comandos y aplicar cambios dentro de un bucle de agente.
- Razonamiento multi-paso orientado a agentes de código (protocolo mini-swe-agent + vLLM en la evaluación).
- Capacidades multimodales heredadas del modelo base (image-text-to-text), aunque el codificador de visión quedó congelado y no se especializó.
- Generación de parches finales no vacíos: 449 de 500 tareas en SWE-bench Verified frente a 76 de 100 en el modelo base (escala distinta, pero indicativa de menor tasa de parches vacíos).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Reparación automática de issues en repositorios: dado un PR description y acceso a herramientas XML, el modelo explora el código, identifica el fallo y genera un parche; es adecuado por su entrenamiento específico en trayectorias SWE-Silin y su rendimiento del 63,0% en SWE-bench Verified.
- Agente de CI/CD para triaje de fallos: integrado en un pipeline, puede recibir el fallo de tests y proponer un parche candidato antes de la revisión humana, reduciendo el tiempo de resolución en bugs de dificultad media (63,2% en tareas de 15 min–1 hora frente a 36,8% del base).
- Asistente de mantenimiento de código legacy: su ventana de 65.536 tokens permite cargar ficheros y contexto de repositorio amplios para tareas de refactorización y corrección de errores de lógica (64,1% en tareas con logic_error).
- Automatización de corrección de errores de estado y serialización: el desglose muestra mejoras de +20,6 pp en state_corruption y +15,4 pp en lifecycle_serialization, útil en pipelines de validación de servicios.
- Generación de parches en entornos con herramientas restringidas: el formato XML de respuestas de herramientas facilita integrarlo en harness de agentes tipo mini-swe-agent con vLLM.
- Evaluación interna de agentes de código: sirve como referencia de checkpoint SFT para comparar contra el base Qwen3.5-9B en tareas de reparación, con métricas de parches vacíos y terminación documentadas.
- Investigación en SFT de agentes: la model card publica logs, trainer state y artefactos de comparación, lo que permite reproducir el entrenamiento y analizar la curva de pérdida.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-9B base | SFT step 290 | Diferencia |
|---|---:|---:|---:|
| SWE-bench Verified 500 (pass@1) | 43,2% (216/500) | 63,0% (315/500) | +19,8 pp (+99) |
| Verified sin SymPy (425 tareas) | 43,3% (184/425) | 63,8% (271/425) | +20,5 pp (+87) |
| Verified 100 fijo | 42/100 | 52/100 | +10 pp |
| Verified 400 restante | no disponible | 263/400 (65,75%) | no disponible |

Desglose por dificultad oficial (500 tareas):

| Dificultad | Tareas | Base | SFT | Diferencia |
|---|---:|---:|---:|---:|
| <15 min fix | 194 | 60,8% | 73,2% | +12,4 pp |
| 15 min–1 hora | 261 | 36,8% | 63,2% | +26,4 pp |
| 1–4 horas | 42 | 4,8% | 19,0% | +14,3 pp |
| >4 horas | 3 | 0,0% | 0,0% | 0,0 pp |

Desglose por subtipo de error (n ≥ 12):

| Subtipo | Tareas | Base | SFT | Diferencia |
|---|---:|---:|---:|---:|
| logic_error | 368 | 41,8% | 64,1% | +22,3 pp |
| type_mismatch | 43 | 53,5% | 62,8% | +9,3 pp |
| state_corruption | 34 | 38,2% | 58,8% | +20,6 pp |
| lifecycle_serialization | 26 | 46,2% | 61,5% | +15,4 pp |
| exception_handling | 15 | 46,7% | 33,3% | -13,3 pp |
| improper_validation | 12 | 33,3% | 58,3% | +25,0 pp |

Métricas de fiabilidad del agente:

| Medida | Base (100 tareas) | SFT (100 tareas) | SFT (500 tareas) |
|---|---:|---:|---:|
| Resueltas oficialmente | 42 | 52 | 315 |
| Parche final no vacío | 76 | 88 | 449 |
| Parche vacío | 24 | 12 | 51 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos (9.409.813.744 parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB para contexto moderado.
- Cuantización: la model card solo publica BF16; no se ofrecen pesos GGUF ni cuantizados. Para reducir VRAM habría que cuantizar externamente (por ejemplo, con llama.cpp o GPTQ/AWQ), sin garantía de calidad documentada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado; para la ventana completa de 65.536 tokens se necesita memoria adicional significativa.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto reducido; en GPUs de 16 GB requeriría cuantización no publicada.
- Despliegue: transformers (librería indicada), vLLM (usado en la evaluación con mini-swe-agent), ms-swift para entrenamiento; no se documentan Ollama, TGI ni llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen3.5-9B-SWE-Silin-SFT | 9,41B | 65.536 | 63,0% (500) | no disponible | Hugging Face |
| Qwen3.5-9B (base) | 9,41B | no disponible | 43,2% (500) | no disponible | Hugging Face |
| Qwen3.5-9B-SWE-Silin-Subset-LogicError-SFT | 9,41B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base Qwen3.5-9B y la del checkpoint antes de producción.
- Idiomas no documentados: no hay información sobre cobertura multilingüe más allá de lo heredado del base.
- El modelo está especializado en reparación de repositorios; su rendimiento en otras tareas de código o texto no está evaluado.
- Regresión en exception_handling: el SFT empeora -13,3 pp en ese subtipo (5/15 frente a 7/15 del base), lo que indica un posible sobreajuste a los patrones de SWE-Silin.
- Tareas de más de 4 horas: 0% de resolución en las 3 tareas de esa categoría; no es adecuado para problemas de alta complejidad.
- Riesgo de alucinación y de parches vacíos: aunque la tasa de parches vacíos baja de 24/100 a 12/100 en el slice de 100, en las 500 tareas quedan 51 parches vacíos.
- Sesgos: no documentados en la información proporcionada.
- Solo se publican pesos BF16; no hay cuantizaciones oficiales, lo que limita el despliegue en hardware modesto.
- El entrenamiento usó 2.316 trayectorias con repositorios disjuntos de validación, pero el rendimiento puede degradarse en dominios de repositorio no representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWE-Radar/Qwen3.5-9B-SWE-Silin-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo complementario (subset logic_error): https://huggingface.co/SWE-Radar/Qwen3.5-9B-SWE-Silin-Subset-LogicError-SFT
- Dataset de evaluación del base: https://huggingface.co/datasets/SWE-Radar/Qwen3.5-9b-Verified-Eval
- Artefactos de entrenamiento (rutas relativas al repo): training_artifacts/training_loss.png, training_artifacts/logging.jsonl, training_artifacts/checkpoint-290_trainer_state.json, training_artifacts/verified500_comparison.json, training_artifacts/comparison.json, training_artifacts/verified-domain-pass-at-1.png, training_artifacts/verified-capability-matrix.png
