# NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42

## Resumen

`NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42` es un ajuste fino completo (full fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` desarrollado por NexaNLP. El modelo está especializado en la tarea CrossRE (extracción de relaciones entre entidades) restringida al dominio de noticias y política, y ha sido entrenado sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`. El sufijo del identificador indica que el entrenamiento se realizó sin instrucciones explícitas, sin el prefijo `Sentence:` en la entrada, en modo autorregresivo y con semilla 42.

Con 3.212.749.824 parámetros y un tamaño de repositorio de 6,4 GB, el modelo se publica en formato safetensors. Se trata de un artefacto de investigación de nicho, con cero descargas y cero likes en el momento de la consulta, diseñado para reproducir un experimento concreto de extracción de relaciones más que como un asistente generalista. Su relevancia radica en que documenta una condición experimental específica dentro de una comparativa de diez condiciones de evaluación, todas guardadas en el directorio `evaluation/` del repositorio.

No se dispone de información sobre idiomas soportados, licencia propia ni pipeline declarado en los metadatos de Hugging Face. El modelo hereda la base instructiva de Llama 3.2, por lo que su comportamiento fuera de la tarea de extracción de relaciones debe considerarse no validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor indica que se siga la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con 3.212.749.824 parámetros. Sobre esa base se aplicó un ajuste fino completo (full fine-tuning) orientado a la tarea CrossRE, una tarea de extracción de relaciones entre entidades. El dataset empleado es `fahmidiqbal/crossre_without_instructions_news-politics`, limitado al ámbito de noticias y política.

El identificador del modelo y la model card indican que el entrenamiento se realizó en una condición concreta: sin instrucciones, sin el prefijo `Sentence:` en la entrada, en modo autorregresivo y con semilla 42. La model card señala además que todas las diez condiciones de evaluación del experimento se guardan en el directorio `evaluation/` del repositorio. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset, la existencia de RLHF o DPO adicionales, ni innovaciones técnicas más allá del ajuste fino completo.

## Capacidades

- Extracción de relaciones (CrossRE) en el dominio de noticias y política, para el que fue ajustado específicamente.
- Generación de texto autorregresiva derivada de la base instructiva Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones heredada del modelo base, aunque no validada tras el ajuste fino.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Extracción de relaciones en textos periodísticos: el modelo está ajustado sobre el dataset `crossre_without_instructions_news-politics`, por lo que es adecuado para identificar relaciones entre entidades en noticias de temática política.
- Reproducción de experimentos académicos: sirve para replicar la condición "sin instrucciones, sin prefijo `Sentence:`, autorregresivo, semilla 42" dentro de la comparativa de diez condiciones del repositorio.
- Evaluación de robustez del ajuste fino: permite contrastar el efecto de eliminar instrucciones y prefijos de entrada frente a otras condiciones del mismo experimento guardadas en `evaluation/`.
- Generación de anotaciones etiquetadas para corpus de noticias políticas: aplicable como primer paso en pipelines de construcción de datasets de relaciones.
- Investigación comparativa sobre modelos base instructivos: útil para estudiar cómo afecta el full fine-tuning en tareas estructuradas a un modelo de 3.200 millones de parámetros.
- Prototipado en entornos con recursos limitados: al tratarse de un modelo de 3,2 mil millones de parámetros, puede ejecutarse en GPU de consumo para experimentación de extracción de relaciones, siempre que se respete la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que las diez condiciones de evaluación se almacenan en el directorio `evaluation/` del repositorio, sin incluir métricas numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: al no haber datos de cuantización publicados, la estimación se deriva del tamaño de parámetros (3.212.749.824). En fp16 se requiere aproximadamente 6,4 GB de pesos más memoria de activaciones y caché KV; en cuantización de 8 bits, en torno a 3,2 GB; en cuantización de 4 bits, en torno a 1,6 GB. Estas cifras son estimaciones calculadas, no datos del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: plausible en GPUs de consumo con al menos 8 GB de VRAM en fp16 y menos si se cuantiza, aunque no está confirmado en la documentación del modelo.
- Opciones de despliegue: no disponibles en la información proporcionada (vLLM, llama.cpp, Ollama, TGI no aparecen en la model card).
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 6,4 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42 | 3.212.749.824 | No disponible | No disponible | No disponible (pendiente de la del modelo base) | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | Hugging Face |
| Otros ajustes de CrossRE del mismo experimento | No disponible | No disponible | No disponible | No disponible | Directorio `evaluation/` del repositorio |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas de la misma categoría o tarea.

## Limitaciones y advertencias

- Modelo de investigación de nicho: cero descargas y cero likes en el momento de la consulta; no está validado para uso generalista en producción.
- Licencia no disponible en los metadatos: el autor advierte de que debe seguirse la licencia aplicable del modelo base `meta-llama/Llama-3.2-3B-Instruct`, cuyas condiciones de uso comercial deben verificarse antes de cualquier explotación.
- Idiomas soportados no disponibles: el comportamiento en idiomas distintos del inglés no está documentado.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre un dataset de noticias políticas, puede heredar sesgos del corpus.
- Riesgo de alucinación: no evaluado en la información proporcionada; el ajuste a la tarea CrossRE puede degradar capacidades instructivas generales del modelo base.
- Longitud de contexto no disponible: no es posible confirmar el límite operativo para entradas largas.
- El directorio `evaluation/` contiene resultados de diez condiciones, pero no se especifica el formato de entrada esperado; usar el formato incorrecto (por ejemplo, con prefijo `Sentence:` o con instrucciones) puede reducir el rendimiento.
- No existe pipeline declarado en Hugging Face, por lo que la integración directa con `transformers` requiere configuración manual.

## Enlaces

- [Hugging Face: NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42](https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42)
- Modelo base: [meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- Dataset: [fahmidiqbal/crossre_without_instructions_news-politics](https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics)
