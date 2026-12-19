# NeuroPlato/neuroplato-mouse-sensorium2022

## Resumen

NeuroPlato Mouse Sensorium 2022 es un decodificador de actividad neuronal para corteza visual primaria (V1) de raton, desarrollado por NeuroPlato. El modelo recibe la actividad de miles de neuronas registrada mediante imagen de calcio de dos fotones y la proyecta a un espacio de embeddings compartido con imagenes, lo que permite identificar que imagen estaba viendo el animal entre 100 candidatas. Resuelve un problema clasico de neurociencia: la decodificacion cerebral a partir de respuestas neuronales ruidosas y de alta dimension.

El modelo tiene 76.634.375 parametros en pesos completos y se distribuye en formato safetensors con licencia Apache 2.0. No es un modelo de lenguaje: su pipeline es `feature-extraction` y su libreria es `neuroplato`, orientada a investigacion en neurociencia. Su relevancia actual radica en que supera de forma clara a las lineas base habituales (regresion ridge sobre caracteristicas de redes profundas, decodificadores contrastivos, arquitecturas tipo POYO+) en el benchmark oficial Sensorium 2022, con un 92,2 % de top-1 promediando repeticiones y un 65,0 % en un solo ensayo.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face y en la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador neuronal; la model card no detalla la arquitectura interna) |
| Parametros totales | 76.634.375 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada variable segun numero de neuronas y presentaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del decodificador. Se sabe que el modelo mapea las respuestas neuronales de un raton a un espacio compartido con imagenes y selecciona la imagen mas cercana entre 100 candidatas. El pipeline incluye un paso de estandarizacion por raton (`standardize`) que convierte presentaciones x neuronas en imagenes x neuronas, seguido de un paso de embedding (`embed`) que produce la representacion de la actividad cerebral.

El entrenamiento se realizo sobre el conjunto de datos Sensorium 2022, con grabaciones de cuatro ratones (identificadores 21067-10-18, 22846-10-16, 23343-5-17 y 23656-14-22). La model card indica que todas las comparativas usan las mismas imagenes y respuestas de entrenamiento y el mismo conjunto de 100 imagenes de test. No se especifica el numero de tokens ni la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). Tres ejecuciones de entrenamiento con semillas distintas produjeron 92,2 %, 91,5 % y 93,5 % de top-1 promediado; el checkpoint publicado corresponde a la primera.

## Capacidades

- Decodificacion de imagenes a partir de actividad de calcio en V1 de raton: identifica la imagen vista entre 100 candidatas.
- Extraccion de embeddings de actividad cerebral en un espacio compartido con imagenes.
- Estandarizacion de respuestas neuronales por raton para normalizar la entrada.
- Evaluacion en dos regimenes: promediando repeticiones de la misma imagen y en un solo ensayo (single trial).
- Generalizacion limitada a un raton no visto en entrenamiento (raton 23964): 59 % top-1 promediado y 28,6 % en single trial sin actualizar pesos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de vision, audio ni thinking mode.

## Casos de uso

- Decodificacion de imagenes en experimentos de neurociencia: el modelo permite inferir que estimulo visual estaba viendo un raton a partir de la actividad de V1 registrada con imagen de calcio, con un 92,2 % de top-1 promediando repeticiones.
- Analisis de representaciones neuronales: los embeddings de actividad cerebral permiten comparar representaciones entre ratones, condiciones experimentales o sesiones, al proyectar la actividad a un espacio compartido con imagenes.
- Validacion de pipelines de registro: sirve como referencia para comprobar la calidad de grabaciones de imagen de calcio, ya que una caida en el top-1 puede indicar problemas de registro o de segmentacion de neuronas.
- Investigacion sobre generalizacion entre individuos: el modelo permite estudiar hasta que punto un decodificador entrenado en cuatro ratones transfiere a un quinto animal no visto (59 % top-1 promediado), lo que es util para disenar estudios con menos datos por animal.
- Reproduccion de resultados publicados: el script `examples/05_mouse_sensorium2022.py` reproduce la tabla por raton de la model card (87 / 91 / 95 / 96, media 92,25 %), lo que facilita la verificacion independiente.
- Comparacion de metodos de decodificacion: el modelo sirve como linea base fuerte frente a regresion ridge, decodificadores contrastivos y arquitecturas tipo POYO+ en el benchmark Sensorium 2022.
- Estudio de decodificacion en single trial: con un 65,0 % de top-1 en un solo ensayo, es adecuado para escenarios donde no se pueden promediar repeticiones de la misma imagen.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card. Tarea: identificacion de imagen a partir de imagen de calcio en V1 de raton (1 entre 100), conjunto Sensorium 2022, split test. Los valores son la media de 4 ratones.

