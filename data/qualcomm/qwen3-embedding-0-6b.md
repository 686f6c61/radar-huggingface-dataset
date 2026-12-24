# qualcomm/Qwen3-Embedding-0.6B

## Resumen
Qwen3-Embedding-0.6B es un modelo de embeddings de 0,6 mil millones de parametros desarrollado originalmente por el equipo Qwen, en este caso distribuido por qualcomm como exportacion optimizada para dispositivos Qualcomm. Genera representaciones vectoriales de 1024 dimensiones pensadas para recuperacion de informacion, similitud semantica y clasificacion de texto. El modelo tiene 28 capas, 16 cabezas de atencion (8 cabezas KV con atencion agrupada por consultas, GQA) y 128 dimensiones por cabeza.

La relevancia de este repositorio concreto reside en que no es el checkpoint original de Qwen, sino una exportacion preparada para ejecucion en dispositivo con la libreria Qualcomm AI Hub Models y el runtime GenieX sobre llama.cpp. Ofrece pesos pre-exportados en cuantizacion q8_0, compatibles con una lista amplia de chipsets Snapdragon, y permite reexportar con pesos personalizados, formas de entrada propias o configuraciones de dispositivo distintas.

Es una opcion interesante para desarrolladores que necesitan indexacion semantica local en moviles, PCs con Snapdragon o dispositivos Dragonwing sin depender de un servicio en la nube, con un coste de memoria reducido gracias a los 0,6B de parametros y cuantizacion de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (28 capas, 16 cabezas de atencion, 8 cabezas KV con GQA, dimension de cabeza 128) |
| Parametros totales | 0,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 y 4096 tokens reportados en las metricas de rendimiento |
| Tipos de cuantizacion | q8_0 (GENIEX_LLAMACPP) |
| Idiomas soportados | Mas de 100 idiomas naturales y de programacion, con recuperacion multilingue, entre idiomas y de codigo, segun la model card original |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (q8_0) y assets PyTorch/Qualcomm AI Hub |
| Dimension del embedding | 1024 |
| Estrategia de pooling | Last-token pooling con normalizacion L2 |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 28 capas con 16 cabezas de atencion, 8 cabezas KV mediante atencion agrupada por consultas (GQA) y dimension de cabeza 128. Produce embeddings de 1024 dimensiones aplicando pooling sobre el ultimo token y normalizacion L2, un esquema habitual en modelos de embeddings basados en LLM que permite reutilizar el backbone de un modelo causal para tareas de representacion.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni de innovaciones especificas del entrenamiento. La model card original citada en el repositorio (Qwen/Qwen3-Embedding-0.6B) y el articulo arXiv:2506.05176 son la referencia para esos detalles, pero no se recogen en la informacion disponible. En este repositorio, el trabajo de qualcomm consiste en compilar y perfilar el modelo con Qualcomm AI Hub Models para su ejecucion en hardware Qualcomm.

## Capacidades
- Generacion de embeddings de texto de 1024 dimensiones para recuperacion y similitud semantica.
- Recuperacion de informacion multilingue y entre idiomas (mas de 100 idiomas naturales y de programacion, segun la model card original).
- Recuperacion de codigo y consultas sobre codigo.
- Clasificacion de texto y clustering a partir de los vectores producidos.
- Tareas de similitud semantica y ranking de fragmentos.
- Ejecucion en dispositivo en moviles, PCs y plataformas Qualcomm mediante GenieX y llama.cpp.
- Exportacion con configuraciones personalizadas (pesos, formas de entrada, dispositivo y runtime) usando la libreria Qualcomm AI Hub Models.
- No dispone, en la informacion disponible, de capacidades de generacion de texto, tool calling, vision o modo de razonamiento.

## Casos de uso
- Busqueda semantica local en aplicaciones moviles: el modelo genera embeddings de 1024 dimensiones en el dispositivo, lo que permite indexar y consultar documentos del usuario sin subir datos a la nube; su tamano de 0,6B en q8_0 cabe en el presupuesto de memoria de un telefono de gama alta.
- Recomendacion de contenido en apps offline: se precalculan embeddings de articulos o productos y se compara la similitud coseno frente al vector de la consulta del usuario, con latencia de decenas de miles de tokens por segundo en Snapdragon X2 Elite a contexto 512.
- Clasificacion y enrutado de tickets de soporte en el propio terminal del agente: se obtienen vectores de los mensajes y se clasifican frente a prototipos por categoria, evitando enviar texto sensible a un servidor.
- Agrupacion de documentos (clustering) en herramientas de escritorio: se generan embeddings por lotes en un PC con Snapdragon X Elite o X2 Elite para organizar correos, notas o ficheros locales por tematica.
- Recuperacion aumentada en asistentes de codigo locales: el modelo soporta recuperacion de codigo y de consultas sobre codigo en mas de 100 lenguajes, lo que facilita indexar repositorios en el dispositivo de desarrollo.
- Deduplicacion y deteccion de contenido casi identico en pipelines de datos: la comparacion de embeddings normalizados en L2 permite detectar duplicados semanticos sin ejecutar modelos generativos.
- Busqueda entre idiomas en aplicaciones de viaje o documentacion tecnica: el soporte multilingue y entre idiomas permite consultar en un idioma y recuperar fragmentos en otro con el mismo espacio vectorial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de rendimiento de inferencia en dispositivo (tokens por segundo de prefill, ya que un embedding se produce en una sola pasada de prompt), con el runtime GENIEX_LLAMACPP y cuantizacion q8_0. Algunos valores representativos:

