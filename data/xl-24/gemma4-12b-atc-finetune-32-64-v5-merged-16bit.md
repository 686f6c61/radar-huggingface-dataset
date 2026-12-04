# xl-24/gemma4-12b-atc-finetune-32-64-v5-merged-16bit

## Resumen

El modelo `xl-24/gemma4-12b-atc-finetune-32-64-v5-merged-16bit` es un ajuste fino (fine-tune) del modelo base `unsloth/gemma-4-12b-it`, publicado por el usuario xl-24 en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, capaz de procesar imágenes y texto de forma conjunta, construido sobre la familia Gemma 4 de Google. El nombre del repositorio sugiere un ajuste orientado a una tarea concreta (la abreviatura "atc" es ambigua en la información disponible) con una ventana de contexto de trabajo de 32 a 64, presumiblemente miles de tokens.

El modelo cuenta con 11.959.730.224 parámetros (aproximadamente 12 mil millones), lo que lo sitúa en la gama media de modelos densos actuales. Los pesos se distribuyen en safetensors en formato de 16 bits, con un tamaño de repositorio de 24 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas. El modelo está etiquetado únicamente para inglés.

La relevancia de esta ficha es limitada: se trata de un fine-tune de autor individual, sin métricas publicadas ni documentación técnica detallada en la model card. La información disponible se reduce a los metadatos del repositorio y a la mención de que fue entrenado con Unsloth y TRL. Cualquier evaluación de su calidad real requeriría pruebas empíricas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (gemma4_unified), no se detalla la variante exacta |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el nombre sugiere 32-64, unidad no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `gemma4_unified`, la variante multimodal unificada de la familia Gemma 4, que integra procesamiento de imagen y texto en un único transformer. El modelo base es `unsloth/gemma-4-12b-it`, la versión instruction-tuned de 12 mil millones de parámetros. El fine-tune se realizó con la librería Unsloth, según indica la model card, que afirma que el entrenamiento fue "2x faster" gracias a dicha herramienta, junto con TRL de Hugging Face.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en este ajuste específico. El sufijo "merged-16bit" indica que los adaptadores del fine-tune se fusionaron con los pesos base y se exportaron en precisión de 16 bits. Tampoco se documentan innovaciones técnicas adicionales más allá de las heredadas del modelo base.

## Capacidades

- Generación de texto conversacional en inglés, heredada de la variante instruction-tuned del modelo base.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que permite tareas de descripción de imágenes, respuesta a preguntas visuales y similares.
- Razonamiento y generación de código: presumiblemente presente por herencia del modelo base, aunque no se documenta explícitamente en este fine-tune.
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este fine-tune concreto.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Multilingüismo: limitado al inglés según la etiqueta de idioma.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en inglés: el modelo puede recibir una imagen y generar texto descriptivo, útil para etiquetado de catálogos o accesibilidad web, gracias a su pipeline image-text-to-text.
- Respuesta a preguntas sobre documentos visuales: extracción de información de capturas, gráficos o formularios en inglés, aprovechando la componente multimodal.
- Asistente conversacional especializado: dado que el nombre sugiere un ajuste fino orientado a una tarea concreta, podría emplearse como chatbot de dominio específico, aunque la naturaleza exacta de la tarea no está documentada.
- Prototipado de aplicaciones multimodales: por su tamaño de 12B y licencia Apache 2.0, sirve para experimentar con pipelines de visión-lenguaje sin restricciones comerciales.
- Generación de texto asistida en inglés: redacción, resumen o reescritura de contenido, heredando las capacidades del modelo base instruction-tuned.
- Investigación sobre fine-tuning: el repositorio documenta el uso de Unsloth y TRL, por lo que puede servir como referencia para reproducir flujos de ajuste eficiente en modelos Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 24 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 32-40 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 12-14 GB; en 4 bits: en torno a 7-8 GB (estimaciones teóricas, no verificadas para este modelo).
- GPU recomendadas: A100 40/80 GB, H100 para producción; en consumer, RTX 4090 (24 GB) podría ejecutar el modelo en 16 bits con contexto limitado o en cuantizaciones menores.
- Cabe en GPU de consumo: sí, en cuantizaciones de 8 o 4 bits en tarjetas con 12-24 GB, aunque no se han publicado pruebas específicas.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference (etiqueta presente), potencialmente vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| xl-24/gemma4-12b-atc-finetune-32-64-v5-merged-16bit | ~12B | no disponible | Apache 2.0 | sí | Hugging Face |
| unsloth/gemma-4-12b-it (base) | ~12B | no disponible | Apache 2.0 | sí | Hugging Face |
| Gemma 4 12B (familia base de Google) | ~12B | no disponible | Apache 2.0 | sí | Hugging Face |

La comparativa se limita al modelo base y su familia, ya que no se dispone de datos de rendimiento de este fine-tune ni de alternativas directamente comparables con métricas verificables en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada sobre la calidad o el rendimiento del fine-tune frente al modelo base.
- Model card mínima: no se documenta el dataset de ajuste, la tarea objetivo ("atc") ni el procedimiento exacto de entrenamiento.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño; sin evaluación específica no puede cuantificarse.
- Sesgos: no documentados; se heredan los del modelo base Gemma 4, que no se detallan aquí.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias (Unsloth, TRL) para producción.
- Contexto: el nombre sugiere 32-64 (unidad sin confirmar); no debe asumirse una ventana mayor sin verificación empírica.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; tratar como experimental.

## Enlaces

- Hugging Face: https://huggingface.co/xl-24/gemma4-12b-atc-finetune-32-64-v5-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
