# Tuwhy/Olmo-3-7B-Instruct-SFT-OPPD-FKL

## Resumen

Olmo-3-7B-Instruct-SFT-OPPD-FKL es un ajuste fino (fine-tuning) del modelo allenai/Olmo-3-7B-Instruct-SFT, publicado por el usuario Tuwhy en Hugging Face. El modelo se ha entrenado con la técnica OPPD (On-Policy Policy Distillation) orientada a la evaluación de matemáticas, utilizando una destilación por divergencia KL de vocabulario completo (forward KL) sobre un prefijo de cada respuesta del estudiante. El profesor recibió una instrucción de razonamiento adicional durante el proceso.

Se trata de un modelo de 7.298.011.136 parámetros (aproximadamente 7,3 mil millones) en formato Safetensors, con un tamaño de repositorio de 14,6 GB. El pipeline declarado es text-generation y la librería es transformers. La relevancia de esta ficha es limitada: el modelo tiene 0 descargas, 0 likes, no declara licencia ni idiomas soportados, y la información pública disponible es muy escasa, por lo que muchos apartados de esta ficha quedan como "no disponible".

El modelo hereda la arquitectura y las capacidades de su base, Olmo-3-7B-Instruct-SFT de AllenAI, pero no se han publicado resultados de benchmarks ni detalles técnicos adicionales en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Olmo-3 (familia OLMo de AllenAI); tipo exacto no disponible |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos Safetensors en precisión completa) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Libreria | transformers |
| Tamano del repositorio | 14,6 GB |
| Modelo base | allenai/Olmo-3-7B-Instruct-SFT |
| Tecnica de entrenamiento | OPPD con forward KL de vocabulario completo sobre prefijo de respuesta |

## Arquitectura y entrenamiento

El modelo parte de allenai/Olmo-3-7B-Instruct-SFT, un modelo de la familia OLMo 3 de AllenAI. La arquitectura concreta (transformer denso, configuración de atención, etc.) no se detalla en la información proporcionada, pero el recuento de parámetros (7.298.011.136) y el tamaño del repositorio (14,6 GB en Safetensors) son consistentes con un modelo denso de aproximadamente 7B en precisión de 16 bits.

El ajuste fino se realizó con OPPD (On-Policy Policy Distillation) para evaluación matemática. Según la model card, el profesor recibió una instrucción de razonamiento adicional y el entrenamiento empleó forward KL de vocabulario completo sobre un prefijo de cada respuesta del estudiante. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO. El repositorio incluye la plantilla de chat necesaria para la inferencia, que debe usarse tal cual.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento matemático y evaluación aritmética, objetivo declarado del ajuste fino OPPD.
- Capacidades heredadas de Olmo-3-7B-Instruct-SFT: no detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la model card; se menciona una instrucción de razonamiento adicional aplicada al profesor durante la destilación.

## Casos de uso

- Evaluación matemática automatizada: el modelo está específicamente ajustado para resolver problemas matemáticos y puede emplearse en bancos de evaluación o competiciones de precisión aritmética, aprovechando la destilación OPPD orientada a este dominio.
- Asistente conversacional especializado en matemáticas: con la plantilla de chat incluida, puede gestionar diálogos de resolución de problemas paso a paso, aunque la ventana de contexto no está documentada.
- Generación de soluciones con trazas de razonamiento: el profesor recibió una instrucción de razonamiento adicional, por lo que el estudiante tiende a reproducir respuestas con pasos intermedios; útil para tutoriales y explicaciones matemáticas.
- Investigación sobre destilación on-policy: sirve como caso de estudio reproducible de OPPD con forward KL sobre prefijo, para comparar técnicas de destilación frente a SFT convencional.
- Prototipado en pipelines de transformers: al estar en formato Safetensors y compatibilidad con endpoints, puede cargarse directamente con la librería transformers para experimentos rápidos en entornos de investigación.
- Base para nuevos ajustes finos en dominios cuantitativos: al estar especializado en matemáticas, puede servir como punto de partida para tareas afines (física, estadística, finanzas cuantitativas), siempre que se verifique la licencia antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el ajuste se realizó "para evaluación matemática", pero no aporta métricas (GSM8K, MATH, MMLU, etc.) ni comparaciones con el modelo base o con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 14-15 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB para comodidad.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-6 GB (estimaciones basadas en el recuento de parámetros; no hay fichas de cuantización publicadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) para FP16 con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) a FP16 con contexto moderado, y en GPUs de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantización de 8 bits o 4 bits.
- Opciones de despliegue: transformers (soportado oficialmente), vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF (no se distribuyen pesos GGUF en el repositorio; la conversión sería responsabilidad del usuario).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3-7B-Instruct-SFT-OPPD-FKL (este) | 7,3B | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| allenai/Olmo-3-7B-Instruct-SFT | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Modelos matematicos de ~7B (p. ej. Qwen2.5-Math-7B, DeepSeek-Math-7B) | ~7B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |

Nota: los datos de los modelos comparables no se han verificado en la información proporcionada; se listan únicamente como referencia de categoría y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Información muy escasa: sin licencia declarada, sin idiomas, sin longitud de contexto y sin benchmarks; no es apto para producción sin evaluación previa.
- Riesgo de alucinación: como todo modelo generativo de 7B, puede producir razonamientos matemáticos plausibles pero incorrectos; requiere verificación en tareas críticas.
- Especialización matemática: el ajuste OPPD puede degradar capacidades generales del modelo base fuera del dominio matemático; no se han publicado evaluaciones que lo confirmen o descarten.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base antes de cualquier despliegue.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide su calidad.
- Plantilla de chat obligatoria: la model card indica que debe usarse la plantilla incluida; usarla incorrectamente puede degradar gravemente las respuestas.
- Sin cuantizaciones oficiales: no hay GGUF ni AWQ/GPTQ publicados; el despliegue en hardware limitado requiere conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/Tuwhy/Olmo-3-7B-Instruct-SFT-OPPD-FKL
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT
- Resultado de búsqueda web no relacionado con el modelo (tendencias de TikTok): https://napoleoncat.com/blog/tiktok-trends/
