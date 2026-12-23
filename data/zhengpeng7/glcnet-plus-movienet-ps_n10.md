# ZhengPeng7/GLCNet-Plus-MovieNet-PS_N10

## Resumen

GLCNet-Plus-MovieNet-PS_N10 es un modelo de *person search* (busqueda de personas en escenas completas) desarrollado por ZhengPeng7, que combina deteccion de personas y re-identificacion en un unico pipeline. Dada una consulta formada por una imagen y una caja delimitadora de una persona, el modelo detecta todas las personas de una galeria de imagenes de escena y ordena las imagenes segun la similitud de su mejor coincidencia con la consulta.

El modelo emplea la arquitectura GLCNet+ con un backbone DINOv3-L y cuenta con 258 millones de parametros. Se ha entrenado sobre el split de entrenamiento de MovieNet-PS con N = 10 instancias por identidad durante 10 epocas. Su relevancia actual radica en que ofrece un pipeline unificado de deteccion y re-identificacion con pesos completos en un unico fichero safetensors, lo que simplifica el despliegue y permite inferencia offline.

La ficha se basa en la informacion publicada en Hugging Face; no se dispone de paper publico de GLCNet+ en el momento de redactarla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLCNet+ con backbone DINOv3-L (transformer de vision) |
| Parametros totales | 258.033.277 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | bf16 (soporte nativo via `use_bf16_weights_for_inference()`); no se documentan otras |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos completos, backbone incluido) |

## Arquitectura y entrenamiento

GLCNet+ es un modelo de vision para *person search* que integra un backbone DINOv3-L con una region proposal network, cabezas RoI y proyecciones de embedding para re-identificacion. El pipeline completo (deteccion de personas en la galeria y extraccion de embeddings de re-ID) se ejecuta dentro del mismo modelo, de modo que `model.safetensors` contiene todos los pesos necesarios sin descargas adicionales.

El entrenamiento se realizo sobre el split de entrenamiento de MovieNet-PS con N = 10 (18.714 imagenes, hasta 10 instancias por identidad) durante 10 epocas, siguiendo el schedule del codigo de GLCNet+ para este dataset. MovieNet-PS se describe como el dataset de person search mas grande y diverso, con 160.000 imagenes (100.000 de entrenamiento), 274.000 cajas delimitadoras y 3.000 identidades. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo generativo.

## Capacidades

- Deteccion de personas en imagenes de escena completa.
- Re-identificacion de personas: extraccion de embeddings de re-ID para comparar personas entre imagenes.
- *Person search* extremo a extremo: dada una consulta (imagen + caja), devuelve las imagenes de la galeria ordenadas por similitud, con la caja de la mejor coincidencia, una puntuacion de similitud (producto interno de embeddings) y una puntuacion de deteccion.
- Procesamiento por lotes: permite detectar las personas de una galeria una sola vez (`detect_people`) y reutilizar esas detecciones para multiples consultas (`rank`).
- Inferencia en bf16 para las partes computacionalmente intensivas (backbone DINOv3, region proposal network, cabezas RoI, proyecciones de embedding).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente visual.

## Casos de uso

- Busqueda de personas en archivos audiovisuales: dado un fotograma y la caja de un personaje, localizar en que otros fotogramas o escenas aparece, usando la galeria de escenas como indice. El modelo unifica deteccion y re-ID, lo que evita mantener dos pipelines separados.
- Indexacion de videotecas y archivos de cine: procesar una galeria de imagenes de escena con `detect_people` una sola vez y reutilizar las detecciones para responder multiples consultas de identidad con `rank`, reduciendo el coste computacional frente a re-detectar en cada busqueda.
- Sistemas de vigilancia y analisis forense (con las cautelas legales correspondientes): localizar la aparicion de una persona concreta en un conjunto de imagenes de camaras, aprovechando la capacidad de ranking por similitud de embeddings.
- Anotacion y curacion de datasets de re-identificacion: generar automaticamente candidatos de coincidencia entre consultas y galerias para acelerar el etiquetado humano en proyectos de investigacion.
- Prototipado en investigacion academica: el modelo se distribuye con licencia MIT y pesos completos en safetensors, lo que facilita reproducir experimentos de person search sobre MovieNet-PS y comparar con la linea base publicada (mAP 61,3 y top-1 92,8).
- Demos interactivas y pruebas de concepto: existe un Space publico (`needle-in-the-crowd`) con imagenes de ejemplo de PRW, util para validar el pipeline antes de integrarlo en un sistema propio.
- Evaluacion comparativa de metodos de re-identificacion: servir como referencia de rendimiento en el protocolo de test de MovieNet-PS con galerias de 2.000 imagenes y 1.000 consultas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre el split de test de MovieNet-PS (galeria de 2.000 imagenes), sin re-ranking en tiempo de test (como CBGM), con pesos en bf16 y la configuracion de inferencia por defecto del codigo de GLCNet+:

