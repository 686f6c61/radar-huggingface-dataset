# sandupama-ai/lernify-ai

## Resumen

Lernify AI es un ajuste fino (fine-tune) del modelo SmolLM3-3B de HuggingFaceTB, publicado por el usuario sandupama-ai en Hugging Face. Su propósito declarado es actuar como asistente de estudio para estudiantes de informática, cubriendo áreas como inteligencia artificial, programación, bases de datos, redes, ciberseguridad e ingeniería de software. Se trata de un modelo conversacional de generación de texto orientado a educación.

El ajuste se realizó mediante LoRA sobre el modelo base SmolLM3-3B, con 3 épocas de entrenamiento y un conjunto de datos muy reducido: 50 pares personalizados de preguntas y respuestas sobre informática. El entrenamiento se llevó a cabo en Kaggle. El repositorio incluye pesos en formato safetensors y GGUF (cuantización Q4_K_M), con un tamaño total de 1,9 GB.

Es relevante como ejemplo de adaptación ligera de un modelo de 3B parámetros a un dominio educativo concreto con recursos mínimos. No obstante, el volumen de datos de entrenamiento (50 ejemplos) y la ausencia de benchmarks publicados limitan seriamente las garantías de calidad y generalización en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B; detalles específicos de la arquitectura base no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos safetensors sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B, un modelo de generación de texto de la familia SmolLM3 de HuggingFaceTB. Sobre esa base se aplicó un ajuste fino con LoRA durante 3 épocas, ejecutado en la plataforma Kaggle. El conjunto de entrenamiento consistió en 50 pares de preguntas y respuestas personalizados sobre temas de informática (IA, programación, bases de datos, redes, ciberseguridad e ingeniería de software).

No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. El proceso declarado es un LoRA estándar con un dataset muy pequeño, lo que sugiere un ajuste de estilo y dominio más que una mejora sustancial de capacidades.

## Capacidades

- Generación de texto conversacional en el dominio educativo de informática.
- Respuesta a preguntas sobre inteligencia artificial, programación, bases de datos, redes, ciberseguridad e ingeniería de software.
- Soporte de conversaciones multi-turno (etiqueta `conversational` en el repo).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling / function calling: no disponibles en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking), visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de estudio para estudiantes de informática: el modelo responde preguntas sobre conceptos de programación, redes o bases de datos, aprovechando el ajuste LoRA orientado a ese dominio. Adecuado para entornos educativos de baja exigencia.
- Apoyo a la resolución de dudas en asignaturas de IA: puede explicar conceptos básicos de inteligencia artificial y machine learning a partir de las respuestas aprendidas durante el ajuste.
- Repaso de conceptos de ciberseguridad: útil como complemento de estudio para preguntas frecuentes sobre fundamentos de seguridad, siempre con verificación humana.
- Prácticas de despliegue local: al incluir GGUF Q4_K_M, el modelo puede ejecutarse en equipos modestos con llama.cpp u Ollama, lo que lo hace útil para demostraciones educativas de inferencia local.
- Prototipado de chatbots educativos: sirve como punto de partida para integrar un asistente conversacional en plataformas de aprendizaje, dado su formato GGUF y compatibilidad con endpoints.
- Experimentación con fine-tuning ligero: el repositorio documenta un flujo LoRA reproducible (Kaggle, 3 épocas, 50 ejemplos) que puede servir de plantilla para otros ajustes de dominio con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada (el recuento de parámetros del repo no está confirmado y no se infiere del tamaño de los pesos; el modelo base es SmolLM3-3B, pero no se dispone de cifras oficiales en la información proporcionada).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; el formato GGUF Q4_K_M sugiere que podría ejecutarse en hardware modesto, pero no hay datos verificados.
- Opciones de despliegue: llama.cpp u Ollama (por el formato GGUF), y servidores compatibles con safetensors/endpoints; no se detallan configuraciones específicas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lernify AI (este modelo) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| SmolLM3-3B (modelo base) | 3B (según nombre del base_model) | No disponible en la información proporcionada | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face (HuggingFaceTB) |
| Alternativas de 3B para educación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado con solo 50 pares de preguntas y respuestas: riesgo alto de sobreajuste y de respuestas pobres fuera del conjunto de entrenamiento.
- Riesgo de alucinación elevado, especialmente en preguntas técnicas que no estén cubiertas por los 50 ejemplos.
- Idiomas soportados no declarados; no hay garantía de comportamiento multilingüe.
- Longitud de contexto no disponible; no se puede asumir la del modelo base sin verificación.
- Sin benchmarks publicados: no hay evidencia objetiva de calidad frente al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se declara "intended for educational purposes"; conviene revisar las condiciones del modelo base SmolLM3-3B antes de uso en producción.
- Repositorio con 0 descargas y 0 likes y creado/actualizado en 2026: no hay validación comunitaria ni evidencia de uso real.
- No se especifican capacidades de tool calling, agentes ni modo de razonamiento; no asumirlas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sandupama-ai/lernify-ai
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
