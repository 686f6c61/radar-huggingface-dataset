# tech-cosmos-halo/halo-svg-qwen3-4b-runs

## Resumen

`halo-svg-qwen3-4b-runs` es un repositorio de artefactos de entrenamiento publicado por el equipo tech-cosmos en Hugging Face, no un modelo con pesos listos para inferencia. Contiene los ficheros de ejecución (logs, salidas de evaluación, filas de anclaje y adaptadores) de las corridas de entrenamiento que dieron lugar al adaptador LoRA `tech-cosmos-halo/halo-svg-qwen3-4b-lora`, presentado al concurso WhiteCircle Halo en la categoría `ft-hf`.

El repositorio ocupa 0,4 GB y aloja pesos en formato safetensors, presumiblemente los adaptadores LoRA y no un modelo base completo. El modelo subyacente es Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parámetros de la familia Qwen3, sobre el que se ha realizado un ajuste fino supervisado con datos de ARC, Dolly 15k y GSM8K.

La relevancia de este repositorio es de trazabilidad y reproducibilidad: permite auditar qué fichero respalda cada cifra reportada en la competición, según indica el manifiesto del envío. No está pensado como un modelo desplegable de propósito general y su uso directo en producción requeriría combinar los adaptadores con el modelo base Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507); el repo contiene adaptadores LoRA y artefactos de entrenamiento |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B-Instruct-2507); parametros del adaptador no disponibles |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia: recoge los artefactos de un ajuste fino LoRA sobre Qwen3-4B-Instruct-2507, un transformer denso de 4 mil millones de parámetros. Los datos de entrenamiento documentados en el fichero `anchors/anchors.jsonl` combinan prompts de ARC train (CC BY-SA 4.0), Dolly 15k (CC BY-SA 3.0) y GSM8K train (MIT), con respuestas generadas por el propio Qwen3-4B-Instruct-2507. Es, por tanto, un esquema de destilación sobre el mismo modelo base con mezcla de tareas de razonamiento, instrucción general y matemáticas.

No se especifican en la información disponible el número de tokens de entrenamiento, hiperparámetros del LoRA (rango, alpha, capas objetivo), ni si hubo fases de RLHF o DPO. El repositorio incluye logs, salidas de evaluación y filas de anclaje que presumiblemente documentan estas decisiones, pero su contenido no se ha detallado en la model card.

## Capacidades

- Generación de texto y respuestas a instrucciones heredadas del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento matemático y resolución de problemas tipo GSM8K, por la inclusión de ese dataset en el entrenamiento.
- Razonamiento abstracto y resolución de puzles tipo ARC, por la inclusión de ARC train.
- Seguimiento de instrucciones generales, por la mezcla con Dolly 15k.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modo thinking: no disponibles en la información proporcionada para este adaptador concreto.
- El repositorio en sí no es un modelo ejecutable: las capacidades anteriores aplican al adaptador una vez fusionado con el modelo base.

## Casos de uso

- Auditoría de un envío a competición: reconstruir qué fichero de log o evaluación respalda cada métrica reportada en el manifiesto del equipo tech-cosmos.
- Reproducibilidad de experimentos: reutilizar los adaptadores y las filas de anclaje para repetir el ajuste LoRA sobre Qwen3-4B-Instruct-2507 con la misma mezcla de datos.
- Investigación en destilación: estudiar el efecto de entrenar con respuestas generadas por el propio modelo base sobre ARC, Dolly y GSM8K.
- Punto de partida para ajustes posteriores: partir de los adaptadores publicados y continuar el entrenamiento con datos propios en tareas de razonamiento.
- Evaluación comparativa de adaptadores: usar las salidas de evaluación incluidas como línea base frente a otros LoRA sobre Qwen3-4B.
- Docencia y formación: mostrar un ejemplo real de estructura de repositorio de artefactos de entrenamiento (logs, anchors, adapters) en un curso de ML.
- No se recomienda su uso directo como servicio de inferencia sin fusionar previamente con el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio (0,4 GB) no es inferible por sí solo; requiere cargar el modelo base Qwen3-4B-Instruct-2507 y aplicar o fusionar el adaptador LoRA.
- VRAM estimada para el modelo base en FP16: en torno a 8 GB; en cuantización de 4 bits, aproximadamente 2,5-3 GB (estimación estándar para 4B parámetros, no confirmada en la información disponible).
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para FP16; GPUs consumer con 6-8 GB para cuantización de 4 bits.
- Cabe en GPU consumer: sí, el modelo base de 4B es viable en tarjetas de 8 GB en cuantización y de 12-16 GB en FP16.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI con el modelo base fusionado; los adaptadores LoRA pueden cargarse dinámicamente en vLLM y TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-svg-qwen3-4b-runs (este repo) | 4B (base) + LoRA | no disponible | CC BY-SA 4.0 | Hugging Face, solo artefactos |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | Apache 2.0 (modelo base) | Hugging Face, pesos completos |
| tech-cosmos-halo/halo-svg-qwen3-4b-lora | 4B (base) + LoRA | no disponible | no disponible | Hugging Face, adaptador LoRA |
| Llama 3.2 3B Instruct | 3B | 128k | Llama 3.2 Community License | Hugging Face, pesos completos |

La comparación relevante es con el propio modelo base y con el adaptador LoRA del mismo equipo: este repositorio no aporta pesos independientes, sino la evidencia de entrenamiento. Frente a Llama 3.2 3B, la diferencia principal es de licencia (CC BY-SA 4.0 frente a licencia comunitaria de Meta) y de propósito (artefactos de competición frente a modelo listo para uso).

## Limitaciones y advertencias

- No es un modelo desplegable: contiene artefactos de entrenamiento y adaptadores, no pesos completos listos para inferencia.
- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir obras derivadas bajo la misma licencia, lo que puede ser incompatible con uso comercial propietario.
- El entrenamiento con respuestas generadas por el propio modelo base puede propagar sesgos y errores del modelo original (destilación de sus propias alucinaciones).
- La mezcla de datos (ARC, Dolly, GSM8K) es limitada y específica; el adaptador puede degradar el rendimiento general del modelo base fuera de esas tareas.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación: inherente al modelo base Qwen3-4B; no se han publicado evaluaciones específicas del adaptador.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- Las fechas de creación (2026-12-11) y actualización (2026-12-13) son posteriores a la fecha actual de referencia habitual; conviene verificar la integridad del repositorio antes de reutilizarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tech-cosmos-halo/halo-svg-qwen3-4b-runs
- Adaptador LoRA asociado: https://huggingface.co/tech-cosmos-halo/halo-svg-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset ARC: no disponible enlace directo en la información proporcionada
- Dataset Dolly 15k: no disponible enlace directo en la información proporcionada
- Dataset GSM8K: no disponible enlace directo en la información proporcionada
- Competición WhiteCircle Halo: no disponible enlace directo en la información proporcionada
