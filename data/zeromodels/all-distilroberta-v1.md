# zeromodels/all-distilroberta-v1

## Resumen

zeromodels/all-distilroberta-v1 es una conversion a Keras 3 puro del checkpoint sentence-transformers/all-distilroberta-v1, publicada por el proyecto ZeroModels (IMvision12). No se trata de un modelo nuevo ni de un reentrenamiento: es una reimplementacion de los pesos originales en el ecosistema Keras 3, pensada para ejecutar sentence embeddings sin depender de PyTorch ni de la libreria sentence-transformers en el momento de la inferencia. El modelo codifica texto en vectores densos de 768 dimensiones mediante un backbone RoBERTa destilado, con pooling de media, normalizacion L2 y similitud coseno como funcion de scoring.

La relevancia de esta ficha es acotada y muy especifica: sirve a desarrolladores que ya trabajan con Keras 3 (backend Torch, TensorFlow o JAX) y quieren integrar embeddings de frases en un pipeline existente sin anadir una segunda pila de dependencias. La ventana de entrada maxima es de 512 tokens y el repositorio ocupa aproximadamente 0,3 GB. La licencia declarada es Apache 2.0, heredada del checkpoint original.

Conviene subrayar que este checkpoint no genera texto ni razona: es un encoder de recuperacion y similitud semantica. Su utilidad practica depende por completo del checkpoint upstream, cuyas capacidades y limitaciones hereda sin cambios. El autor verifica la paridad numerica con el original con una diferencia absoluta maxima en embeddings de 8,19564e-08 y una similitud coseno minima de 1,00000000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder RoBERTa destilado (DistilRoBERTa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en formato Keras HDF5; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible en la model card de esta conversion; el checkpoint original esta orientado principalmente a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | model.weights.h5 (Keras 3), mas zm_config.json y tokenizer.json |
| Dimension de embedding | 768 |
| Pooling | Media (mean) |
| Normalizacion | L2 (si) |
| Funcion de scoring | Similitud coseno |
| Proyeccion densa | Ninguna |
| Libreria | zeromodels (Keras 3) |
| Modelo base | sentence-transformers/all-distilroberta-v1 (revision 842eaed40bee4d61673a81c92d5689a8fed7a09f) |
| Tamano del repositorio | 0,3 GB |
| Descargas | 17 |
| Fecha de creacion | 2026-10-13 |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer RoBERTa en su variante destilada (DistilRoBERTa), heredada directamente del checkpoint sentence-transformers/all-distilroberta-v1. El modelo produce representaciones de frase aplicando pooling de media sobre las salidas del encoder y normalizando el vector resultante a norma unitaria; la similitud entre frases se calcula con producto escalar sobre esos vectores normalizados, equivalente a similitud coseno. No hay capa densa de proyeccion adicional ni cabecera de clasificacion.

Esta publicacion no incluye entrenamiento propio. El autor declara explicitamente que la conversion preserva la receta de embeddings del modelo fuente y que no introduce una nueva ejecucion de entrenamiento. Por tanto, no hay datos disponibles aqui sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo original uso RLHF, DPO u objetivo contrastivo. La unica innovacion tecnica de esta version es la reimplementacion en Keras 3 con verificacion de paridad numerica frente a Sentence Transformers en la revision fijada del checkpoint fuente. La paridad se comprobo en el backend Torch; el autor no reclama paridad completa en TensorFlow ni en JAX.

## Capacidades

- Generacion de embeddings de frases y parrafos de 768 dimensiones.
- Calculo de similitud semantica entre textos mediante similitud coseno.
- Recuperacion densa (dense retrieval) en busquedas semanticas sobre corpus indexados.
- Deteccion de parafrasis y duplicados near-duplicate.
- Clustering y agrupamiento de documentos por similitud en el espacio de embeddings.
- Ejecucion nativa en Keras 3 con backend Torch, seleccionable mediante la variable de entorno KERAS_BACKEND.
- Carga de pesos desde el repositorio de Hugging Face con ZMSentenceTransformer.from_weights.
- Carga del checkpoint original sin conversion mediante el prefijo hf: en from_weights.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 512 tokens y recuperar los mas cercanos a una consulta mediante similitud coseno; el modelo es adecuado por su bajo coste de inferencia y su receta de normalizacion L2, que hace comparables los productos escalares directamente.
- Deduplicacion de tickets de soporte: agrupar incidencias por similitud de embeddings para fusionar casos repetidos antes de asignarlos a un agente, aprovechando el pooling de media para representar textos cortos y medianos.
- Motor de recomendacion de articulos: calcular la matriz de similitud entre el historial de lectura del usuario y el catalogo de contenidos, con vectores de 768 dimensiones que caben comodamente en memoria para catalogos de decenas de miles de documentos.
- Filtrado de candidatos en pipelines RAG: usar el encoder como recuperador de primera etapa sobre una base vectorial, enviando despues los fragmentos seleccionados a un modelo generativo; su ventana de 512 tokens encaja con el troceado habitual de documentos.
- Moderacion y clasificacion por prototipos: comparar mensajes entrantes contra un conjunto de embeddings de referencia etiquetados y asignar la categoria del prototipo mas cercano, sin necesidad de reentrenar un clasificador.
- Integracion en aplicaciones Keras existentes: equipos que ya despliegan modelos Keras 3 pueden anadir embeddings de texto sin incorporar PyTorch ni sentence-transformers, manteniendo una unica pila de dependencias en produccion.
- Evaluacion de calidad de traducciones o resumenes: medir la similitud semantica entre la salida del sistema y una referencia para detectar degradaciones en pipelines de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de verificacion de la conversion frente al checkpoint original:

| Metrica de paridad | Valor |
|---|---|
| Diferencia absoluta maxima en embeddings | 8,19564e-08 |
| Similitud coseno minima entre embeddings | 1,00000000 |
| Diferencia absoluta maxima en score de similitud | 2,98023e-07 |

No se incluyen resultados de MTEB, STS ni otras evaluaciones de recuperacion para esta version convertida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB, por lo que la huella en memoria es reducida y compatible con GPUs de gama baja.
- GPU recomendadas: cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es suficiente para lotes moderados; para alto throughput en produccion se recomiendan A100 o H100, aunque el modelo no las requiere.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos unos pocos GB de VRAM, dado el tamano del checkpoint.
- Opciones de despliegue: la via documentada es la libreria zeromodels sobre Keras 3 con backend Torch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeromodels/all-distilroberta-v1 | no disponible | 512 tokens | 768 | Apache 2.0 | Hugging Face, Keras 3 |
| sentence-transformers/all-distilroberta-v1 | no disponible | 512 tokens | 768 | Apache 2.0 | Hugging Face, sentence-transformers |
| zeromodels/all-MiniLM-L6-v2 | no disponible | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face, Keras 3 |
| zeromodels/all-mpnet-base-v2 | no disponible | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face, Keras 3 |

La comparativa se limita a la variante de implementacion, ya que esta publicacion es una conversion del mismo checkpoint y no un modelo con entrenamiento propio. Los datos de parametros y contexto de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Ventana de contexto limitada a 512 tokens; los documentos mas largos deben trocearse antes de la codificacion.
- La model card no especifica los idiomas soportados; el checkpoint original esta orientado principalmente al ingles, por lo que el rendimiento en castellano no esta garantizado ni documentado.
- La paridad numerica se verifico solo en el backend Torch de Keras 3; el autor no reclama paridad completa en TensorFlow ni en JAX.
- Es necesario fijar KERAS_BACKEND antes de importar Keras o ZeroModels; hacerlo despues provoca un comportamiento incorrecto.
- El tokenizador debe cargarse del mismo repositorio que el modelo para preservar la truncacion a 512 tokens.
- Pasar normalize=True a encode en un checkpoint ya normalizado altera la receta original y puede cambiar los scores de recuperacion.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de recuperaciones erroneas cuando los textos consultados no tienen representacion adecuada en el espacio aprendido.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint upstream y la atribucion al equipo de Sentence Transformers.
- El numero de descargas (17) y la ausencia de likes indican una adopcion muy baja; no hay evidencia de uso en produccion a gran escala.
- No se documentan sesgos especificos de esta conversion; los sesgos del checkpoint original se heredan sin modificacion.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/zeromodels/all-distilroberta-v1
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de ZeroModels para Sentence Transformers: https://imvision12.github.io/ZeroModels/sentence_transformer/
- Checkpoint original: https://huggingface.co/sentence-transformers/all-distilroberta-v1
- Revision fijada del checkpoint original: https://huggingface.co/sentence-transformers/all-distilroberta-v1/tree/842eaed40bee4d61673a81c92d5689a8fed7a09f
