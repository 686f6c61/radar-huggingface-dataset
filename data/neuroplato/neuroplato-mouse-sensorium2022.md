# NeuroPlato/neuroplato-mouse-sensorium2022

## Resumen

NeuroPlato Mouse Sensorium 2022 es un decodificador neuronal entrenado para identificar qué imagen está viendo un ratón a partir de la actividad de miles de neuronas de su corteza visual primaria (V1), registrada mediante imagen de calcio por dos fotones. Ha sido desarrollado por el proyecto NeuroPlato y publicado como el decodificador que respalda el resultado de Sensorium 2022 en la figura 5 de arXiv 2612.24909 v1.

El modelo resuelve una tarea de decodificación cerebral concreta: dado el patrón de actividad neuronal, elegir la imagen observada entre 100 candidatas. Con 76,6 millones de parámetros totales, alcanza un 92,2 % de top-1 (y un 99,0 % de top-5) promediando las repeticiones de cada estímulo, frente al 1 % y el 5 % esperados por azar. En un único ensayo, sin promedio, obtiene un 65,0 % de top-1.

Es relevante ahora porque demuestra que un decodificador entrenado de extremo a extremo con características de imagen compartidas supera ampliamente a las regresiones ridge clásicas sobre características de redes como AlexNet, CORnet-S o ResNet-50, y además generaliza a un quinto ratón no visto en el entrenamiento (59 % top-1 sin reentrenar). El modelo se distribuye con librería propia (`neuroplato`), pesos en safetensors y una licencia MITNC-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador neuronal; la model card no detalla la arquitectura interna) |
| Parametros totales | 76.634.375 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | MITNC-1.0 (`other`, con archivo LICENSE en el repositorio) |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Libreria | neuroplato |
| Tarea | brain-decoding (imagen de calcio en V1 de raton) |
| Dataset de referencia | Sensorium 2022 (split test) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del decodificador: es un modelo entrenado de extremo a extremo que mapea las respuestas neuronales de un ratón a un espacio conjuntamente alineado con imágenes, de modo que la identificación se resuelve buscando la imagen candidata más cercana en ese espacio. Frente a enfoques clásicos, los decodificadores de NeuroPlato se entrenan directamente sobre las imágenes y respuestas de entrenamiento, en lugar de ajustar una regresión ridge sobre características congeladas de una red preentrenada.

El entrenamiento utiliza las grabaciones oficiales de Sensorium 2022 (cuatro ratones) y una evaluación sobre 100 imágenes de test, cada una mostrada entre 9 y 10 veces. La model card compara el enfoque con varias alternativas bajo el mismo conjunto de entrenamiento y test: regresión ridge sobre características de NeuroPlato, MLP contrastivo, ridge sobre AlexNet conv3, CORnet-S V1, ResNet-50 capa 3 y CLIP ViT-H/14, además de una arquitectura POYO+ entrenada desde cero. Tres ejecuciones de entrenamiento con semillas distintas producen resultados de 92,2 %, 91,5 % y 93,5 %; el checkpoint publicado corresponde a la primera ejecución. La model card indica que arXiv v2 utiliza un decodificador distinto que alcanza el 86,9 %, por lo que este checkpoint corresponde a la cifra de v1.

## Capacidades

- Decodificación de imágenes a partir de actividad neuronal de calcio en V1 de ratón: identificación top-1 y top-5 entre 100 imágenes candidatas.
- Extracción de características: el pipeline declarado es `feature-extraction`, es decir, produce representaciones del registro neuronal en un espacio alineado con imágenes.
- Funciona con respuestas promediadas sobre repeticiones de un mismo estímulo y con ensayos individuales (single trial).
- Evaluado en cuatro ratones de Sensorium 2022 y, sin ajuste de pesos, en un quinto ratón no visto (59 % top-1).
- No es un modelo de generación de texto ni de lenguaje: no hay capacidades de NLP, tool calling ni agentes.
- No se declaran capacidades multimodales, audio, visión generativa ni soporte multilingüe.

## Casos de uso

