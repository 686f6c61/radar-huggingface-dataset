# south-estonian-nlp/south-estonian-embeddings

## Resumen

South Estonian Embeddings es un modelo de embeddings de frases y pasajes publicado por el grupo south-estonian-nlp, obtenido mediante fine-tuning de MongoDB/voyage-4-nano (aproximadamente 346 millones de parametros). Convierte texto en voro, seto, mulgi, estonio e ingles en vectores de 2.048 dimensiones para tareas de similitud semantica, busqueda semantica, agrupacion tematica y recuperacion de traducciones. Su relevancia radica en que cubre el estonio meridional (voro, seto y mulgi), variedades con muy pocos recursos y practicamente ausentes en los modelos de embeddings comerciales, mientras mantiene un rendimiento alto en estonio e ingles.

El modelo se distribuye en formato safetensors dentro de la libreria sentence-transformers, con un repo de 1,4 GB y licencia Apache-2.0. Soporta dimensiones Matryoshka (2.048, 1.024, 512 y 256) y requiere el uso de prompts diferenciados para consulta y documento. Segun la model card, la version v3 supera de forma consistente a su version anterior (v2) y a Voyage 4 Nano en el benchmark especifico de estonio meridional, con una mejora de +0,76 puntos porcentuales sobre v2 en el indice compuesto primario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen 3 (base Voyage 4 Nano, fine-tuning para embeddings); embedding de 2.048 dimensiones |
| Parametros totales | 346.451.968 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventana de entrenamiento de 2.048 tokens; evaluado hasta 8.192 tokens |
| Tipos de cuantizacion | bfloat16 en pesos publicados; no se documentan otras cuantizaciones especificas |
| Idiomas soportados | vro (voro), et (estonio), en (ingles); tambien seto y mulgi en la practica |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de MongoDB/voyage-4-nano, que a su vez se construye sobre Qwen 3 de Alibaba Cloud, y se afina para producir embeddings de frases y pasajes. El entrenamiento se realizo durante 1.680 pasos con 96 pares por paso (161.280 pares en total) usando GradCache, perdida Matryoshka sobre 2.048/1.024/512/256 dimensiones, negativos duros densos en modalidad dual, negativos de consultas sin respuesta y destilacion con profesor congelado trilinguie (estonio, ingles, finlandes) para preservar la geometria de recuperacion del modelo original. Los pesos publicados corresponden a una mezcla ponderada de un 20 % del paso 1.440 y un 80 % del paso 1.680 (blend-1440-1680-20-80).

Los datos de entrenamiento proceden de periodicos, Wikipedia, ficcion, folclore, paginas web y diccionarios. Se excluyeron las fuentes solo para uso no comercial, aunque muchos textos historicos y web carecen de licencia declarada. No se distribuye ningun texto de entrenamiento en el repositorio. El modelo emplea prompts diferenciados (prompt de consulta y prompt de documento): la model card indica que debe usarse el prompt de consulta para preguntas y terminos de busqueda, y el de documento para el resto de textos, incluso al comparar dos textos del mismo tipo.

## Capacidades

- Generacion de embeddings de frases, pasajes y documentos largos (evaluado hasta 8.192 tokens) en voro, seto, mulgi, estonio e ingles.
- Busqueda semantica multilingue: permite consultar textos en estonio meridional con preguntas en estonio, ingles o la propia variedad dialectal.
- Similitud semantica entre textos, incluyendo deteccion de resumenes y oraciones verdaderas frente a falsas (NLI).
- Recuperacion de traducciones y correspondencias entre textos (bitext) hacia estonio e ingles.
- Agrupacion tematica y deduplicacion de documentos por similitud vectorial.
- Compresion de dimensiones Matryoshka a 1.024, 512 o 256 sin reentrenar.
- Compatibilidad con text-embeddings-inference y endpoints compatibles en Hugging Face.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio; es exclusivamente un modelo de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en corpus de estonio meridional: indexar periodicos, paginas web o folclore en voro, seto o mulgi y recuperar pasajes relevantes usando preguntas en estonio, ingles o dialecto, gracias a la ventana evaluada de hasta 8.192 tokens y a la mejora de 61,6 nDCG@10 en busqueda tematica.
- Recuperacion bilingue y traduccion asistida: localizar oraciones o pasajes equivalentes entre textos dialectales y sus traducciones al estonio o al ingles (97,3 R@1 en FLORES bitext), util para construir corpus paralelos.
- Sistemas de preguntas y respuestas extractivas sobre documentacion dialectal: emparejar una pregunta con su pasaje de respuesta (72,3 MRR en la prueba correspondiente) mediante un indice vectorial y un recuperador.
- Clasificacion y agrupacion tematica de archivos historicos o periodisticos: generar embeddings de documentos de 4k-8k caracteres (38,9 MRR en documentos largos) y agruparlos por tema o deduplicarlos.
- Comprension lectora multilingue en voro: usar los embeddings para seleccionar el pasaje correcto en tareas de lectura tipo Belebele (90,2 MRR), por ejemplo en herramientas educativas de lengua y cultura del estonio meridional.
- Enriquecimiento de diccionarios y tesauros: encontrar sinonimos y correspondencias entre entradas lexicas (23,1 R@100 en sinonimos) para apoyar la documentacion de variedades con pocos recursos.
- Filtrado y moderacion de contenido semantica en plataformas en estonio e ingles: comparar documentos con patrones de referencia usando dimensiones reducidas a 512 o 256 para ahorrar memoria en produccion.

