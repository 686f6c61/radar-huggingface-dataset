# zeromodels/multi-qa-distilbert-cos-v1

## Resumen

zeromodels/multi-qa-distilbert-cos-v1 es una conversion a Keras 3 puro del checkpoint sentence-transformers/multi-qa-distilbert-cos-v1, publicada por el proyecto ZeroModels (IMvision12). No se trata de un modelo nuevo ni de un reentrenamiento: reproduce la receta de embeddings del checkpoint original (backbone DistilBERT, pooling de media, normalizacion L2 y similitud coseno) en el ecosistema Keras 3, de modo que puede cargarse sin depender de la libreria sentence-transformers.

El modelo genera embeddings de frases de 768 dimensiones orientados a recuperacion de informacion y busqueda semantica de preguntas y respuestas. Su relevancia es practica: permite ejecutar el mismo pipeline de embeddings sobre backends de Keras (Torch verificado; TensorFlow y JAX no garantizados) manteniendo una paridad numerica muy alta con el original (diferencia absoluta maxima de embeddings de 0,000373 y coseno minimo de 0,99999702).

El repositorio ocupa 0,3 GB, tiene 17 descargas y ningun like en el momento de la consulta. La model card no declara licencia ni lista de idiomas soportados, y el propio autor advierte que el checkpoint upstream tampoco declara licencia, por lo que los derechos de redistribucion deben verificarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (backbone de sentence-transformers) |
| Parametros totales | no disponible (DistilBERT base, ~66 M en el checkpoint original; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que el checkpoint upstream no declara licencia) |
| Formato de pesos | model.weights.h5 (Keras 3), zm_config.json, tokenizer.json |
| Dimension de embedding | 768 |
| Pooling | media (mean) |
| Normalizacion | L2 (si) |
| Funcion de similitud | similitud coseno |
| Proyeccion densa | ninguna |
| Libreria | zeromodels (Keras 3) |
| Checkpoint original | sentence-transformers/multi-qa-distilbert-cos-v1 (revision bc2339dca6eba2b116cc7c2cfa06f63e4ff87e3f) |

## Arquitectura y entrenamiento

La arquitectura es un encoder DistilBERT (variante destilada de BERT) que produce representaciones contextuales de tokens; sobre ellas se aplica pooling de media para obtener un unico vector de frase de 768 dimensiones, que se normaliza a longitud unitaria (L2). La puntuacion entre vectores se realiza mediante similitud coseno, coherente con la normalizacion aplicada. No hay capa densa de proyeccion adicional.