- Decodificación de estímulos visuales en experimentos de neurociencia: dado el registro de calcio de un ratón durante la presentación de una imagen, identificar la imagen vista entre 100 candidatas. Es el uso directo para el que se ha entrenado el modelo y el que se evalúa en el benchmark principal.
- Análisis de representación en V1: usar las características extraídas por el modelo para estudiar qué información visual está codificada en la actividad neuronal, comparando el rendimiento en ensayos promediados y single trial.
- Evaluación comparativa de métodos de decodificación: servir como referencia para validar decodificadores alternativos (ridge, MLP contrastivo, arquitecturas tipo POYO+) sobre Sensorium 2022 bajo el mismo protocolo.
- Prueba de generalización entre animales: aplicar el checkpoint a un quinto ratón sin reentrenar para medir cuánta información se transfiere entre individuos (59 % top-1 en el ratón 23964 frente al 85 % de un ridge ajustado con datos propios).
- Selección de protocolo experimental: comparar el rendimiento en single trial (65,0 %) frente al promediado (92,2 %) para decidir cuántas repeticiones son necesarias en el diseño experimental.
- Reproducción de resultados de investigación: el repositorio incluye un script de ejemplo (`examples/05_mouse_sensorium2022.py`) que descarga los pesos, lee las cinco grabaciones oficiales y reproduce la tabla de resultados (87, 91, 95, 96; media 92,25 %).
- Referencia para pipelines de análisis neurocientífico con PyTorch: el modelo se carga mediante `MouseCalciumDecoder.from_pretrained(device="cuda")` y se integra en flujos de inferencia en GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, sin verificar). Tarea: identificación de imagen entre 100 candidatas a partir de imagen de calcio en V1 de ratón; dataset Sensorium 2022, split test; media de los 4 ratones.

| Metodo | Top-1 promediado | Top-1 single trial |
|---|---:|---:|
| NeuroPlato (este modelo) | 92,2 % | 65,0 % |
| Ridge regression → características de imagen NeuroPlato | 85,0 % | 53,7 % |
| MLP contrastivo → características de imagen NeuroPlato | 79,4 % | 43,9 % |
| Ridge regression → AlexNet conv3 | 69,8 % | 49,0 % |
| Ridge regression → CORnet-S V1 | 56,8 % | 38,6 % |
| Ridge regression → ResNet-50 capa 3 | 37,0 % | 21,8 % |
| POYO+ entrenado desde cero | 19,1 % | 30,3 % |
| Ridge regression → embedding CLIP ViT-H/14 | 7,3 % | 5,9 % |
| Azar | 1,0 % | 1,0 % |

Desglose por raton (Top-1 / top-5 / single trial / Ridge top-1):

| Raton (grabacion) | NeuroPlato top-1 | Top-5 | Single trial | Ridge top-1 |
|---|---:|---:|---:|---:|
| 21067-10-18 | 87 % | 99 % | 57,9 % | 72 % |
| 22846-10-16 | 91 % | 99 % | 64,6 % | 92 % |
| 23343-5-17 | 95 % | 99 % | 60,9 % | 90 % |
| 23656-14-22 | 96 % | 99 % | 76,7 % | 86 % |
| Media | 92,2 % | 99,0 % | 65,0 % | 85,0 % |

Otros resultados declarados:

- Top-5 promediado: 99,0 % (azar: 5 %).
- Raton nuevo no visto (23964), sin actualizar pesos: 59 % top-1 y 28,6 % single trial; un ridge ajustado con los datos de entrenamiento de ese raton llega al 85 %.
- Configuracion de modelos de codificacion (encoding): 99,0 % promediado y 82,3 % single trial en el mismo test, pero requiere un codificador entrenado por raton y solo puede ordenar un conjunto fijo de imagenes candidatas.
- OmniMouse no se incluye en la comparativa de Sensorium 2022 porque sus datos de preentrenamiento incluyen las respuestas de test de ese dataset; en el dataset MTSD (100 imagenes), fuera de su preentrenamiento, un decodificador sobre su nucleo congelado alcanza 32,4 % top-1 frente al 42,6 % de un decodificador NeuroPlato entrenado en MTSD.

## Requisitos de hardware

