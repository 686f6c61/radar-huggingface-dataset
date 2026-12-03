# tarunn011/qwen3-8-2-4t-a95b-int4

## Resumen

Qwen3.8-2.4T-A95B-INT4 es una cuantización comunitaria del checkpoint oficial Qwen/Qwen3.8-2.4T-A95B-FP8, publicada por el usuario tarunn011 en Hugging Face. Se trata de una conversión de los expertos enrutados (routed experts) de un modelo de mezcla de expertos (MoE) de gran escala a 4 bits, manteniendo el resto de tensores en BF16 tal y como aparecen en la release original. El objetivo declarado por el autor es reducir el coste de memoria de una pasada de inferencia de aproximadamente 2,5 TB a unos 1,6 TB, permitiendo el scoring de verosimilitud capa por capa en GPUs pequeñas.

El modelo base es un MoE de Qwen con 2,4 billones de parámetros totales y 95 mil millones de parámetros activos por token (según la nomenclatura A95B del identificador), distribuido originalmente en FP8 con escalas de bloque de 128x128. La cuantización afecta únicamente a las matrices de peso de los expertos enrutados, que pasan a un formato int4 con escalas y mínimos en float32 por fila de salida y cada 64 entradas de la dimensión de entrada.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión agresiva sobre un modelo de escala extrema; por otro, advierte de que se trata de un artefacto de cuantización sin validación publicada más allá de una comprobación de correlación de log-probabilidades, con cero descargas y sin información sobre idiomas, pipeline o benchmarks. No es un modelo entrenado desde cero ni un fine-tune, sino una transformación de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, según el modelo base Qwen3.8-2.4T-A95B; detalles de capas no disponibles |
| Parametros totales | 2,4 billones (2.4T), según el identificador del modelo base |
| Parametros activos | 95 mil millones (A95B), según el identificador del modelo base |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4-g64-asym-f32s-v1 en expertos enrutados; BF16 en el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | other (la del modelo base de Qwen; ver LICENSE en el repositorio) |
| Formato de pesos | safetensors, con tensores qweight (int32 empaquetado), scales y mins (float32) para expertos |

## Arquitectura y entrenamiento

El artefacto no incluye entrenamiento propio: es una conversión de pesos del checkpoint FP8 Qwen/Qwen3.8-2.4T-A95B-FP8 en la revisión d2dc35658bcf77e66643428cb52e774cc3b5bd29. La arquitectura subyacente es un transformer con mezcla de expertos de 2,4 billones de parámetros totales y 95 mil millones activos, aunque la model card no detalla el número de capas, la configuración de expertos por capa ni la composición del dataset de entrenamiento original. Toda esa información debe consultarse en la model card del modelo base de Qwen.

La innovación técnica de esta release es el formato de cuantización int4-g64-asym-f32s-v1. Cada matriz de peso de experto enrutado, originalmente en FP8 con escalas de bloque de 128x128, se transforma en tres tensores: qweight en int32 que empaqueta ocho códigos de 4 bits por palabra a lo largo de la dimensión de entrada (nibble más bajo primero), scales y mins en float32 con una entrada por fila de salida y cada 64 entradas de entrada. La reconstrucción es weight = code * scale + min con redondeo al más cercano, es decir, una cuantización asimétrica por grupos de 64. El resto de tensores se conserva en BF16 sin cambios. Los shards se reescriben en uno o más ficheros por shard original (por ejemplo, model-00001-of-00213.safetensors y model-00001s2-of-00213.safetensors), manteniendo los nombres de tensor.

El autor declara una validación sobre 530 pasajes frente al modelo FP8, con una correlación media de log-probabilidad por pasaje de 0,9992. No se documentan pasos de calibración adicionales, ni evaluación de perplejidad agregada, ni comparación de benchmarks.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-2.4T-A95B, aunque no se documentan capacidades específicas en esta model card.
- Código y matemáticas: presumiblemente presentes en el modelo base, sin evaluación publicada en esta release.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas no está relleno.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Scoring de verosimilitud: capacidad principal declarada por el autor, orientada a calcular log-probabilidades capa por capa sobre pasajes de texto.

