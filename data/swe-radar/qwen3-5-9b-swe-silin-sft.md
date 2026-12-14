# SWE-Radar/Qwen3.5-9B-SWE-Silin-SFT

## Resumen

Qwen3.5-9B-SWE-Silin-SFT es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo multimodal Qwen3.5-9B de Alibaba Qwen, desarrollado por SWE-Radar. El objetivo es especializar el modelo base en tareas de reparación de repositorios de software (resolución automática de issues de GitHub), un dominio conocido como coding agents o SWE agents. El modelo parte de una arquitectura transformer densa de aproximadamente 9.400 millones de parámetros con capacidades de imagen-texto a texto, y conserva el codificador visual congelado durante el entrenamiento.

La relevancia del modelo radica en su mejora medida sobre el modelo base en SWE-bench Verified: pasa del 43,2% al 63,0% de tareas resueltas en el conjunto completo de 500 tareas, una ganancia de 19,8 puntos porcentuales. El entrenamiento se realizó sobre 2.316 trayectorias de reparación exitosas del conjunto SWE-Silin, con una ventana de contexto máxima de 65.536 tokens y un protocolo de evaluación basado en vLLM y mini-swe-agent.

El modelo se distribuye en BF16 con safetensors, pensado para despliegue en transformers y entornos compatibles con endpoints. Su licencia e idiomas soportados no están declarados en la información disponible, lo que constituye una limitación importante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parámetros completos (full-SFT) del Qwen3.5-9B, un transformer denso de 9.400 millones de parámetros con torre visual y alineador multimodal. Durante el SFT se congelaron el codificador visual y el alineador, de modo que el entrenamiento afectó únicamente al cuerpo del modelo de lenguaje. El ajuste se realizó con ms-swift 4.4.2, FSDP2, precisión BF16, atención SDPA, kernels Liger y checkpointing de activaciones. La longitud máxima de secuencia fue de 65.536 tokens con packing desactivado, batch global de 16 (cuatro dispositivos, un microbatch por dispositivo y acumulación de cuatro), AdamW con betas (0,9; 0,95), weight decay 0,1, clipping de gradiente 1,0 y tasa de aprendizaje pico de 1e-5 con 5% de warmup y decaimiento coseno durante dos épocas y 290 pasos.

Los datos de entrenamiento provienen del split limpio de SWE-Silin: 2.316 trayectorias de entrenamiento y 257 de validación, con repositorios disjuntos entre splits y sin solapamiento de task IDs con la evaluación fija Verified 100. Cada trayectoria incluye una descripción de PR delimitada por etiquetas pr_description y respuestas de herramientas en XML. La plantilla de Qwen3.5 preservó el modo de razonamiento y aplicó la pérdida nativa default+ignore_empty_think. La pérdida de validación bajó de 1,4897 en el paso 0 a 0,9440 en el paso 290, con un mínimo intermedio de 0,9457 en la época 1.

## Capacidades

- Generación de código y reparación de repositorios: resolución de issues reales mediante edición de ficheros y ejecución de comandos en un bucle de agente.
- Razonamiento multi-paso con herramientas: uso de herramientas XML y planificación iterativa dentro de un agente tipo mini-swe-agent.
- Razonamiento explícito: la plantilla preserva las etiquetas think para el modo de pensamiento nativo del modelo base.
- Capacidades multimodales heredadas: pipeline image-text-to-text, aunque el codificador visual se mantiene congelado y no fue objeto del ajuste.
- Comprensión de descripciones de PR y contexto de repositorio en formato estructurado.
- Terminación controlada de episodios: el modelo aprende a emitir parches finales no vacíos y a reducir errores de formato repetido.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: soportado a través del protocolo de herramientas XML usado en el entrenamiento.

## Casos de uso

- Resolución automática de issues en repositorios: el modelo recibe una descripción de PR o issue y el estado del repositorio, y produce un parche que resuelve el problema. Es adecuado porque fue entrenado específicamente sobre trayectorias de reparación exitosas con contexto de hasta 65.536 tokens.
- Agente de CI/CD para corrección de tests fallidos: integrado en un pipeline que ejecuta la suite de tests, el modelo puede leer los fallos, localizar el código afectado y proponer un parche antes de la revisión humana.
- Mantenimiento de dependencias y refactorizaciones menores: tareas de dificultad baja y media (menos de una hora de fix), donde el modelo alcanza un 73,2% y un 63,2% de resolución respectivamente en SWE-bench Verified.
- Asistente de revisión de pull requests: el modelo puede analizar el diff y el contexto del repositorio para detectar errores lógicos, dado su buen rendimiento en tareas con logic_error (64,1%).
- Automatización de tareas de serialización y gestión de estado: útil en bases de código con errores de lifecycle_serialization y state_corruption, donde el modelo mejora 15,4 y 20,6 puntos porcentuales sobre el base.
- Generación de parches en entornos con herramientas restringidas: el protocolo XML y la baja tasa de errores de formato repetido (0 en el slice de 100 tareas) lo hacen apto para agentes que deben respetar un esquema estricto de herramientas.
- Evaluación e investigación en SWE agents: sirve como referencia reproducible para estudiar el efecto del SFT completo sobre tareas de reparación, con checkpoints y logs publicados.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-9B base | Full-Data SFT (paso 290) | Diferencia |
|---|---:|---:|---:|
| SWE-bench Verified (500 tareas) | 43,2% (216/500) | 63,0% (315/500) | +19,8 pp |
| SWE-bench Verified sin SymPy (425 tareas) | 43,3% (184/425) | 63,8% (271/425) | +20,5 pp |
| Verified 100 (slice fijo) | 42,0% (42/100) | 52,0% (52/100) | +10,0 pp |
| Verified 400 (slice disjunto) | no disponible | 65,75% (263/400) | no disponible |

