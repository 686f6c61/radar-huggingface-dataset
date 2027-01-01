# Tiendat88/F2LLM-v2-80M-mlx-6bit

## Resumen

F2LLM-v2-80M-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo de embeddings de frases codefuse-ai/F2LLM-v2-80M, publicada por el usuario de la comunidad Tiendat88. Su propósito es la búsqueda semántica y la similitud de oraciones (pipeline `sentence-similarity`) ejecutándose de forma local en hardware Apple Silicon (chips M de Apple) mediante la biblioteca mlx-embeddings. No es una conversión de los autores originales, sino un trabajo comunitario derivado del modelo base.

El modelo base está construido sobre la arquitectura Qwen3 (según las etiquetas de Qwen3) con 80M parámetros y se presentan como un encoder de embeddings para recuperación de texto. La versión cuantizada ocupa 65 MB (frente a 160 MB del original), lo que permite desplegarlo en entornos muy restringidos de memoria o portátiles Mac sin GPU dedicada.

Su relevancia actual radica en la combinación de un modelo de embeddings compacto, licencia Apache 2.0 y una cuantización de 6 bits que conserva casi por completo la calidad del original en las mediciones publicadas (coseno de 0.9978 con el original, nDCG@10 en XQuAD en inglés de 96.1 frente a 96.0 del original). El modelo se distribuye con soporte declarado para decenas de idiomas y para búsqueda por preguntas con prefijos de instrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer encoder; etiquetas del repo: qwen3, embeddings) |
| Parametros totales | 80M (según nombre del modelo base; alcance de recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información; los ejemplos de uso emplean truncado a 512 tokens |
| Tipos de cuantizacion | 6-bit (MLX) |
| Idiomas soportados | 86 idiomas declarados, entre ellos inglés, chino, ruso, español, francés, alemán, árabe, neerlandés, vietnamita, hindi, coreano, japonés, italiano, indonesio, portugués, polaco, turco, danés, tailandés, sueco, persa, ucraniano, checo, noruego, griego, catalán, rumano, finés, búlgaro, tagalo, gallego, birmano, armenio, jemer, nepalí, húngaro, euskera, hebreo, lao, suajili, azerbaiyano, letón, cingalés, eslovaco, tayiko, estonio, lituano, malayo, croata, islandés, esloveno, serbio, urdu, bengalí, afrikáans, tamil, georgiano, telugu, malabar, mongol, noruego nynorsk, kazajo, galés, maratí, albanés, noruego bokmål, macedonio, javanés, canarés, esperanto, latín, guyaratí, uzbeco, amárico, occitano, bielorruso, malgache, volapük, punyabí, luxemburgués, criollo haitiano, bretón, irlandés, xhosa, tártaro, bosnio y yoruba |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX cuantizado, 65 MB) |

## Arquitectura y entrenamiento

El modelo deriva de codefuse-ai/F2LLM-v2-80M, que según las etiquetas del repositorio emplea arquitectura Qwen3 en su variante de 80M parámetros. La conversión aplicada por la comunidad es una cuantización a 6 bits en formato MLX (Apple Silicon), sin datos publicados sobre el proceso de calibración de la cuantización ni sobre el pipeline de conversión utilizado. El modelo produce embeddings mediante pooling del último token (last-token pooling), tal como indica la model card.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO, técnicas de instruction tuning para recuperación) no están disponibles en la información proporcionada. La model card remite al repositorio del modelo original (codefuse-ai/F2LLM-v2-80M) para los detalles de entrenamiento, limitaciones y citación. No se documenta en el repositorio ninguna innovación técnica de inferencia como decodificación especulativa o atención linear.

## Capacidades

- Generación de embeddings de texto (similitud de oraciones y recuperación semántica).
- Búsqueda semántica de documentos y pasajes mediante vectores normalizados.
- Soporte de prefijos de instrucción para consultas de recuperación (por ejemplo, "Instruct: Given a question, retrieve passages that can help answer the question.\nQuery: ...").
- Capacidad multilingüe declarada en 86 idiomas, aunque solo se han publicado mediciones de rendimiento en inglés.
- Pooling de último token y embeddings sin normalizar; el ejemplo oficial normaliza con `mx.linalg.norm` antes de calcular similitud por producto escalar.
- No dispone de generación de texto, razonamiento autónomo, tool calling, agentes, visión ni audio.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica local en Mac: indexar un corpus de documentos (artículos, notas, correos) con este modelo y consultar por sentido en una aplicación nativa de Apple Silicon usando MLX. El tamaño de 65 MB permite cargarlo en memoria sin impactar la RAM disponible.
- Recuperación en sistemas RAG ligeros: generar embeddings de bloques de texto de hasta 512 tokens y alimentar un índice vectorial para recuperar pasajes relevantes en un asistente local o de borde.
- Asistente de preguntas sobre documentación: usar el prefijo de instrucción "Given a question, retrieve passages that can help answer the question" para convertir preguntas del usuario en consultas de recuperación y localizar las fuentes antes de pasarlas a un LLM.
- Deduplicación y clustering de textos: calcular la similitud coseno entre pares de documentos o pasajes para agrupar contenido redundante o detectar duplicados en una base de conocimiento.
- Filtrado de candidatos en recomendación de contenido: generar embeddings de titulares o descripciones y ordenar la recomendación por cercanía semántica a la consulta o al historial del usuario.
- Búsqueda multilingüe de base moderada: al declarar 86 idiomas, permite indexar contenido en español, catalán, gallego, euskera u otros idiomas del listado y buscar con consultas en otro idioma, aunque la validación publicada solo cubre inglés.
- Clasificación de textos por proximidad a ejemplos: crear prototipos (centroides) de cada categoría y asignar nuevos textos a la categoría más cercana sin necesidad de entrenar un clasificador dedicado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son comparativas entre el original y las cuantizaciones de 8 y 6 bits, en tareas de recuperación en inglés (nDCG@10) y similitud coseno con el original.

