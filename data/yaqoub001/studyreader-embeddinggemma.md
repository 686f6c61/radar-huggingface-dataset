# Yaqoub001/studyreader-embeddinggemma

## Resumen

Studyreader-embeddinggemma es un repositorio de distribucion que contiene una copia sin modificar del modelo EmbeddingGemma 300M de Google, convertido a formato LiteRT (TFLite) y cuantizado a precision mixta, con una longitud maxima de secuencia de 256 tokens. Lo publica el usuario Yaqoub001 como dependencia de la aplicacion Android Study Reader, una app de estudio offline que descarga estos ficheros una sola vez y ejecuta la inferencia localmente en el telefono, sin conexion a red.

El modelo subyacente, EmbeddingGemma 300M, es un modelo de embeddings de frases (pipeline sentence-similarity) derivado de la familia Gemma, disenado para busqueda semantica y similitud entre textos. Este repositorio no aporta ninguna modificacion tecnica: es un espejo de los ficheros publicados en litert-community/embeddinggemma-300m, que a su vez son un derivado convertido y cuantizado del original google/embeddinggemma-300m.

Su relevancia es practica y acotada: demuestra el patron de despliegue de un modelo de embeddings en un dispositivo Android de gama media mediante LiteRT, con un peso de unos 179 MB para el fichero TFLite y 4,7 MB para el tokenizador SentencePiece. No hay informacion publicada sobre rendimiento, benchmarks ni composicion del entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings derivado de Gemma; sin detalle de capas en la informacion proporcionada) |
| Parametros totales | 300M (segun el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (variante seq256 del fichero) |
| Tipos de cuantizacion | precision mixta (mixed-precision) en formato TFLite; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (uso sujeto a la Seccion 3.2 y a la Gemma Prohibited Use Policy) |
| Formato de pesos | TFLite (LiteRT) y SentencePiece para el tokenizador |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que EmbeddingGemma 300M es un modelo de embeddings derivado de Gemma, orientado a la produccion de representaciones vectoriales para similitud semantica, y que este repositorio contiene una conversion a LiteRT con cuantizacion de precision mixta y truncamiento a 256 tokens de secuencia. El fichero resultante ocupa 179.131.736 bytes y el tokenizador SentencePiece 4.683.319 bytes.

No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa u otras) mas alla de la propia conversion a LiteRT para inferencia en dispositivo. El autor indica explicitamente que los ficheros son copias sin modificar del repositorio litert-community/embeddinggemma-300m.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y busqueda por significado.
- Busqueda semantica offline en dispositivo: el modelo se ejecuta en el telefono tras una descarga unica.
- Emparejamiento texto-texto mediante similitud coseno u otras metricas sobre los vectores resultantes.
- Integracion en aplicaciones Android mediante LiteRT (antes TensorFlow Lite).
- Procesamiento de secuencias de hasta 256 tokens por entrada.
- No hay evidencia en la informacion disponible de soporte de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento. Es un modelo de embeddings, no un modelo generativo conversacional.

## Casos de uso

- Busqueda semantica dentro de una app de estudio offline: la app descarga una vez el TFLite y el tokenizador, y luego indexa y consulta apuntes del usuario sin conexion, usando los embeddings para recuperar fragmentos por significado en lugar de por coincidencia exacta de palabras.
- Recuperacion aumentada en movil: dado un corpus de apuntes de hasta 256 tokens por fragmento, se generan embeddings locales y se recuperan los pasajes mas similares a una pregunta del estudiante.
- Clasificacion y agrupamiento de notas: los vectores permiten agrupar apuntes por tematica o detectar duplicados sin enviar datos a un servidor.
- Deduplicacion de contenido en el dispositivo: comparar embeddings de entradas de un diario de estudio para detectar material repetido.
- Filtrado de preguntas frecuentes: emparejar la consulta del usuario con una base de respuestas predefinidas mediante similitud de embeddings.
- Prototipado de funciones de recomendacion de material: sugerir lecturas relacionadas a partir de la similitud entre el texto consultado y el catalogo indexado.
- Evaluacion de LiteRT en Android para modelos de embeddings: sirve como referencia de tamano y formato para equipos que quieran desplegar un modelo de 300M en un telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario objetivo (inferencia en CPU/GPU movil via LiteRT). El fichero TFLite pesa 179 MB, por lo que el consumo de memoria en dispositivo sera del orden de esa cifra mas el estado de ejecucion.
- GPU recomendadas: no disponibles para el caso de servidor; el destino es hardware Android con aceleracion LiteRT (GPU o NPU del telefono, segun soporte del dispositivo).
- Cabe en GPU de consumo: no hay datos de ejecucion en GPU de escritorio; el formato TFLite esta pensado para movil y edge.
- Opciones de despliegue: LiteRT/TFLite en Android; el tokenizador requiere SentencePiece. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no son el destino de este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Studyreader-embeddinggemma (este repo) | 300M | 256 tokens | TFLite + SentencePiece | Gemma Terms of Use | Hugging Face, 0 descargas |
| google/embeddinggemma-300m | 300M | no disponible | safetensors (presumiblemente) | Gemma Terms of Use | Hugging Face (original) |
| litert-community/embeddinggemma-300m | 300M | 256 tokens (variante seq256) | TFLite | Gemma Terms of Use | Hugging Face (fuente de este repo) |

La comparativa se limita a las variantes del mismo modelo porque la informacion disponible no incluye datos de rendimiento ni especificaciones de alternativas de otros proveedores. No se dispone de metricas para comparar calidad de embeddings.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 256 tokens por entrada; textos mas largos deben trocearse, lo que puede degradar la calidad de la representacion.
- Es un modelo de embeddings, no generativo: no produce texto, no razona ni responde preguntas directamente.
- Repositorio espejo sin mantenimiento aparente: 0 descargas y 0 likes en el momento de la consulta; la fuente autorizada es litert-community/embeddinggemma-300m.
- Licencia Gemma Terms of Use: el uso comercial y la redistribucion estan sujetos a la Seccion 3.2 y a la Gemma Prohibited Use Policy; es necesario revisar los ficheros Notice.txt, Gemma-Terms-of-Use.txt y Gemma-Prohibited-Use-Policy.txt incluidos en el repositorio.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingue sin evaluacion propia.
- Riesgo de sesgos y alucinacion: no hay informacion sobre sesgos conocidos; en un modelo de embeddings el riesgo se traduce en recuperaciones erroneas o sesgadas, no en texto inventado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad para validar el modelo en produccion.
- Dependencia de LiteRT: el despliegue esta atado al ecosistema LiteRT/TFLite y a las capacidades del dispositivo Android concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yaqoub001/studyreader-embeddinggemma
- Fuente de los ficheros: https://huggingface.co/litert-community/embeddinggemma-300m
- Modelo original: https://huggingface.co/google/embeddinggemma-300m
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
