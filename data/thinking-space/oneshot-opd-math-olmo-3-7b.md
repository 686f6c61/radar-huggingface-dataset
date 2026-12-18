# Thinking-Space/OneShot-OPD-Math-OLMo-3-7B

## Resumen

OneShot-OPD-Math-OLMo-3-7B es un modelo especializado en razonamiento matemático desarrollado por Thinking-Space, obtenido mediante destilación on-policy (OPD) de un único ejemplo de entrenamiento. Parte de OLMo-3-7B-Instruct-DPO como estudiante y utiliza OLMo-3-7B-Instruct como profesor, ambos de AI2 (Allen Institute for AI). El modelo tiene 7.298.011.136 parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

La propuesta es metodológica: demuestra que una sola consulta de dificultad media (`t22`) del dataset DAPO-Math-17k, exportada en el paso 300, basta para transferir capacidades de razonamiento matemático del profesor al estudiante mediante 300 pasos de destilación con 64 rollouts por paso. El resultado es una mejora sustancial en benchmarks de matemáticas (MATH-500 de 79,65 a 87,83; AIME 2025 de 17,50 a 29,17) sin necesidad de un corpus de destilación masivo.

Es relevante porque cuestiona la práctica habitual de construir datasets extensos para destilación y reduce drásticamente el coste computacional del proceso. El modelo está orientado a generación de texto en inglés con modo de razonamiento paso a paso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia OLMo 3) |
| Parámetros totales | 7.298.011.136 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (prompt máximo de entrenamiento: 1.024 tokens; respuesta máxima: 7.168 tokens) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (14,6 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 3 de AI2, un transformer denso de aproximadamente 7.300 millones de parámetros. El entrenamiento consiste en una destilación on-policy (sampled-token) en la que el estudiante (OLMo-3-7B-Instruct-DPO) genera rollouts y el profesor (OLMo-3-7B-Instruct) proporciona la señal de supervisión token a token. Se ejecutaron 300 pasos con 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y límites de 1.024 tokens de prompt y 7.168 tokens de respuesta.

La innovación principal es el uso de un único prompt de entrenamiento (`t22`, dificultad media, del dataset DAPO-Math-17k en su paso 300). El artículo asociado, "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172), analiza cómo la selección de una consulta representativa puede sustituir a datasets de destilación completos, manteniendo la transferencia de capacidades de razonamiento matemático. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición del dataset más allá de la consulta citada.

## Capacidades

- Generación de texto en inglés con modo de razonamiento paso a paso (la model card muestra etiquetas think en el formato de chat).
- Resolución de problemas matemáticos, incluyendo álgebra y problemas de competición (MATH-500, AIME).
- Formato de respuesta con `\boxed{}` para extraer la respuesta final.
- Conversacional, con plantilla de chat aplicable mediante `apply_chat_template`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Tutoría matemática interactiva: el modelo gestiona conversaciones de chat en inglés y produce razonamientos paso a paso, adecuado para explicar la resolución de ecuaciones y problemas de álgebra a estudiantes.
- Generación de soluciones verificables en pipelines de evaluación: el formato `\boxed{}` permite extraer automáticamente la respuesta final y compararla con la solución de referencia en sistemas de corrección automática.
- Investigación sobre destilación on-policy: sirve como caso de estudio reproducible para validar la hipótesis de que un único ejemplo de entrenamiento puede transferir capacidades del profesor al estudiante.
- Benchmarking de modelos matemáticos: con resultados publicados en MATH-500 y AIME 2025, puede usarse como línea base en experimentos comparativos de razonamiento matemático.
- Generación de problemas y soluciones de práctica: el modelo puede producir enunciados y desarrollos matemáticos en inglés para material educativo.
- Integración en aplicaciones de resolución de problemas con `transformers`: la model card incluye un ejemplo de uso con `AutoModelForCausalLM` y `device_map="auto"`, adecuado para prototipos y entornos de investigación.

## Benchmarks y rendimiento

| Benchmark | Student Base (OLMo-3-7B-Instruct-DPO) | OneShot-OPD-Math-OLMo-3-7B | Teacher (OLMo-3-7B-Instruct) |
|---|---:|---:|---:|
| MATH-500 | 79,65 | 87,83 | 90,70 |
| AIME 2025 | 17,50 | 29,17 | 32,10 |
| Media | 48,58 | 58,50 | 61,40 |

La media reportada en la model card (48,58 / 58,50 / 61,40) no coincide con la media aritmética de las dos filas anteriores; se reproduce tal cual aparece en la fuente sin reinterpretarla. El modelo supera al estudiante base en ambos benchmarks y se aproxima al profesor, con una brecha de 2,87 puntos en MATH-500 y 2,93 en AIME 2025.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 14,6 GB en safetensors, lo que corresponde a pesos en precisión de 16 bits (aproximadamente 14,6 GB de VRAM para cargar el modelo completo). Con cuantización a 8 bits se reduciría a unos 7-8 GB y a 4 bits a unos 4-5 GB, aunque no se proporcionan cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o RTX 4090 24 GB para inferencia en fp16/bf16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y GPUs con 16 GB o más en fp16; en GPUs de 8-12 GB requeriría cuantización.
- Opciones de despliegue: `transformers` con `device_map="auto"` (documentado en la model card). vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles. La model card sugiere `max_new_tokens=16384` para generación, lo que implica respuestas largas con razonamiento extendido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | AIME 2025 | Licencia |
|---|---|---:|---:|---:|---|
| OneShot-OPD-Math-OLMo-3-7B | 7,30 B | No disponible | 87,83 | 29,17 | Apache 2.0 |
| OLMo-3-7B-Instruct-DPO (base) | 7,30 B | No disponible | 79,65 | 17,50 | Apache 2.0 |
| OLMo-3-7B-Instruct (profesor) | 7,30 B | No disponible | 90,70 | 32,10 | Apache 2.0 |

Los tres modelos comparten arquitectura y tamaño; la comparativa relevante es interna a la familia OLMo 3. No se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- Especializado en matemáticas: el ajuste con un único prompt de matemáticas puede degradar capacidades generales fuera del dominio, aunque no se reportan evaluaciones que lo confirmen.
- Riesgo de alucinación en razonamientos matemáticos largos, especialmente en problemas de competición (AIME 2025 con 29,17 puntos indica margen de mejora amplio).
- El contexto máximo de entrenamiento es de 1.024 tokens de prompt y 7.168 de respuesta; prompts más largos pueden degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base OLMo 3.
- El modelo se distribuye sin cuantizaciones oficiales; el despliegue en hardware limitado requiere cuantización manual.
- Creado en diciembre de 2026 con 0 descargas y 0 likes en el Hub: sin validación comunitaria ni soporte conocido.
- La media de benchmarks reportada en la model card no es consistente con la media aritmética de las filas; conviene verificar los resultados antes de usarlos como referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-OLMo-3-7B
- Artículo (arXiv): https://arxiv.org/abs/2609.04172
- Artículo (HTML): https://arxiv.org/html/2609.04172v1
- Página del artículo en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Colección en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Modelo profesor: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Publicación en X: https://x.com/HBX_hbx/status/2095716853196747175
