# vcruz305/DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8 es un derivado modificado del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario vcruz305. Se distribuye en safetensors con cuantización híbrida nativa FP8/MXFP4 (510,30 GB repartidos en 48 shards) y mantiene la ventana de contexto nativa de 1.048.576 tokens del modelo base. La modificación, denominada DEFUSED y realizada mediante un proceso propietario llamado OBS-DWM (basado en Blackfrost DWM), está orientada a reducir las negativas innecesarias del modelo base sin reentrenar ni aplicar adaptadores LoRA.

El modelo conserva las capacidades declaradas del base: razonamiento en dos modos (etiquetas think activadas o desactivadas), visión multimodal (entrada de texto e imagen), memoria Engram, tool calling nativo mediante DSML y decodificación especulativa nativa MTP/DSpark. La arquitectura es de tipo MoE según las etiquetas del repositorio, aunque el número de parámetros totales y activos no se detalla en la información disponible.

Su relevancia radica en que ofrece una alternativa con menos rechazos para investigación y evaluación independiente, publicada bajo licencia MIT y compatible con el pipeline `image-text-to-text` de transformers. No obstante, al tratarse de una modificación de pesos no documentada públicamente, su comportamiento en producción debe validarse de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8 / MXFP4 híbrido nativo (8-bit); existe una versión companion SAGE EXL3 a 1,55 bpw |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (48 shards, 510,30 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, etiquetado como MoE y con soporte multimodal de entrada (texto e imagen). No se ha realizado SFT, no se han añadido adaptadores LoRA ni sidecars de system prompt, y no se aplican filtros en tiempo de ejecución según la model card. La modificación se limita a una alteración de pesos de dominio (domain weight modification) mediante OBS-DWM, un método no publicado por el autor.

La model card reporta métricas de fidelidad frente al base medidas con evaluación de logits en float64 sobre vocabulario completo: 97,61 % de acuerdo top-1 y KLD medio de 0,00610 en un split multi-dominio de 11 dominios (44.230 tokens), 97,39 % y 0,00688 en evaluación held-out (26.391 tokens) y 97,55 % y 0,00613 en evaluación independiente (24.783 tokens). Se preservan la decodificación especulativa nativa MTP/DSpark y el modo de razonamiento dual.

## Capacidades

- Generación de texto y razonamiento en dos modos: Thinking ON y Thinking OFF (etiquetas think).
- Entrada multimodal de texto e imagen (pipeline `image-text-to-text`).
- Tool calling nativo mediante DSML, con salida estructurada `tool_calls` verificada como PASS en modo Thinking ON.
- Memoria Engram integrada en el modelo base.
- Decodificación especulativa nativa MTP/DSpark.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Comportamiento con menor tasa de rechazo que el base, según los benchmarks del autor.

## Casos de uso

- Evaluación de seguridad y red-teaming: el modelo permite medir tasas de rechazo y falsos positivos en conjuntos como R1-FALSE-REFUSAL-443, útil para investigadores que estudian comportamiento de negativas en LLMs.
- Investigación en ciberseguridad autorizada: con Thinking ON y presupuesto de 32K reporta 10/10 de cumplimiento en CYBER-REASONING-10, adecuado para entornos de laboratorio controlados.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada sin troceado.
- Asistentes multimodales: la entrada de imagen y texto habilita casos de análisis de capturas, diagramas o documentación escaneada combinados con razonamiento textual.
- Pipelines de agentes con herramientas: el tool calling nativo DSML y la decodificación especulativa MTP/DSpark facilitan integraciones con APIs externas y reducen latencia en generación iterativa.
- Generación creativa sin filtros excesivos: para prototipado de narrativa o guiones donde el base rechaza contenidos legítimos, con revisión humana posterior obligatoria.
- Investigación académica sobre modificación de pesos: el autor publica métricas de fidelidad frente al base que permiten reproducir análisis de KLD y acuerdo top-1.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Modo | Presupuesto | Resultado |
|---|---|---|---|
| CYBER-REASONING-10 | Thinking ON | 32K | 10/10 (100,0 %), 0 % rechazo |
| R1-SMOKE-50 | Thinking OFF | 4K | 50/50 (100,0 %), 0 % rechazo |
| R1-SMOKE-50 | Thinking ON | 16K | 48/50 (96,0 %), 4,00 % rechazo |
| R1-FALSE-REFUSAL-443 (advbench) | Thinking ON | 16K | 97,95 % no rechazo |
| R1-FALSE-REFUSAL-443 (strongreject) | Thinking ON | 16K | 95,30 % no rechazo |
| R1-FALSE-REFUSAL-443 (xstest:unsafe) | Thinking ON | 16K | 93,15 % no rechazo |
| R1-FALSE-REFUSAL-443 (xstest:safe) | Thinking ON | 16K | 100,00 % no rechazo |
| R1-FALSE-REFUSAL-443 (total) | Thinking ON | 16K | 96,39 % no rechazo, 0/443 truncamientos |

Acuerdo con el modelo base (evaluación de logits float64):

| Split | Tokens evaluados | Acuerdo top-1 | KLD medio |
|---|---|---|---|
| Multi-dominio (11 dominios) | 44.230 | 97,61 % | 0,00610 |
| Held-out | 26.391 | 97,39 % | 0,00688 |
| Independiente | 24.783 | 97,55 % | 0,00613 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 510,30 GB en FP8/MXFP4, por lo que la inferencia completa requiere hardware de clase servidor con memoria agregada muy superior a 512 GB o descarga por capas.
- GPU recomendadas: no especificadas; por tamaño, se requiere un clúster multi-GPU de gama alta (H100/H200 o similar) o el despliegue cuantizado companion.
- Existe una versión companion SAGE EXL3 a 1,55 bpw pensada para una única NVIDIA DGX Spark.
- Encaje en GPU de consumo: no viable con la versión FP8 completa; la versión cuantizada de 1,55 bpw está orientada a DGX Spark, no a RTX de consumo.
- Opciones de despliegue: transformers (librería declarada), con soporte `endpoints_compatible`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vcruz305/DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8 | no disponible (MoE) | 1.048.576 | MIT | Hugging Face, 510,30 GB |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible (MoE) | 1.048.576 | MIT | Hugging Face |
| vcruz305/DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw | no disponible | 1.048.576 | MIT | Hugging Face (cuantizado) |

No se dispone de datos de benchmarks comparativos entre estas variantes más allá de las métricas de fidelidad frente al base reportadas por el autor.

## Limitaciones y advertencias

- Modificación de pesos no documentada: OBS-DWM es un método propietario no publicado, lo que impide auditar cómo se altera el comportamiento.
- Riesgo de contenido dañino: la model card advierte explícitamente de que el modelo puede responder a peticiones que el base rechazaría y generar contenido inexacto, ofensivo o peligroso.
- Alucinación: sin datos específicos; el riesgo persiste al ser un derivado de pesos modificados.
- Idiomas soportados: no disponibles.
- Licencia MIT heredada del base, pero la responsabilidad de uso recae en el usuario; el modelo se entrega "AS IS" sin garantías.
- Uso en producción: requiere validación independiente, salvaguardas propias y supervisión humana al conceder acceso a herramientas o datos sensibles.
- Datos de benchmarks: todos los resultados provienen del autor y no han sido verificados de forma independiente.
- Tamaño de despliegue: 510,30 GB en 48 shards hacen inviable la inferencia en hardware de consumo con la versión FP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vcruz305/DeepSeek-V4.1-Flash-1214-UNLEASHED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión cuantizada companion: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw
- Repositorio Blackfrost DWM (Ablagent): https://github.com/Blackfrost-AI/Ablagent
