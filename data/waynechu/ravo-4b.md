# waynechu/RAVO-4B

## Resumen

RAVO-4B es un checkpoint de inferencia derivado de Qwen3.5-4B mediante una técnica de destilación on-policy denominada Reliability-Aware Visual On-Policy Distillation (RAVO), desarrollada por Weiye Zhu y colaboradores. El modelo resuelve el problema de transferir conocimiento perceptivo de alta granularidad desde evidencias regionales privilegiadas hacia un estudiante que solo ve la imagen completa, mejorando así la capacidad de razonamiento visual sobre detalles finos sin necesidad de recortes en tiempo de inferencia.

Se trata de un modelo vision-language multimodal construido sobre la arquitectura Qwen3.5 (transformer denso, no MoE), con 5.174.964.736 parámetros totales según los pesos en safetensors. El entrenamiento se realizó durante una época sobre aproximadamente 6.200 muestras de Vision-OPD, con un mecanismo de gating que selecciona consultas según la fiabilidad del profesor y un esquema de ponderación adaptativa de la supervisión.

Su relevancia radica en que aborda tareas de percepción visual de alta resolución (V* Bench, ZoomBench, HR-Bench 4K/8K, MME-RealWorld) con un modelo de tamaño contenido y licencia Apache 2.0, lo que facilita su despliegue en entornos de investigación y producción con recursos moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5), vision-language |
| Parametros totales | 5.174.964.736 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 (sujeta tambien a la licencia de Qwen3.5-4B) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso multimodal con torre de visión y proyección al espacio del lenguaje. Sobre esta base, RAVO aplica destilación on-policy: el estudiante procesa la imagen completa mientras un profesor privilegiado accede a evidencias regionales. La verificación independiente de respuestas compara las salidas bajo tres condiciones de entrada visual (privilegiada, imagen completa y corrupta) usando la misma instantánea de parámetros del estudiante, lo que permite estimar la fiabilidad de cada consulta.

El gating reliability-aware compara las tasas de éxito empíricas de las tres condiciones para decidir qué consultas se admiten en la destilación. La ponderación adaptativa escala la supervisión admitida según el éxito del profesor positivo y aplica RLVR (aprendizaje por refuerzo con recompensa verificable) al estudiante en función de la variación de su recompensa, de forma independiente al gating. El entrenamiento se realizó durante una época sobre aproximadamente 6.200 muestras de Vision-OPD, y la evaluación emplea el checkpoint del paso final.

## Capacidades

- Generación de texto y razonamiento multimodal sobre pares imagen-texto.
- Percepción visual de alta resolución y detalles finos (V* Bench, ZoomBench, HR-Bench 4K/8K).
- Razonamiento sobre escenas del mundo real en inglés y chino (MME-RealWorld EN/CN).
- Conversación multi-turno en modalidad image-text-to-text.
- Comprensión de imágenes de alta resolución sin necesidad de recortes regionales en inferencia.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de imágenes de alta resolución: el modelo procesa la imagen completa y mantiene la capacidad perceptiva transferida por RAVO, útil para inspección visual de documentos, capturas o fotografías de gran tamaño (HR-Bench 4K/8K).
- Descripción detallada de escenas y objetos pequeños: adecuado para tareas de captioning fino o detección de detalles sutiles donde los modelos estándar pierden información.
- Asistencia en entornos bilingües inglés-chino: atención a usuarios o análisis de contenido en ambas lenguas con una sola implementación.
- Investigación en destilación visual: sirve como referencia reproducible para estudiar transferencia de conocimiento perceptivo y gating por fiabilidad.
- Evaluación comparativa de modelos vision-language: su conjunto de benchmarks publicado permite usarlo como baseline en experimentos académicos.
- Procesamiento por lotes de imágenes en pipelines de investigación: el tamaño de 4B de parámetros facilita el despliegue en GPUs de gama alta consumer o profesional.
- Generación de respuestas conversacionales sobre imágenes en prototipos de asistentes visuales, dado su pipeline image-text-to-text.

## Benchmarks y rendimiento

Evaluación con entrada de imagen completa del estudiante, coincidencia determinista de respuestas y un juez fijo Qwen3.8-27B para respuestas no resueltas.

| Benchmark | Accuracy |
|---|---|
| V* Bench | 91,10 |
| ZoomBench | 62,72 |
| HR-Bench 4K | 83,25 |
| HR-Bench 8K | 80,25 |
| MME-RealWorld EN | 71,19 |
| MME-RealWorld CN | 69,27 |
| Media no ponderada | 76,30 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.174.964.736 parámetros, en fp16 se requieren aproximadamente 10,3 GB solo para pesos, más overhead de activaciones y torre de visión.
- En cuantización de 8 bits se estiman unos 5,2 GB de pesos; en 4 bits, unos 2,6 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs con 16-24 GB de VRAM en fp16 con margen limitado.
- Cabe en GPU consumer de gama alta (24 GB) en fp16; en 8 bits o 4 bits podría caber en GPUs de 8-12 GB, aunque sin confirmación oficial.
- Opciones de despliegue: transformers (librería indicada en la model card); vLLM, llama.cpp, Ollama o TGI no están confirmados como soportados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| RAVO-4B | 5,17B | No disponible | Apache 2.0 | en, zh | Destilación visual on-policy sobre Qwen3.5-4B |
| Qwen3.5-4B (base) | ~4B | No disponible | Apache 2.0 | en, zh | Modelo base sin destilación RAVO |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otras lenguas.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredar de Qwen3.5-4B, puede arrastrar sesgos del corpus del modelo base.
- Riesgo de alucinación: no cuantificado en la model card; como modelo generativo multimodal, es esperable en tareas de percepción ambigua.
- La longitud de contexto no se especifica, lo que dificulta planificar despliegues con entradas largas.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversión manual.
- El uso comercial está permitido por Apache 2.0, pero debe cumplirse también la licencia de Qwen3.5-4B.
- El entrenamiento se limita a una época sobre ~6.200 muestras, lo que puede reducir la generalización fuera de los benchmarks evaluados.
- No hay confirmación de soporte para tool calling, agentes o modo thinking, por lo que no debe asumirse en producción.
- El checkpoint evaluado es el del paso final de entrenamiento; no se documentan variantes intermedias ni curvas de aprendizaje.

## Enlaces

- Hugging Face: https://huggingface.co/waynechu/RAVO-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Repositorio GitHub: https://github.com/waynechu1021/RAVO
- Paper arXiv: https://arxiv.org/abs/2612.00724
