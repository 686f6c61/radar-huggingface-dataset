# SlayerLab/Wroblex-1.7B-v0.1

## Resumen

Wroblex-1.7B-v0.1 es un checkpoint experimental de 1.728.801.536 parámetros desarrollado por SlayerLab, consistente en un ajuste fino supervisado (SFT) de parámetros completos sobre `SlayerLab/Wrobel-1.7B-Preview`, que a su vez deriva de `LiquidAI/LFM3-1.7B-Base`. Está especializado en dominio legal polaco y se distribuye con la plantilla de chat oficial de LFM3 y el tokenizador sin modificar. El modelo resuelve el problema de responder preguntas de tipo test del examen de acceso a la abogacía, la notaría y el turno de oficio en Polonia, mejorando en +7,35 puntos porcentuales a su modelo base en el examen oficial del 26 de septiembre de 2026 (57,5% frente a 50,1%, 258/449 aciertos frente a 225/449, McNemar exacto p = 0,006).

La relevancia de este checkpoint es doble: por un lado, demuestra que un ajuste fino de dominio sobre un modelo de 1,7B puede superar de forma estadísticamente significativa a su base en una tarea legal concreta; por otro, publica una evaluación rigurosa con protocolo de rotación cíclica de opciones para reducir el sesgo de posición. El modelo es multilingüe limitado a polaco (principal) e inglés, con una ventana de contexto no especificada en la documentación disponible, y se publica bajo la LFM Open License v1.0 con restricción comercial por umbral de facturación anual de 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (liquid; misma que el modelo base) |
| Parametros totales | 1.728.801.536 (~1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en fp32/bf16 |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (licencia "other" en el Hub) |
| Formato de pesos | safetensors (librería transformers, requiere `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es LFM3, la familia "liquid" de LiquidAI, heredada sin cambios estructurales desde `LiquidAI/LFM3-1.7B-Base` a través de `SlayerLab/Wrobel-1.7B-Preview`. El checkpoint no modifica código ni tokenizador: solo los pesos, mediante ajuste fino supervisado de parámetros completos (full-parameter SFT). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset fuera del dominio legal, ni si hubo etapas de RLHF o DPO.

El dato de entrenamiento más relevante es que el SFT incluyó preguntas de los exámenes oficiales de acceso a las profesiones legales polacas de 2017 a 2025, publicados por el Ministerio de Justicia de Polonia. Esta decisión de diseño explica tanto la mejora en el examen de 2026 (que se mantuvo fuera del ajuste) como la advertencia de contaminación sobre benchmarks construidos con preguntas de esos años. La evaluación se realizó con un protocolo de log-verosimilitud de la letra de respuesta, promediado sobre tres rotaciones cíclicas del orden de opciones, en fp32 y sin recuperación.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con plantilla de chat oficial de LFM3.
- Respuesta a preguntas de opción múltiple (A/B/C) en dominio legal polaco, con precisión medida del 57,5% en el examen oficial de 2026.
- Razonamiento de dominio limitado: mejora en exámenes legales, pero sin acceso a legislación vigente ni a fuentes externas.
- Capacidad multilingüe restringida a polaco (principal) e inglés; no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión ni audio en la información disponible.
- Capacidad de instrucciones generales medida con IFEval (59,89 de precisión estricta a nivel de prompt, 541 prompts, decodificación greedy, hasta 1024 tokens nuevos).

## Casos de uso

- Preparación de opositores al examen de acceso a la abogacía, notaría y turno de oficio en Polonia: el modelo puede responder preguntas de tipo test con opciones A/B/C y explicar la respuesta, aprovechando su ajuste específico sobre exámenes de 2017-2025 y su evaluación en el examen de 2026.
- Asistente de estudio para estudiantes de Derecho polaco: generación de preguntas de repaso y resolución de supuestos prácticos con opciones múltiples, con la salvedad de que no debe usarse como fuente de derecho vigente.
- Clasificación y etiquetado de preguntas legales en pipelines de datos: el modelo puede asignar la opción correcta en conjuntos de preguntas de examen ya etiquetados, útil para construir datasets de evaluación o para filtrar contenido.
- Generación de borradores de respuestas a consultas legales en polaco, siempre con revisión humana y sin valor de asesoramiento legal, dado que el modelo no tiene acceso a legislación actualizada.
- Evaluación comparativa de modelos polacos: el checkpoint sirve como referencia reproducible para medir el efecto de un SFT de dominio sobre un base de 1,7B, con protocolo de log-verosimilitud documentado.
- Investigación sobre contaminación de benchmarks: al publicar explícitamente el solapamiento con exámenes de 2017-2025, el modelo es útil como caso de estudio para diseñar evaluaciones con conjuntos de retención temporal.
- Despliegue en entornos con recursos limitados: con 1,73B de parámetros y pesos en safetensors, puede ejecutarse en GPUs de consumo para tareas de generación de texto en polaco, aunque la calidad conversacional no está medida.

## Benchmarks y rendimiento

Evaluación en el examen oficial de acceso del 26 de septiembre de 2026 (449 preguntas únicas, tres hojas oficiales: abogado/asesor legal, notario, turno de oficio; protocolo de log-verosimilitud con tres rotaciones cíclicas de opciones, fp32, sin recuperación):

| Modelo | Precisión (449) |
|---|---:|
| Bielik-11B-v2.3-Instruct | 73,5% |
| **Wroblex-1.7B-v0.1** | **57,5%** |
| Wrobel-1.7B-Preview | 50,1% |
| Wrobel-1.7B-SFT | 49,2% |
| LFM3-1.7B-Base | 47,4% |

Diferencia frente al base: 258/449 frente a 225/449, +7,35 pp (IC 95% +2,2 a +12,5; McNemar exacto p = 0,006). Umbral de aprobado en el examen real: ~66,7%; azar: 33,3%. En un segundo protocolo (completar la frase sin letras de opción) la ganancia no es significativa (+1,6 pp), por lo que la mejora solo se confirma en respuesta de opción múltiple.

Evaluación general con lm-evaluation-harness 0.4.13 (0-shot, bf16), configuración de Post-Training Arena:

| Benchmark (métrica) | Wrobel-1.7B-SFT | Wroblex-1.7B-v0.1 |
|---|---:|---:|
| IFEval (prompt strict) | 65,62 | 59,89 |
| ARC-Easy (acc_norm) | 78,37 | 79,67 |
| ARC-Challenge (acc_norm) | 51,37 | 52,47 |
| HellaSwag (acc_norm) | 58,39 | 59,22 |
| PIQA (acc_norm) | 73,23 | 72,14 |
| MathQA (acc_norm) | 41,14 | 41,14 |
| MedMCQA (acc_norm) | 40,59 | 42,58 |
| WinoGrande (acc) | 60,46 | 59,83 |
| Social IQa (acc) | 44,52 | 44,98 |
| WSC273 (acc) | 74,73 | 72,89 |
| LAMBADA OpenAI (acc) | 53,44 | 50,65 |
| BLiMP (acc) | 81,69 | 81,54 |
| MultiBLiMP Polish (acc) | 95,26 | 94,35 |
| WikiText-2 bits-per-byte (menor es mejor) | 0,7141 | 0,7195 |
| WikiText-2 byte perplexity (menor es mejor) | 1,6404 | 1,6467 |

No medidos: EWoK, PubMedQA, GPQA Diamond y el panel de agentes de la arena. La columna Wrobel-1.7B-SFT es una remedición del mismo run y difiere ligeramente de los valores publicados en su model card.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,5 GB en fp16/bf16 (1,73B × 2 bytes) más overhead de activaciones y KV cache; ~1,8-2 GB en cuantización de 8 bits; ~1,0-1,2 GB en 4 bits. No se publican requisitos oficiales.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter como A100, H100 o L40S para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, por el tamaño de 1,73B, incluso en fp16 en tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers con `custom_code` (requerido por la arquitectura LFM3); no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión examen 2026 (449) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Bielik-11B-v2.3-Instruct | ~11B | no disponible | 73,5% | no disponible | Hugging Face |
| **Wroblex-1.7B-v0.1** | 1,73B | no disponible | 57,5% | LFM Open License v1.0 (restricción comercial >10 M USD) | Hugging Face |
| Wrobel-1.7B-Preview | ~1,73B | no disponible | 50,1% | no disponible | Hugging Face |
| Wrobel-1.7B-SFT | ~1,73B | no disponible | 49,2% | no disponible | Hugging Face |
| LFM3-1.7B-Base | ~1,73B | no disponible | 47,4% | no disponible | Hugging Face |

La comparación con Bielik-11B-v2.3-Instruct usa el mismo protocolo y el mismo código, pero no es comparable con cifras publicadas bajo otros protocolos. El modelo de 11B supera claramente al de 1,73B en el examen, lo que indica que el tamaño sigue siendo un factor limitante para el dominio legal polaco.

## Limitaciones y advertencias

- Advertencia de contaminación: el ajuste supervisado incluyó preguntas de los exámenes del Ministerio de Justicia de 2017-2025; benchmarks construidos con esos años (por ejemplo, la parte de examen de PolishLawLLM) pueden solaparse con el entrenamiento y no deben usarse para medir este modelo.
- Checkpoint experimental de investigación; no constituye asesoramiento legal. Las leyes cambian y el modelo no tiene acceso a legislación vigente, por lo que puede citar disposiciones obsoletas o erróneas.
- En textos de evaluación de Wikipedia polaca (117 artículos), el bits-per-byte es un 1,92% peor que el de un ajuste fino conversacional general del mismo base no publicado.
- El seguimiento de instrucciones es más débil que en `SlayerLab/Wrobel-1.7B-SFT` (IFEval 59,89 frente a 65,62); la calidad conversacional no está medida.
- La ganancia solo se confirma en elección entre opciones A/B/C; no es significativa sin letras de opción.
- Restricción de licencia: según la Sección 5 de la LFM Open License v1.0, el uso comercial está condicionado a que el usuario o su entidad jurídica no superen el umbral de 10 millones de dólares de facturación anual; por encima de ese umbral no está licenciado.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: alto en dominio legal por falta de acceso a fuentes actualizadas.
- Idiomas: solo polaco e inglés; no se documenta soporte de otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wroblex-1.7B-v0.1
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Modelo base original de LiquidAI: `LiquidAI/LFM3-1.7B-Base` (referenciado en la model card, sin URL explícita)
- Preguntas de examen del Ministerio de Justicia de Polonia: https://www.gov.pl/web/sprawiedliwosc/zestawy-pytan-testowych
- Post-Training Arena (configuración de evaluación): https://huggingface.co/spaces/SlayerLab/post-training-arena
- Licencia LFM Open License v1.0: archivo `LICENSE` en el repositorio del modelo
- Aviso de cambios: archivo `MODIFIED.txt` en el repositorio del modelo
