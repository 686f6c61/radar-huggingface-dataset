# Younicorn/bart-large-xsum-CT2

## Resumen

bart-large-xsum-CT2 es una conversión a formato CTranslate2 del modelo facebook/bart-large-xsum, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: toma los pesos del BART-large ajustado para resumen abstractivo en el corpus XSum (noticias de la BBC, resúmenes de una sola frase) y los empaqueta en dos carpetas con precisión almacenada distinta para su uso con la librería ctranslate2.

El modelo hereda la arquitectura BART (transformer encoder-decoder con 12 capas en cada lado, aproximadamente 406 millones de parámetros) y la tarea para la que fue afinado: generar resúmenes muy concisos y abstractivos a partir de documentos de noticias. La contribución del autor es exclusivamente operativa: ofrece una variante en float16 (816 MB) y otra en int8_float16 (414 MB), con la posibilidad de elegir el tipo de cómputo en tiempo de carga entre float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16.

Es relevante para quienes necesitan desplegar resumen abstractivo en producción con CTranslate2, ya que permite reducir el peso en disco y memoria frente a los pesos originales en PyTorch, manteniendo la compatibilidad con CPU y CUDA. La licencia MIT del artefacto facilita su integración, aunque conviene revisar las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART) |
| Parametros totales | aproximadamente 406 millones (heredados de facebook/bart-large-xsum) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (BART-large usa 1024 tokens de posiciones, dato no confirmado en la model card) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | no disponible (el modelo base esta orientado a ingles por el corpus XSum) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16 e int8_float16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es BART-large, un transformer encoder-decoder bidireccional en el encoder y autorregresivo en el decoder, con normalización tipo LayerNorm y mecanismos de atención multi-cabeza estándar. El modelo base facebook/bart-large-xsum fue afinado sobre el dataset XSum, compuesto por artículos de la BBC y resúmenes de una sola frase, lo que lo especializa en resumen muy extractivo-abstratactivo y de alta compresión. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación de esta publicación es puramente de despliegue: la conversión a CTranslate2 con dos precisiones almacenadas y la selección del tipo de cómputo en el momento de la carga. Esto permite, por ejemplo, cargar los pesos en float16 y ejecutar en int8 en CPU, o mantener int8_float16 para reducir a la mitad la descarga. No se documentan técnicas adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de resumen abstractivo de documentos, especialmente noticias, con salidas concisas de una frase.
- Generación de texto condicionada a una entrada (seq2seq), no orientada a chat multi-turno.
- Compresión de contenido largo en resúmenes breves.
- Ejecución en CPU y CUDA mediante CTranslate2, con selección de precisión en carga.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está orientado al inglés.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Resumen automático de noticias: el modelo recibe un artículo y devuelve una frase de resumen, adecuado por su afinamiento específico en XSum y su bajo coste de inferencia en CTranslate2.
- Generación de titulares y entradillas: útil para medios digitales que necesitan síntesis rápida de piezas informativas con estilo conciso.
- Procesamiento por lotes en CPU: la variante int8_float16 (414 MB) permite ejecutar resumen en servidores sin GPU, reduciendo costes de infraestructura.
- Despliegue en entornos con memoria limitada: la carga en int8 o int16 permite ajustar el consumo según el hardware disponible sin cambiar de artefacto.
- Preprocesado de corpus para búsqueda o indexación: resumir documentos antes de almacenarlos en un motor de búsqueda o base vectorial para reducir longitud.
- Integración en pipelines de CTranslate2 existentes: al compartir formato con otras conversiones, se puede reutilizar la misma infraestructura de serving y gestión de modelos.
- Filtrado y triaje de contenido: resumir grandes volúmenes de texto para revisión humana posterior en flujos editoriales o de moderación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la variante float16 ocupa 816 MB en disco y aproximadamente esa cifra en memoria; int8_float16 ocupa 414 MB. La VRAM real depende del tipo de cómputo elegido en carga.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre es suficiente; no se requiere A100 ni H100 para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: CTranslate2 (librería nativa), con soporte de CPU y CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| bart-large-xsum-CT2 | ~406 M | no disponible | Resumen abstractivo | MIT | CTranslate2 |
| facebook/bart-large-xsum | ~406 M | no disponible | Resumen abstractivo | MIT (modelo base) | PyTorch safetensors/bin |
| facebook/bart-large-cnn | ~406 M | no disponible | Resumen abstractivo | MIT | PyTorch |
| google/pegasus-xsum | ~568 M | no disponible | Resumen abstractivo | Apache 2.0 | PyTorch/TensorFlow |

La comparación se limita a parámetros, tarea y licencia, ya que no se dispone de datos de rendimiento en la información proporcionada. La diferencia principal de esta publicación frente a los modelos base es el formato CTranslate2 y la doble precisión almacenada, no la calidad del modelo.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo nuevo: su calidad depende enteramente de facebook/bart-large-xsum.
- Orientado al inglés por el corpus XSum; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Riesgo de alucinación en resúmenes abstractivos, especialmente con documentos largos o fuera de dominio.
- No soporta conversación multi-turno ni instrucciones complejas; es un modelo seq2seq de resumen.
- La licencia MIT del artefacto no exime de revisar las condiciones del modelo base y del corpus de entrenamiento.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por la comunidad.
- No se documentan sesgos específicos, pero hereda los del corpus de noticias de la BBC.
- Para producción, conviene validar la calidad del resumen en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/bart-large-xsum-CT2
- Modelo base: https://huggingface.co/facebook/bart-large-xsum
- Documentación de CTranslate2: no disponible en la información proporcionada
- Paper de BART: no disponible en la información proporcionada
- Dataset XSum: no disponible en la información proporcionada
