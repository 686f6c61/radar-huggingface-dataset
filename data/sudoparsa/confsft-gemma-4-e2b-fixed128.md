# sudoparsa/ConfSFT-Gemma-4-E2B-Fixed128

## Resumen

ConfSFT-Gemma-4-E2B-Fixed128 es un ajuste fino (fine-tuning) de `google/gemma-4-E2B-it` desarrollado por sudoparsa, orientado a mejorar la eficiencia del razonamiento en modelos con modo "thinking". La idea central de ConfSFT es entrenar al modelo para que prediga su propia confianza en puntos intermedios del bloque de razonamiento, usando como etiquetas sus propias probabilidades de token. El resultado es un modelo que, sin cambiar la interfaz de inferencia ni requerir prompts de confianza, genera aproximadamente un 10,2% menos de tokens manteniendo una precisión media casi idéntica (59,9 frente a 60,8 del modelo base).

El modelo tiene 5.506.950.723 parámetros según los metadatos del Hub, se distribuye en formato safetensors con un tamaño de repositorio de 11,0 GB y se publica bajo licencia Apache 2.0. Es relevante ahora porque aborda un problema práctico de los modelos de razonamiento: el coste computacional y la latencia derivados de cadenas de pensamiento largas. La variante "Fixed128" coloca los puntos de decisión cada 128 tokens de finalización dentro del bloque de razonamiento, de forma independiente del contenido, hasta un máximo de 32 puntos por trayectoria.

Este checkpoint forma parte de una familia de tres variantes que difieren únicamente en la ubicación de los puntos de decisión: `Wait`, `Paragraph` (saltos de párrafo) y `Fixed128` (cada 128 tokens). El trabajo está respaldado por el artículo *Learning to Stop without Learning to Stop: Self-Supervised Confidence Training Improves Reasoning Efficiency* (ICLR 2027).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con modo de razonamiento (thinking); arquitectura base Gemma 4 (no se detalla la variante exacta) |
| Parametros totales | 5.506.950.723 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y se entrena con ajuste fino de todos los parámetros (full-parameter) a una tasa de aprendizaje de 1e-6, durante 4 rondas con aproximadamente 8 problemas por ronda. Los datos de entrenamiento proceden de AIME 2000-2023, con un grupo nuevo de problemas en cada ronda, y AIME 2024 se reserva para validación. La etiqueta objetivo es la confianza en la respuesta de prueba sobre una rejilla de 50 niveles (pasos del 2%), y la función de pérdida se aplica únicamente a los tokens de la etiqueta, sin términos asociados a longitud ni a parada.

La innovación técnica reside en la ubicación de los puntos de decisión: en esta variante se insertan cada 128 tokens de finalización dentro del bloque de razonamiento, con independencia del contenido y con un máximo de 32 puntos por trayectoria. El entrenamiento es auto-supervisado en el sentido de que los objetivos de confianza provienen de las propias probabilidades de token del modelo. Durante la inferencia no se requiere ningún prompt de confianza ni mecanismo de salida temprana: el modelo se usa exactamente igual que su base, pero tiende a producir cadenas más cortas. No se han publicado detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo "thinking" (etiquetas think), activable mediante `enable_thinking=True` en la plantilla de chat.
- Razonamiento matemático y resolución de problemas competitivos (entrenado con problemas de AIME).
- Generación de código y evaluación en tareas de programación (evaluado en LiveCodeBench y HumanEval).
- Razonamiento científico y de conocimiento avanzado (evaluado en GPQA-Diamond).
- Aritmética y problemas de palabras (evaluado en GSM8K).
- Capacidad de predicción de confianza en puntos intermedios del razonamiento, aprendida durante el ajuste fino.
- Interfaz conversacional compatible con la plantilla de chat del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking permite cadenas de razonamiento extensas.
- Capacidades multilingües: no disponible.
- Etiqueta `image-text-to-text` en el Hub, pero sin detalles sobre capacidades de visión en la model card.

## Casos de uso

- Resolución de problemas matemáticos competitivos: el modelo está entrenado con problemas de AIME y mantiene una precisión media de 59,9 en el conjunto de evaluación, por lo que es adecuado para generar soluciones paso a paso con cadenas de razonamiento más cortas que el modelo base.
- Generación de código en pipelines de evaluación: al reducir un 10,2% los tokens generados sin pérdida apreciable de precisión, es útil en entornos donde se ejecutan muchas muestras por problema (el artículo usa 16 muestras por problema) y el coste por inferencia es crítico.
- Sistemas de razonamiento con presupuesto de tokens: la reducción de tokens permite desplegar el modelo en escenarios con límites estrictos de latencia o coste, manteniendo la interfaz estándar del modelo base.
- Investigación en eficiencia de razonamiento: sirve como checkpoint de referencia para comparar estrategias de puntos de decisión (Fixed128 frente a Wait o Paragraph) en experimentos sobre cadenas de pensamiento.
- Evaluación comparativa de modelos de razonamiento: al compartir base con `google/gemma-4-E2B-it`, permite medir el efecto aislado del ajuste ConfSFT sobre benchmarks como GSM8K, GPQA-Diamond, LiveCodeBench y HumanEval.
- Despliegue en entornos con recursos limitados: con 5,5 mil millones de parámetros y pesos en bfloat16, puede ejecutarse en GPUs de gama alta para consumidor, lo que facilita prototipado y pruebas locales.
- Aplicaciones educativas de tutoría matemática: el modo thinking y la capacidad de razonamiento paso a paso permiten explicar soluciones, aunque no se dispone de datos específicos sobre calidad pedagógica.

