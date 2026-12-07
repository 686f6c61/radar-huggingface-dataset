# vinteai/EmojiFinder

## Resumen

EmojiFinder v2 es un modelo de busqueda semantica de emojis desarrollado por vinteai. Dado un texto en lenguaje natural (una palabra, frase u oracion), devuelve una lista ordenada de emojis que encajan con su significado, no solo con coincidencias literales de palabras clave. El modelo esta afinado a partir de `sentence-transformers/all-MiniLM-L6-v2` y se distribuye como un bi-encoder ONNX en FP16 de unos 45,2 MB, pensado para ejecutarse en CPU y de forma totalmente offline.

La relevancia practica del modelo reside en su tamano reducido y su latencia: segun la model card, una busqueda completa tarda 2,9 ms de mediana en un solo hilo de CPU (Apple M3), sin necesidad de PyTorch ni de Transformers. Cubre un catalogo de 1.923 emojis hasta Emoji 18.0, mas 2.040 variantes de tono de piel, y esta entrenado para abstenerse cuando ningun emoji encaja, en lugar de forzar una sugerencia.

La version 2 sustituye el clasificador de n-gramas con hashing de la v1 por un encoder de frases preentrenado, e incorpora analisis de tonos de piel, busqueda a partir de un emoji pegado y un reparto de resultados entre "fuertes" y "atenuados". La licencia es Apache-2.0 para los pesos, con avisos de Unicode y emojilib retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder transformer (MiniLM de 6 capas), mean pooling a 384 dimensiones |
| Parametros totales | Aproximadamente 22,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens (truncado del tokenizer) |
| Tipos de cuantizacion | FP16 (ONNX); no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (pesos); avisos de Unicode y emojilib retenidos |
| Formato de pesos | ONNX (`model.onnx`), mas `emoji_vectors.npy`, `tokenizer.json` y `metadata.json` |

## Arquitectura y entrenamiento

El modelo es un bi-encoder: un encoder MiniLM de 6 capas afinado desde `all-MiniLM-L6-v2` que transforma la consulta en un vector unitario de 384 dimensiones mediante mean pooling. Cada emoji del catalogo tiene un vector precalculado (`emoji_vectors.npy`) generado por el mismo encoder a partir de sus nombres y palabras clave. La puntuacion se obtiene con un producto escalar escalado entre la consulta y los 1.923 vectores, seguido de una softmax que produce una distribucion sobre el catalogo.

El pipeline de inferencia incluye normalizacion (casefolding, eliminacion de acentos y de apostrofes), tokenizacion WordPiece con truncado a 32 tokens y una capa de reglas ligeras: `associations.json` fija respuestas curadas para frases exactas (por ejemplo, `touch grass` o `rip`) y `serving-rules.json` mantiene neutrales las consultas de toponimos (solo la bandera del pais nombrado, sin banderas rivales ni simbolos religiosos, y sin banderas de regiones disputadas). La model card indica que el modelo fue entrenado para abstenerse en palabras sin emoji adecuado y con contrastes de negacion ("lost", "no longer", "not"), aunque no se detallan el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Busqueda semantica de emojis a partir de texto en lenguaje natural, con ranking completo y umbral de confianza calibrado (fuerte frente a atenuado).
- Comprension de intencion mas alla de palabras clave: `we lost the match` devuelve emojis tristes en lugar de un trofeo.
- Abtencion explicita: cuando ningun emoji alcanza el umbral minimo, responde que no hay emoji adecuado.
- Analisis de tonos de piel a partir de la consulta ("dark skin", "tone 3", o un emoji con tono pegado como 👍🏽).
- Busqueda por emoji pegado: introducir 😀 devuelve emojis similares.
- Manejo de negaciones y contrastes en la consulta.
- Reglas de neutralidad para toponimos y respuestas fijadas para frases exactas.
- Ejecucion offline en CPU con ONNX Runtime, sin dependencia de PyTorch ni de Transformers.
- No soporta tool calling, agentes, vision, audio ni generacion de texto; es exclusivamente un modelo de busqueda y clasificacion.

## Casos de uso

