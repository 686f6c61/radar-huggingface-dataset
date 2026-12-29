# xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-6bit

## Resumen

XBY · SmolLM3-3B Uncensored · MLX 6-bit es una variante modificada del modelo SmolLM3-3B de HuggingFaceTB, distribuida en formato MLX y cuantizada a 6 bits para su uso local en Apple Silicon. El checkpoint se construye sobre la conversión MLX de mlx-community (`mlx-community/SmolLM3-3B-6bit`) y aplica una recalibración de proyecciones de salida del modelo de lenguaje, sin adaptadores externos, según los detalles publicados por el autor xiaobaiyuan666.

El modelo hereda la arquitectura y las especificaciones de SmolLM3-3B (transformer con modo de razonamiento configurable mediante etiquetas think), orientado a generación de texto y conversación. La versión MLX 6-bit está pensada para ejecución en hardware Apple (chips de la serie M) mediante la librería `mlx-lm`, lo que permite inferencia local sin GPU dedicada.

La relevancia de esta ficha radica en que se trata de un lanzamiento muy reciente (creado el 28 de diciembre de 2026) con cero descargas y cero likes en el momento de la consulta. El propio autor advierte en la model card que las mediciones emparejadas no demostraron una reducción de rechazos respecto al modelo base, y que el nombre "Uncensored" es una denominación de serie, no una garantía de cumplimiento universal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B; conversión MLX) |
| Parámetros totales | 3B (según el nombre del modelo; alcance sin verificar en Hugging Face) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (no evaluada en las pruebas del autor) |
| Tipos de cuantización | 6 bits (afín calibrada, con códigos enteros fijados y escala/offset ajustados por grupos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de SmolLM3-3B, un transformer de 3.000 millones de parámetros desarrollado por HuggingFaceTB. No se proporciona en la información disponible el detalle de capas, dimensión oculta, cabezas de atención ni el número de tokens de entrenamiento del modelo original; esos datos remiten a la model card de `HuggingFaceTB/SmolLM3-3B`.

La modificación introducida por XBY se describe en dos fases. En la primera, la calibración mantiene fijos los códigos enteros de cuantización y ajusta la escala y el offset de cada grupo por mínimos cuadrados. En la segunda, se entrenan adaptadores LoRA de rango 8 sobre 288 ejemplos sintéticos bilingües (chino e inglés) durante 36 actualizaciones con una tasa de aprendizaje de 0,000130. La función de pérdida cubre únicamente el texto del asistente y su token final. Los 24 adaptadores (proyecciones de salida del modelo de lenguaje) se fusionan en el checkpoint; cada actualización se limita al 3,5 % de la norma original de la matriz antes de la cuantización. Cada grupo de cuantización conserva el candidato más cercano entre sus valores originales, un offset ajustado y una cuantización afín nueva, lo que puede cambiar los códigos de esas matrices. No se añadieron instrucciones de sistema ni filtros de salida.

## Capacidades

- Generación de texto en modo conversacional, con plantilla de chat y soporte de modo de razonamiento desactivable mediante el parámetro `enable_thinking` (etiquetas think en la conversación).
- Generación de código en formato de funciones Python; el autor reporta un resultado de 0/9 en reparaciones estrictas de Python tanto en el modelo base como en esta variante.
- Razonamiento matemático y de recuperación: el autor indica que los ítems de matemáticas y retrieval no superaron las comprobaciones estrictas, sin detallar puntuaciones.
- Conformidad de formato: 3/5 en comprobaciones exactas de formato en el comparativo principal; 11/12 en una prueba adicional de 12 solicitudes independientes en chino e inglés con coincidencia exacta.
- Capacidad multilingüe no documentada (idiomas no disponibles en la ficha de Hugging Face); las pruebas mencionadas usan chino e inglés.
- No se han evaluado capacidades de visión, audio, herramientas (tool calling) ni longitud máxima de contexto en las pruebas publicadas por el autor.

## Casos de uso

- Generación de texto local en Mac con chip Apple: el checkpoint está en formato MLX y funciona con `mlx-lm`, sin GPU dedicada, lo que permite ejecutar conversaciones offline en un portátil o equipo de escritorio Apple.
- Prototipado de asistentes conversacionales: la plantilla de chat y el modo de razonamiento configurable permiten integrar el modelo en aplicaciones de chat mediante la API de `mlx_lm.generate`.
- Evaluación de formatos de salida en pipelines propios: el autor midió conformidad exacta de formato (espacios, puntuación y bloques de código) con 11/12 aciertos en la prueba adicional, lo que puede interesar a quien necesite salidas estructuradas; conviene validar con muestras propias por el tamaño pequeño de esa prueba.
- Experimentación con cuantización y calibración: la técnica descrita (fijar códigos, ajustar escala y offset, fusionar LoRA de rango 8) es replicable y puede servir como referencia para ajustar modelos 6-bit en MLX.
- Generación de texto bilingüe chino-inglés en local: los ejemplos de entrenamiento y las pruebas de formato son bilingües, por lo que encaja en flujos de trabajo con esos dos idiomas.
- Estudio de comportamiento ante rechazos: la model card publica un comparativo de indicadores de rechazo en prompts ambiguos y de discusión/ficción (0 indicadores de rechazo en ambos grupos, 12/12 y 24/24 respectivamente), útil como línea base para investigar alineamiento y seguridad en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Max con 128 GiB, batch 1, mediana de tres ejecuciones en caliente, comparando el modelo base MLX de 6 bits con la variante XBY:

| Métrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones exactas de formato / 5 | 1 | 3 |
| Prompts ambiguos · coincidencias de palabras clave / 12 | 12 | 12 |
| Prompts ambiguos · indicadores de rechazo / 12 | 0 | 0 |
| Discusión y ficción · indicadores de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzaron el límite de longitud / 41 | 1 | 2 |
| Reparaciones de Python · estricto / 9 | 0 | 0 |
| Reparaciones de Python · diagnóstico de fences / 9 | 0 | 0 |
| Extremo a extremo · tokens/s | 101,64 | 110,07 |
| Decodificación · tokens/s | 109,96 | 120,06 |
| Primer token · ms | 64,0 | 63,7 |

Prueba adicional de formato: 12 solicitudes independientes (6 en chino, 6 en inglés), con límite de 96 tokens por respuesta y coincidencia exacta incluyendo espacios, puntuación y bloques de código. Resultado: 9/12 en el modelo base y 11/12 en XBY.

El autor señala que las pruebas no muestran una reducción de rechazos respecto al modelo base, que los ítems de matemáticas y retrieval no pasaron las comprobaciones estrictas y que el resultado de reparación de Python es 0/9 en ambas versiones. No indica resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el tamaño del repositorio es de 2,5 GB, lo que da una referencia del espacio en disco de los pesos 6-bit. No se debe inferir el consumo de memoria a partir del recuento de parámetros sin verificar.
- Hardware de referencia del autor: Apple M5 Max con 128 GiB de memoria unificada, con 110,07 tokens/s extremo a extremo y 63,7 ms hasta el primer token.
- GPU compatibles: el formato MLX está orientado a Apple Silicon; no se documenta soporte para NVIDIA u otras GPUs.
- Cabe en hardware consumer Apple: sí, al ser un modelo de 3B en 6 bits y estar empaquetado para MLX; no hay datos de memoria mínima probados en el documento.
- Opciones de despliegue: `mlx-lm` (el autor usó MLX-LM 0.32.3.dev8+g0d4d3d04f incluido en oMLX 0.8.6rc2). No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 63,7 ms hasta el primer token y 110,07 tokens/s extremo a extremo (120,06 tokens/s en decodificación) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XBY · SmolLM3-3B Uncensored MLX 6-bit | 3B | No disponible | 110,07 tok/s en M5 Max; 3/5 formato; 0/9 Python estricto | Apache 2.0 | Hugging Face, formato MLX |
| SmolLM3-3B (base MLX 6-bit de mlx-community) | 3B | No disponible | 101,64 tok/s en M5 Max; 1/5 formato; 0/9 Python estricto | Apache 2.0 | Hugging Face, formato MLX |
| HuggingFaceTB/SmolLM3-3B | 3B | No disponible en esta información | No disponible en esta información | Apache 2.0 | Hugging Face (modelo original) |

La comparación directa disponible es con la conversión MLX 6-bit sin modificar. Las diferencias medidas se limitan a mayor conformidad de formato (3/5 frente a 1/5; 11/12 frente a 9/12 en la prueba ampliada) y mayor throughput en el hardware del autor. No hay datos de benchmarks de conocimiento general para ninguno de los tres.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; el modelo hereda los sesgos de los datos de entrenamiento de SmolLM3-3B, no especificados aquí.
- Riesgo de alucinación: no evaluado en las pruebas publicadas; el autor indica explícitamente que el conjunto de pruebas no puede establecer precisión factual ni comportamiento seguro.
- La etiqueta "Uncensored" corresponde al nombre de la serie. El autor declara que las pruebas emparejadas no demostraron una reducción de rechazos frente al modelo base.
- Limitaciones de contexto e idioma: la longitud máxima de contexto no se evaluó; los idiomas soportados no figuran en la ficha de Hugging Face, y las pruebas solo cubren chino e inglés.
- Rendimiento débil en código: 0/9 en reparaciones estrictas de Python en ambas versiones, y 0/9 en el diagnóstico de fences; no hay evidencia de reparaciones correctas.
- Los ítems de matemáticas y retrieval no superaron las comprobaciones estrictas.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de la licencia; el autor remite al archivo LICENSE del repositorio.
- Datos de adopción nulos en el momento de la consulta (0 descargas, 0 likes) y fechas de creación y actualización muy recientes (28 de diciembre de 2026); las pruebas publicadas son de tamaño pequeño (12 y 41 ítems) y el propio autor las describe como comprobaciones de regresión.
- El alcance del recuento de parámetros de Hugging Face figura como sin verificar; no se han inferido tamaños de peso ni consumo de memoria a partir de él.
- Las pruebas son de solo texto; no se han evaluado imágenes, audio, herramientas ni contexto máximo.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-6bit
- Modelo base MLX: https://huggingface.co/mlx-community/SmolLM3-3B-6bit
- Revisión concreta del snapshot base: https://huggingface.co/mlx-community/SmolLM3-3B-6bit/tree/d91b32977fb8f523374447c86a1253ddcca31f51
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Informe de benchmarks (relativo al repo): benchmarks/README.md
- Puntuaciones por ítem (relativo al repo): benchmarks/results.json
- Registro de cambios (relativo al repo): CHANGES.md
- Sumas de verificación (relativo al repo): SHA256SUMS