Desglose por dificultad en las 500 tareas:

| Dificultad oficial | Tareas | Base | SFT | Diferencia |
|---|---:|---:|---:|---:|
| Fix < 15 min | 194 | 60,8% | 73,2% | +12,4 pp |
| 15 min – 1 hora | 261 | 36,8% | 63,2% | +26,4 pp |
| 1 – 4 horas | 42 | 4,8% | 19,0% | +14,3 pp |
| > 4 horas | 3 | 0,0% | 0,0% | 0,0 pp |

Métricas de fiabilidad del agente:

| Medida | Base (100 tareas) | SFT (100 tareas) | SFT (500 tareas) |
|---|---:|---:|---:|
| Resueltas oficialmente | 42 | 52 | 315 |
| Parche final no vacío | 76 | 88 | 449 |
| Parche vacío | 24 | 12 | 51 |
| LimitsExceeded (250 pasos) | 14 | 8 | 37 |
| ContextWindowLimit | 5 | 4 | 10 |
| RepeatedFormatError | 4 | 0 | 3 |
| ≥100 comandos idénticos consecutivos | 11 | 0 | 1 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24-32 GB para contexto moderado.
- Cuantización a 8 bits: alrededor de 9,4 GB de pesos; cuantización a 4 bits: alrededor de 4,7 GB, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en BF16 pero con margen ajustado para secuencias largas.
- Consumer GPU: viable en RTX 4090 y RTX 3090 con cuantización o contextos reducidos; en GPUs de 16 GB requeriría cuantización a 8 o 4 bits.
- Opciones de despliegue: transformers, vLLM (protocolo usado en la evaluación), TGI y llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen3.5-9B-SWE-Silin-SFT | 9,4 B | 65.536 | 63,0% (500 tareas) | no disponible | Hugging Face |
| Qwen3.5-9B (base) | 9,4 B | no disponible | 43,2% (500 tareas) | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base Qwen3.5-9B antes de desplegar en producción.
- Idiomas no declarados: el soporte multilingüe no está documentado y el entrenamiento se centró en trayectorias de repositorios, probablemente en inglés.
- Riesgo de alucinación en parches: aunque el modelo genera parches no vacíos en el 89,8% de las tareas del conjunto de 500, solo resuelve oficialmente el 63,0%, por lo que un parche plausible puede ser incorrecto.
- Degradación en subtipos concretos: en exception_handling el modelo empeora 13,3 puntos porcentuales respecto al base, lo que sugiere sobreajuste a ciertos patrones.
- Tareas de alta complejidad: en tareas de más de 4 horas de fix el modelo no resuelve ninguna de las 3 evaluadas; en el rango de 1 a 4 horas solo alcanza el 19,0%.
- Límite de contexto en producción: aunque el entrenamiento usa 65.536 tokens, el agente puede agotar la ventana (10 casos en 500 tareas), lo que requiere gestión externa del contexto.
- Codificador visual congelado: las capacidades de imagen no fueron ajustadas, por lo que su rendimiento multimodal es el del modelo base.
- Sesgos: no se documentan análisis de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SWE-Radar/Qwen3.5-9B-SWE-Silin-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de evaluación base: https://huggingface.co/datasets/SWE-Radar/Qwen3.5-9b-Verified-Eval
- Resumen de comparación Verified 500: training_artifacts/verified500_comparison.json (en el repositorio del modelo)
- Resumen de comparación pareada 100: training_artifacts/comparison.json (en el repositorio del modelo)
- Log de entrenamiento: training_artifacts/logging.jsonl (en el repositorio del modelo)
- Historial del trainer: training_artifacts/checkpoint-290_trainer_state.json (en el repositorio del modelo)
- Curva de pérdida: training_artifacts/training_loss.png (en el repositorio del modelo)
