# richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF

## Resumen

Este repositorio contiene una cuantización en formato GGUF del modelo richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic, un derivado de Mistral Small Instruct 2409 (22.247 millones de parámetros) sometido a un proceso de "abliteration" (eliminación de rechazos) y a un ajuste adicional mediante MPOA (Multi-Preference Optimization Alignment, segun la referencia arXiv asociada). El resultado es un modelo conversacional sin filtros de seguridad orientado a investigación sobre alineamiento y comportamiento de modelos, no a uso en producción general.

El autor, richardyoung, publica esta variante cuantizada para su uso con llama.cpp y Ollama, facilitando la inferencia local en hardware de consumo. La relevancia actual del modelo reside en su valor como objeto de estudio: permite a investigadores analizar cómo el proceso de abliteration afecta al comportamiento del modelo base, a su tasa de rechazo y a su calidad general en tareas estándar.

Se trata de un modelo de acceso restringido (gated) en Hugging Face, con licencia "mrl" (Mistral Research License), lo que limita explícitamente su uso comercial. El repositorio ocupa 37 GB e incluye múltiples niveles de cuantización GGUF, con etiquetas que indican compatibilidad con endpoints y con el ecosistema llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Small Instruct 2409) |
| Parámetros totales | 22.247.282.688 (~22,2 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Mistral Small 2409 soporta 128k tokens; no confirmado para esta variante) |
| Tipos de cuantización | GGUF (múltiples niveles, no detallados en la información disponible) |
| Idiomas soportados | inglés (según metadatos; el modelo base es multilingüe, pero esta ficha solo declara "en") |
| Licencia | mrl (Mistral Research License), etiquetada como "other" |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Mistral Small Instruct 2409, un transformer denso de aproximadamente 22,2 mil millones de parámetros. Sobre ese modelo base, el autor aplicó un proceso de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) y posteriormente un ajuste con MPOA (Multi-Preference Optimization Alignment), una técnica de alineamiento por preferencias que, según la referencia arXiv:2611.17846, busca optimizar el comportamiento del modelo frente a múltiples objetivos de preferencia simultáneamente.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni la metodología exacta de RLHF/DPO empleada en esta variante. La etiqueta "imatrix" sugiere que las cuantizaciones GGUF se generaron utilizando matrices de importancia (importance matrices) para preservar la calidad en los niveles de compresión más agresivos. El proceso de abliteration implica modificar los pesos para eliminar la dirección que induce rechazos, lo que típicamente reduce la tasa de negativas del modelo a costa de posibles degradaciones en coherencia y seguridad.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento general y respuesta a instrucciones (heredado del modelo base Mistral Small Instruct).
- Generación de código y matemáticas (capacidades del modelo base, no verificadas específicamente en esta variante).
- Soporte de tool calling / function calling: no confirmado en la información disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: limitadas a inglés según los metadatos del repositorio.
- Comportamiento sin filtros de rechazo (abliterated/uncensored), orientado a investigación.
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Investigación sobre alineamiento: analizar cómo la abliteration y el ajuste MPOA afectan a la tasa de rechazo y a la calidad del modelo en comparación con el Mistral Small Instruct original, usando las distintas cuantizaciones GGUF para experimentos reproducibles en local.
- Estudio de robustez y seguridad: evaluar la facilidad con la que un modelo abliterated responde a prompts que el modelo base rechazaría, como parte de trabajos de red-teaming académico.
- Inferencia local en hardware de consumo: gracias al formato GGUF y a los 22,2 B de parámetros, puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con GPU de gama alta o incluso en CPU con suficiente RAM, para pruebas de concepto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye varios niveles GGUF generados con imatrix, lo que permite medir la degradación de calidad entre cuantizaciones sobre un mismo modelo base.
- Generación de texto creativo sin restricciones: para proyectos de escritura donde se requiere un modelo que no aplique filtros de contenido, siempre dentro de los límites de la licencia de investigación.
- Docencia e investigación en NLP: servir como ejemplo práctico de las técnicas de abliteration y de alineamiento por preferencias en cursos o talleres, con la ventaja de que el modelo cabe en un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para 22,2 B de parámetros, una cuantización Q4_K_M requiere aproximadamente 13-14 GB de VRAM; Q5_K_M en torno a 16 GB; Q8_0 cerca de 24 GB; FP16 aproximadamente 45 GB.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 a Q8; A100 40/80 GB o H100 para FP16 y contextos largos.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con cuantizaciones Q4-Q8; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) con Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-MPOA-heretic-GGUF (este) | 22,2 B | no disponible | mrl (research) | Gated en HF | Abliterated, GGUF, solo inglés declarado |
| Mistral Small Instruct 2409 (original) | 22,2 B | 128k | MRL / Apache 2.0 según variante | Público | Modelo base alineado, multilingüe |
| Mistral-Small-Instruct-2409-MPOA-heretic (sin cuantizar) | 22,2 B | no disponible | mrl | Gated en HF | Versión safetensors del mismo derivado |
| Otras variantes abliterated de Mistral Small | ~22 B | variable | variable | Variable | No se dispone de datos comparativos de rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta variante con alternativas.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo puede degradar la coherencia, aumentar la generación de contenido dañino o inexacto y reducir la fiabilidad en tareas que requieren matices de seguridad.
- Riesgo de alucinación: inherente al modelo base y potencialmente agravado por el proceso de abliteration, que puede alterar la calibración del modelo.
- Idiomas: los metadatos solo declaran inglés; el rendimiento en castellano u otros idiomas no está garantizado aunque el modelo base sea multilingüe.
- Licencia MRL (Mistral Research License): restringe el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la distribución y el uso automatizado.
- Contexto: no se ha confirmado la longitud de contexto soportada en esta variante cuantizada; las cuantizaciones GGUF pueden reducir la ventana efectiva.
- Sin datos de benchmarks: no hay evidencia publicada sobre la calidad de esta variante frente al modelo base.
- Uso previsto: investigación; no recomendado para aplicaciones de cara al usuario sin una evaluación de seguridad exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic
- Referencia arXiv citada en los tags: arxiv:2611.17846 (no verificable en la información disponible)
- Mistral Small Instruct 2409 (modelo original): no disponible en la información proporcionada
