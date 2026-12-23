# SceneWorks/muse-glimmer-1.5-30b-candle-q8-v3

## Resumen
Muse Glimmer 1.5 30B (candle Q8 v3) es una conversión cuantizada a 8 bits del modelo base Meta Muse-Glimmer-1.5-30B, publicada por SceneWorks. El objetivo de esta ficha es ofrecer una versión ejecutable en CPU mediante el runtime candle, manteniendo en BF16 el vision tower, el embedding de tokens sin atar y la cabeza de salida, y cuantizando únicamente las matrices de las capas del decoder a Q8_0 con un esquema de bloques de 32 valores y escala FP16.

El modelo base es un transformer multimodal de aproximadamente 31.349.359.616 parámetros de peso según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de 30B orientados a tareas de visión y lenguaje. La relevancia práctica de esta conversión reside en que reduce el repositorio a 36,0 GB y permite inferencia en CPU con candle, a costa de requerir un lector Q8 específico y de que la cualificación del runtime es un proceso separado que el autor no certifica.

La ficha se basa exclusivamente en los metadatos y la model card disponibles; no hay información publicada sobre datos de entrenamiento, benchmarks, idiomas ni contexto, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con vision tower (decoder cuantizado, tower y cabezas en BF16); detalles internos no disponibles |
| Parametros totales | 31.349.359.616 |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 en bloques de 32 valores con escala FP16 little-endian; resto de tensores en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con política de uso de Meta adicional) |
| Formato de pesos | safetensors; repositorio de 36,0 GB; requiere lector candle Glimmer Q8 compatible |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B es un transformer de aproximadamente 31,3 mil millones de parámetros con un componente de visión (vision tower) y un decoder de lenguaje, según se deduce de la descripción de la conversión: se cuantizan solo las matrices de las capas del decoder, mientras que el vision tower, el embedding de tokens sin atar y la cabeza de salida permanecen en BF16. No se dispone de información sobre el número de capas, dimensiones ocultas, mecanismo de atención ni si emplea técnicas como atención lineal o decodificación especulativa.

Respecto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La conversión de SceneWorks parte de la release BF16 de Meta en un commit concreto y aplica un esquema de cuantización Q8_0 v3: cada bloque de 32 valores almacena una escala FP16 en little-endian seguido de 32 bytes con signo; el cálculo usa d = max(abs(x))/127 en FP32, redondeo al más cercano con empates fuera de cero y cero inverso cuando d = 0. Los ficheros PRECISION.json y SOURCE_REVISION.json documentan las matrices modificadas, los tensores retenidos en BF16 y las revisiones de origen y productor.

## Capacidades
- Generación de texto y procesamiento de lenguaje natural en el modelo base, aunque no se documentan capacidades concretas en la información disponible.
- Procesamiento de visión: la presencia de un vision tower en BF16 indica soporte multimodal de entrada de imagen, sin detalles sobre tareas específicas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso
- Inferencia en CPU sin GPU: la conversión Q8_0 con candle está pensada para ejecutar el modelo en servidores sin acelerador, reduciendo el peso a 36 GB y manteniendo el vision tower en BF16 para no degradar la parte visual.
- Despliegue en entornos con memoria limitada: al cuantizar solo las matrices del decoder, se obtiene un equilibrio entre tamaño y fidelidad numérica, adecuado para máquinas con RAM amplia pero sin VRAM suficiente para el modelo en BF16.
- Evaluación comparativa de cuantizaciones: el repositorio incluye PRECISION.json y SOURCE_REVISION.json, lo que facilita reproducir y auditar qué tensores se modificaron, útil en estudios de impacto de la cuantización Q8_0 frente a BF16.
- Prototipado de pipelines multimodales: el vision tower en BF16 permite mantener la calidad de la rama visual mientras se experimenta con el decoder cuantizado en tareas de descripción de imágenes o VQA.
- Integración en herramientas basadas en candle: al requerir un lector candle Glimmer Q8 compatible, encaja en proyectos que ya usan este runtime en Rust para servir modelos localmente.
- Validación de seguridad y calidad previa a producción: la model card recomienda verificar calidad y seguridad para la aplicación concreta, por lo que el snapshot sirve como base para pruebas internas antes de adoptar el modelo base completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el repositorio pesa 36,0 GB; en CPU se necesita al menos esa cantidad de RAM más el overhead del runtime candle, y en GPU el vision tower y las cabezas en BF16 añaden requisitos adicionales no cuantificados.
- GPU recomendadas: no disponibles en la información proporcionada; el snapshot está orientado a ejecución en CPU con candle.
- Cabe en consumer GPU: no disponible; con 36 GB de pesos en Q8, no cabe en GPUs de 24 GB sin técnicas adicionales de offload.
- Opciones de despliegue: candle (lector Glimmer Q8 compatible); no se documentan vLLM, llama.cpp, Ollama ni TGI para este snapshot.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SceneWorks/muse-glimmer-1.5-30b-candle-q8-v3 | 31.349.359.616 | No disponible | Apache 2.0 | Hugging Face, Q8 candle |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 31.349.359.616 | No disponible | Apache 2.0 | Hugging Face, BF16 |
| Otras conversiones Q8 de Muse-Glimmer | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base BF16 del que deriva, ya que no se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La cuantización Q8_0 introduce pérdida de precisión en las matrices del decoder; la model card recomienda verificar calidad y seguridad para cada aplicación.
- Requiere un lector candle Glimmer Q8 compatible; la cualificación del runtime es un proceso separado y no está certificada por el autor.
- El vision tower, el embedding sin atar y la cabeza de salida permanecen en BF16, por lo que el ahorro de memoria es parcial y el consumo total sigue siendo elevado.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto; deben evaluarse empíricamente.
- Licencia Apache 2.0, pero el modelo base incluye una política de uso de Meta (USAGE_POLICY.md) que debe respetarse en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de uso o validación.
- No se han publicado benchmarks que permitan comparar el rendimiento de esta conversión frente al modelo base BF16.

## Enlaces
- Hugging Face: https://huggingface.co/SceneWorks/muse-glimmer-1.5-30b-candle-q8-v3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Revisión de origen citada: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Ficheros de precisión y revisión: PRECISION.json y SOURCE_REVISION.json en el repositorio
- Licencia y política de uso: LICENSE y USAGE_POLICY.md en el repositorio
