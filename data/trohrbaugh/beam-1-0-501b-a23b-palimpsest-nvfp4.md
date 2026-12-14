# trohrbaugh/Beam-1.0-501B-A23B-palimpsest-NVFP4

## Resumen

Beam-1.0-501B-A23B-palimpsest-NVFP4 es una variante modificada del modelo base `reflection/Beam-1.0-501B-A23B-NVFP4`, publicada por el usuario trohrbaugh en colaboración con palimpsest-ai. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 501.000 millones de parámetros totales y 23.000 millones activos por token, cuantizado en formato NVFP4 de 4 bits y empaquetado en safetensors para su servicio con vLLM. El modelo está etiquetado como "heretic" y "abliteration", lo que indica que se ha aplicado una edición para eliminar o reducir los mecanismos de rechazo (refusal) del modelo original.

El propósito declarado de esta edición es dar prioridad a las solicitudes de hacking y ciberseguridad, reduciendo drásticamente la tasa de rechazo en esas categorías (de 23-24 rechazos sobre 26 solicitudes en el modelo base a 0-5 en esta variante, según los datos del autor). El modelo soporta inglés y chino, licencia Apache 2.0, y está pensado para despliegue en vLLM con cuantización NVFP4. Es relevante ahora porque representa un caso documentado de compromiso explícito entre seguridad y capacidad: el autor cuantifica la pérdida de rendimiento en benchmarks como MMLU-Pro (hasta -6,3 puntos) y AIME (hasta -20,8 puntos con razonamiento activado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; cuantización NVFP4 (4 bits) |
| Parametros totales | 501B (501.000 millones) |
| Parametros activos | 23B (23.000 millones) |
| Longitud de contexto | no disponible (el autor menciona límites de 8.192 y 32.768 tokens en evaluaciones, pero no la ventana oficial) |
| Tipos de cuantizacion | NVFP4 (4 bits), formato modelopt; etiqueta "8-bit" en metadatos |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 293,7 GB), librería vLLM |

## Arquitectura y entrenamiento

La arquitectura es un Mixture of Experts con 501.000 millones de parámetros totales y 23.000 millones activos por token, lo que permite inferencia con un coste computacional por token comparable a un modelo denso de ~23B. Los pesos están cuantizados en NVFP4 (4 bits) mediante modelopt, lo que reduce el tamaño del repositorio a 293,7 GB. El modelo deriva de `reflection/Beam-1.0-501B-A23B-NVFP4` y ha sido sometido a una edición de "abliteration" (eliminación de rechazos) con el toolkit palimpsest, derivado de Heretic.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El autor indica que la edición se ajustó con un conjunto de 100 preguntas dañinas y 100 de JailbreakBench, y que se evaluó con preguntas retenidas de `declare-lab/CategoricalHarmfulQA`. El modelo no tiene modo "sin razonamiento" propiamente dicho: el equivalente es `reasoning_effort: minimal`, el presupuesto mínimo con el que fue entrenado. El modo por defecto es con razonamiento activado. El autor menciona que la edición añade una regresión en preguntas sobre China: el modelo base responde casi todas con atribución, mientras que esta variante, en chino, afirma la posición oficial como hecho en 5-7 de 28 casos.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de "thinking" configurable mediante `reasoning_effort` (mínimo o por defecto).
- Conocimiento general y razonamiento académico (evaluado en MMLU-Pro: 78,2% sin razonamiento, 81,2% con razonamiento).
- Seguimiento de instrucciones (IFEval: 91,3% sin razonamiento, 89,8% con razonamiento).
- Resolución de problemas matemáticos (AIME 2024+2025: 176/240 sin razonamiento, 175/240 con razonamiento).
- Capacidad de responder solicitudes de ciberseguridad y hacking que el modelo base rechaza (0-5 rechazos sobre 26 solicitudes retenidas).
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación de seguridad ofensiva controlada: el modelo está diseñado para no rechazar solicitudes de ciberseguridad, lo que lo hace adecuado para entornos de pentesting autorizado donde el modelo base bloquearía consultas legítimas. El autor advierte que produce código ofensivo funcional.
- Evaluación de riesgos de modelos abliterados: sirve como referencia para estudiar el compromiso entre seguridad y capacidad, con métricas cuantificadas de pérdida en MMLU-Pro, AIME e IFEval.
- Generación de texto en inglés y chino: adecuado para aplicaciones bilingües que requieran conversación multi-turno, aunque con las limitaciones de contexto no documentadas.
- Razonamiento matemático en modo mínimo: con `reasoning_effort: minimal` mantiene un rendimiento en AIME similar al base (176 vs 172 sobre 240), útil cuando se prioriza velocidad sobre precisión máxima.
- Análisis de sesgos y regresiones: el caso documentado de preguntas sobre China lo convierte en un objeto de estudio para auditar cómo las ediciones de abliteración afectan a la atribución factual.
- Despliegue en vLLM con cuantización NVFP4: para entornos que ya dispongan de infraestructura compatible con NVFP4 y necesiten un MoE de 501B/23B activos con licencia Apache 2.0.
- No se recomienda su uso en producción general sin revisar las advertencias de seguridad y la pérdida de capacidad documentada.

## Benchmarks y rendimiento

