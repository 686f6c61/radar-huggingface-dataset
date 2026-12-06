# voodooquant/Eval-abenzerps-Inkling-2-Mini-GSQ-RCO-GGUF

## Resumen

Inkling-2-Mini-GSQ-RCO-GGUF es una cuantización comunitaria en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab. Esta copia concreta, publicada por el usuario abenzerps y reempaquetada por voodooquant como copia de evaluación, emplea una cuantización mixta IQ4_XS bajo el esquema GSQ-RCO. El modelo resuelve tareas de imagen-a-texto (image-text-to-text), es decir, entrada conjunta de imágenes y texto con salida conversacional.

El modelo original cuenta con aproximadamente 26.070 millones de parámetros (26B), lo que lo sitúa en la gama media-alta de modelos multimodales. Esta versión GGUF está pensada para inferencia local en hardware de consumo o servidores modestos, reduciendo el peso del repositorio a 35,9 GB gracias a la cuantización de 4 bits. La licencia Apache 2.0 facilita su uso comercial, aunque se mantiene la política de uso aceptable del autor original.

La relevancia de esta ficha radica en que documenta una copia de evaluación reproducible (con commit fijado) orientada a comparativas de cuantización dentro del registro de experimentos PTQR. No obstante, la información pública disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles de arquitectura no publicados en la información disponible) |
| Parámetros totales | 26.070.385.536 (≈26B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (mixta, esquema GSQ-RCO) en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso aceptable del modelo original) |
| Formato de pesos | GGUF (archivo `Inkling-2-Mini-GSQ-RCO-IQ4_XS.gguf`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. La pipeline declarada es image-text-to-text, lo que indica un modelo multimodal capaz de procesar imágenes junto con texto y generar respuestas conversacionales. El número de parámetros (≈26B) sugiere un transformer de gran tamaño, pero no se confirma si emplea mezcla de expertos (MoE), atención lineal u otra innovación.

Respecto al entrenamiento, no se han publicado en esta información el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo original es obra de Thinking Machines Lab; esta copia es una cuantización comunitaria (GSQ-RCO, precisión mixta IQ4_XS) publicada por abenzerps y reempaquetada por voodooquant para comparativas de evaluación. No se documentan innovaciones técnicas adicionales más allá del propio esquema de cuantización.

## Capacidades

- Generación de texto conversacional a partir de entradas multimodales (imagen + texto).
- Procesamiento de imágenes integrado en el pipeline image-text-to-text.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la información.

## Casos de uso

- Descripción automática de imágenes: el modelo puede recibir una imagen y generar una descripción textual detallada, útil para accesibilidad o catalogación de contenido visual.
- Asistentes conversacionales con entrada visual: integración en chats donde el usuario adjunta capturas o fotografías y espera respuestas contextualizadas en varios turnos.
- Moderación de contenido visual con apoyo textual: análisis de imágenes acompañadas de texto para clasificar o resumir su contenido en pipelines de revisión.
- Extracción de información de documentos escaneados: dado su pipeline image-text-to-text, puede emplearse para transcribir o resumir capturas y documentos, siempre que se valide su precisión.
- Evaluación comparativa de cuantizaciones: esta copia está pensada explícitamente para el registro de experimentos PTQR, permitiendo comparar el rendimiento de IQ4_XS frente a otras precisiones.
- Despliegue local en hardware de consumo: al estar en GGUF de 4 bits (35,9 GB de repositorio), puede ejecutarse con llama.cpp u Ollama en estaciones con suficiente VRAM/RAM unificada.
- Prototipado de aplicaciones multimodales: gracias a la licencia Apache 2.0, sirve para pruebas internas y demos comerciales sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_XS de 4 bits y ≈26B parámetros, se estima en torno a 14-16 GB solo para los pesos, más overhead de contexto y de la torre visual (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la información; por tamaño, cabría esperar A100 40GB, H100 o RTX 4090/A6000 para ejecución cómoda.
- ¿Cabe en GPU de consumo? Probablemente en GPUs con 24 GB de VRAM (RTX 3090/4090) usando offload parcial; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan arquitectura interna, contexto, idiomas ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en esta información.
- Sesgos conocidos: no documentados; se recomienda auditoría propia antes de uso comercial.
- Limitaciones de contexto e idioma: desconocidas; no se confirman idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero se mantiene la política de uso aceptable del modelo original de Thinking Machines Lab, que debe respetarse.
- Copia de evaluación: el autor la publica para comparativas PTQR con commit fijado; no es necesariamente la versión recomendada para producción.
- Cuantización de 4 bits: puede degradar la calidad frente a los pesos originales en tareas sensibles (OCR, razonamiento visual fino).
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia empírica de su comportamiento.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/voodooquant/Eval-abenzerps-Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo base en Hugging Face: https://huggingface.co/abenzerps/Inkling-2-Mini-GSQ-RCO-GGUF
- Model card del publicador (commit fijado): https://huggingface.co/abenzerps/Inkling-2-Mini-GSQ-RCO-GGUF/blob/1521075ea92562d1f589b664cbea60720a1bf563/README.md
- Archivos originales (commit fijado): https://huggingface.co/abenzerps/Inkling-2-Mini-GSQ-RCO-GGUF/tree/1521075ea92562d1f589b664cbea60720a1bf563
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