Esta publicacion no incluye entrenamiento propio: es una conversion de pesos que preserva la receta del checkpoint original de sentence-transformers, cuyo proceso de entrenamiento (datos, tokens, posible uso de tecnicas de contrastive learning) no se detalla en la informacion proporcionada. La unica innovacion tecnica reseñable es la reimplementacion en Keras 3 con verificacion de paridad frente a Sentence Transformers en la revision fijada del modelo fuente: diferencia absoluta maxima de embeddings de 0,000373073, coseno minimo de 0,99999702 y diferencia absoluta maxima de puntuaciones de similitud de 0,000217676.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para frases, parrafos y preguntas.
- Similitud semantica entre textos mediante similitud coseno.
- Recuperacion de informacion y busqueda semantica (el checkpoint original esta orientado a multi-qa, es decir, pregunta-respuesta).
- Codificacion de consultas y de documentos en el mismo espacio vectorial para ranking.
- Truncamiento controlado a 512 tokens mediante el tokenizador incluido en el mismo repositorio.
- Ejecucion sobre Keras 3 con backend Torch (paridad verificada); paridad completa con TensorFlow y JAX no declarada.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de embeddings.
- Capacidades multilingues: no disponibles segun la informacion proporcionada.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de documentacion como vectores de 768 dimensiones y recuperar los mas cercanos a la consulta del usuario mediante similitud coseno, aprovechando la ventana de 512 tokens para chunks de tamano moderado.
- Preguntas frecuentes y atencion al cliente: emparejar la pregunta entrante con la FAQ mas similar del corpus, ya que el checkpoint original esta entrenado para tareas de question answering.
- Deduplicacion y agrupacion de tickets: calcular embeddings de tickets de soporte y agrupar por similitud para detectar incidencias repetidas o construir clusters tematicos.
- Motor de recomendacion de contenido: representar articulos o productos como vectores y recomendar items cercanos al historial del usuario en el espacio de embeddings.
- RAG ligero en entornos Keras: usar el modelo como codificador del recuperador en un pipeline de retrieval-augmented generation cuando el resto del stack ya esta construido sobre Keras 3.
- Deteccion de parafrasis y similitud entre frases: comparar pares de oraciones con similitud coseno para tareas de moderacion, evaluacion de respuestas o control de calidad de traducciones.
- Clasificacion zero-shot basada en prototipos: construir un vector prototipo por categoria a partir de descripciones textuales y asignar etiquetas al texto mas cercano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento aportada es la verificacion de paridad con el checkpoint original: diferencia absoluta maxima de embeddings de 0,000373073, coseno minimo de 0,99999702 y diferencia absoluta maxima de puntuaciones de similitud de 0,000217676.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; el repositorio pesa 0,3 GB y el backbone DistilBERT base ronda las decenas de millones de parametros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en CPU para volumenes moderados.
- Opciones de despliegue: la via documentada es la libreria zeromodels con Keras 3 (backend Torch verificado). El checkpoint original puede servirse con sentence-transformers, y sus pesos podrian exportarse a otros runtimes, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeromodels/multi-qa-distilbert-cos-v1 | no disponible (DistilBERT base) | 512 tokens | 768 | no disponible | Hugging Face, Keras 3 |
| sentence-transformers/multi-qa-distilbert-cos-v1 | no disponible (DistilBERT base) | 512 tokens | 768 | no declarada | Hugging Face, sentence-transformers |
| zeromodels/multi-qa-MiniLM-L6-cos-v1 | no disponible (BERT MiniLM) | no disponible | no disponible | no disponible | Hugging Face, Keras 3 |
| zeromodels/multi-qa-mpnet-base-dot-v1 | no disponible (MPNet base) | no disponible | no disponible | no disponible | Hugging Face, Keras 3 |

Las variantes de la misma familia ZeroModels comparten el enfoque de conversion a Keras 3, pero difieren en encoder (DistilBERT, BERT MiniLM, MPNet) y en la receta de pooling y scoring (media + normalizacion frente a CLS + producto escalar). Los datos de rendimiento comparativo entre ellas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada ni en este repositorio ni, segun el autor, en el checkpoint upstream; verificar derechos de redistribucion y uso comercial antes de desplegar.
- Es un modelo exclusivamente de embeddings: no genera texto ni soporta instrucciones, tool calling ni razonamiento multi-paso.
- La longitud de entrada esta limitada a 512 tokens; textos mas largos se truncan, lo que puede degradar la recuperacion en documentos extensos.
- La paridad numerica solo se ha verificado con el backend Torch de Keras; el comportamiento con TensorFlow o JAX no esta garantizado.
- El tokenizador debe cargarse del mismo repositorio que el modelo para respetar la longitud de truncamiento de 512 tokens.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas soportados, lo que dificulta evaluar su comportamiento fuera del ingles o en dominios especializados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en recuperacion cuando los textos comparten vocabulario sin compartir significado.
- El repositorio tiene un volumen de descargas muy bajo (17) y ningun like, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeromodels/multi-qa-distilbert-cos-v1
- Checkpoint original: https://huggingface.co/sentence-transformers/multi-qa-distilbert-cos-v1
- Revision fijada del checkpoint original: https://huggingface.co/sentence-transformers/multi-qa-distilbert-cos-v1/tree/bc2339dca6eba2b116cc7c2cfa06f63e4ff87e3f
- Repositorio ZeroModels en GitHub: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