- Teclados y pickers de emojis en aplicaciones moviles: el modelo devuelve en milisegundos un ranking de emojis para la frase que el usuario esta escribiendo, y su ejecucion en CPU sin PyTorch permite integrarlo en el propio dispositivo.
- Sugerencia de emojis en clientes de mensajeria: al redactar un mensaje, se consulta el modelo con el texto parcial y se muestran los emojis fuertes como sugerencia contextual.
- Busqueda dentro de un catalogo de emojis: una caja de busqueda semantica sobre los 1.923 emojis disponibles, con soporte de tonos de piel y de busqueda por emoji pegado para descubrir alternativas.
- Moderacion y enriquecimiento de contenido: asignar emojis de forma automatica a titulos, noticias o publicaciones segun su tono, usando la abtencion del modelo para evitar etiquetados forzados.
- Automatizacion de respuestas en soporte o chatbots: enriquecer respuestas con emojis coherentes con el sentimiento del mensaje, con reglas de neutralidad para toponimos que evitan banderas conflictivas.
- Etiquetado y clasificacion ligera en pipelines de datos: usar el encoder como extractor de embeddings de 384 dimensiones para tareas auxiliares de similitud textual en entornos sin GPU.
- Prototipado rapido y demos offline: al ocupar unos 45 MB en FP16 y no requerir framework de deep learning, se puede empaquetar en aplicaciones de escritorio o entornos con recursos limitados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.), ya que el modelo no es un LLM generativo. El unico dato de evaluacion disponible es el top-1 en consultas retenidas (naturales y de categoria):

| Metrica | v1 | v2 |
|---|---|---|
| Top-1 en consultas retenidas (naturales + categoria) | 60,0 % | 87,6 % |
| Latencia mediana de busqueda completa (1 hilo CPU, Apple M3) | No disponible | 2,9 ms |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para CPU. El peso ONNX en FP16 ocupa 45,2 MB.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En GPU solo tendria sentido para lotes masivos mediante ONNX Runtime con `CUDAExecutionProvider`, no documentado por el autor.
- Cabe en cualquier equipo consumer: el modelo completo y los vectores de emojis ocupan del orden de 0,1 GB en el repositorio.
- Opciones de despliegue: ONNX Runtime (CPU), con `tokenizers`, `numpy` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: 2,9 ms de mediana por busqueda completa en un solo hilo de CPU (Apple M3), segun el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de busqueda semantica de emojis en la documentacion proporcionada. Como referencia, se compara con su modelo base y su version anterior:

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| EmojiFinder v2 | ~22,7 M | 32 tokens | Bi-encoder MiniLM + catalogo de 1.923 emojis | Apache-2.0 |
| EmojiFinder v1 | No disponible | No disponible | Clasificador de n-gramas con hashing | No disponible |
| all-MiniLM-L6-v2 (base) | ~22,7 M | 256 tokens (tipico del modelo base) | Sentence encoder generico | Apache-2.0 |

## Limitaciones y advertencias

- Solo soporta ingles; las consultas en otros idiomas no estan cubiertas por el entrenamiento.
- La ventana de contexto es de solo 32 tokens, adecuada para frases cortas pero no para parrafos largos.
- Es un modelo de recuperacion y clasificacion, no generativo: no produce texto, codigo ni razonamiento.
- Riesgo de sugerencias poco adecuadas en consultas ambiguas; el umbral fuerte/atenuado y la abtencion mitigan el problema, pero no lo eliminan.
- Las reglas de neutralidad para toponimos y las respuestas fijadas dependen de archivos auxiliares (`serving-rules.json`, `associations.json`) que deben integrarse correctamente; la model card advierte de que la integracion completa requiere pasos adicionales descritos en `INTEGRATION.md`.
- La licencia Apache-2.0 cubre los pesos, pero se retienen avisos de Unicode y emojilib que deben conservarse en la redistribucion.
- El modelo se publico en octubre de 2026 y cuenta con muy pocas descargas (62) y likes (1), por lo que la validacion externa es limitada.
- La fecha de creacion indicada en la informacion (2026) es posterior a la fecha actual de referencia; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vinteai/EmojiFinder
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Integracion (`INTEGRATION.md`): referenciado en la model card dentro del repositorio de Hugging Face
- Fixtures de validacion (`deployment-fixtures.json`, 43 casos): referenciado en la model card dentro del repositorio de Hugging Face
