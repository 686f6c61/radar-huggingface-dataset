# strangelab/siglip2-base-patch16-naflex-vision-fp16

## Resumen

SigLIP 2 NaFlex Base vision FP16 es un checkpoint derivado de `google/siglip2-base-patch16-naflex` que conserva unicamente el codificador de imagen del modelo original, descartando el codificador de texto. Lo publica Strange Lab bajo licencia Apache 2.0 y esta pensado para indexacion y busqueda de imagenes mediante embeddings vectoriales de 768 dimensiones. El modelo resuelve el problema del coste de despliegue: frente a los 1.501 MB del checkpoint conjunto de Google, este paquete pesa 185,9 MB, un 87,6 % menos, manteniendo identicos resultados de recuperacion en Flickr8k cuando se ejecuta en FP32.

La arquitectura es un vision transformer SigLIP 2 con atencion NaFlex (procesamiento de parches con preservacion de relacion de aspecto y hasta 256 parches por imagen por defecto). Los pesos se almacenan en FP16 pero la model card recomienda cargarlos y ejecutar la inferencia en FP32 para reproducir con exactitud los vectores del modelo original. Con 92.930.304 parametros, es un modelo pequeno y ligero, adecuado para pipelines de recuperacion de imagenes a gran escala.

Su relevancia actual radica en que permite reutilizar indices de embeddings ya generados con el codificador de texto original de Google sin necesidad de descargar el modelo conjunto completo. Es una pieza de infraestructura para sistemas de busqueda visual, deduplicacion de imagenes y clasificacion por similitud, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer SigLIP 2 con atencion NaFlex (parches flexibles) |
| Parametros totales | 92.930.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, hasta 256 parches por imagen por defecto) |
| Tipos de cuantizacion | pesos almacenados en FP16; inferencia recomendada en FP32 |
| Idiomas soportados | no disponible (el componente de texto se ha eliminado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 (pooler_output normalizado) |
| Tamano del repo | 0,2 GB (pesos: 185,9 MB) |
| Modelo base | google/siglip2-base-patch16-naflex |

## Arquitectura y entrenamiento

El modelo es el codificador de imagen de SigLIP 2, un vision transformer que procesa la imagen dividiendola en parches y aplicando atencion con un esquema NaFlex que preserva la relacion de aspecto original y admite un numero variable de parches (hasta 256 por defecto). La salida es un vector pooled de 768 dimensiones por imagen, normalizable para comparacion por similitud coseno.

Strange Lab no ha reentrenado el modelo: ha tomado el checkpoint de Google, ha eliminado el codificador de texto y ha redondeado los pesos de vision de FP32 a FP16. No hay datos publicados sobre el dataset de entrenamiento original dentro de la informacion disponible; el paper de SigLIP 2 (arXiv:2502.14786) es la referencia para los detalles de preentrenamiento, aunque esta ficha no los reproduce. La innovacion practica del checkpoint es la reduccion de tamano manteniendo equivalencia numerica en recuperacion cuando se opera en FP32.

## Capacidades

- Extraccion de embeddings de imagen (un vector de 768 dimensiones por imagen).
- Recuperacion imagen-texto e texto-imagen cuando se combina con embeddings de texto compatibles del modelo original de Google.
- Busqueda de imagenes similares por similitud coseno.
- Indexacion de grandes colecciones de imagenes para motores de busqueda vectorial.
- Comparacion de una imagen nueva contra un indice de embeddings ya almacenados generados con el codificador de texto original.
- Procesamiento con preservacion de relacion de aspecto mediante atencion NaFlex.
- No incluye generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.
- No incluye capacidades multilingues propias (el codificador de texto se ha eliminado).

## Casos de uso

- Busqueda visual en catalogos de producto: se indexan las imagenes del catalogo con este codificador y se consultan con embeddings de texto generados por el codificador de Google, permitiendo busquedas del tipo "zapatilla roja" sobre un indice ya construido sin reindexar.
- Deduplicacion de imagenes: se calculan embeddings de un corpus y se agrupan por similitud coseno para eliminar duplicados o near-duplicates en pipelines de datos de entrenamiento.
- Moderacion y clasificacion por similitud: se comparan imagenes entrantes contra un conjunto de referencia de imagenes etiquetadas para asignar categorias por vecino mas cercano.
- Recomendacion visual: dado un historial de imagenes vistas, se recuperan elementos visualmente similares del catalogo usando el indice de embeddings.
- Construccion de indices para RAG multimodal: se precalculan embeddings de imagenes de documentacion y se combinan con embeddings de texto para responder consultas sobre material grafico.
- Deteccion de contenido duplicado en plataformas UGC: se indexan las subidas y se comparan contra la base existente para identificar reenvios o variaciones.
- Evaluacion de calidad de datasets de vision: se mide la diversidad y la redundancia de un conjunto de imagenes mediante la distribucion de sus embeddings.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre Flickr8k test (1.000 imagenes y 5.000 captions, split `test`, revision `56f58c9`), con computo en FP32 y comparacion contra los embeddings de texto originales de Google:

| Pesos y aritmetica | I2T R@1 | I2T R@5 | I2T R@10 | T2I R@1 | T2I R@5 | T2I R@10 |
|---|---:|---:|---:|---:|---:|---:|
| Google FP32, aritmetica FP32 | 87,4 % | 98,3 % | 99,7 % | 74,56 % | 93,68 % | 97,22 % |
| Este modelo, aritmetica FP32 | 87,4 % | 98,3 % | 99,7 % | 74,56 % | 93,68 % | 97,20 % |
| Este modelo, aritmetica FP16 | 87,1 % | 98,3 % | 99,7 % | 74,56 % | 93,68 % | 97,22 % |

El autor senala que la aritmetica FP32 produce los vectores pooled mas cercanos al modelo original de Google. Los resultados no estan verificados de forma independiente (`verified: false` en el model-index).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 y en torno a 0,4-0,5 GB en FP32 para los pesos; el consumo real depende del tamano del lote y del numero de parches por imagen.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4, T4 y RTX 4090 son sobredimensionadas para este modelo y utiles solo por paralelismo de lotes.
- Cabe en GPU de consumo: si, en cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1660 y superiores) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` con `AutoImageProcessor` y `Siglip2VisionModel` (probado con Transformers 5.23.0 y 4.57.6); integrable en pipelines propios de indexacion; el plugin FiftyOne SigLIP probado solo acepta nombres de modelo registrados, por lo que hay que usar la ruta de Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que una instalacion limpia en CPU obtuvo similitudes cosenas de 0,819 y 0,431 en su ejemplo de tres imagenes, sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / parches | Recuperacion Flickr8k (I2T R@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/siglip2-base-patch16-naflex-vision-fp16 | 92,9 M | hasta 256 parches | 87,4 % | apache-2.0 | Hugging Face |
| google/siglip2-base-patch16-naflex (conjunto) | no disponible en la informacion | hasta 256 parches | 87,4 % | no disponible en la informacion | Hugging Face |
| strangelab/siglip2-base-patch16-naflex-fp16-storage (ambos codificadores) | no disponible en la informacion | hasta 256 parches | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita a los checkpoints citados en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene el codificador de imagen: no puede generar embeddings de texto por si mismo. Para consultas de texto nuevas hace falta el codificador de texto original de Google o el checkpoint conjunto de Strange Lab.
- Los resultados de recuperacion dependen de que los embeddings de texto procedan del codificador original de Google; mezclar codificadores distintos invalida la comparacion.
- La aritmetica FP16 reduce ligeramente la recall imagen-texto a 1 (87,1 % frente a 87,4 %); se recomienda FP32 para maxima fidelidad.
- El autor no ha verificado de forma independiente los benchmarks (`verified: false`).
- No hay informacion sobre sesgos del dataset de preentrenamiento original en la informacion disponible.
- Riesgo de falsos positivos en recuperacion por similitud cosena en dominios visualmente homogeneos; requiere umbrales calibrados por caso de uso.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base de Google y del paper asociado.
- El plugin FiftyOne probado no acepta este Hub ID directamente; hay que usar la ruta de Transformers para producir embeddings.
- No es un modelo generativo: no debe emplearse para captioning, VQA ni tareas que requieran decodificacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/siglip2-base-patch16-naflex-vision-fp16
- Checkpoint conjunto (ambos codificadores): https://huggingface.co/strangelab/siglip2-base-patch16-naflex-fp16-storage
- Modelo base de Google: https://huggingface.co/google/siglip2-base-patch16-naflex
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Documentacion de Transformers para SigLIP 2: https://huggingface.co/docs/transformers/model_doc/siglip2
- Dataset Flickr8k: https://huggingface.co/datasets/jxie/flickr8k
- Plugin FiftyOne SigLIP probado: https://github.com/harpreetsahota204/siglip2
- Imagenes de ejemplo (torchvision): https://github.com/pytorch/vision/tree/4174d08e42fb04453a373a1208bb086913347adf/gallery/assets
