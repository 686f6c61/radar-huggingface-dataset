# pmwynne1/gemma-4-E4B-pat-wynne-facts-GGUF

## Resumen

gemma-4-E4B-pat-wynne-facts-GGUF es una versión cuantizada en formato GGUF de un ajuste fino del modelo Gemma 4 E4B, publicada por el usuario pmwynne1 en Hugging Face. El modelo base pertenece a la familia Gemma de Google, y este derivado se ha entrenado y convertido con la herramienta Unsloth, que acelera el proceso de fine-tuning y la exportación a GGUF para su uso con llama.cpp. El nombre del repositorio sugiere que el ajuste fino se ha orientado a incorporar hechos concretos ("facts"), aunque la model card no detalla la composición del dataset de entrenamiento.

El modelo tiene 7.518.069.290 parámetros reales según los datos de safetensors, lo que lo sitúa en la gama de modelos de aproximadamente 7.500 millones de parámetros. Se distribuye en dos ficheros: un peso principal cuantizado en Q8_0 y un fichero separado mmproj en BF16, lo que indica que se trata de un modelo de visión y lenguaje (vision-language model). El repositorio ocupa 9,0 GB.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo derivado de bajo perfil (0 descargas, 0 likes en el momento de la consulta) que ejemplifica el flujo de trabajo habitual de fine-tuning con Unsloth y despliegue con llama.cpp. No se dispone de información sobre licencia, idiomas soportados ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), vision-language model |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (peso principal), BF16 (mmproj de visión) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma 4 E4B, un transformer de la familia Gemma de Google, según se deduce del nombre del repositorio y de las etiquetas. La etiqueta "vision-language-model" y la presencia de un fichero mmproj en BF16 confirman que el modelo incorpora un codificador visual multimodal, de modo que puede procesar imágenes además de texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El proceso de entrenamiento y conversión se realizó con Unsloth, que según la model card permitió entrenar "2x más rápido". La exportación a GGUF produce un fichero principal cuantizado en Q8_0 y un fichero mmproj separado para la parte visual. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational".
- Procesamiento de imágenes y texto (vision-language model) mediante el fichero mmproj.
- Ejecución con llama.cpp a través de `llama-cli` (solo texto) y `llama-mtmd-cli` (multimodal).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de plantillas de chat mediante el flag `--jinja`.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local de texto: el fichero Q8_0 puede ejecutarse con `llama-cli` en equipos con recursos moderados, adecuado para prototipos y pruebas de conversación.
- Análisis de imágenes con descripción textual: mediante `llama-mtmd-cli` y el fichero mmproj, el modelo puede recibir una imagen y generar una respuesta textual, útil para tareas de captioning o respuesta a preguntas visuales.
- Despliegue en Ollama: la model card describe cómo crear un modelo Ollama a partir del Modelfile y el modelo bf16 fusionado, lo que permite integrar el modelo en flujos de trabajo locales con una interfaz sencilla.
- Experimentación con fine-tuning: al estar construido con Unsloth, sirve como ejemplo reproducible de ajuste fino y exportación a GGUF para desarrolladores que quieran replicar el pipeline.
- Pruebas de integración con endpoints compatibles: la etiqueta "endpoints_compatible" sugiere su uso en servicios que expongan una API compatible con OpenAI, útil para validar integraciones.
- Evaluación de modelos multimodal en local: permite comparar el comportamiento de un Gemma 4 E4B ajustado frente al modelo base en tareas de visión y texto sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 de un modelo de ~7.500 millones de parámetros ocupa aproximadamente 8 GB, por lo que se necesitan al menos 8-10 GB de VRAM para cargarlo completo en GPU, más el espacio del fichero mmproj en BF16.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con 12-16 GB o más (por ejemplo, RTX 4070 Ti, RTX 4080, RTX 4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, siempre que dispongan de suficiente VRAM para el fichero Q8_0 y el mmproj.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (con las limitaciones indicadas para modelos de visión), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a datos estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| gemma-4-E4B-pat-wynne-facts-GGUF | 7.518.069.290 | no disponible | no disponible | GGUF |
| Gemma 4 E4B (base) | no disponible | no disponible | no disponible | safetensors |
| Otros derivados GGUF de ~7B | no disponible | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible, lo que impide confirmar si se permite uso comercial.
- No se documentan los idiomas soportados; el comportamiento multilingüe es incierto.
- Al ser un ajuste fino orientado a "facts", existe riesgo de sobreajuste a hechos concretos y de degradación en tareas generales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones que lo cuantifiquen.
- Ollama no soporta ficheros mmproj separados para modelos de visión, según advierte la propia model card; es necesario crear un modelo bf16 fusionado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validación externa.
- No se dispone de información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/pmwynne1/gemma-4-E4B-pat-wynne-facts-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
