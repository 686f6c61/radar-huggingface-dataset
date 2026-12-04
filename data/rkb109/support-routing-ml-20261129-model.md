# RKB109/support-routing-ml-20261129-model

## Resumen

El modelo `RKB109/support-routing-ml-20261129-model` es un prototipo de clasificación de texto publicado por el usuario RKB109 en Hugging Face. Su propósito declarado es servir como base reproducible para el enrutamiento de tickets de soporte, es decir, asignar automáticamente una consulta entrante a una categoría o cola de atención. No se trata de un modelo neuronal de gran escala, sino de un clasificador ligero que combina pesos de tokens por etiqueta con recuperación de evidencia ponderada por IDF, según describe su propia model card.

El modelo se presenta como una "baseline transparente" generada a partir de datos sintéticos, sin llamadas a LLM alojados. Está pensado para demostrar arquitecturas reproducibles, servir de ejemplo en pipelines de CI/evaluación y permitir comparaciones locales. La relevancia actual es limitada: se trata de un artefacto educativo y de prototipado, no de un modelo listo para producción.

La información disponible es escasa: no se publican parámetros, arquitectura detallada, longitud de contexto ni idiomas soportados. La evaluación reportada se basa en 4 ejemplos sintéticos de validación, lo que hace que cualquier métrica sea anecdótica y no generalizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador basado en pesos de tokens por etiqueta con recuperación de evidencia ponderada por IDF (no es un transformer neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato JSON propio, no cuantizable de forma estándar) |
| Idiomas soportados | no disponible (la model card advierte que los tickets sintéticos no representan todas las poblaciones ni idiomas) |
| Licencia | MIT |
| Formato de pesos | JSON propietario del modelo (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Según la model card, el modelo combina pesos de tokens por etiqueta con recuperación de evidencia ponderada por IDF. No se especifica que sea un transformer, ni se detallan capas, dimensiones ocultas ni mecanismos de atención. Tampoco se indica el número de parámetros ni el volumen de tokens de entrenamiento.

El entrenamiento se realizó sobre el dataset `RKB109/support-routing-ml-20261129-dataset`, descrito como sintético y pequeño. No se menciona uso de RLHF, DPO ni ajuste fino supervisado con datos reales. La reproducibilidad se apoya en un repositorio de GitHub que incluye `train.py`, el split exacto del dataset, el código de evaluación y el formato JSON del modelo. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto: asignación de tickets o consultas a etiquetas predefinidas.
- Clasificación zero-shot: la model card declara cobertura de esta tarea, aunque sin detalles metodológicos.
- Similitud de frases: declarada como tarea cubierta, sin especificar el mecanismo.
- Resumen: declarado como tarea cubierta, sin detalles sobre el enfoque.
- Recuperación de evidencia ponderada por IDF para justificar la predicción.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Prototipado de arquitectura de enrutamiento: usar el modelo como referencia mínima para comparar con clasificadores neuronales en una misma tarea de asignación de tickets. Es adecuado por su transparencia y su formato JSON inspeccionable.
- Ejemplos de CI y evaluación: integrar el modelo en pipelines de integración continua para validar que el código de entrenamiento y evaluación funciona de extremo a extremo antes de escalar a modelos mayores.
- Comparación de baselines locales: ejecutar el modelo en local sin dependencia de servicios alojados para obtener una línea base de accuracy y cobertura de automatización frente a alternativas más complejas.
- Experimentación educativa: usar el repositorio para enseñar cómo se combinan pesos de tokens y recuperación IDF en un clasificador de texto, con código y split reproducibles.
- Demostración de enrutamiento con abstención: aprovechar la exposición de confianza para mostrar cómo un sistema puede derivar casos inciertos a revisión humana, aunque con la advertencia de que los datos sintéticos no representan poblaciones reales.
- Validación de formato de modelo: emplear el JSON del modelo como contrato de formato en herramientas internas que luego consumirán modelos de mayor tamaño.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy | 1.0 | Sobre 4 ejemplos sintéticos de validación |
| Ejemplos de validación | 4 | Muestra no representativa |
| Cobertura de automatización | no disponible | Métrica prevista, sin valor publicado |
| Precisión de escalado | no disponible | Métrica prevista, sin valor publicado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El único dato reportado es una accuracy de 1 sobre 4 ejemplos sintéticos, que no debe interpretarse como rendimiento generalizable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un clasificador ligero con pesos en JSON, probablemente cabe en CPU y en cualquier GPU consumer, pero no se publican medidas.
- GPU recomendadas: no disponible; no se requiere GPU según la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí, dado el formato ligero, aunque no se confirma con datos.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la librería declarada es `custom`, por lo que el despliegue dependerá del código del repositorio GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RKB109/support-routing-ml-20261129-model | no disponible | no disponible | accuracy 1.0 sobre 4 ejemplos sintéticos | MIT | Hugging Face, 0 descargas |
| Clasificadores tipo TF-IDF + regresión logística (scikit-learn) | no aplica | no aplica | depende del dataset | BSD-3 | Amplia, estándar en la industria |
| Modelos de clasificación zero-shot tipo BART-large-MNLI | ~400M | 1024 tokens | benchmarks públicos en MNLI | MIT | Hugging Face, ampliamente usado |
| Clasificadores basados en embeddings (p. ej. sentence-transformers) | 20M-300M | 256-512 tokens | benchmarks públicos en MTEB | Apache-2.0 / MIT | Hugging Face, ampliamente usado |

La comparación es orientativa: el modelo de RKB109 no publica parámetros ni benchmarks comparables, por lo que no puede situarse con rigor frente a alternativas establecidas.

## Limitaciones y advertencias

- Datos sintéticos y muy pequeños: la evaluación se basa en 4 ejemplos, por lo que la accuracy de 1.0 no es indicativa de rendimiento real.
- Sesgos desconocidos: la model card advierte que los tickets sintéticos no representan todas las poblaciones ni idiomas, y que se requiere análisis de sesgo con datos reales.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación de evidencia IDF puede producir justificaciones poco fiables fuera del dominio sintético.
- Limitaciones de idioma: no se declaran idiomas soportados; la cobertura multilingüe es incierta.
- Restricciones de licencia: licencia MIT, permite uso comercial, pero la propia model card desaconseja decisiones consecuentes sin datos representativos y revisión experta.
- No apto para producción: el autor indica explícitamente que no debe usarse para decisiones consecuentes sin evaluación a escala de producción.
- Formato propietario: los pesos en JSON no son compatibles con ecosistemas estándar como transformers, vLLM o llama.cpp, lo que limita su integración.
- Sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta, sin señales de comunidad o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/RKB109/support-routing-ml-20261129-model
- Dataset: https://huggingface.co/datasets/RKB109/support-routing-ml-20261129-dataset
- Repositorio GitHub con `train.py`, split y evaluación: no disponible en la información proporcionada (la model card lo menciona sin enlace)
- Paper, blog o demo: no disponible en la información proporcionada
