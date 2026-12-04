# wasi-master/embeddinggemma-2-tflite

## Resumen

EmbeddingGemma 2 TFLite es un reempaquetado del modelo de embeddings multimodales EmbeddingGemma 2 de Google, distribuido en ficheros TFLite planos por el desarrollador independiente wasi-master. El paquete combina el modelo de texto de 270M parámetros con el codificador de imagen del modelo multimodal de 440M, y está pensado para búsqueda semántica en la aplicación WM Keyboard. No se trata de una versión oficial de Google: el autor parte de los bundles publicados por litert-community y reorganiza los pesos para facilitar su integración en aplicaciones móviles.

El modelo resuelve el problema de generar embeddings densos de texto e imagen para búsqueda por significado en entornos con recursos limitados, como teclados y aplicaciones Android. La salida es un vector de 768 dimensiones que debe normalizarse en L2. Al estar en formato TFLite, se puede ejecutar con el intérprete de TensorFlow Lite y con LiteRT, lo que permite despliegue en dispositivos sin GPU dedicada.

La relevancia actual radica en la creciente demanda de recuperación semántica on-device y en la escasez de paquetes TFLite autocontenidos de modelos de embeddings de calidad. El repositorio ocupa 0,4 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings (encoder de texto de 270M y encoder de visión de 440M) |
| Parametros totales | 270M (texto) y 440M (texto+visión); el paquete incluye el encoder de texto de 270M y el encoder de imagen del modelo de 440M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el autor indica que no se recuantizó; el bundle de origen incluye una tabla de tokens int4 (fichero `eg2-tokens.bin`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (copyright Google LLC) |
| Formato de pesos | TFLite (`eg2-text-encoder.tflite`, `eg2-vision-encoder.tflite`, `eg2-vision-adapter.tflite`), tokenizer SentencePiece (`eg2-tokenizer.model`), tabla de tokens binaria (`eg2-tokens.bin`) y fichero binario auxiliar (`eg2-image-end.bin`) |

## Arquitectura y entrenamiento

El paquete se compone de dos codificadores independientes. El codificador de texto (`eg2-text-encoder.tflite`, 79 MB) corresponde al modelo de 270M parámetros de EmbeddingGemma 2. El codificador de imagen (`eg2-vision-encoder.tflite`, 219 MB) y el adaptador de visión (`eg2-vision-adapter.tflite`, 1,6 MB) provienen del modelo multimodal de 440M. La salida de ambos se proyecta a un espacio común de 768 dimensiones que debe normalizarse en L2 antes de comparar por similitud coseno.

El autor no reentrenó ni recuantizó el modelo: únicamente reinsertó los pesos externos en los ficheros TFLite, eliminó firmas no utilizadas y convirtió la tabla de tokens int4 en un fichero plano `WMTE`. Según la model card, las firmas restantes producen exactamente la misma salida que los bundles originales. No se detallan en la información disponible los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El script de reempaquetado está publicado en el repositorio `wasi-master/wmkeyboard-data`.

El formato de entrada de texto es `<bos>`, los tokens y `<eos>`. Para búsqueda se antepone `task: search result | query: ` a la consulta y `title: none | text: ` al texto almacenado.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para búsqueda semántica y recuperación densa.
- Generación de embeddings de imagen mediante el codificador de visión y el adaptador incluidos.
- Espacio de embedding compartido entre texto e imagen, lo que permite búsqueda cruzada texto-imagen.
- Ejecución on-device mediante el intérprete TFLite o LiteRT, sin necesidad de GPU.
- Tokenización SentencePiece incluida en el paquete (`eg2-tokenizer.model`).
- No soporta tool calling ni function calling: es un modelo de extracción de características, no generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo thinking, audio ni otras modalidades más allá de texto e imagen.

## Casos de uso

- Búsqueda semántica en teclados móviles: WM Keyboard usa el modelo para sugerir contenido por significado mientras el usuario escribe, aprovechando la ejecución TFLite sin conexión y el reducido tamaño del encoder de texto.
- Recuperación aumentada en aplicaciones Android: indexar notas o documentos localmente y recuperar fragmentos relevantes mediante similitud coseno sobre los embeddings de 768 dimensiones, sin enviar datos a la nube.
- Búsqueda multimodal en galerías de imágenes: usar el encoder de visión para indexar fotos y el de texto para consultas en lenguaje natural, con el adaptador de visión que alinea ambos espacios.
- Deduplicación y clustering de contenido: calcular embeddings de grandes colecciones de textos cortos y agrupar por similitud para detectar duplicados o temas recurrentes.
- Filtrado de contenido y moderación: comparar embeddings de mensajes entrantes contra un conjunto de referencia de textos etiquetados para clasificar por proximidad semántica.
- Sistemas de recomendación ligeros: generar embeddings de ítems y de perfiles de usuario y ordenar candidatos por similitud coseno en el dispositivo.
- Búsqueda en documentación técnica offline: empaquetar el modelo en una aplicación de escritorio o móvil para consultar manuales sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma estricta; el paquete está pensado para CPU y aceleradores móviles. El encoder de texto ocupa 79 MB y el de visión 219 MB en disco, por lo que la memoria en tiempo de ejecución es del orden de cientos de MB.
- GPU recomendadas: no se especifican; el formato TFLite permite delegados GPU en Android (GPU delegate) y en escritorio, pero el autor no documenta configuraciones concretas.
- Cabe en GPU de consumo: sí, por tamaño, aunque el destino principal son dispositivos móviles y CPU.
- Opciones de despliegue: intérprete TensorFlow Lite, LiteRT, y los delegados de GPU/NNAPI de TFLite en Android.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| EmbeddingGemma 2 TFLite (este) | 270M texto + 440M visión | no disponible | TFLite | Apache-2.0 | Reempaquetado no oficial, orientado a móvil |
| EmbeddingGemma 2 (Google) | 270M texto / 440M multimodal | no disponible | safetensors y bundles LiteRT | Apache-2.0 | Versión oficial de referencia |
| Bundles litert-community | 270M / 440M | no disponible | LiteRT | Apache-2.0 | Origen de los pesos reempaquetados |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- No es una versión oficial de Google; el autor advierte explícitamente de ello y cualquier incidencia debe atribuirse al reempaquetado.
- Es un modelo de embeddings, no generativo: no produce texto, código ni respuestas.
- Riesgo de alucinación no aplica directamente, pero la calidad de la recuperación depende de la normalización L2 y del preprocesado correcto de prefijos (`task: search result | query: ` y `title: none | text: `).
- Longitud de contexto e idiomas soportados no documentados en la información disponible; conviene validar el comportamiento en textos largos y en castellano antes de producción.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright de Google LLC y verificar las condiciones de los bundles de origen.
- El paquete incluye solo el encoder de texto de 270M y el encoder de visión del modelo de 440M; no incluye el encoder de texto del modelo multimodal, por lo que la alineación texto-imagen depende del adaptador de visión incluido.
- El tamaño del repositorio (0,4 GB) y la ausencia de benchmarks publicados dificultan la evaluación previa; se recomienda medir latencia y calidad en el dispositivo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wasi-master/embeddinggemma-2-tflite
- Modelo base texto: https://huggingface.co/litert-community/embeddinggemma-2-text-270m-litert-lm
- Modelo base texto y visión: https://huggingface.co/litert-community/embeddinggemma-2-text-vision-440m-litert-lm
- Modelo oficial de Google: https://huggingface.co/google/embeddinggemma-2
- Aplicación WM Keyboard: https://github.com/wasi-master/wmkeyboard
- Repositorio de datos y script de reempaquetado: https://github.com/wasi-master/wmkeyboard-data/blob/main/scripts/repack_embeddinggemma2.py
- Notas de construcción y medidas: https://github.com/wasi-master/wmkeyboard-data/blob/main/models/README.md