| Metodo | Top-1 promediado | Top-1 single trial |
|---|---:|---:|
| NeuroPlato (este modelo) | 92,2 % | 65,0 % |
| Ridge regression → caracteristicas de imagen NeuroPlato | 85,0 % | 53,7 % |
| Decodificador MLP contrastivo → caracteristicas de imagen NeuroPlato | 79,4 % | 43,9 % |
| Ridge regression → AlexNet conv3 | 69,8 % | 49,0 % |
| Ridge regression → CORnet-S V1 | 56,8 % | 38,6 % |
| Ridge regression → ResNet-50 layer 3 | 37,0 % | 21,8 % |
| Arquitectura POYO+ entrenada desde cero | 19,1 % | 30,3 % |
| Ridge regression → embedding CLIP ViT-H/14 | 7,3 % | 5,9 % |
| Azar | 1,0 % | 1,0 % |

Resultados por raton (top-1 promediado, top-5 y single trial):

| Raton (grabacion) | Top-1 NeuroPlato | Top-5 | Single trial | Top-1 ridge |
|---|---:|---:|---:|---:|
| 21067-10-18 | 87 % | 99 % | 57,9 % | 72 % |
| 22846-10-16 | 91 % | 99 % | 64,6 % | 92 % |
| 23343-5-17 | 95 % | 99 % | 60,9 % | 90 % |
| 23656-14-22 | 96 % | 99 % | 76,7 % | 86 % |
| Media | 92,2 % | 99,0 % | 65,0 % | 85,0 % |

Datos adicionales de la model card:

- Top-5 promediado: 99,0 % (azar 5 %).
- Raton no visto (23964), sin actualizar pesos: 59 % top-1 promediado y 28,6 % single trial; una regresion ridge ajustada con los datos de entrenamiento de ese raton alcanza el 85 %.
- Los modelos de codificacion (encoding) estilo Sensorium alcanzan 99,0 % promediado y 82,3 % single trial en el mismo test, pero requieren un codificador entrenado por raton y no producen embeddings de la actividad cerebral.
- OmniMouse no se incluye en la comparativa de Sensorium 2022 porque sus datos de preentrenamiento incluyen las respuestas de test; en el dataset MTSD (100 imagenes), un decodificador sobre el nucleo congelado de OmniMouse alcanza 32,4 % top-1 frente al 42,6 % de un decodificador NeuroPlato entrenado en MTSD (no este checkpoint).
- Las metricas del model-index figuran como no verificadas (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 76,6 millones de parametros y un repositorio de 0,3 GB, el modelo es pequeno en terminos de pesos; la memoria real dependera del numero de neuronas y presentaciones procesadas por lotes.
- GPU recomendadas: no disponible. El quickstart usa `device="cuda"`, por lo que se espera una GPU con CUDA; no se especifica modelo minimo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: libreria `neuroplato` (instalacion con `python -m pip install ".[vision]"`), script `examples/05_mouse_sensorium2022.py` y API de Python (`MouseCalciumDecoder.from_pretrained`, `standardize`, `embed`, `identify`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Top-1 promediado (Sensorium 2022) | Top-1 single trial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NeuroPlato Mouse Sensorium 2022 | 76.634.375 | no disponible | 92,2 % | 65,0 % | Apache 2.0 | Hugging Face |
| Ridge regression → caracteristicas NeuroPlato | no disponible | no aplica | 85,0 % | 53,7 % | no disponible | linea base de la model card |
| Decodificador MLP contrastivo → caracteristicas NeuroPlato | no disponible | no aplica | 79,4 % | 43,9 % | no disponible | linea base de la model card |
| Ridge regression → AlexNet conv3 | no disponible | no aplica | 69,8 % | 49,0 % | no disponible | linea base de la model card |
| POYO+ entrenado desde cero | no disponible | no disponible | 19,1 % | 30,3 % | no disponible | pesos preentrenados no publicos segun la model card |
| OmniMouse | no disponible | no disponible | no comparable (fuga de datos de test) | no comparable | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero la identificacion puede ser erronea; el rendimiento baja del 92,2 % al 65,0 % en single trial.
- Generalizacion entre animales: en un raton no visto (23964) el top-1 cae al 59 % promediado y al 28,6 % en single trial; para un animal nuevo, ajustar un decodificador con sus propios datos (85 % con ridge) sigue siendo mejor opcion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso de licencia habituales; no se indican restricciones adicionales.
- Caveats para produccion: las metricas del model-index estan marcadas como no verificadas; el modelo depende de la disponibilidad de los datos Sensorium 2022 (descarga desde GIN) y de la libreria `neuroplato`; no se documentan cuantizaciones ni requisitos de hardware; el checkpoint corresponde a una de tres ejecuciones con semillas distintas (92,2 %, 91,5 % y 93,5 %), por lo que existe variabilidad entre entrenamientos.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-mouse-sensorium2022
- Paper (arXiv 2612.24909): https://arxiv.org/abs/2612.24909
- Paper de referencia (arXiv 2206.08666): https://arxiv.org/abs/2206.08666
- Pagina del proyecto: https://neuroplato.github.io
- Codigo en GitHub: https://github.com/NeuroPlato/NeuroPlato
- Dataset Sensorium 2022: https://gin.g-node.org/cajal/Sensorium2022
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
