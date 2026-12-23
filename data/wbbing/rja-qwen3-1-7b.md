# wbbing/RJA-Qwen3-1.7B

## Resumen

RJA-Qwen3-1.7B es un ajuste fino (finetune) del modelo Qwen3-1.7B de Alibaba, entrenado por el autor wbbing con la metodología RJA (Reasoning-based Judgment and Action) descrita en el artículo "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act" (ICLR 2027). El objetivo del modelo es reducir el exceso de rechazo (over-refusal) en modelos de razonamiento: en lugar de negarse sistemáticamente ante peticiones ambiguas, el modelo aprende a discernir entre peticiones dañinas y benignas antes de actuar, manteniendo la seguridad sin sacrificar utilidad.

El modelo se entrenó sobre dos conjuntos de datos publicados por el mismo autor: RJA-star-harmful-1k (1.000 prompts dañinos de STAR-41K, 125 por categoría de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas de esos mismos prompts). El resultado es un modelo de 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) con licencia Apache 2.0, orientado a generación de texto en inglés y con soporte de modo de razonamiento (thinking).

Es relevante ahora porque aborda un problema práctico de los modelos de razonamiento modernos: la tendencia a rechazar peticiones legítimas por miedo a producir contenido dañino, lo que degrada la experiencia de usuario en producción. La metodología RJA propone que el modelo juzgue primero y actúe después, un enfoque de seguridad más matizado que el simple refusal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con 2.031.739.904 parámetros. Sobre esa base se aplica un ajuste fino con la metodología RJA, que según el título del artículo enseña a los modelos de razonamiento a "juzgar antes de actuar". El entrenamiento utiliza dos datasets publicados por el autor: RJA-star-harmful-1k (1.000 prompts dañinos extraídos de STAR-41K, con 125 muestras por categoría de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas de 882 de esos prompts dañinos). Existe además un tercer dataset, RJA-star-harmful-1k-unpaired (1.000 prompts dañinos adicionales de STAR-41K), utilizado como control no emparejado.

Los tags del modelo indican que el entrenamiento emplea aprendizaje por refuerzo (reinforcement-learning) y que el modelo conserva el modo de razonamiento (thinking) de la familia Qwen3. La model card no detalla el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO adicionales. La evaluación se realizó con temperatura 0.6, top-p 0.95, top-k 20 y penalización de repetición 1.2, con el modo thinking activado y sin system prompt; el archivo `generation_config.json` no fija parámetros de muestreo, por lo que deben pasarse explícitamente.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) activable.
- Discernimiento de seguridad: distingue peticiones dañinas de peticiones benignas antes de responder, reduciendo el over-refusal.
- Razonamiento multi-paso orientado a la evaluación de riesgo de una petición.
- Conversación multi-turno (tag `conversational`).
- Compatible con text-generation-inference y endpoints compatibles según los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.

## Casos de uso

- Moderación de contenido con matiz: el modelo puede evaluar si una petición es dañina o legítima antes de responder, lo que permite usarlo como primera capa de filtrado en sistemas de moderación que necesitan distinguir entre consultas sensibles legítimas (por ejemplo, educación médica) y peticiones realmente peligrosas.
- Asistentes conversacionales con baja tasa de falsos rechazos: en atención al cliente o asistentes de productividad, el modelo reduce los rechazos innecesarios ante preguntas ambiguas, mejorando la utilidad percibida sin comprometer la seguridad.
- Evaluación de políticas de seguridad: investigadores pueden usar el modelo como referencia para medir el over-refusal de otros modelos de razonamiento, comparando respuestas ante los datasets RJA-star-harmful-1k y RJA-star-benign-1k.
- Investigación en alineación y seguridad: el modelo sirve como caso de estudio reproducible de la metodología RJA, con código y datasets abiertos, para experimentar con técnicas de discernimiento en lugar de refusal.
- Generación de texto con razonamiento en entornos con recursos limitados: al tener ~2 mil millones de parámetros, puede desplegarse en GPUs de consumo para tareas de generación y razonamiento en inglés.
- Pipelines de anotación de datos: el modelo puede preclasificar prompts como dañinos o benignos en conjuntos de entrenamiento de seguridad, acelerando la curación de datasets.
- Despliegue en endpoints compatibles con TGI: gracias a los tags `text-generation-inference` y `endpoints_compatible`, puede servirse en infraestructura estándar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del proyecto para ver la evaluación, pero no incluye tablas con métricas (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa por tamaño (2,03 mil millones de parámetros), en fp16 requeriría aproximadamente 4-5 GB de VRAM; en cuantización de 8 bits, alrededor de 2-3 GB; en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones por tamaño, no datos publicados por el autor.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues de mayor throughput.
- Cabe en consumer GPU: sí, por tamaño de parámetros (estimación orientativa; no confirmado por el autor).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se mencionan llama.cpp, Ollama ni vLLM en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RJA-Qwen3-1.7B | 2,03 mil millones | no disponible | Apache 2.0 | Finetune de Qwen3-1.7B con metodología RJA para reducir over-refusal |
| Qwen3-1.7B (base) | ~1,7 mil millones (según nombre; metadatos del finetune: 2,03 mil millones) | no disponible | Apache 2.0 | Modelo base sin ajuste RJA; no disponible comparativa de rendimiento en la información |
| RJA-R1-Distill-Qwen-1.5B | no disponible | no disponible | no disponible | Mismo autor, misma metodología RJA sobre DeepSeek-R1-Distill-Qwen-1.5B |
| RJA-Qwen3-4B | no disponible | no disponible | no disponible | Mismo autor, misma metodología RJA sobre Qwen3-4B |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numérico entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado solo en inglés, el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: no evaluado en la información proporcionada; como modelo de razonamiento de tamaño pequeño (~2 mil millones de parámetros), es esperable una tasa de alucinación superior a modelos mayores, pero no hay datos publicados.
- Limitaciones de contexto o idioma: el campo `language: en` indica soporte únicamente en inglés; la longitud de contexto no está especificada en la información proporcionada.
- Restricciones de licencia: Apache 2.0, permite uso comercial; los pesos son una versión modificada de Qwen3-1.7B cambiada por el entrenamiento RJA, según indica el autor.
- Caveat de producción: el archivo `generation_config.json` no fija parámetros de muestreo; es necesario pasar explícitamente temperatura 0.6, top-p 0.95, top-k 20 y penalización de repetición 1.2 para reproducir la configuración de evaluación del autor. El modo thinking debe activarse explícitamente y la evaluación se hizo sin system prompt.
- El modelo está diseñado para reducir rechazos; en producción debe validarse cuidadosamente que el discernimiento no permita respuestas dañinas en casos límite, ya que el equilibrio seguridad-utilidad es el núcleo del método y no hay métricas de seguridad publicadas en la información disponible.
- Descargas y likes en el Hub: 0 en el momento de la consulta, lo que indica una adopción aún incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/RJA-Qwen3-1.7B
- Paper (ICLR 2027, OpenReview): https://openreview.net/forum?id=PJ3ZdImcJM
- Colección RJA Data & Models: https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Código (GitHub): https://github.com/JunyiShu/RJA
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- RJA-R1-Distill-Qwen-1.5B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
- RJA-R1-Distill-Qwen-7B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
- Llama-RJA-R1-Distill-8B: https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
- RJA-Qwen3-4B: https://huggingface.co/wbbing/RJA-Qwen3-4B
