# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de lenguaje causal de 0,6B de parámetros desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) mediante destilación de conocimiento desde Qwen3-30B-A3B-Thinking hacia el modelo base Qwen/Qwen3-0.6B. El objetivo es transferir la estructura de razonamiento extendido de un profesor MoE de 30B a un estudiante denso de 0,6B, una compresión de 50x, especializada en dominios STEM (matemáticas, física, ingeniería, biología).

La innovación principal es el uso de un profesor en variante Thinking (con trazas de razonamiento interno más largas y distribuciones softmax de mayor entropía) en lugar de la variante Instruct, combinado con una función de pérdida ponderada por pruebas que amplifica la señal en la región de derivación. El modelo está pensado para inferencia en dispositivos edge y como componente rápido de razonamiento en pipelines multimodelo.

El repositorio ocupa 1,5 GB, los pesos suman 751.632.384 parámetros en bf16 y la ventana de contexto de entrenamiento es de solo 1024 tokens, lo que limita su uso a problemas cortos y autocontenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM (RoPE, GQA) |
| Parametros totales | 751.632.384 (~0,75B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-0.6B |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Thinking-2507 |
| Ratio de compresion | 50x (30B a 0,6B) |
| Precision de entrenamiento | bf16 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3, con atención RoPE y GQA, inicializado desde Qwen/Qwen3-0.6B. El entrenamiento consistió en una única época sobre 5.815 muestras (95% de 6.122) con 307 muestras de evaluación reservadas, batch efectivo de 8, optimizador AdamW con weight decay 0,01, learning rate de 1,5e-5 a 1e-6 con decaimiento coseno y 30 pasos de warmup, gradient clipping de 1,0 y temperatura de destilación T=2,0.

La función de pérdida combina dos términos: cross-entropy ponderada por pruebas (55% del total) con peso amplificado 2,5x que decae linealmente a 1,5x sobre los tokens dentro de la región de derivación, y divergencia KL de destilación de conocimiento (45%) entre las softmax del estudiante y del profesor a T=2,0 escalada por T². La fórmula combinada es L = 0,55 * CE_weighted + 0,45 * KD_kl. El dataset procede de 12 dominios publicados por el usuario 0xZee, con predominio de física (2.254 muestras), álgebra lineal (667), ecuaciones diferenciales (636) y electromagnetismo (580), e infrarepresentación de biología molecular (71) y fisiología (114). El formato de entrenamiento es una plantilla con secciones "Problem:", "Proof:" y "Final Answer:".

## Capacidades

- Generación de texto y razonamiento paso a paso con formato estructurado de derivación (secciones Proof y Final Answer).
- Razonamiento matemático y científico en dominios STEM: cálculo avanzado, álgebra lineal, ecuaciones diferenciales, mecánica clásica y teórica, electromagnetismo, física moderna, ingeniería, fisiología y biología molecular.
- Generación de trazas de chain-of-thought siguiendo el patrón aprendido del profesor Thinking.
- Conversación básica en inglés (tag conversational).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autónomo más allá de la traza CoT.
- Capacidades multilingües limitadas al inglés (tag language: en).
- No se documenta visión, audio ni modo thinking explícito con etiquetas think en la información disponible.

## Casos de uso

- Tutoría educativa en dispositivos edge: el modelo cabe en menos de 500 MB cuantizado y puede ejecutarse en móviles o IoT para generar derivaciones paso a paso de problemas de física o matemáticas de nivel universitario, aprovechando el formato Proof/Final Answer aprendido.
- Componente rápido de razonamiento en pipelines multimodelo: se puede usar como primer eslabón que produce una derivación preliminar de bajo coste y deja la verificación o el refinamiento a un modelo mayor, reduciendo el coste total de inferencia.
- Borrador de demostraciones en entornos de estudio: útil para que estudiantes comparen su propia derivación con la generada por el modelo en problemas de álgebra lineal, cálculo o mecánica, siempre con verificación humana posterior.
- Generación de explicaciones didácticas en plataformas de e-learning: el modelo produce texto estructurado con secciones diferenciadas, adecuado para insertar en interfaces que separan el razonamiento de la respuesta final.
- Filtrado y preclasificación de problemas STEM: en un pipeline de datos, el modelo puede generar una derivación corta para decidir si un problema requiere revisión por un modelo mayor o un experto humano.
- Inferencia en entornos con recursos muy limitados (embebidos, Raspberry Pi, portátiles sin GPU): con cuantización adecuada y 1024 tokens de contexto, puede atender consultas cortas de física o matemáticas en local sin conexión.
- Prototipado de asistentes técnicos especializados: como base para fine-tuning posterior en dominios concretos de ingeniería, aprovechando que ya está alineado con el formato de derivación rigurosa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bf16 (751M parámetros x 2 bytes) más overhead de activaciones y KV cache; en cuantización de 8 bits alrededor de 0,8 GB; en 4 bits alrededor de 0,4-0,5 GB (el autor menciona "under 500MB quantized").
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090 pueden ejecutarlo con holgura. En GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en memoria, pero es válido para servir muchas instancias en paralelo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM en bf16 y en GPUs integradas o CPU con cuantización 4 bits.
- Opciones de despliegue: transformers (soporte nativo según la model card), text-generation-inference (tag text-generation-inference), endpoints compatibles (tag endpoints_compatible). No se documenta explícitamente soporte de llama.cpp, Ollama, vLLM o TGI, aunque al ser un Qwen3 estándar en safetensors debería ser convertible a GGUF con las herramientas habituales.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B (este) | ~0,75B | 1024 (entrenamiento) | Apache 2.0 | Destilado de Qwen3-30B-A3B-Thinking en STEM CoT |
| Qwen/Qwen3-0.6B (base) | ~0,6B | no disponible en esta ficha | Apache 2.0 | Modelo base sin destilación STEM específica |
| Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales / 3B activos (MoE) | no disponible en esta ficha | Apache 2.0 | Profesor original, 50x más grande |
| SmolLM2-360M / 1.7B | 360M / 1.7B | no disponible en esta ficha | Apache 2.0 | Alternativas pequeñas generalistas, sin especialización STEM |

La comparativa detallada con benchmarks no está disponible porque el autor no publica métricas de evaluación frente a estos modelos.

## Limitaciones y advertencias

- Capacidad muy limitada por el tamaño: 0,6B es una restricción dura; el autor advierte que el modelo fallará en demostraciones de más de ~8 pasos de razonamiento, problemas con múltiples variables complejas y dominios poco representados (biología molecular, fisiología).
- Riesgo de alucinación en pasos intermedios: puede generar derivaciones plausibles pero incorrectas; siempre requiere verificación humana o por un modelo mayor.
- Contexto de solo 1024 tokens: inadecuado para problemas largos, conversaciones multi-turno extensas o documentos completos.
- Solo inglés: no hay soporte multilingüe documentado.
- No apto para verificación formal de pruebas, análisis crítico de seguridad, consejo médico ni asesoramiento legal (según el propio autor).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-0.6B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El autor menciona un marco teórico ("Discrepancy Calculus") en la model card cuya sección aparece truncada en la información disponible; no se puede evaluar su rigor ni su relevancia práctica.
- El identificador del modelo en la model card ("Qwen3-0.6B-STEM-Proof-Distilled-Thinking") difiere del ID del repositorio en Hugging Face ("reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B"); conviene verificar cuál es el correcto antes de usarlo en producción.
- El modelo tiene 0 likes y 2.447 descargas en el momento de la consulta; no hay evidencia pública de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Organización del autor de datasets: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com
