# nova-mech-0724/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic

## Resumen
DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic es un modelo de lenguaje de 4.539 millones de parámetros publicado por el usuario nova-mech-0724 en Hugging Face. Se trata de una versión "descensurada" (abliterated) del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B, que a su vez es un ajuste fino de Qwen3.5-4B destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect. El proceso de eliminación de rechazos se ha realizado con la herramienta Heretic v2.0.0 mediante una técnica de ablación de rango arbitrario (ARA).

El modelo hereda el enfoque de razonamiento estructurado y la especialización en matemáticas y STEM del modelo base, entrenado sobre una mezcla de aproximadamente 250.000 muestras. La modificación heretic reduce drásticamente las negativas del modelo: pasa de 99/100 rechazos en el original a 5/100 en esta versión, con una divergencia KL de 0,0378 respecto al modelo de partida, lo que indica que la distribución de salida se mantiene relativamente próxima.

Es relevante para desarrolladores que necesitan un modelo compacto de 4B con capacidades de razonamiento matemático y que no aplique filtros de rechazo en dominios donde el modelo original se negaría a responder. La licencia Apache 2.0 facilita su integración en productos comerciales, aunque la naturaleza descensurada plantea consideraciones de seguridad y cumplimiento que deben evaluarse antes de un despliegue en producción.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino con destilación |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo contiene safetensors; se menciona MTP-Q8 en la evaluación) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only basado en la arquitectura Qwen3.5, con 4.539 millones de parámetros. El modelo base Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B se obtuvo mediante ajuste fino supervisado (SFT) sobre Qwen3.5-4B, destilando respuestas de DeepSeek-V4-Pro en modo Max Effect. El conjunto de entrenamiento comprende aproximadamente 250.000 muestras centradas en razonamiento matemático y STEM, siguiendo el mismo pipeline que la versión de 9B del mismo autor.

Sobre ese modelo base, nova-mech-0724 aplicó Heretic v2.0.0, una herramienta de eliminación de comportamientos de rechazo mediante ablación de rango arbitrario (ARA). Los parámetros ARA documentados son: start_layer_index 16, end_layer_index 32, preserve_good_behavior_weight 0,9854, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 0,6587 y neighbor_count 10. La intervención se aplica en las capas 16 a 32 del modelo, preservando en gran medida el comportamiento original (peso 0,9854) mientras se atenúa el comportamiento de rechazo (peso 0,0002). El resultado es una divergencia KL de 0,0378 respecto al modelo base y una reducción de rechazos de 99/100 a 5/100. No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto conversacional y razonamiento multi-paso, con patrones de descomposición explícita de problemas heredados de la destilación de DeepSeek-V4-Pro.
- Razonamiento matemático y científico (STEM), entrenado específicamente sobre unas 250.000 muestras de matemáticas y ciencia.
- Capacidad de razonamiento estructurado con posible modo de pensamiento (etiquetas think), aunque la model card no detalla el formato exacto de activación.
- Soporte multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Comportamiento descensurado: reduce drásticamente las negativas a responder (5/100 frente a 99/100 del original).
- No se documenta soporte explícito de tool calling, function calling ni capacidades de agente en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades, pese a la etiqueta image-text-to-text del repo (el pipeline declarado es text-generation).

## Casos de uso
- Resolución de problemas matemáticos y científicos: el modelo puede descomponer problemas de cálculo, álgebra o física paso a paso, aprovechando el entrenamiento sobre 250.000 muestras STEM y los patrones de razonamiento destilados de DeepSeek-V4-Pro.
- Tutoría técnica automatizada: para explicar conceptos de matemáticas o programación sin que el modelo rechace preguntas por considerarlas sensibles, útil en entornos educativos donde se abordan temas delicados de forma académica.
- Generación de documentación técnica y científica: redacción de explicaciones y resúmenes en dominios STEM, con capacidad multilingüe para equipos internacionales (en, zh, ko, ja, es, ru).
- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio de ablación de rechazos, permitiendo analizar qué comportamientos se preservan y cuáles se eliminan tras la intervención ARA en las capas 16-32.
- Procesamiento de texto en seis idiomas: atención al cliente o generación de contenido en inglés, chino, coreano, japonés, español y ruso con un único modelo de 4B.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 4B, puede ejecutarse en GPUs de consumo para prototipos de razonamiento matemático y generación de texto.
- Experimentación con modelos descensurados: evaluación comparativa del impacto de Heretic v2.0.0 en la calidad y coherencia de las respuestas frente al modelo base.

## Benchmarks y rendimiento
| Métrica | Este modelo | Modelo original (Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B) |
|---|---|---|
| Rechazos | 5/100 | 99/100 |
| Divergencia KL | 0,0378 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 9 GB para los 4.539 millones de parámetros (el repo ocupa 9,3 GB en safetensors).
- VRAM estimada en cuantización de 8 bits: en torno a 4,5-5 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 2,5-3 GB.
- GPU recomendadas: A100 o H100 para servir en FP16 con concurrencia; RTX 4090, RTX 4080 o RTX 3090 para inferencia en FP16 de un solo usuario.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en FP16 (RTX 3070/4060 Ti en adelante) y en GPUs con 4-6 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta del repo), y previsiblemente llama.cpp/Ollama/vLLM si se generan pesos GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (este) | 4,54B | no disponible | Apache 2.0 | Descensurado con Heretic v2.0.0; 5/100 rechazos |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4,54B | no disponible | Apache 2.0 | Modelo base; 99/100 rechazos |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9B | no disponible | no disponible | Versión descensurada de 9B del mismo pipeline |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | ~4B | no disponible | no disponible | Ajuste fino científico basado en este modelo |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- Modelo descensurado (abliterated): la eliminación de rechazos implica que puede generar contenido que el modelo original bloquearía, lo que exige filtros y políticas de uso adicionales en producción.
- Riesgo de alucinación: como todo modelo de 4B, la precisión en razonamiento complejo es limitada; la destilación de un modelo mayor no garantiza fidelidad factual.
- La intervención ARA en las capas 16-32 puede degradar sutilmente la coherencia o el comportamiento en dominios distintos al de entrenamiento, aunque la divergencia KL reportada es baja (0,0378).
- Sesgos conocidos: no documentados en la información disponible; el modelo base Qwen3.5 y la destilación de DeepSeek-V4-Pro pueden arrastrar sesgos de sus datos de entrenamiento.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.
- Idiomas: aunque se declaran seis idiomas, el entrenamiento se centra en matemáticas y STEM, por lo que el rendimiento en tareas generales en español o ruso puede ser inferior al de modelos multilingües específicos.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo descensurado conlleva responsabilidad legal y reputacional sobre el contenido generado.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling sin validación previa.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria ni reportes de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/nova-mech-0724/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Versión 9B descensurada: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Ajuste fino STEM relacionado: https://huggingface.co/xtools-at/Qwen3.5-4B-DeepThought-STEM
- Heretic: https://heretic-project.org
