# software-mansion/embeddinggemma-2-ExecuTorch

## Resumen

EmbeddingGemma 2 es un modelo de extracción de características (embeddings de texto) desarrollado originalmente por Google y redistribuido aquí por Software Mansion en formato ExecuTorch. Esta variante concreta no contiene los pesos originales en safetensors, sino programas `.pte` compilados para ejecutarse en dispositivo (on-device) mediante el runtime ExecuTorch, orientados a la librería React Native ExecuTorch para aplicaciones móviles en Android e iOS.

El repositorio empaqueta tres variantes cuantizadas del modelo base: dos compiladas con backend MLX en precisión int8 (una de ellas con extensión CoreML) y una con backend XNNPACK en esquema 8da4w. El tamaño del repositorio es de 2,1 GB, con ficheros `.pte` individuales que van desde 537 MB (XNNPACK) hasta 800 MB (MLX con CoreML).

La relevancia de esta ficha reside en que permite ejecutar un modelo de embeddings de Gemma 2 completamente offline en un teléfono, sin depender de APIs externas. No obstante, la información publicada por el autor es muy escasa: no se detallan parámetros, longitud de contexto, idiomas ni resultados de benchmarks, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base EmbeddingGemma 2 de Google; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variantes MLX), 8da4w (variante XNNPACK) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (programas compilados); tokenizer.json; config.json |

## Arquitectura y entrenamiento

El modelo base es EmbeddingGemma 2 de Google, un modelo de extracción de características diseñado para generar representaciones vectoriales densas de texto. La model card de esta redistribución no aporta detalles sobre la arquitectura interna (número de capas, dimensión de embedding, mecanismo de atención), el volumen de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. Toda esa información debe consultarse en el repositorio upstream `google/embeddinggemma-2`.

La innovación técnica de esta variante no está en el entrenamiento sino en el pipeline de exportación: los pesos se convierten a programas ExecuTorch mediante recetas de exportación publicadas por Software Mansion, con dos backends diferenciados. XNNPACK se emplea para cómputo en CPU en Android e iOS, mientras que MLX aprovecha aceleración específica en dispositivos iOS físicos. La variante CoreML+MLX combina ambos backends. La cuantización 8da4w de XNNPACK aplica pesos de 4 bits con activaciones de 8 bits, reduciendo el tamaño del fichero a 537 MB frente a los 764-800 MB de las variantes int8.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación semántica, búsqueda y similitud.
- Extracción de características (pipeline `feature-extraction`) apta para RAG local en dispositivo.
- Ejecución completamente offline: no requiere conexión a red ni APIs externas.
- Compatible con React Native ExecuTorch para integración en apps móviles Android e iOS.
- Soporte de cuantización int8 y 8da4w para reducir huella de memoria.
- Capacidades multilingües: no disponibles en la información publicada (dependen del modelo base).
- Tool calling, agentes, visión, audio y modo thinking: no disponibles / no aplicables según la información publicada.

## Casos de uso

- Búsqueda semántica local en apps móviles: el modelo genera embeddings en el propio dispositivo para indexar y recuperar notas, mensajes o documentos del usuario sin enviar datos a la nube, lo que resulta adecuado por su formato ExecuTorch y su tamaño contenido (537-800 MB).
- RAG offline en aplicaciones React Native: integrado mediante el pipeline de la librería, permite construir un sistema de recuperación aumentada sobre una base documental local, manteniendo la privacidad y funcionando sin conectividad.
- Clasificación y agrupamiento de textos en el dispositivo: los vectores generados sirven para clustering de correos, detección de duplicados o etiquetado automático de contenido sin coste de inferencia en servidor.
- Deduplicación y similitud de contenido en apps de notas: comparar embeddings de entradas para sugerir fusiones o detectar contenido repetido, aprovechando la latencia baja de la inferencia on-device.
- Filtrado de contenido y moderación local: calcular similitud contra un conjunto de referencia de textos prohibidos o sensibles, ejecutándose íntegramente en el teléfono.
- Prototipado de funciones de búsqueda en apps iOS: la variante MLX permite validar en dispositivo físico el rendimiento de un motor de búsqueda semántica antes de decidir un despliegue a mayor escala.
- Sistemas de recomendación de contenido ligero: generar embeddings de artículos o productos y calcular afinidad con el perfil del usuario en tiempo real dentro de la app.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre 537 MB (XNNPACK 8da4w) y 800 MB (MLX CoreML int8) solo para los pesos; hay que sumar el overhead del runtime ExecuTorch y del tokenizador (32,2 MB de tokenizer.json).
- GPU recomendadas: no aplica en el sentido de GPU de servidor; el objetivo es cómputo en dispositivo móvil. La variante XNNPACK usa CPU (Android e iOS); las variantes MLX requieren un dispositivo iOS físico con aceleración MLX; la variante CoreML+MLX requiere habilitar ambos backends.
- Cabe en hardware de consumo: sí, está diseñado para ejecutarse en teléfonos móviles, no en GPU de escritorio.
- Opciones de despliegue: runtime ExecuTorch v1.6.0 y la librería React Native ExecuTorch (registro de modelos de la librería). No está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.pte` no es compatible con esos servidores.
- Latencia y throughput: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| software-mansion/embeddinggemma-2-ExecuTorch | no disponible | no disponible | ExecuTorch `.pte` (int8, 8da4w) | Apache 2.0 | Hugging Face, runtime ExecuTorch v1.6.0 |
| google/embeddinggemma-2 (upstream) | no disponible | no disponible | safetensors (presumiblemente) | no disponible en esta ficha | Hugging Face |
| Alternativas de embeddings on-device | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Sin garantía de compatibilidad hacia delante: los ficheros `.pte` están compilados para ExecuTorch v1.6.0; un runtime más antiguo puede fallar al cargarlos.
- Las variantes MLX requieren un dispositivo iOS físico; no funcionan en simulador ni en Android.
- La variante CoreML+MLX necesita habilitar dos backends simultáneamente, lo que añade complejidad de integración.
- No es un modelo generativo: no produce texto, solo embeddings; no sirve para chat, razonamiento ni generación de código.
- No se documentan sesgos, riesgos de alucinación (no aplica directamente al ser un encoder) ni limitaciones idiomáticas; deben evaluarse sobre el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream `google/embeddinggemma-2` y de los términos de uso de Gemma de Google, que pueden imponer restricciones adicionales.
- La información sobre parámetros, contexto e idiomas es inexistente en esta model card; para producción es imprescindible consultar la documentación del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/software-mansion/embeddinggemma-2-ExecuTorch
- Modelo base upstream: https://huggingface.co/google/embeddinggemma-2
- Librería React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Receta de exportación: https://github.com/software-mansion-labs/executorch-export-recipes/tree/8c5c44af0b87af5947588abcbe78e4f9e41dae33/exporter_models/embeddinggemma_2