## Benchmarks y rendimiento

South Estonian Benchmark 2 (medias de voro, seto y mulgi, en porcentaje):

| Prueba | v3 (este modelo) | v3 a 512 dim | v2 (anterior) | Voyage 4 Nano |
|---|---:|---:|---:|---:|
| Compuesto primario (5 familias) | 67,85 | 65,97 | 67,09 | 52,15 |
| Busqueda tematica, todas las consultas (nDCG@10) | 61,6 | 58,2 | 59,5 | 44,5 |
| Busqueda con consultas en estonio | 62,4 | 60,0 | 61,6 | 46,8 |
| Busqueda con consultas en estonio meridional | 61,0 | 57,1 | 59,5 | 42,4 |
| Busqueda con consultas en ingles | 61,4 | 57,4 | 57,5 | 44,4 |
| Pregunta a su pasaje (MRR) | 72,3 | 68,0 | 71,3 | 46,3 |
| Resumen a su pasaje (MRR) | 96,0 | 95,6 | 95,6 | 84,5 |
| Enunciado verdadero mas cercano que falso (NLI) | 87,5 | 86,9 | 87,8 | 78,7 |
| Traduccion de palabras sin cognados (R@10) | 21,9 | 21,2 | 21,2 | 6,7 |
| Sinonimos (R@100) | 23,1 | 23,5 | 21,5 | 11,8 |
| Documentos largos 1k-8k caracteres (MRR) | 39,4 | 32,7 | 30,5 | 20,6 |
| Documentos largos 4k-8k caracteres | 38,9 | 30,4 | 24,3 | 17,1 |
| FLORES bitext hacia estonio e ingles (R@1) | 97,3 | 97,2 | 97,8 | 84,6 |
| Belebele Voro, comprension lectora (MRR) | 90,2 | 87,7 | 88,6 | 83,8 |

La comparacion con bootstrap emparejado frente a v2 da +0,76 puntos porcentuales (IC del 95 % [+0,26, +1,24]), sin regresiones en las familias primarias.

Retencion en estonio e ingles (nDCG@10 x 100, deduplicado frente a lotes de entrenamiento):

| Benchmark | Idioma | v3 (este modelo) | Voyage 4 Nano (base) |
|---|---|---:|---:|
| EstQA (quick) | Estonio | 90,32 | 90,43 |
| MIRACL Hard (quick) | Ingles | 92,85 | 93,02 |
| ArguAna Hard (quick) | Ingles | 76,29 | 72,12 |
| Media de 7 tareas de recuperacion en ingles | Ingles | 75,89 | 75,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 690 MB en bfloat16 solo para los pesos (346 millones de parametros); con el runtime de sentence-transformers y el tokenizador el consumo real ronda 1-2 GB, mas la memoria del indice vectorial.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para inferencia por lotes pequenos; para indexacion masiva de alta velocidad se recomienda una RTX 4090, L4, A10G, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (con `trust_remote_code=True`), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face y la libreria south-estonian-nltk (desde la version 0.2.0).
- Latencia y throughput: no se han publicado cifras especificas; el tamano reducido del modelo y la opcion de truncar dimensiones a 256-512 permiten despliegues de baja latencia en CPU y GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark 2 (compuesto) | Busqueda EstQA | Licencia |
|---|---:|---|---:|---:|---|
| South Estonian Embeddings v3 | 346 M | 2.048 (evaluado 8.192) | 67,85 | 90,32 | Apache-2.0 |
| Voyage 4 Nano (base) | 346 M | 2.048 | 52,15 | 90,43 | Apache-2.0 |
| South Estonian Embeddings v2 | 346 M | 2.048 | 67,09 | no disponible | Apache-2.0 |
| Voyage 4 Large | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card senala que Voyage 4 Large sigue siendo mas fuerte en busqueda tematica de documentos largos puro estonio-estonio o ingles-ingles debido al tamano del modelo. Los datos de parametros y contexto de Voyage 4 Large no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Las busquedas reales pueden mostrar una ventaja menor que la de los benchmarks: la mayoria de las preguntas, resumenes y enunciados de Benchmark 2 fueron escritos por un modelo de lenguaje y el checkpoint final se selecciono usando estas evaluaciones.
- Las palabras sueltas funcionan mucho peor que las frases o los pares palabra + glosa (21,9 % R@10 en no cognados; los falsos amigos siguen siendo dificiles con un 11,6 %).
- Entrenado con ventana de 2.048 tokens y evaluado hasta 8.192; los documentos muy largos deben dividirse en pasajes.
- Tartu, Lutsi, Leivu y Kraasna no se evaluaron directamente en Benchmark 2.
- No mezclar los vectores de este modelo con los de Voyage 4: hay que reindexar los textos.
- Riesgo de alucinacion no aplica directamente por ser un modelo de embeddings, pero si el riesgo de recuperar documentos semanticamente proximos pero incorrectos en tareas de QA.
- Muchos textos historicos y web de entrenamiento carecen de licencia declarada, aunque se excluyeron fuentes solo para uso no comercial; los pesos se publican bajo Apache-2.0 como el modelo base.
- Requiere descargar codigo remoto (`trust_remote_code=True`) con sentence-transformers y usar los prompts de consulta y documento de forma consistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-embeddings
- Modelo base Voyage 4 Nano: https://huggingface.co/MongoDB/voyage-4-nano
- Libreria South Estonian NLTK: https://github.com/south-estonian-nlp/south-estonian-nltk
- Repositorio del autor: https://huggingface.co/south-estonian-nlp