## Casos de uso

- Scoring de verosimilitud en GPUs de gama alta con memoria limitada: el formato int4 reduce el coste de una pasada de unos 2,5 TB a unos 1,6 TB, lo que permite evaluar log-probabilidades de pasajes sin disponer de un clúster con memoria agregada para el checkpoint FP8 completo.
- Investigación sobre cuantización de MoE a gran escala: sirve como artefacto de referencia para estudiar el impacto de cuantizar solo expertos enrutados a 4 bits manteniendo el resto en BF16, con una métrica de correlación de log-probabilidades ya medida.
- Filtrado y deduplicación de corpus: el scoring por pasaje permite puntuar grandes colecciones de texto y descartar documentos de baja verosimilitud, aprovechando la reducción de memoria frente al modelo FP8.
- Evaluación de modelos base: útil para comparar la distribución de probabilidad de un MoE de 2,4T contra modelos más pequeños en tareas de selección de respuestas o ranking.
- Reproducción de experimentos de cuantización: al conservar nombres de tensor y estructura de shards, facilita scripts que carguen selectivamente qweight, scales y mins para validar la reconstrucción.
- Despliegue experimental en nodos con menos VRAM: aunque el checkpoint sigue siendo de escala de terabytes, la reducción de huella permite distribuir la inferencia en configuraciones de memoria más ajustadas que las requeridas por el FP8 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la correlación media de log-probabilidad por pasaje de 0,9992 frente al modelo FP8, medida sobre 530 pasajes.

## Requisitos de hardware

- VRAM estimada: el autor indica un coste de aproximadamente 1,6 TB por pasada con el formato int4, frente a unos 2,5 TB del checkpoint FP8. El checkpoint completo, con el resto de tensores en BF16, sigue siendo de escala de terabytes.
- GPU recomendadas: no se especifican modelos concretos; por el volumen de memoria, requiere agregación de memoria en múltiples aceleradores (por ejemplo, nodos con varias A100 80 GB o H100 80 GB) o almacenamiento en disco con carga por capas.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; el autor menciona "small GPUs" en el contexto de scoring capa por capa, lo que implica carga parcial de capas, no residencia completa del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el formato qweight/scales/mins es propietario de esta release y requiere código de carga específico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tarunn011/qwen3-8-2-4t-a95b-int4 | 2,4 T | 95 B | no disponible | int4 en expertos, BF16 resto | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-2.4T-A95B-FP8 (base) | 2,4 T | 95 B | no disponible | FP8 con escalas 128x128 | la de Qwen | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de cuantización sin entrenamiento: no incorpora mejoras de alineación ni de seguridad respecto al modelo base; hereda los sesgos y riesgos del checkpoint FP8 de Qwen.
- Validación limitada: la única comprobación publicada es la correlación de log-probabilidades sobre 530 pasajes; no hay evaluación de benchmarks, perplejidad agregada ni pruebas de generación.
- Riesgo de degradación en generación: la cuantización asimétrica a 4 bits por grupos de 64 puede introducir errores acumulados en tareas generativas largas, aunque la correlación reportada sea alta.
- Alucinación: no se documentan medidas de mitigación; el riesgo es el del modelo base, no evaluado en esta release.
- Idiomas y contexto: sin información sobre cobertura lingüística ni longitud de contexto, lo que impide garantizar su comportamiento en producción multilingüe o con ventanas largas.
- Licencia: marcada como "other"; es responsabilidad del usuario revisar la LICENSE del repositorio y la del modelo base de Qwen antes de cualquier uso comercial.
- Formato no estándar: qweight, scales y mins requieren código de carga propio; no es compatible directamente con runners convencionales sin adaptación.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin historial de mantenimiento ni issues; tratar como experimento, no como artefacto de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tarunn011/qwen3-8-2-4t-a95b-int4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B-FP8
- Revisión del modelo base citada: d2dc35658bcf77e66643428cb52e774cc3b5bd29
