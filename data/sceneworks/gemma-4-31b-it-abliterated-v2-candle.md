# SceneWorks/gemma-4-31b-it-abliterated-v2-candle

## Resumen

SceneWorks/gemma-4-31b-it-abliterated-v2-candle es una redistribución cuantizada del modelo huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2, que a su vez deriva de la versión oficial google/gemma-4-31B-it. El autor, SceneWorks, publica los pesos en formato safetensors adaptados para su propio runtime de inferencia (candle-llm, dentro del repositorio SceneWorks/inference), con variantes de cuantización q4 y q8 orientadas a reducir el espacio en disco y la memoria necesaria para ejecutar un modelo de aproximadamente 31.000 millones de parámetros.

El modelo es multimodal (pipeline image-text-to-text), de modo que acepta entradas de imagen y texto y genera texto. La variante «abliterated» implica que el modelo base de huihui-ai ha sido modificado para reducir los mecanismos de rechazo de contenido, lo que cambia sustancialmente el perfil de seguridad respecto al Gemma original de Google. Esta ficha describe únicamente lo que consta en la información disponible; muchos datos técnicos (contexto, composición del entrenamiento, benchmarks) no se detallan en la model card.

La relevancia de esta publicación es fundamentalmente operativa: ofrece pesos listos para un motor concreto (candle-llm) con recetas de cuantización documentadas y un manifiesto de diferencias frente a la release oficial de Google. No obstante, el repositorio no incluye documentación sobre rendimiento, evaluación ni idiomas, y el número de descargas es cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de arquitectura no disponibles en la model card |
| Parametros totales | Aproximadamente 31.000 millones (deducido del nombre del modelo) |
| Parametros activos | no disponible (la model card menciona «MoE expert banks», pero no se especifica el número de expertos ni los parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (proyecciones del decoder y bancos de expertos MoE en 4 bits; embedding de tokens en 8 bits; cabeza de salida no atada en 8 bits si existe; bf16 para encoder de visión, proyector de visión, router, normas y escalares); q8 (bloques GGML Q8_0); q4 usa Q4_K y Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; los bloques q4/q8 son GGML (Q8_0, Q4_K, Q4_0) legibles por candle-llm |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de indicios: se trata de un transformer multimodal con un encoder de visión y un proyector de visión separados, y con «MoE expert banks» en el decoder, lo que sugiere una arquitectura de mezcla de expertos (MoE) al menos parcial. La cuantización documentada distingue claramente entre componentes: el encoder de visión, el proyector de visión, el router, las normas y los escalares se mantienen en bf16, mientras que las proyecciones del decoder y los bancos de expertos se cuantizan a 4 bits en la variante q4. El embedding de tokens se guarda en 8 bits, y la cabeza de salida (no atada, si existe) también en 8 bits.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si hubo RLHF, DPO u otras etapas de alineación. La model card tampoco detalla innovaciones técnicas como decodificación especulativa o atención lineal. El único elemento de trazabilidad técnica es el archivo DIFFERENCES_FROM_OFFICIAL.json, que enumera cada tensor en el que esta versión difiere de google/gemma-4-31B-it y confirma que ninguno de esos cambios afecta al encoder de visión, al proyector de visión ni al embedding de tokens.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline image-text-to-text declarado.
- Procesamiento de imágenes mediante encoder y proyector de visión dedicados, conservados en bf16 en las variantes cuantizadas.
- Razonamiento y generación de lenguaje natural: capacidades heredadas del modelo base Gemma 4 de 31B, aunque no se documentan evaluaciones específicas.
- Posible soporte de mezcla de expertos (MoE) en el decoder, según la mención a «MoE expert banks».
- Comportamiento «abliterated»: el modelo base de huihui-ai ha sido modificado para reducir los rechazos, lo que afecta al filtrado de contenido pero no se traduce en una capacidad técnica adicional verificable.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia multimodal en el runtime candle-llm: el formato de los pesos (bloques GGML Q8_0, Q4_K y Q4_0) está pensado para cargarse directamente en candle-llm dentro de SceneWorks/inference; es el caso de uso principal y el único documentado explícitamente por el autor.
- Despliegue con restricciones de memoria: la variante q4 reduce las proyecciones del decoder y los bancos de expertos a 4 bits, lo que permite ejecutar un modelo de ~31B en entornos donde el peso en bf16 completo no cabría, manteniendo visión y router en bf16 para preservar calidad en esas rutas.
- Prototipado de aplicaciones imagen-texto: al conservar el encoder y el proyector de visión sin cuantizar, el modelo sirve para experimentar con descripción de imágenes, respuesta a preguntas sobre imágenes y tareas similares en un pipeline image-text-to-text.
- Investigación sobre alineación y seguridad: la naturaleza «abliterated» del modelo base lo hace útil para estudiar el efecto de eliminar los mecanismos de rechazo en las respuestas, comparando con la release oficial de Google.
- Reproducibilidad de cuantizaciones: los archivos SOURCE_REVISION.json y DIFFERENCES_FROM_OFFICIAL.json permiten auditar exactamente qué tensores difieren del modelo oficial, lo que facilita trabajos de verificación de recetas de cuantización.
- Evaluación de motores de inferencia alternativos: dado que los bloques GGML q4/q8 pueden no cargarse en otro software, el modelo sirve para comparar el comportamiento de candle-llm frente a otros runners con los mismos pesos de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, el repositorio completo ocupa 19,2 GB, lo que sugiere que la variante q4 cabe en GPUs con alrededor de 20-24 GB de VRAM, pero esta cifra no está confirmada por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de repo (19,2 GB) podría ser viable en GPUs de consumo con 24 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: candle-llm (SceneWorks/inference) es el runtime previsto; otros motores pueden no cargar los bloques GGML Q4_K, Q4_0 y Q8_0 generados por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SceneWorks/gemma-4-31b-it-abliterated-v2-candle | ~31B (MoE parcial, activos no disponibles) | no disponible | Apache-2.0 | Hugging Face, formato safetensors/GGML para candle-llm | Cuantizado q4/q8, multimodal, abliterated |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2 | ~31B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base directo de esta publicación |
| google/gemma-4-31B-it | ~31B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Release oficial de Google; referencia de DIFFERENCES_FROM_OFFICIAL.json |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparados en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo es «abliterated»: se ha modificado para reducir los rechazos de contenido, lo que implica un riesgo elevado de generar respuestas inapropiadas, dañinas o inexactas sin filtrado. No es apto para producción orientada al usuario final sin capas adicionales de moderación.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; al ser un modelo de lenguaje de gran tamaño, la alucinación es esperable y no está cuantificada.
- Idiomas soportados no declarados: no hay garantía de calidad fuera de los idiomas que maneje el modelo base.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificación empírica.
- Compatibilidad limitada: los bloques GGML q4/q8 están pensados para candle-llm y «otro software puede no cargarlos»; no son intercambiables con llama.cpp u otros runners sin conversión.
- Licencia Apache-2.0 declarada, pero el modelo deriva de Gemma 4 de Google; conviene verificar las condiciones de uso del modelo base oficial antes de un despliegue comercial.
- Repositorio sin tracción: cero descargas y un solo «like» en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Sin datos de benchmarks, hardware ni rendimiento: cualquier estimación de calidad o de requisitos es especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/gemma-4-31b-it-abliterated-v2-candle
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2/tree/7db456efccc577dbd137aaed1fa6aaba086f260c
- Modelo oficial de referencia: https://huggingface.co/google/gemma-4-31B-it
- Runtime previsto: SceneWorks/inference (candle-llm), sin URL directa en la información proporcionada.
