# Yiriru/gemma-4-26B-A4B-it-pure-GGUF

## Resumen

`Yiriru/gemma-4-26B-A4B-it-pure-GGUF` es una conversión a formato GGUF del modelo base `google/gemma-4-26B-A4B-it`, publicada por el usuario Yiriru en Hugging Face. Por el identificador del modelo base se deduce que se trata de una variante Mixture-of-Experts (MoE) de la familia Gemma 4 de Google, con 26 000 millones de parámetros totales y aproximadamente 4 000 millones de parámetros activos por token (de ahí la nomenclatura "26B-A4B"). El sufijo "-it" indica que el modelo base está ajustado para instrucciones (instruction-tuned).

El propósito de este repositorio es ofrecer los pesos cuantizados en GGUF, el formato estándar de llama.cpp y de sus derivados (Ollama, LM Studio, entre otros), de modo que el modelo pueda ejecutarse en hardware de consumo con memoria limitada. La cuantización es especialmente relevante en un MoE de 26B, ya que reduce drásticamente el espacio en disco y la VRAM necesaria sin activar todos los parámetros en cada paso de inferencia.

La model card publicada es mínima: solo incluye los metadatos de licencia (Apache 2.0) y el enlace al modelo base. No se documentan detalles de cuantización, idiomas, contexto ni benchmarks, por lo que buena parte de la ficha se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), según el identificador del modelo base; detalles internos no disponibles |
| Parametros totales | 26B (según el nombre del modelo base) |
| Parametros activos | ~4B (según el nombre del modelo base, "A4B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` pertenece a la familia Gemma 4 de Google. Por la nomenclatura "26B-A4B" se trata de una arquitectura Mixture-of-Experts con 26 000 millones de parámetros totales y aproximadamente 4 000 millones activos por token, lo que permite un coste de inferencia cercano al de un modelo denso de 4B pese a la capacidad de representación de un modelo de 26B.

El sufijo "-it" indica ajuste por instrucciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas de la arquitectura. Esta versión es una conversión a GGUF realizada por un tercero (Yiriru), sin detalles publicados sobre el proceso de cuantización ni sobre las herramientas empleadas.

## Capacidades

- Generación de texto en el modelo base; capacidades específicas del modelo base no documentadas en este repositorio.
- Al ser un modelo ajustado a instrucciones ("-it"), se espera soporte para seguir instrucciones en lenguaje natural, aunque no hay documentación que lo confirme en este repo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución local mediante el formato GGUF, compatible con llama.cpp, Ollama, LM Studio y otros clientes que soporten GGUF.

## Casos de uso

- Inferencia local en estación de trabajo: al estar en formato GGUF y ser un MoE con ~4B parámetros activos, el modelo puede ejecutarse en equipos con GPU de consumo o incluso en CPU, manteniendo una capacidad de representación superior a la de un modelo denso de 4B.
- Prototipado y evaluación de modelos MoE: útil para investigadores que quieran probar el comportamiento de un MoE de 26B en hardware limitado antes de desplegarlo en infraestructura mayor.
- Integración en aplicaciones de escritorio con Ollama o LM Studio: el formato GGUF permite cargar el modelo en clientes locales sin necesidad de infraestructura de servidor, adecuado para asistentes personales o herramientas internas.
- Pipelines de generación de texto en entornos con restricciones de memoria: la cuantización reduce el consumo de VRAM, lo que facilita desplegar el modelo en servidores modestos o en entornos de desarrollo.
- Experimentación con cuantizaciones: al ser una conversión "pure GGUF" de un tercero, sirve como referencia para comparar calidad y rendimiento frente a otras cuantizaciones del mismo modelo base.
- Base para ajuste fino o destilación posterior: los pesos cuantizados pueden servir para evaluar el modelo antes de invertir en el ajuste fino sobre los pesos originales en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia orientativa basada en el tamaño del modelo (26B totales, ~4B activos), una cuantización de 4 bits ocuparía del orden de 13-15 GB de pesos, y una de 8 bits del orden de 26-28 GB; estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, una GPU con 16-24 GB de VRAM (RTX 4090, RTX 3090, A10, L4) sería adecuada para cuantizaciones de 4 bits; para 8 bits se necesitarían GPUs de 40-80 GB (A100, H100).
- Cabe en GPU de consumo: probablemente sí en cuantizaciones de 4 bits en GPUs de 16-24 GB, aunque no está confirmado por el autor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yiriru/gemma-4-26B-A4B-it-pure-GGUF | 26B totales / ~4B activos | no disponible | Apache 2.0 | GGUF | Conversión de terceros del modelo base de Google |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | Apache 2.0 | safetensors | Modelo base oficial de Google |
| Otras cuantizaciones GGUF de Gemma 4 26B-A4B | 26B totales / ~4B activos | no disponible | Apache 2.0 | GGUF | Publicadas por otros usuarios; calidad y niveles de cuantización variables |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La model card es mínima: no se documentan niveles de cuantización, método de cuantización ni pérdida de calidad asociada.
- Al ser una conversión de terceros, no hay garantía de que la cuantización preserve fielmente el comportamiento del modelo base oficial.
- Sesgos conocidos: no disponible; dependen del modelo base de Google, no documentados aquí.
- Riesgo de alucinación: no disponible; inherente a los modelos de lenguaje, pero sin datos específicos para este modelo.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base oficial de Google, que puede imponer condiciones adicionales (por ejemplo, políticas de uso aceptable).
- Caveat para producción: al no haber benchmarks ni documentación de cuantización, se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yiriru/gemma-4-26B-A4B-it-pure-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
