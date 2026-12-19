# ProjectEuphoria/Euphoria-27B-GGUF

## Resumen

Euphoria-27B-GGUF es la edición cuantizada en formato GGUF del modelo Euphoria-27B, desarrollado por Project Euphoria, una iniciativa independiente y no comercial centrada en generación de texto creativo. El modelo parte de la arquitectura Qwen3.5 y ha sido sometido a un proceso de preentrenamiento continuado sobre 70 millones de artículos de su corpus propietario Euphoria-Writing-Pretrain-Corpus-70M, seguido de un ajuste mediante aprendizaje por refuerzo guiado por rúbricas (rubric-guided RL) sobre 15.000 prompts únicos distribuidos en 14 tareas de escritura.

El objetivo declarado del proyecto es estudiar cómo los datos de entrenamiento y el feedback moldean la narrativa generada por modelos de lenguaje, con especial énfasis en la generación de contenido NSFW. Con 26.895.998.464 parámetros (aproximadamente 27B), el modelo se posiciona en la categoría de modelos densos de gran tamaño orientados a escritura creativa y razonamiento narrativo. La versión GGUF está pensada para inferencia local, con un repositorio de 144 GB que agrupa múltiples cuantizaciones.

La relevancia actual del modelo radica en su enfoque especializado: frente a modelos generalistas, Euphoria incorpora un pipeline de RL con criterios ponderados (requisitos binarios de idioma, longitud y punto de vista, y calidad de escritura de 0 a 4) que busca mejorar coherencia narrativa, motivación de personajes y ritmo. No obstante, la información pública disponible es limitada y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3.5 (no se detalla si es MoE o denso; los metadatos indican 26.895.998.464 parámetros totales) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo de 144 GB sugiere múltiples niveles de cuantización, pero no se listan explícitamente) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor declara iniciativa no comercial, sin licencia formal especificada) |
| Formato de pesos | GGUF (derivado de safetensors del modelo base Euphoria-27B) |

## Arquitectura y entrenamiento

Euphoria-27B se construye sobre Qwen3.5 como modelo base. El entrenamiento se divide en dos fases. La primera es un preentrenamiento continuado con predicción de siguiente token sobre 70 millones de artículos del corpus Euphoria-Writing-Pretrain-Corpus-70M, utilizando el optimizador Muon con warmup de learning rate seguido de decaimiento coseno. La segunda fase aplica aprendizaje por refuerzo guiado por rúbricas sobre Euphoria-Writing-RL-15k, un conjunto de 15.000 prompts únicos repartidos en 14 tareas de escritura, donde cada prompt cuenta con entre 15 y 20 criterios ponderados que actúan como recompensa.

Los criterios de recompensa se dividen en dos bloques: requisitos binarios (0 o 1) que evalúan idioma, longitud y punto de vista, y criterios de calidad de escritura (0 a 4) que cubren coherencia narrativa, motivación de personajes y ritmo. La model card muestra curvas de pérdida de preentrenamiento y de recompensa de RL para las variantes 9B y 27B, con el entrenamiento RL de la variante 27B registrado hasta el paso 64. No se especifica la composición detallada del dataset ni si hubo fases adicionales de DPO o RLHF clásico.

## Capacidades

- Generación de texto creativo y narrativa larga, con énfasis declarado en contenido NSFW.
- Razonamiento narrativo y coherencia de personajes, reforzado mediante RL guiado por rúbricas.
- Escritura en 14 tareas distintas de escritura creativa (según el dataset de RL).
- Generación conversacional (pipeline text-generation, tag conversational).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Escritura creativa asistida: el modelo puede generar relatos, capítulos y escenas con coherencia narrativa gracias al ajuste RL sobre criterios de motivación de personajes y ritmo, adecuado para autores que buscan borradores o expansión de ideas.
- Generación de ficción interactiva y juegos de rol: su entrenamiento en tareas de escritura y su naturaleza conversacional permiten mantener diálogos multi-turno con personajes consistentes, aunque la longitud de contexto no está documentada.
- Investigación sobre alineación y feedback: el pipeline de rubric-guided RL con criterios ponderados lo convierte en un caso de estudio para analizar cómo las rúbricas moldean el estilo y la calidad narrativa.
- Contenido NSFW controlado para investigación: el énfasis explícito del proyecto en contenido para adultos lo hace relevante para estudios sobre seguridad, filtrado y moderación en modelos locales.
- Inferencia local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU de consumo o Apple Silicon, útil para prototipado sin depender de la nube.
- Generación de guiones y material narrativo para medios: adecuado para producir borradores de guiones o descripciones de escena que luego se revisan manualmente.
- Evaluación comparativa de cuantizaciones: el repo GGUF de 144 GB permite estudiar el impacto de distintas cuantizaciones en la calidad narrativa de un modelo de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo denso de ~27B, las cuantizaciones GGUF típicas requieren aproximadamente 16-18 GB en Q4_K_M, 20-24 GB en Q5/Q6 y 54 GB en FP16. Estos valores son estimaciones basadas en el tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB (esta última solo con cuantizaciones Q4 o inferiores).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización Q4, y potencialmente en GPUs de 16 GB con cuantizaciones más agresivas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Euphoria-27B-GGUF | ~27B | no disponible | Escritura creativa, NSFW | no disponible | GGUF en Hugging Face |
| Qwen3.5 (base) | no disponible | no disponible | Generalista | no disponible | no disponible |
| Euphoria-9B-GGUF | ~9B | no disponible | Escritura creativa, NSFW | no disponible | GGUF en Hugging Face |

La comparativa con alternativas externas no está disponible en la información proporcionada. El único comparable documentado es la variante Euphoria-9B del mismo proyecto, con menor tamaño y presumiblemente menores requisitos de hardware.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el entrenamiento con énfasis en NSFW y datos de escritura creativa puede introducir sesgos estilísticos y temáticos.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo de narrativa, es esperable que invente detalles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados.
- Restricciones de licencia: el autor declara una iniciativa no comercial y comparte los modelos "solo para investigación, aprendizaje y discusión", pero no hay licencia formal; el uso comercial es incierto y potencialmente restringido.
- Contenido sensible: el modelo está entrenado explícitamente para contenido NSFW y algunos prompts de entrenamiento contienen material explícito; no es adecuado para despliegues sin moderación.
- Caveat de producción: la ausencia de benchmarks, licencia y especificaciones de contexto limita su uso en entornos productivos sin evaluación previa.
- Proyecto independiente con 0 descargas y 2 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/ProjectEuphoria/Euphoria-27B-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B
- Dataset de preentrenamiento: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset de SFT: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k
