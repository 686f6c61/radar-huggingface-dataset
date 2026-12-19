# swdq/NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3 es una conversión cuantizada y empaquetada del modelo mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated, que a su vez deriva del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview. El autor de esta conversión es el usuario swdq, y el resultado está diseñado específicamente para ejecutarse en un clúster de tres DGX Spark mediante el motor C++/CUDA propio llamado nemochonk-spark.

Se trata de un modelo MoE con 95B de parámetros totales y aproximadamente 7B activos (según la nomenclatura A7B), cuantizado en MXFP4/INT4/FP8 y particionado en tres rangos iguales que deben cargarse de forma conjunta. La conversión no añade entrenamiento ni evaluación de seguridad; hereda el comportamiento "abliterated" del modelo base, que modifica la tasa de rechazos del modelo original.

Su relevancia es acotada pero técnica: no es un modelo de propósito general para Transformers, sino un artefacto de despliegue para hardware concreto (DGX Spark) y un motor específico, con un formato de pesos propietario (nemochonk-spark-1) que no puede interpretarse con cargadores estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atención y expertos dispersos; detalles exactos no disponibles |
| Parametros totales | 95B (según nomenclatura del modelo) |
| Parametros activos | ~7B (nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, INT4 (tiles afines), FP8 (e4m3 con escalas y exponentes), BF16 expandido para prefill |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con nombre específico) |
| Formato de pesos | safetensors empaquetados en layout nemochonk-spark-1 (rank-0, rank-1, rank-2 y vision.safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo Mixture of Experts de 95B de parámetros totales con aproximadamente 7B activos por token, derivado de la familia NemoChonk de Mistral. El modelo base fue modificado mediante "abliteration", una técnica de edición de pesos orientada a reducir la tasa de rechazos del modelo original. Esta conversión concreta no añade entrenamiento, ajuste fino ni evaluación de seguridad adicional: es exclusivamente un proceso de cuantización y empaquetado.

La innovación técnica de este artefacto no está en el modelo sino en el formato de despliegue. Los tensores se organizan en tres rangos iguales que deben cargarse simultáneamente; los nombres terminados en `.mxfp4` contienen expertos empaquetados con segundas matrices en orden unit-major, `.e4m3`, `.scale` y `.exponent` almacenan códigos y escalas FP8, `.int4` contiene tiles INT4 afines para decodificación y `.prefill` almacena matrices de prompt expandidas en BF16. Además, `output.draft` es un escaneo MXFP4 separado del vocabulario local, lo que sugiere soporte de decodificación especulativa o borrador. El orden de cuantización y acumulación puede alterar las salidas del modelo.

## Capacidades

- Generación de texto autoregresiva en el motor nemochonk-spark (no verificable con cargadores estándar de Transformers).
- Razonamiento y generación de código heredados del modelo base NemoChonk, aunque no hay documentación específica en la información disponible.
- Capacidades de visión: el archivo `vision.safetensors` contiene tensores de visión originales para el rango 0, cargados en la primera petición de imagen.
- Soporte de decodificación especulativa o borrador mediante `output.draft` (escaneo MXFP4 del vocabulario local).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y comportamiento de agentes: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en clúster de tres DGX Spark: el modelo está empaquetado específicamente para el motor nemochonk-spark con `--world 3 --trunk mixed`. Se usaría siguiendo el flujo documentado: colocar los archivos en `checkpoints/nano-3/`, verificar con `pack_checkpoint.py --verify`, sincronizar con `./cluster.sh sync` y arrancar con `./cluster.sh start`.
- Inferencia multimodal con imágenes: el archivo `vision.safetensors` permite cargar los tensores de visión en el rango 0 en la primera petición con imagen, habilitando tareas de comprensión visual dentro del motor compatible.
- Investigación sobre cuantización MXFP4/INT4/FP8: el repositorio sirve como referencia práctica de cómo empaquetar expertos MoE en formatos de baja precisión con escalas FP8 y tiles INT4 afines, útil para estudiar el impacto de la cuantización en las salidas.
- Evaluación de comportamiento "abliterated": el modelo permite estudiar cómo la edición de pesos para reducir rechazos afecta a la calidad y a la seguridad de las respuestas, aunque el autor no proporciona evaluación de seguridad.
- Pruebas de decodificación especulativa: el tensor `output.draft` como escaneo MXFP4 del vocabulario local puede emplearse para experimentar con técnicas de borrador en el motor nemochonk-spark.
- Integración en pipelines de inferencia de baja precisión: para equipos que ya operan el motor nemochonk-spark y necesitan un modelo MoE grande con 7B activos, este checkpoint ofrece una alternativa preempaquetada para tres nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 70.6 GB en disco, repartidos en tres archivos de rango más los tensores de visión. La inferencia requiere cargar los tres rangos simultáneamente, por lo que la memoria agregada del clúster debe cubrir al menos ese volumen más las matrices de prefill expandidas en BF16.
- GPU recomendadas: tres NVIDIA DGX Spark (hardware objetivo declarado en el nombre y la model card). No se documentan otras GPU compatibles.
- GPU de consumo: no cabe en una GPU de consumo individual; el modelo está diseñado para un clúster de tres nodos.
- Opciones de despliegue: exclusivamente el motor C++/CUDA nemochonk-spark con `--world 3 --trunk mixed`. Los cargadores genéricos de Transformers no pueden interpretar las matrices empaquetadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3 (este) | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors empaquetado para nemochonk-spark, 3 rangos |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B / ~7B activos | no disponible | no disponible | safetensors estándar, modelo base de esta conversión |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / ~7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | safetensors estándar, modelo original |

## Limitaciones y advertencias

- El formato de pesos nemochonk-spark-1 es propietario del motor nemochonk-spark; no es cargable con Transformers, vLLM, llama.cpp ni Ollama.
- Requiere los tres rangos simultáneamente; no hay degradación a un solo nodo.
- La cuantización y el orden de acumulación pueden cambiar las salidas del modelo respecto al original, por lo que los resultados no son equivalentes bit a bit al modelo base.
- El modelo es "abliterated", lo que modifica la tasa de rechazos; el autor declara explícitamente que no añade evaluación de seguridad, por lo que no se recomienda su uso en producción sin filtros externos.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas de uso comercial que deben revisarse en LICENSE.md antes de desplegar.
- No hay información sobre idiomas soportados, longitud de contexto, sesgos conocidos ni riesgo de alucinación documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- La fecha de creación (2026-12-19) y el nombre del modelo ("Preview") indican un artefacto experimental y no una versión estable.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/swdq/NemoChonk-Nano-95B-A7B-Preview-abliterated-Spark3
- Modelo base (abliterated): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md en el repositorio del modelo
