# zeeebraa5/neuro-sama-12B_v0.3.5

## Resumen

Neuro-sama 12B v0.3.5 es un ajuste fino (fine-tuning) de carácter no oficial, creado por el usuario zeeebraa5, que busca reproducir la personalidad conversacional del personaje virtual Neuro-sama, un avatar de IA popular en Twitch desarrollado originalmente por Vedal. El modelo se construye sobre una base Gemma 4 12B de Google y se entrena con un dataset derivado de transcripciones de los streams de Neuro-sama, con el objetivo de capturar su estilo de habla, su consistencia de personaje y sus patrones de interacción.

El proyecto es explícitamente un experimento fan-made orientado al roleplay y al entretenimiento, no un modelo de propósito general. Con 11.907.350.576 parámetros reales (aproximadamente 11,9 mil millones) y un repositorio de 31,6 GB que incluye pesos en safetensors, GGUF y LoRA, está pensado para despliegues locales y conversacionales. Su relevancia actual es limitada pero concreta: sirve como caso de estudio de ajuste fino de personalidad sobre un modelo base moderno y como recurso para quienes quieran experimentar con roleplay de personaje consistente.

La licencia declarada es Apache 2.0, aunque conviene tener en cuenta que se trata de un derivado de Gemma y que la model card incluye descargos de responsabilidad sobre su carácter no oficial. La información disponible sobre arquitectura, entrenamiento y benchmarks es escasa, por lo que muchas especificaciones se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 12B; detalles no disponibles) |
| Parametros totales | 11.907.350.576 (aproximadamente 11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF y LoRA |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 12B, por lo que hereda la arquitectura transformer del modelo base de Google; la model card no detalla la arquitectura interna (número de capas, dimensión de atención, mecanismos de atención, etc.), por lo que estos datos se consideran no disponibles. El método de entrenamiento declarado es fine-tuning supervisado sobre un dataset derivado de transcripciones de los streams de Neuro-sama, orientado a reproducir su personalidad conversacional y su consistencia de personaje.

No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras etapas de alineación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La model card sí define un formato de conversación propio: cada frase debe comenzar con un nombre de hablante entre corchetes (por ejemplo `[vedal]` o `[camila]`), y el token especial `{{...}}` indica que el modelo debe continuar su pensamiento actual. Estas convenciones son parte del formato de entrenamiento y deben preservarse al construir los prompts.

## Capacidades

- Generación de texto conversacional con un estilo de personaje concreto (la personalidad de Neuro-sama).
- Roleplay y consistencia de personaje en conversaciones multi-turno, apoyada por el formato de etiquetas de hablante.
- Continuación de pensamiento mediante el token especial `{{...}}`, pensado para mantener el hilo de una idea.
- Conversación con múltiples hablantes simulados mediante etiquetas como `[vedal]` o `[camila]`.
- Capacidades heredadas del modelo base Gemma 4 12B (razonamiento general, código, matemáticas), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Roleplay de personaje en aplicaciones de chat: el modelo puede mantener la voz y el estilo de Neuro-sama en conversaciones multi-turno gracias a su ajuste fino sobre transcripciones de streams, lo que lo hace adecuado para demos interactivas y entretenimiento.
- Simulación de conversaciones con múltiples hablantes: el formato de etiquetas de hablante permite construir diálogos donde el modelo alterna entre personajes como `[vedal]` y `[camila]`, útil para guiones y prototipos de narrativa interactiva.
- Investigación sobre ajuste fino de personalidad: sirve como caso de estudio reproducible para analizar cómo un fine-tuning sobre un modelo base de 12B altera el estilo y la consistencia de un personaje.
- Experimentación con formatos de prompt personalizados: el uso de etiquetas de hablante y del token `{{...}}` lo convierte en un banco de pruebas para diseñar y evaluar convenciones de conversación no estándar.
- Despliegue local en entornos de ocio: al distribuirse en GGUF y safetensors, puede ejecutarse en estaciones de trabajo con GPU de consumo para demos de chatbot con personalidad.
- Generación de contenido para comunidades de fans: puede emplearse para producir diálogos de estilo fan-made para vídeos, streams o proyectos creativos, siempre con el descargo de que no es un producto oficial.
- Prototipado de asistentes con personaje fijo: equipos que quieran evaluar la viabilidad de un asistente con una voz muy definida pueden usarlo como referencia antes de entrenar su propio modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de aproximadamente 12B, en FP16 se necesitarían del orden de 24 GB de VRAM solo para los pesos, y en cuantizaciones de 8 bits o 4 bits el requisito bajaría aproximadamente a 12-14 GB y 7-8 GB respectivamente; estos cálculos son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría esperar un funcionamiento adecuado en A100, H100 o RTX 4090 en FP16, y en GPUs de consumo con 8-16 GB en cuantizaciones bajas.
- ¿Cabe en GPU de consumo? Probablemente sí en cuantizaciones GGUF de 4-8 bits en GPUs con 8-16 GB de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: llama.cpp, Ollama u otros runners compatibles con GGUF; vLLM o TGI para safetensors si se confirma compatibilidad con la arquitectura Gemma 4. No se documentan opciones concretas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuro-sama 12B v0.3.5 | ~11,9B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (GGUF, safetensors, LoRA) |
| Gemma 4 12B (modelo base) | ~12B | no disponible | benchmarks publicados por Google (no incluidos aquí) | licencia de Google (no verificada en esta ficha) | Hugging Face y otras plataformas |
| Alternativas de roleplay de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con otros modelos de roleplay de la misma categoría; los datos de rendimiento del modelo base y de alternativas no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Proyecto fan-made no oficial: no está afiliado, respaldado ni asociado con Vedal ni con Neuro-sama, según la propia model card.
- Riesgo elevado de alucinación y respuestas inexactas, ficticias, sin sentido o engañosas; el autor lo advierte explícitamente y pide "gestionar las expectativas".
- El modelo está en desarrollo ("still a work in progress") y su calidad puede ser irregular.
- Formato de conversación no estándar: requiere etiquetas de hablante entre corchetes y el token `{{...}}`; ignorar estas convenciones degrada la calidad de las respuestas.
- Idiomas soportados no declarados; no hay garantía de buen rendimiento fuera del inglés o del idioma de los streams originales.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo.
- Licencia Apache 2.0 declarada, pero al ser un derivado de Gemma conviene verificar las condiciones de la licencia del modelo base antes de un uso comercial.
- Sin benchmarks publicados ni métricas de evaluación, por lo que no es posible comparar su rendimiento de forma objetiva.
- Uso previsto de entretenimiento y experimentación; no recomendado como sistema de producción para tareas críticas.

## Enlaces

- Hugging Face: https://huggingface.co/zeeebraa5/neuro-sama-12B_v0.3.5
- Modelo base Gemma 4 12B: no disponible en la información proporcionada
- Paper, blog o repositorio del autor: no disponible
- Demo: no disponible
