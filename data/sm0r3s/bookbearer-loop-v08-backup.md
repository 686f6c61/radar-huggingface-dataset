# Sm0r3s/Bookbearer-Loop-V08-Backup

## Resumen

Bookbearer Loop V08 Backup es un checkpoint experimental del proyecto Bookbearer, desarrollado por el usuario Sm0r3s, que explora una arquitectura de inferencia con recirculación de capas ("loop"). El modelo parte de la base swiss-ai/Apertus-v1.5-8B-base y aplica un esquema fijo de 28 capas físicas, 44 capas efectivas y 3 pasadas, lo que implica que las representaciones atraviesan el bloque de capas varias veces antes de producir la salida. Se trata de un experimento de "healing checkpoints", es decir, ajustes correctivos sobre un modelo padre (Bookbearer Loop V07R) para corregir pasos de entrenamiento rechazados.

No es un modelo de instrucciones publicado ni listo para producción: el propio autor indica explícitamente que no es un "released instruction model" y que requiere aplicar el script de carga del padre (`standalone_parent/load_bookbearer.py`) junto con un overlay aceptado de V0.8. El interés técnico reside en la idea de reutilizar capas mediante pasadas múltiples para aumentar la profundidad efectiva sin aumentar el número de parámetros físicos, un enfoque relacionado con Universal Transformers y otras arquitecturas con recirculación.

La ficha se redacta a partir de la información pública disponible en la model card; muchos datos técnicos (licencia, idiomas, cuantizaciones, benchmarks) no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recirculación de capas (28 capas físicas, 44 capas efectivas, 3 pasadas) |
| Parametros totales | No disponible (base: Apertus-v1.5-8B-base, ~8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la model card; se incluye LICENSE.txt de la base Apertus-v1.5-8B-base |
| Formato de pesos | No disponible (requiere overlay aplicado sobre el checkpoint padre V07R) |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer con recirculación de capas: el modelo mantiene 28 capas físicas pero ejecuta 3 pasadas, lo que resulta en 44 capas efectivas. Este diseño busca incrementar la profundidad efectiva de la red y la capacidad de cómputo por token sin multiplicar el número de parámetros. La base es swiss-ai/Apertus-v1.5-8B-base, un modelo de aproximadamente 8.000 millones de parámetros.

El entrenamiento se realizó mediante supervisión de texto corto verificada con un profesor (teacher) Qwen3.5-9B, cuyos artefactos incluyen problemas sintéticos y ejemplos de entrenamiento del dataset ARC (allenai/ai2_arc, licencia CC BY-SA 4.0). Los identificadores originales y la configuración de ARC se conservan, y las obligaciones de licencia de los datasets fuente siguen siendo aplicables. El corpus crudo de entrenamiento empaquetado no está publicado. Este checkpoint V0.8 es una "healing" corrección sobre el padre V07R, y el autor advierte de que no se debe aplicar el overlay rechazado del paso 12 de V0.7R.

## Capacidades

- Generación de texto y razonamiento experimental mediante recirculación de capas.
- Supervisión de texto corto con un modelo profesor (Qwen3.5-9B), orientada a tareas de razonamiento y problemas sintéticos.
- Ejemplos de entrenamiento del dataset ARC (razonamiento visual y abstracto).
- Capacidades de tool calling: no disponibles.
- Capacidades de agentes y multi-step reasoning: no disponibles.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.
- No es un modelo de instrucciones publicado; su uso requiere el script de carga del padre y un overlay aceptado.

## Casos de uso

- Investigación sobre arquitecturas con recirculación de capas: el modelo sirve como banco de pruebas para estudiar el efecto de 3 pasadas sobre 28 capas físicas en calidad de razonamiento frente a un transformer estándar de 8B.
- Evaluación de técnicas de "healing checkpoints": permite reproducir el proceso de corrección de pasos de entrenamiento rechazados y comparar checkpoints aceptados frente a rechazados.
- Estudio de destilación desde un profesor (Qwen3.5-9B): útil para analizar cómo la supervisión de texto corto transfiere capacidades de razonamiento a una base de 8B.
- Experimentos con el dataset ARC: el modelo incorpora ejemplos de allenai/ai2_arc, por lo que puede emplearse para evaluar razonamiento abstracto y visual en tareas tipo ARC.
- Análisis de eficiencia computacional: comparar el coste de inferencia de 3 pasadas sobre 28 capas frente a un modelo de 44 capas físicas equivalentes.
- Reproducibilidad de pipelines de carga personalizados: el requisito de aplicar `standalone_parent/load_bookbearer.py` y overlays aceptados lo convierte en un caso de estudio de gestión de checkpoints experimentales.
- No se recomienda su uso en aplicaciones de producción, atención al cliente ni generación de código, dado que no es un modelo de instrucciones publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "qualification reports" y "selected candidate" experimentales, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, un modelo base de ~8B en precisión FP16 requiere aproximadamente 16 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones generales para modelos de ese tamaño, no datos publicados para este checkpoint.
- GPU recomendadas: no disponible. Por tamaño de base (~8B), cabría esperar que funcione en GPUs consumer de gama alta (RTX 4090, 24 GB) en FP16, y en GPUs de 8-12 GB con cuantización, pero no hay confirmación del autor.
- Opciones de despliegue: no disponible. El autor exige usar el script de carga del padre (`standalone_parent/load_bookbearer.py`) y aplicar un overlay aceptado; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La recirculación de 3 pasadas sobre 28 capas incrementa el coste de cómputo por token frente a una pasada simple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bookbearer Loop V08 Backup | ~8B (base Apertus-v1.5-8B) | No disponible | No disponible | No disponible (LICENSE.txt de la base) | Checkpoint experimental, requiere overlay |
| swiss-ai/Apertus-v1.5-8B-base | ~8B | No disponible | No disponible | Licencia de la base (LICENSE.txt incluido) | Público en Hugging Face |
| Qwen3.5-9B (profesor) | ~9B | No disponible | No disponible | No disponible | Público en Hugging Face |

No se dispone de datos de rendimiento comparativo; la comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de instrucciones publicado: el autor indica explícitamente "Not a released instruction model".
- Requiere aplicar el script de carga del padre V07R y un overlay aceptado de V0.8; no se debe aplicar el overlay rechazado del paso 12 de V0.7R.
- Los informes de cualificación y el candidato seleccionado son experimentales; `candidate_pass` debe ser verdadero antes de considerar su promoción.
- El corpus crudo de entrenamiento empaquetado no está publicado, lo que limita la reproducibilidad completa.
- Licencia no disponible en la model card; las obligaciones de licencia de los datasets fuente (incluido ARC, CC BY-SA 4.0) siguen siendo aplicables.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- Uso comercial: no disponible; debe verificarse la licencia de la base Apertus-v1.5-8B-base antes de cualquier uso en producción.
- La recirculación de capas con 3 pasadas incrementa el coste de inferencia y puede complicar el despliegue en frameworks estándar.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Sm0r3s/Bookbearer-Loop-V08-Backup
- Modelo padre requerido: https://huggingface.co/Sm0r3s/Bookbearer-Loop-V07R-Backup/tree/b107cac81b3c083880aa0ed82cf4e990c98c6309
- Base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Profesor (Qwen3.5-9B): no se proporciona enlace directo en la model card.