- Tamaño del repositorio: 0,3 GB; pesos de 76,6 millones de parametros en safetensors (aproximadamente 306 MB en fp32), por lo que la huella de memoria es moderada.
- La model card no publica requisitos de VRAM ni GPUs recomendadas; la carga se ejemplifica con `device="cuda"`.
- Por tamaño de pesos, el modelo cabe en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4070, RTX 4090), aunque la memoria real dependerá del tamaño de lote y de los registros neuronales procesados.
- No se declaran opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; la libreria propia `neuroplato` y PyTorch son las vias documentadas.
- No se publican medidas de latencia ni de throughput.
- El script de ejemplo descarga los pesos y lee las cinco grabaciones oficiales de Sensorium 2022, por lo que se necesita almacenamiento adicional para el dataset.

## Comparativa con modelos similares

| Modelo / metodo | Tipo | Parametros | Contexto | Top-1 promediado | Top-1 single trial | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| NeuroPlato Mouse Sensorium 2022 | Decodificador neuronal | 76,6 M | no disponible | 92,2 % | 65,0 % | MITNC-1.0 | Pesos en Hugging Face, codigo en GitHub |
| Ridge regression → caracteristicas NeuroPlato | Decodificador lineal | no disponible | no disponible | 85,0 % | 53,7 % | no disponible | Metodo de referencia; ajuste por raton |
| MLP contrastivo → caracteristicas NeuroPlato | Red neuronal | no disponible | no disponible | 79,4 % | 43,9 % | no disponible | Metodo de referencia; red compartida entre 4 ratones |
| Ridge regression → AlexNet conv3 | Decodificador lineal | no disponible | no disponible | 69,8 % | 49,0 % | no disponible | Metodo de referencia |
| POYO+ entrenado desde cero | Arquitectura neuronal | no disponible | no disponible | 19,1 % | 30,3 % | no disponible | Pesos preentrenados no publicos |
| OmniMouse | Modelo de cerebro | no disponible | no disponible | no disponible | no disponible | no disponible | Excluido de Sensorium 2022 por fuga en preentrenamiento |

## Limitaciones y advertencias

- Los resultados del model-index estan marcados como `verified: false`: son cifras declaradas por el autor, no verificadas de forma independiente.
- El checkpoint corresponde a la formulacion de arXiv 2612.24909 v1; la version v2 usa un decodificador distinto que alcanza el 86,9 %, por lo que reproducir v2 exigira otro modelo.
- La generalizacion a un animal nuevo sin reentrenar es limitada: 59 % top-1 en el raton 23964, lejos del 85 % que alcanza un ridge ajustado con los datos propios de ese animal.
- El rendimiento en single trial (65,0 %) es considerablemente inferior al promediado (92,2 %); en aplicaciones en tiempo real con un solo ensayo el margen de error es alto.
- La tarea evaluada se restringe a un conjunto fijo de 100 imagenes candidatas; no se ha demostrado la identificacion en un espacio abierto.
- No hay informacion sobre sesgos, composicion de datos de entrenamiento ni comportamiento en condiciones experimentales distintas de las de Sensorium 2022.
- La licencia es MITNC-1.0 (`license: other`); conviene revisar el archivo LICENSE antes de uso comercial o redistribucion, ya que el texto completo de sus condiciones no se detalla en la model card.
- La model card advierte de que OmniMouse no se incluye en la comparativa por incluir respuestas de test de Sensorium 2022 en su preentrenamiento; las comparativas con otros modelos deben controlar las posibles fugas de datos.
- No se declaran requisitos de hardware, latencias, cuantizaciones ni formatos alternativos de despliegue; la integracion en produccion depende de la libreria `neuroplato`.
- Los modelos de codificacion alcanzan 99,0 % promediado, pero requieren un codificador entrenado por raton y no producen un embedding de la actividad cerebral, lo que limita su uso frente a este decodificador.

## Enlaces

- Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-mouse-sensorium2022
- Pagina del proyecto: https://neuroplato.github.io
- Repositorio de codigo: https://github.com/NeuroPlato/NeuroPlato
- Paper arXiv 2612.24909 (v1): https://arxiv.org/abs/2612.24909
- Paper arXiv 2612.24909 v1 (version citada por la model card): https://arxiv.org/abs/2612.24909v1
- Paper arXiv 2206.08666: https://arxiv.org/abs/2206.08666
- Licencia en el repositorio: https://huggingface.co/NeuroPlato/neuroplato-mouse-sensorium2022/blob/main/LICENSE
- Dataset Sensorium 2022: https://gin.g-node.org/cajal/Sensorium2022
