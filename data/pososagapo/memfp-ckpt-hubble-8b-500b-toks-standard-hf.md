# PososAgapo/memfp-ckpt-hubble-8b-500b-toks-standard-hf

## Resumen

Este repositorio contiene checkpoints de investigación derivados de `allegrolab/hubble-8b-500b_toks-standard-hf`, un modelo base de 8.000 millones de parámetros entrenado sobre 500.000 millones de tokens. Los checkpoints publicados corresponden a pruebas cortas de preentrenamiento continuado (unas pocas centenas de pasos por ejecución), organizados en carpetas independientes por ejecución y paso. No se trata de modelos utilizables en producción: el propio autor los etiqueta como `research-checkpoint` y advierte explícitamente de que no están pensados como modelos funcionales.

El interés de esta publicación es acotado y de naturaleza experimental: sirve como material de referencia para estudiar la evolución de los pesos durante un ajuste ligero sobre el modelo base, o para reproducir configuraciones de entrenamiento. No hay información publicada sobre la arquitectura interna, el dataset de preentrenamiento o los hiperparámetros de estas ejecuciones más allá de lo que aporta la model card del modelo base.

El repositorio ocupa 49,6 GB y distribuye únicamente pesos en formato safetensors, sin tokenizador, sin configuración de generación y sin código de inferencia documentado. La licencia es Apache 2.0, heredada del modelo base, y el pipeline no está declarado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer causal, inferido del uso de `AutoModelForCausalLM`) |
| Parametros totales | 8.000 millones (según el identificador del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente en precisión de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (organizados en subcarpetas por ejecución y paso) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos en la información proporcionada. El identificador del modelo base (`hubble-8b-500b_toks-standard-hf`) sugiere un transformer causal de 8.000 millones de parámetros preentrenado sobre 500.000 millones de tokens con una configuración de datos "standard", pero ni la model card del checkpoint ni los metadatos de Hugging Face confirman capas, dimensión oculta, cabezas de atención, tipo de normalización o vocabulario.

Respecto al entrenamiento de estos checkpoints, la model card indica que son ejecuciones cortas de preentrenamiento continuado de unas pocas centenas de pasos cada una, con una carpeta por ejecución y paso. No se especifican la composición del dataset, la tasa de aprendizaje, el tamaño de batch, si hubo RLHF o DPO, ni ninguna innovación técnica (atención lineal, decodificación especulativa, MoE, etc.). Tampoco se documenta qué variante de "memfp" (probablemente relacionada con memoria o precisión mixta, a juzgar por el nombre) se aplicó en estas pruebas.

## Capacidades

- No se documentan capacidades funcionales: el autor declara que estos checkpoints no están pensados como modelos utilizables.
- No hay evidencia publicada de generación de texto coherente, razonamiento, código, matemáticas o visión en estos checkpoints concretos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Al ser derivados de un modelo base de 8B, es plausible que conserven parte de las capacidades del modelo original, pero no hay evaluación que lo respalde y el ajuste corto puede haber degradado el rendimiento.

## Casos de uso

- Estudio de dinámica de pesos: comparar los tensores de distintas carpetas (por paso) para analizar cómo evolucionan los pesos durante un preentrenamiento continuado corto. Adecuado porque el repositorio organiza los checkpoints por ejecución y paso.
- Reproducción de experimentos: servir como referencia para replicar configuraciones de ajuste ligero sobre `allegrolab/hubble-8b-500b_toks-standard-hf` y contrastar resultados.
- Investigación sobre olvido catastrófico: evaluar si unas pocas centenas de pasos de preentrenamiento continuado degradan las capacidades del modelo base en tareas estándar.
- Análisis de estabilidad numérica: inspeccionar la distribución de pesos y posibles anomalías tras un ajuste corto, útil para estudiar técnicas de precisión mixta o de memoria (sugeridas por el prefijo "memfp").
- Material docente: ilustrar en un curso o taller cómo se publican checkpoints intermedios y cómo se cargan con `AutoModelForCausalLM.from_pretrained(..., subfolder=...)`.
- Base para futuros ajustes supervisados: partir de un checkpoint intermedio como inicialización alternativa, aunque sin garantías de que sea mejor que el modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Como referencia orientativa para un modelo de 8B en safetensors: en fp16 requiere aproximadamente 16 GB de VRAM solo para pesos, más memoria para el KV cache; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones genéricas, no datos publicados para este checkpoint.
- GPU recomendadas: no disponible. Por tamaño, cabría en A100, H100, L40S o RTX 4090 (24 GB) en fp16, y en GPUs consumer de 8-12 GB solo con cuantización.
- Cabe en GPU consumer: probablemente sí, en GPUs con 16 GB o más en fp16, o con 8 GB o más aplicando cuantización, siempre que se genere el formato cuantizado a partir de los safetensors.
- Opciones de despliegue: no documentadas. Al ser safetensors, podría cargarse con Transformers, vLLM o TGI si se dispone de la configuración y el tokenizador del modelo base; llama.cpp u Ollama requerirían conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: no hay benchmarks publicados de este checkpoint ni datos de rendimiento del modelo base en la información proporcionada. Como referencia de categoría, se incluyen modelos de tamaño similar, pero los datos de estos últimos no forman parte de la información suministrada y deben verificarse en sus respectivas model cards.

| Modelo | Parametros | Contexto | Licencia | Naturaleza |
|---|---|---|---|---|
| PososAgapo/memfp-ckpt-hubble-8b-500b-toks-standard-hf | 8B | no disponible | Apache 2.0 | Checkpoint de investigación, no usable |
| allegrolab/hubble-8b-500b_toks-standard-hf | 8B | no disponible | no disponible | Modelo base del que deriva |
| Otros modelos abiertos de 8B (p. ej., familias Llama 3 8B, Mistral 7B, Qwen2.5 7B) | 7-8B | 8K-128K según modelo | varía | Modelos instructivos utilizables |

## Limitaciones y advertencias

- No es un modelo utilizable: el autor lo declara explícitamente como checkpoint de investigación y advierte de que no está pensado para uso real.
- Ausencia de documentación: no hay información sobre arquitectura, contexto, tokenizador, idiomas ni datos de entrenamiento en este repositorio.
- Riesgo de degradación: al ser ejecuciones de pocas centenas de pasos, es probable que el modelo haya perdido coherencia respecto al modelo base, aunque no hay evaluación que lo cuantifique.
- Riesgo de alucinación: no evaluado; en un checkpoint intermedio de preentrenamiento continuado el riesgo es alto y no está caracterizado.
- Sesgos: no documentados; al no conocerse la composición del dataset de preentrenamiento, no se pueden identificar sesgos conocidos.
- Limitaciones de idioma: no disponible; no se declaran idiomas soportados.
- Licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base y el autor remite a la licencia de este; conviene verificar la model card de `allegrolab/hubble-8b-500b_toks-standard-hf` antes de cualquier uso.
- Producción: no apto. No hay garantías de calidad, ni tokenizador incluido, ni configuración de generación, ni evaluación de seguridad.
- Carga: requiere especificar la subcarpeta correspondiente al checkpoint con el parámetro `subfolder` de `from_pretrained`; sin ese paso la carga fallará o cargará una estructura incompleta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-hubble-8b-500b-toks-standard-hf
- Modelo base: https://huggingface.co/allegrolab/hubble-8b-500b_toks-standard-hf
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