## Benchmarks y rendimiento

Resultados publicados en la model card, promedio sobre AIME 2025, GSM8K, GPQA-Diamond, LiveCodeBench y HumanEval (16 muestras por problema):

| Modelo | Precisión media | Reducción de tokens frente al base |
|---|:---:|:---:|
| Base (google/gemma-4-E2B-it) | 60,8 | – |
| ConfSFT-Gemma-4-E2B-Fixed128 | 59,9 | 10,2% |

No se han publicado resultados desglosados por benchmark individual en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 5,5 mil millones de parámetros en bfloat16 (2 bytes por parámetro), los pesos ocupan aproximadamente 11 GB, por lo que se necesita algo más de 11 GB de VRAM para cargar el modelo en precisión completa, más memoria para el contexto y las cachés KV.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs con 16 GB o más de VRAM en bfloat16 (por ejemplo, RTX 4090 de 24 GB), aunque no se confirma oficialmente.
- ¿Cabe en GPU de consumidor? No confirmado; el tamaño del repositorio (11,0 GB) sugiere que sí en GPUs de 16-24 GB en bfloat16, y potencialmente en GPUs de 8-12 GB con cuantización, aunque no se han publicado recetas de cuantización.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `dtype="bfloat16"`, `device_map="auto"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica una reducción del 10,2% en tokens generados, lo que implica una mejora proporcional en coste de decodificación, pero no se dan cifras absolutas de latencia o throughput.
- Configuración de generación recomendada: `max_new_tokens=16384`, `do_sample=True`, `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-E2B-it (base) | 5,5 mil millones (según metadatos del derivado) | no disponible | 60,8 | Apache 2.0 (según este derivado) | Hugging Face |
| ConfSFT-Gemma-4-E2B-Fixed128 | 5.506.950.723 | no disponible | 59,9 | Apache 2.0 | Hugging Face |
| ConfSFT-Gemma-4-E2B-Wait | no disponible | no disponible | no disponible | Apache 2.0 (según la familia) | Hugging Face |
| ConfSFT-Gemma-4-E2B-Paragraph | no disponible | no disponible | no disponible | Apache 2.0 (según la familia) | Hugging Face |

Las tres variantes ConfSFT comparten base y solo difieren en la ubicación de los puntos de decisión. No se dispone de datos comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al heredar el base de Gemma 4, es previsible que arrastre los sesgos del modelo original, pero no se detallan.
- Riesgo de alucinación: no se cuantifica; el modelo mantiene una precisión media de 59,9 en los benchmarks evaluados, lo que implica que aproximadamente un 40% de las respuestas evaluadas no son correctas en ese conjunto.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Restricciones de licencia: la model card declara Apache 2.0, pero enlaza a la licencia de Gemma 4 (`https://ai.google.dev/gemma/docs/gemma_4_license`), lo que puede introducir términos adicionales o condiciones de uso; conviene revisar ambos documentos antes de uso comercial.
- Caveat de producción: el modelo está entrenado específicamente con problemas de AIME y evaluado en un conjunto concreto de cinco benchmarks; su comportamiento fuera de dominios matemáticos o de razonamiento competitivo no está caracterizado.
- La reducción de tokens (10,2%) es un promedio sobre el conjunto de evaluación; no se garantiza en todas las tareas ni en todos los prompts.
- No se han publicado detalles sobre cuantización, por lo que el despliegue en hardware limitado requeriría validación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-17; se trata de un checkpoint reciente con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudoparsa/ConfSFT-Gemma-4-E2B-Fixed128
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Artículo (arXiv): https://arxiv.org/abs/2609.31619
- Código: https://github.com/sudoparsa/ConfSFT
- Configuración de entrenamiento: https://github.com/sudoparsa/ConfSFT/blob/master/configs/gemma4_e2b_fixed128.json
- Colección de checkpoints ConfSFT: https://huggingface.co/collections/sudoparsa/confsft-6acfb5535250e9c07ae0727d
- Variante Wait: https://huggingface.co/sudoparsa/ConfSFT-Gemma-4-E2B-Wait
- Variante Paragraph: https://huggingface.co/sudoparsa/ConfSFT-Gemma-4-E2B-Paragraph
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
