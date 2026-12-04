# RenaissanceLabsEU/prelude-9b-sv-hemma-v0.2

## Resumen

Prelude 9B SV Hemma v0.2 es un ajuste fino (finetune) en sueco del modelo base openeurollm/Prelude-SFT-Propella-Excellent-v0.2, desarrollado por Renaissance Labs EU. Se trata de la segunda entrega de su serie "Hemma" de post-entrenamiento en sueco realizada íntegramente en Apple Silicon. El modelo parte de una arquitectura Qwen3 de aproximadamente 9.093 millones de parámetros y se distribuye en formato MLX de 4 bits, pensado para ejecutarse en equipos Mac con memoria unificada.

El objetivo del proyecto es mejorar la calidad del sueco generado por el modelo base, que según la propia model card presentaba errores tipográficos y palabras mal formadas, además de un conocimiento factual muy limitado del sueco. El ajuste se realiza mediante QLoRA de 4 bits sobre un conjunto de datos de 27.119 filas de instrucciones en sueco con datos de repetición de código y razonamiento, manteniendo hiperparámetros idénticos a los de su modelo hermano gemma-4-12b-sv-hemma-v0.1 para permitir comparaciones controladas.

La relevancia de este modelo es doble: por un lado, demuestra que es posible realizar post-entrenamiento efectivo de un modelo de 9B en un único MacBook con 32 GB de memoria unificada en aproximadamente 1 hora y 35 minutos; por otro, publica los adaptadores LoRA sin fusionar junto con los pesos fusionados y los registros de evaluación antes/después, lo que facilita la reproducibilidad y el análisis del impacto del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (según tags del repositorio) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (pesos fusionados); adaptadores LoRA sin fusionar en safetensors |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit fusionado y adaptadores LoRA) |
| Modelo base | openeurollm/Prelude-SFT-Propella-Excellent-v0.2 |
| Parametros entrenables | 19,4 M (0,213 % del total) |
| Tamano del repositorio | 5,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base Prelude-SFT-Propella-Excellent-v0.2, que según las etiquetas del repositorio corresponde a la familia Qwen3. Sobre esta base se aplica un ajuste QLoRA de 4 bits con rango 16, escala 32, dropout de 0,05 y entrenamiento únicamente de las 16 capas superiores, lo que resulta en 19,4 millones de parámetros entrenables (0,213 % del total). El entrenamiento se ejecutó en un único Apple M5 MacBook con 32 GB de memoria unificada, a aproximadamente 125 tokens por segundo, con un tiempo total de 1 hora y 35 minutos.

El conjunto de datos utilizado es RenaissanceLabsEU/hemma-sv-sft-v0.2, con 27.119 filas de instrucciones en sueco con licencia abierta más datos de repetición de código y razonamiento. La programación de entrenamiento consistió en 2.000 pasos (664.000 tokens supervisados), batch size de 1, acumulación de gradiente de 8, learning rate de 1e-5 con decaimiento coseno y 100 pasos de calentamiento, enmascaramiento del prompt y checkpointing de gradiente. El mejor checkpoint se seleccionó en el paso 1.200 según la pérdida de validación (0,869).

## Capacidades

- Generación de texto conversacional en sueco e inglés.
- Redacción de correo electrónico y texto administrativo en sueco con estilo idiomático y klarspråk (lenguaje claro), según la evaluación cualitativa de la model card.
- Repetición de capacidades de código y razonamiento heredadas del modelo base, reforzadas mediante los datos de repetición del dataset de ajuste.
- Comprensión y respuesta a preguntas factuales sobre Suecia (evaluado con el conjunto liu-nlp/swedish-facts-v1).
- Razonamiento de sentido común en sueco (evaluado con Tarnyd/sv-blimp).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Redacción de correo electrónico profesional en sueco: el modelo está específicamente ajustado para producir sueco idiomático y natural en contextos de correo y comunicación administrativa, lo que lo hace adecuado para borradores de mensajes formales en empresas suecas.
- Atención al cliente en sueco: puede gestionar conversaciones multi-turno en sueco con un registro limpio y algo formal, adecuado para respuestas automatizadas de primer nivel en sectores como administración pública o servicios.
- Generación de documentación administrativa con lenguaje claro: el ajuste hacia klarspråk lo hace útil para reescribir textos técnicos o jurídicos en un sueco más comprensible para el ciudadano.
- Asistente de escritura para desarrolladores suecoparlantes: combina la repetición de código del dataset con la mejora del sueco, permitiendo generar comentarios, documentación y mensajes de commit en sueco correcto.
- Procesamiento de texto en local en Apple Silicon: al distribuirse en MLX 4-bit y ocupar aproximadamente 4,8 GB, puede ejecutarse en un MacBook con 16-32 GB de memoria unificada para tareas de generación de texto sin conexión a servicios en la nube.
- Investigación sobre post-entrenamiento eficiente: la publicación de adaptadores LoRA sin fusionar, registros de evaluación y configuración de entrenamiento permite reproducir y analizar el impacto del ajuste en un entorno de recursos limitados.
- Evaluación comparativa de modelos en sueco: sirve como referencia para estudiar cómo un ajuste LoRA de bajo rango afecta a métricas de conocimiento factual y comprensión lectora en sueco.