| Test set | mAP | top-1 |
|---|---:|---:|
| MovieNet-PS (gallery size 2000) | 61,3 | 92,8 |

Notas del autor: el log de evaluacion guardado con estos pesos se genero durante el entrenamiento con pesos en float32 bajo autocast bf16, por lo que sus numeros difieren de la tabla en hasta 0,5 puntos. Los resultados del model-index figuran como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 258 millones de parametros, en bf16 los pesos ocupan aproximadamente 0,5 GB; en float32, aproximadamente 1 GB. A ello hay que sumar la memoria de activaciones del backbone DINOv3-L y de las cabezas de deteccion, que depende de la resolucion de entrada y del tamano de la galeria.
- GPU recomendadas: no se especifican en la informacion disponible. El modelo soporta inferencia en GPU con bf16 y en CPU (el ejemplo de la model card indica llamar a `use_bf16_weights_for_inference()` en CPU antes de mover el modelo a CUDA).
- Cabe en GPU de consumo: por tamano de pesos es plausible en GPUs consumer con suficiente VRAM, pero no se publican requisitos minimos verificados.
- Opciones de despliegue: libreria `transformers` con `trust_remote_code=True`; el repositorio incluye un `requirements.txt` con versiones fijadas (`torch==2.14.1`, `torchvision==0.29.1`, `timm==1.0.30`, `transformers==5.25.1`, `numpy==2.5.5`, `pillow==13.0.0`), que solo instala automaticamente Hugging Face Inference Endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de modelos comparables de person search (por ejemplo, variantes de GLCNet, OIM, NAE u otros) sobre el mismo protocolo de MovieNet-PS, por lo que no es posible construir una comparativa cuantitativa fiable. Los unicos datos comparativos disponibles son los del propio modelo frente a si mismo en distintos ajustes de evaluacion (con y sin re-ranking), que no se detallan.

| Modelo | Parametros | Contexto | Rendimiento (MovieNet-PS, galeria 2000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLCNet-Plus-MovieNet-PS_N10 | 258 M | no aplica | mAP 61,3 / top-1 92,8 | MIT | Hugging Face |
| Alternativas de person search | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible. Al entrenarse sobre MovieNet-PS (fotogramas de peliculas), el dominio de aplicacion puede diferir de escenas de vigilancia o fotografia cotidiana.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en la deteccion y de coincidencias erroneas en el ranking de re-ID, especialmente con galerias grandes.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin componente textual). El rendimiento depende de la calidad de la caja de consulta y de la resolucion de las imagenes.
- Restricciones de licencia: los pesos tienen licencia MIT, pero el dataset de entrenamiento y evaluacion (MovieNet-PS) se distribuye bajo CC BY-NC-SA 4.0, solo para investigacion o educacion no comercial. El uso comercial del modelo entrenado sobre esos datos requiere revisar las implicaciones de la licencia del dataset.
- Caveat de evaluacion: los numeros del model-index no estan verificados y el log de evaluacion del entrenamiento difiere de la tabla en hasta 0,5 puntos por la precision de los pesos (float32 con autocast bf16 frente a bf16).
- Dependencia de codigo remoto: el uso requiere `trust_remote_code=True` y versiones concretas de `torch`, `torchvision`, `timm` y `transformers`, lo que puede complicar la integracion en entornos con versiones distintas.
- No se ha publicado paper de GLCNet+ en el momento de redactar la ficha (la model card incluye un TODO al respecto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhengPeng7/GLCNet-Plus-MovieNet-PS_N10
- Codigo de GLCNet+: https://github.com/ZhengPeng7/GLCNet-Plus
- Demo online: https://huggingface.co/spaces/ZhengPeng7/needle-in-the-crowd
- Todos los pesos de GLCNet+: https://huggingface.co/models?search=ZhengPeng7/GLCNet-Plus
- Dataset MovieNet-PS: https://huggingface.co/datasets/ZhengPeng7/MovieNet-PS
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
- Paper de MovieNet-PS (ICASSP 2023): https://ieeexplore.ieee.org/document/10096010
- arXiv referenciado en los tags: https://arxiv.org/abs/2112.02500