| Modelo | Tamano | XQuAD en nDCG@10 ↑ | SciFact nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| Original (codefuse-ai/F2LLM-v2-80M) | 160 MB | 96.0 | 67.6 | – |
| Cuantización 8-bit (Tiendat88) | 85 MB | 95.8 | 67.6 | 0.9999 |
| Cuantización 6-bit (Tiendat88) | 65 MB | 96.1 | 67.5 | 0.9978 |

Caveats declarados por el autor comunitario:
- XQuAD en: 600 consultas sobre 240 documentos.
- SciFact: 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. El muestreo eleva las puntuaciones respecto a la evaluación sobre el corpus completo, por lo que los resultados no son comparables con tablas de ranking públicas (leaderboards).
- Textos truncados a 512 tokens.
- Solo se midió en inglés.

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otras pruebas de generación, ya que se trata de un modelo exclusivamente de embeddings.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el tamaño del repositorio es de 65 MB, por lo que la huella de pesos en memoria es pequeña.
- Diseñado para ejecución en Apple Silicon mediante MLX (la model card cita "máquina Mac chip Apple"); no se documentan requisitos para GPUs NVIDIA, AMD o CPU genéricas.
- Cabe en cualquier Mac con chip Apple Silicon (M1 o posterior) sin necesidades de GPU dedicada.
- Opciones de despliegue: mlx-embeddings (biblioteca oficial del flujo de uso); para el modelo base en formatos estándar existen conversiones no especificadas en esta ficha; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para esta cuantización MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/F2LLM-v2-80M-mlx-6bit | ~80M (no verificado), 6-bit MLX | no disponible (uso con truncado a 512) | XQuAD en 96.1 (nDCG@10) | Apache 2.0 | MLX (Apple Silicon) |
| Tiendat88/F2LLM-v2-80M-mlx-8bit | ~80M, 8-bit MLX | no disponible | XQuAD en 95.8 | Apache 2.0 | MLX (85 MB) |
| codefuse-ai/F2LLM-v2-80M (original) | ~80M (según nombre) | no disponible | XQuAD en 96.0, SciFact 67.6 | Apache 2.0 | Hugging Face, safetensors (160 MB) |
| Otros modelos de embeddings de ~80M (p. ej., familia sentence-transformers) | no disponible en la información | no disponible | no disponible en la información | no disponible | no disponible |

La comparación directa disponible se limita a la propia familia F2LLM-v2-80M (original, 8-bit y 6-bit), donde la versión 6-bit reduce el espacio de pesos de 160 MB a 65 MB con una variación de 0.1 puntos en XQuAD y 0.1 puntos en SciFact, y un coseno de 0.9978 con el original.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una deriva de 0.0022 en similitud coseno respecto al original (0.9978); el impacto en tareas muy sensibles no está cuantificado más allá de los dos benchmarks en inglés.
- Solo se han publicado mediciones en inglés, pese a declarar 86 idiomas; el rendimiento en español, catalán u otros idiomas no está validado en la información disponible.
- Los resultados de SciFact provienen de un corpus muestreado (2.000 de 5.183 documentos), por lo que sobrestiman la calidad frente a evaluación sobre corpus completo y no son comparables con tablas de ranking.
- Los textos se truncan a 512 tokens en la evaluación; el comportamiento para contextos más largos no está documentado.
- Es una conversión comunitaria sin afiliación con los autores originales; puede no incorporar actualizaciones o correcciones del modelo base.
- No es un modelo generativo: no puede producir respuestas, razonar ni ejecutar tool calling. Solo produce embeddings.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de falsos positivos en similitud semántica si los documentos están truncados o cuantizados de forma agresiva.
- Licencia Apache 2.0, permisiva para uso comercial, siempre que se cumplan las obligaciones de atribución y notificación de cambios; se recomienda revisar también la licencia del modelo base (Apache 2.0 según la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay señales de validación por terceros.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/F2LLM-v2-80M-mlx-6bit
- Modelo base: https://huggingface.co/codefuse-ai/F2LLM-v2-80M
- Cuantización 8-bit de la misma familia: https://huggingface.co/Tiendat88/F2LLM-v2-80M-mlx-8bit
- Biblioteca de inferencia MLX: https://github.com/Blaizzy/mlx-embeddings
