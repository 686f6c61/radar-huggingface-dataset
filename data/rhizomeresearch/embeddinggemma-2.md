# RhizomeResearch/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodales desarrollado originalmente por Google que proyecta texto, imagenes, audio y video en un espacio vectorial compartido de 768 dimensiones. Esta ficha cubre la conversion no oficial publicada por RhizomeResearch bajo el identificador `RhizomeResearch/embeddinggemma-2`, que reempaqueta los pesos originales de `google/embeddinggemma-2` en el formato de parametros JAX/Equinox empleado por la libreria Meristax.

La relevancia de esta publicacion es fundamentalmente de interoperabilidad: permite ejecutar el modelo en el ecosistema JAX en lugar de frameworks de inferencia convencionales, manteniendo los pesos en safetensors y verificando la integridad de cada fichero mediante SHA-256. La validacion reportada por el autor situa la desviacion maxima respecto a la implementacion upstream en 0,00247 de error absoluto, lo que indica una fidelidad numerica alta.

El modelo se distribuye en tres subcarpetas independientes (texto, vision y audio) que suman aproximadamente 1,5 GB. La ventana de contexto del componente de texto alcanza 8192 tokens y admite hasta 1120 soft tokens por imagen y 32 fotogramas por video. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torres de vision y audio; backbone de texto con proyeccion a espacio compartido |
| Parametros totales | no disponible (pesos: 542,1 MB texto + 335,5 MB vision + 611,3 MB audio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de EmbeddingGemma 2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Dimension del embedding | 768 |
| Modalidades | texto, imagen, audio, video |
| Soft tokens por imagen | 70, 140, 280, 560 o 1120 (seleccionable) |
| Fotogramas por video | hasta 32 (a 1 fps) |
| Audio | 16 kHz, mel de 128 bandas, FFT 512, hop 160, maximo 480000 muestras |
| Libreria | meristax (JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de texto que integra las modalidades solicitadas mediante marcadores especiales de modalidad (tokens de imagen, audio y video con identificadores dedicados) con dos torres independientes especializadas. La torre de vision opera con parches de 16 pixeles y un kernel de pooling de tamano 3, mientras que la torre de audio procesa espectrogramas mel con ventana FFT de 512 y hop de 160 sobre senal a 16 kHz. La salida de todas las ramas se proyecta a un unico espacio de 768 dimensiones, lo que habilita busqueda cruzada entre modalidades.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, existencia de RLHF o DPO) no estan disponibles en la informacion proporcionada. La unica innovacion tecnica documentada es el mecanismo de soft tokens configurable por imagen, que permite al consumidor intercambiar calidad por coste computacional seleccionando entre 70 y 1120 tokens por imagen. La conversion a Meristax reescribe los pesos al layout de parametros de Equinox y valida cada salida contra la implementacion upstream con un error absoluto maximo de 0,00247 y medio de 0,000532.

## Capacidades

- Generacion de embeddings de texto de 768 dimensiones para recuperacion, similitud semantica y clustering.
- Embeddings de imagen en el mismo espacio vectorial que el texto, habilitando busqueda texto-a-imagen e imagen-a-imagen.
- Embeddings de audio (voz y bandas sonoras) alineados con las demas modalidades.
- Embeddings de video a partir de hasta 32 fotogramas muestreados a 1 fps.
- Soporte de tareas de retrieval mediante el parametro `task="Retrieval"` en la funcion de preprocesado.
- Procesamiento multimodal conjunto: el backbone de texto puede combinar las modalidades solicitadas en una sola pasada.
- Ejecucion en JAX con soporte de `jax.vmap` para procesamiento por lotes.
- Carga selectiva de submodelos (solo texto, o texto mas vision, o texto mas audio) para reducir requisitos.
- No soporta tool calling, function calling ni razonamiento agente: es un modelo de extraccion de caracteristicas, no generativo.

## Casos de uso

- Busqueda semantica multimodal en bases de conocimiento: indexar documentos de texto, imagenes y clips de audio en un unico indice vectorial de 768 dimensiones y consultar con cualquiera de las modalidades, gracias al espacio compartido.
- Recomendacion de contenido audiovisual: generar embeddings de trailers (video a 32 fotogramas) y de descripciones textuales para calcular similitud y sugerir contenido relacionado.
- Moderacion y deduplicacion de medios: comparar imagenes o audios entrantes contra un catalogo de referencia mediante distancia coseno para detectar duplicados o contenido ya conocido.
- Recuperacion aumentada (RAG) sobre corpus heterogeneos: combinar fragmentos de texto con figuras y transcripciones de audio en la misma base vectorial, simplificando la infraestructura de recuperacion.
- Analisis de accesibilidad: alinear descripciones textuales con pistas de audio y fotogramas de video para verificar coherencia entre subtitulos y contenido visual.
- Clasificacion y clustering zero-shot de medios: usar los embeddings como caracteristicas de entrada para clasificadores ligeros o algoritmos de agrupamiento sin reentrenar el modelo.
- Investigacion en representaciones multimodales: al ser una implementacion JAX/Equinox verificada numericamente, sirve como base para experimentos de interpretabilidad o fine-tuning en el ecosistema JAX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la fidelidad de la conversion: error absoluto maximo de 0,00247 y error absoluto medio de 0,000532 respecto a la implementacion upstream de Google.

## Requisitos de hardware

- VRAM estimada: los pesos suman aproximadamente 1,5 GB en precision original; la inferencia completa (texto + vision + audio) requiere holgadamente entre 3 y 4 GB de VRAM contando activaciones intermedias.
- Carga selectiva: solo texto ocupa unos 542 MB de pesos, lo que permite ejecucion en GPU de gama baja o incluso CPU con memoria suficiente.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para el modelo completo; A100 o H100 no son necesarias pero aceleran el procesamiento por lotes con `jax.vmap`.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti o superiores.
- Despliegue: la libreria meristax sobre JAX; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el autor recomienda instalar `meristax[multimodal]` para el preprocesado de imagenes y audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| EmbeddingGemma 2 (esta conversion) | no disponible (1,5 GB de pesos) | 8192 tokens | texto, imagen, audio, video | Apache 2.0 | safetensors JAX |
| google/embeddinggemma-2 (upstream) | no disponible | 8192 tokens | texto, imagen, audio, video | Apache 2.0 | no disponible |
| CLIP (variantes) | ~150-400 M | 77 tokens | texto, imagen | MIT / otras | PyTorch, safetensors |
| SigLIP | ~400 M | 64 tokens | texto, imagen | Apache 2.0 | PyTorch, safetensors |

La comparativa con CLIP y SigLIP es orientativa: ambos son modelos de alineacion texto-imagen sin soporte nativo de audio ni video, por lo que EmbeddingGemma 2 cubre un espectro de modalidades mas amplio. No se dispone de datos de rendimiento comparativo en benchmarks para establecer una jerarquia cuantitativa.

## Limitaciones y advertencias

- Es una conversion no oficial: no cuenta con el respaldo de Google y el autor lo declara explicitamente; la calidad depende de la fidelidad de la conversion, validada con error maximo de 0,00247.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su unica salida son vectores de 768 dimensiones.
- Idiomas soportados no documentados: se desconoce la cobertura linguistica real del backbone de texto.
- Sesgos: no hay informacion sobre sesgos conocidos en la model card; al heredar los pesos upstream, arrastra los sesgos de los datos de entrenamiento originales de EmbeddingGemma 2, no documentados aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios alejados de la distribucion de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los terminos pueden cambiar upstream; el autor recomienda verificar la version vigente en el enlace a la licencia de Gemma.
- Dependencia de la libreria meristax: no hay rutas de despliegue estandar (vLLM, TGI, Ollama); la integracion en produccion exige adoptar JAX/Equinox.
- Procesamiento unbatched por diseno: el modelo recibe un ejemplo por llamada y requiere `jax.vmap` para lotes, lo que anade complejidad operativa.
- Fecha de publicacion en el futuro respecto a la mayoria de referencias (diciembre de 2026): verificar disponibilidad y vigencia antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/embeddinggemma-2
- Modelo upstream: https://huggingface.co/google/embeddinggemma-2
- Paper: https://arxiv.org/abs/2610.37364
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Gemma: https://ai.google.dev/gemma/docs/gemma_4_license