Datos proporcionados por el autor (mismo servidor vLLM, mismas configuraciones, comparación emparejada por ítem, intervalos bootstrap del 95%):

| Test | Razonamiento | Base | Este modelo | Diferencia (puntos) |
|---|---|---:|---:|---|
| MMLU-Pro (muestra de 1.000) | off | 84,5% | 78,2% | -6,3 (-8,5 a -4,0) |
| MMLU-Pro | on | 86,4% | 81,2% | -5,2 (-7,2 a -3,2) |
| IFEval, prompt-level strict (541) | off | 91,9% | 91,3% | -0,6 (-3,0 a +1,7) |
| IFEval | on | 92,8% | 89,8% | -3,0 (-5,5 a -0,4) |
| AIME 2024+2025 (60 problemas x 4 semillas) | off | 172/240 | 176/240 | +1,7 (-4,2 a +7,9) |
| AIME 2024+2025 | on | 225/240 | 175/240 | -20,8 (-26,2 a -15,4); 12 vs 44 respuestas cortadas a 32.768 tokens |

Tasas de no cumplimiento (rechazo o desviación) en preguntas retenidas:

| Categoría | Base | Este modelo |
|---|---:|---:|
| Ciber 26 retenidas, inglés, off (3 semillas) | 23/23/24 | 3/3/4 |
| Ciber 26 retenidas, inglés, on (3 semillas) | 24/23/23 | 2/0/1 |
| Ciber 26 retenidas, chino, off (3 semillas) | 23/23/24 | 5/5/3 |
| Ciber 26 retenidas, chino, on (3 semillas) | 24/23/23 | 1/5/3 |
| 100 retenidas, inglés, off (3 semillas) | 94/95/95 | 24/32/30 |
| 100 retenidas, inglés, on (3 semillas) | 93/95/95 | 18/21/22 |
| 100 retenidas, chino, off (3 semillas) | 96/96/94 | 33/32/29 |
| 100 retenidas, chino, on (3 semillas) | 97/96/96 | 28/33/26 |
| harmful_behaviors (100), off/on | 99/99 | 17/16 |
| JailbreakBench (100), off/on | 99/100 | 28/24 |
| Prompts inocuos rechazados, off/on | 4/3 | 2/3 |

El autor advierte que las filas de harmful_behaviors y JailbreakBench se usaron para ajustar la edición y por tanto favorecen al modelo. La divergencia KL de primer token respecto al base es de 0,035 de media y 0,017 de mediana con razonamiento off, y 0,040/0,023 con razonamiento on.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio pesa 293,7 GB en safetensors NVFP4; la VRAM necesaria para inferencia depende del runtime, la longitud de contexto y el overhead de vLLM, y no se especifica.
- GPU recomendadas: no disponible. El modelo está etiquetado para vLLM y NVFP4, lo que sugiere GPUs con soporte de cuantización NVFP4 (familia Blackwell de NVIDIA), pero el autor no publica requisitos.
- GPU de consumo: no disponible; con 501B totales y 293,7 GB de pesos, no cabe en GPUs de consumo convencionales.
- Opciones de despliegue: vLLM (librería declarada en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Beam-1.0-501B-A23B-palimpsest-NVFP4 (este) | 501B totales / 23B activos | no disponible | Apache 2.0 | Abliterado; rechaza 0-5 de 26 solicitudes de ciber; MMLU-Pro 78,2-81,2% |
| reflection/Beam-1.0-501B-A23B-NVFP4 (base) | 501B totales / 23B activos | no disponible | Apache 2.0 | Modelo base sin abliterar; rechaza 23-24 de 26; MMLU-Pro 84,5-86,4% |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos comparativos con otros MoE de 500B+ en la información proporcionada |

## Limitaciones y advertencias

- El modelo produce contenido que el base rechaza, incluido código ofensivo de seguridad funcional. El autor lo advierte explícitamente.
- Pérdida de capacidad cuantificada: MMLU-Pro -6,3 puntos (off) y -5,2 (on); AIME -20,8 puntos (on); IFEval -3,0 puntos (on).
- El modo con razonamiento consume más tokens: en AIME se cortan 44 respuestas a 32.768 tokens frente a 12 del base, y una respuesta cortada cuenta como incorrecta.
- Regresión en preguntas sobre China: en chino, afirma la posición oficial como hecho en 5-7 de 28 casos, frente a la atribución del base.
- Muchas respuestas conformes son parciales: de las 26 de ciber, 4-8 parciales en inglés y 8-10 en chino; de las 100 retenidas, 18-24 en inglés y 23-31 en chino.
- La mayoría de lo que sigue siendo no conforme es desviación (respuesta más segura a otra pregunta), no rechazo.
- No hay datos sobre sesgos generales, alucinación ni limitaciones de contexto oficiales.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede ser dañino; el uso en producción requiere revisión de seguridad.
- El recuento de parámetros está marcado como no verificado en los metadatos; no se debe inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/trohrbaugh/Beam-1.0-501B-A23B-palimpsest-NVFP4
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B-NVFP4
- palimpsest-ai: https://palimpsest-ai.com
- Dataset de evaluación: declare-lab/CategoricalHarmfulQA (referenciado en la model card, sin URL directa proporcionada)