## Benchmarks y rendimiento

La model card proporciona una comparación directa con el modelo base y con el modelo hermano gemma-4-12b-sv-hemma-v0.1, evaluada en 4-bit MLX sobre 64 pares de Tarnyd/sv-blimp y 30 preguntas de liu-nlp/swedish-facts-v1.

| Modelo | Pérdida de validación | Sv-BLiMP (64 pares) | Swedish Facts (30 preguntas) | Calidad cualitativa en sueco |
|---|---:|---:|---:|---|
| Prelude-SFT-Propella-Excellent-v0.2 (base) | 1,815 | 33/64 (51,6 %) | 3/30 (10,0 %) | Errores tipográficos y palabras mal formadas |
| prelude-9b-sv-hemma-v0.1 (1.200 pasos, datos v0.1) | 1,434 | 32/64 (50,0 %) | 3/30 (10,0 %) | Limpio, ligeramente formal |
| prelude-9b-sv-hemma-v0.2 (2.000 pasos, datos v0.2) | 0,869 (paso 1.200) | 32/64 (50,0 %) | 4/30 (13,3 %) | Sueco natural e idiomático en correo y klarspråk |
| gemma-4-12b-sv-hemma-v0.1 (2.000 pasos, datos v0.2) | 1,059 | 61/64 (95,3 %) | 2/30 (6,7 %) | Sueco nativo y código limpio |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB en la versión fusionada de 4 bits MLX; el repositorio completo ocupa 5,3 GB.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4, M5) con memoria unificada; no está pensado para GPU NVIDIA de forma nativa.
- Cabe en Apple Silicon consumer: sí, en equipos con 16 GB de memoria unificada o superior; el entrenamiento documentado se realizó en un M5 con 32 GB.
- Opciones de despliegue: MLX (librería mlx), mlx-lm; para otras plataformas sería necesario convertir los pesos a safetensors estándar o GGUF, conversión no documentada en la información disponible.
- Latencia y throughput: aproximadamente 125 tokens por segundo durante el entrenamiento en un Apple M5 con 32 GB; no se documenta throughput de inferencia.
- Los adaptadores LoRA sin fusionar permiten reutilizar el ajuste sobre el modelo base con otros backends compatibles con LoRA, siempre que se conviertan los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento en sueco |
|---|---:|---|---|---|---|
| prelude-9b-sv-hemma-v0.2 | 9,09 B | no disponible | Apache 2.0 | Hugging Face (MLX 4-bit y LoRA) | Sv-BLiMP 50,0 %; Swedish Facts 13,3 % |
| Prelude-SFT-Propella-Excellent-v0.2 (base) | 9,09 B (estimado) | no disponible | no disponible | Hugging Face | Sv-BLiMP 51,6 %; Swedish Facts 10,0 % |
| prelude-9b-sv-hemma-v0.1 | 9,09 B (estimado) | no disponible | no disponible | Hugging Face | Sv-BLiMP 50,0 %; Swedish Facts 10,0 % |
| gemma-4-12b-sv-hemma-v0.1 | aproximadamente 12 B | no disponible | no disponible | Hugging Face | Sv-BLiMP 95,3 %; Swedish Facts 6,7 % |

La comparación con modelos de la misma categoría fuera del ecosistema Hemma no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El conocimiento factual sobre Suecia sigue siendo muy bajo: solo 4 de 30 preguntas correctas (13,3 %) en liu-nlp/swedish-facts-v1, lo que indica un riesgo alto de respuestas incorrectas en preguntas factuales.
- El rendimiento en Sv-BLiMP (50,0 %) es prácticamente idéntico al del modelo base (51,6 %) e inferior al del modelo hermano Gemma (95,3 %), lo que sugiere que el ajuste mejora el estilo pero no la comprensión lectora en sueco.
- La mejora se concentra en la calidad superficial del texto (correo, klarspråk) más que en capacidades cognitivas profundas.
- Riesgo de alucinación en preguntas factuales y en contextos que requieran conocimiento actualizado o específico de Suecia.
- El modelo está entrenado solo para sueco e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Los pesos se distribuyen en formato MLX 4-bit, lo que limita su uso directo a Apple Silicon; no se documenta una versión GGUF o safetensors estándar para otros backends.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset deben verificarse por separado para confirmar compatibilidad.
- El ajuste se realizó con un conjunto de datos relativamente pequeño (27.119 filas) y solo 16 capas superiores entrenadas, lo que limita la profundidad del cambio de comportamiento.
- No hay información sobre sesgos específicos, filtrado de seguridad ni evaluación de toxicidad; se recomienda auditoría antes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RenaissanceLabsEU/prelude-9b-sv-hemma-v0.2
- Dataset de ajuste: https://huggingface.co/datasets/RenaissanceLabsEU/hemma-sv-sft-v0.2
- Modelo base: https://huggingface.co/openeurollm/Prelude-SFT-Propella-Excellent-v0.2
- Modelo hermano Gemma: https://huggingface.co/RenaissanceLabsEU/gemma-4-12b-sv-hemma-v0.1
- Benchmark Sv-BLiMP: https://huggingface.co/datasets/Tarnyd/sv-blimp
- Benchmark Swedish Facts: https://huggingface.co/datasets/liu-nlp/swedish-facts-v1