| Chipset | Contexto | Velocidad reportada (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 512 | 50,6 a 85,1 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 4096 | 14,4 a 36,0 |
| Snapdragon 8 Elite For Galaxy Mobile | 512 | 52,4 a 66,3 |
| Snapdragon 8 Elite For Galaxy Mobile | 4096 | 12,7 a 35,0 |
| Snapdragon X2 Elite | 512 | 85,8 a 117,3 |
| Snapdragon X2 Elite | 4096 | 40,4 a 51,9 |
| Snapdragon X Elite | 512 | 50,3 a 69,1 |
| Snapdragon X Elite | 4096 | 19,8 a 28,0 |
| Dragonwing IQ-8275 | 512 | 6,6 a 14,6 |

La model card lista varias filas por chipset y contexto sin especificar que configuración o repetición corresponde a cada una, por lo que se presenta el rango observado.

## Requisitos de hardware
- VRAM/RAM estimada: alrededor de 0,6 GB en q8_0 para los pesos, mas el espacio de activaciones y KV segun la longitud de contexto; con contexto 4096 el consumo crece respecto a 512.
- Hardware objetivo principal: chipsets Qualcomm Snapdragon 8 Elite, Snapdragon 8 Elite Gen 5, Snapdragon X Elite, Snapdragon X2 Elite y Dragonwing IQ-8275, ejecutados con GenieX sobre llama.cpp.
- GPU de consumo: no hay datos de ejecucion en GPU Nvidia en la informacion disponible; por tamano, un modelo de 0,6B en q8_0 cabe en cualquier GPU de consumo moderna y en CPU, pero la exportacion de este repositorio esta orientada a hardware Qualcomm.
- Opciones de despliegue: GenieX (quickstart oficial de Qualcomm AI Hub), llama.cpp (runtime GENIEX_LLAMACPP), Qualcomm AI Hub Models para compilar y exportar con configuraciones personalizadas, y Qualcomm AI Hub Workbench para perfilar en dispositivo alojado.
- Rendimiento: segun la tabla anterior, entre 6,6 y 117,3 tokens por segundo de prefill a contexto 512, y entre 12,7 y 51,9 a contexto 4096, dependiendo del chipset.
- Memoria de almacenamiento: el fichero GGUF q8_0 esta publicado en el repositorio de Qwen (Qwen3-Embedding-0.6B-GGUF).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B (este repositorio, qualcomm) | 0,6B | 512 y 4096 en metricas | Embeddings, exportado para dispositivos Qualcomm | Apache-2.0 | Hugging Face y Qualcomm AI Hub |
| Qwen3-Embedding-0.6B (original, Qwen) | 0,6B | no disponible en la informacion | Embeddings | Apache-2.0 | Hugging Face |
| Otros modelos de embeddings de ~0,5B | no disponible | no disponible | Embeddings | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables alternativos, por lo que la comparativa se limita a la version original del mismo modelo.

## Limitaciones y advertencias
- Es un modelo de embeddings, no un modelo generativo: aunque la etiqueta de pipeline en Hugging Face es text-generation, su funcion es producir vectores; no debe usarse para generar texto.
- Los datos de idiomas, entrenamiento y evaluacion de calidad provienen de la model card original de Qwen; este repositorio no aporta evaluaciones de precision propias.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperaciones erroneas por similitud semantica en dominios muy especializados; conviene validar con conjuntos propios.
- La longitud de contexto efectiva esta acotada por las configuraciones exportadas (512 y 4096 en las metricas); textos mas largos deben trocearse.
- Las metricas de rendimiento publicadas corresponden a dispositivos Qualcomm concretos y al runtime GENIEX_LLAMACPP; en otros entornos el rendimiento puede diferir.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los componentes de terceros (llama.cpp, GenieX, Qualcomm AI Hub Models) y de los terminos de uso de Qualcomm AI Hub.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 16 de diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- No hay informacion sobre sesgos especificos del modelo en la documentacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/qualcomm/Qwen3-Embedding-0.6B
- Modelo original: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Pesos GGUF: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF/resolve/main/Qwen3-Embedding-0.6B-Q8_0.gguf
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/qwen3_embedding_0_6b
- Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen3_embedding_0_6b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Articulo arXiv: https://arxiv.org/abs/2506.05176
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
