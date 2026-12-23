# NeuroPlato/neuroplato-mouse-sensorium2022

## Resumen

NeuroPlato Mouse Sensorium 2022 es un decodificador neuronal especializado en visión de ratón: lee la actividad de miles de neuronas de la corteza visual primaria (V1) registrada mediante imagen de calcio de dos fotones y determina qué imagen, de entre 100 candidatas, estaba viendo el animal. Lo desarrolla NeuroPlato y se publica como el decodificador detrás del resultado de Sensorium 2022 presentado en la Figura 5 de su artículo (arXiv:2612.24909).

El modelo resuelve una tarea concreta de brain-decoding: mapear respuestas neuronales a un espacio compartido con las imágenes y seleccionar la más cercana. Con 76,6 millones de parámetros y un repositorio de 0,3 GB, es un modelo compacto de extracción de características (pipeline `feature-extraction`) que se distribuye en formato safetensors bajo la librería `neuroplato`.

Su relevancia radica en el salto de rendimiento frente a líneas base clásicas: alcanza un 92,2 % de top-1 promediando repeticiones (frente al 85,0 % de la mejor línea base con regresión ridge) y un 65,0 % en un único ensayo, muy por encima de arquitecturas como POYO+ entrenada desde cero (19,1 %) o regresiones sobre características de CLIP ViT-H/14 (7,3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (decodificador neuronal; la model card no detalla la arquitectura interna) |
| Parametros totales | 76.634.375 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no lingüístico) |
| Licencia | MITNC-1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | safetensors |
| Libreria | neuroplato |
| Pipeline | feature-extraction |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del decodificador más allá de su función: transforma las respuestas neuronales de un ratón a un espacio compartido con las imágenes y selecciona la imagen más cercana entre 100 candidatas. El modelo se entrenó sobre el conjunto de datos Sensorium 2022, con grabaciones de imagen de calcio de dos fotones en V1 de ratón, y se compara en la propia model card con alternativas como regresión ridge, un MLP contrastivo y la arquitectura POYO+ entrenada desde cero.

Un detalle metodológico relevante es que el decodificador se entrena de forma compartida entre los cuatro ratones del conjunto de test (la línea base contrastiva MLP y POYO+ también comparten red), mientras que las líneas base ridge se ajustan por ratón. La model card indica además que el modelo generaliza a un quinto ratón no visto (23964) sin actualizar pesos, con un 59 % de top-1, aunque una regresión ridge ajustada con los datos de entrenamiento de ese mismo ratón alcanza el 85 %, por lo que para un animal nuevo sigue siendo preferible ajustar un decodificador propio.

## Capacidades

- Decodificación de imágenes a partir de actividad neuronal de V1 de ratón (imagen de calcio de dos fotones).
- Identificación top-1 y top-5 entre 100 imágenes candidatas.
- Funcionamiento en dos regímenes: promediando repeticiones de la misma presentación (92,2 % top-1) y en un único ensayo (65,0 % top-1).
- Extracción de características (pipeline `feature-extraction`) para integrarse en pipelines de análisis neurocientífico.
- Generalización a un ratón no visto en entrenamiento sin reentrenamiento (59 % top-1, 28,6 % en un único ensayo).
- No dispone de capacidades de generación de texto, código, matemáticas, visión artificial clásica, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Decodificación de estímulos visuales en experimentos de neurociencia: el modelo permite inferir qué imagen se presentó a un ratón a partir de las respuestas de calcio registradas, sustituyendo análisis manuales y ofreciendo una métrica objetiva de cuánta información visual contiene la actividad de V1.
- Evaluación de la calidad de grabaciones de imagen de calcio: comparar el top-1 obtenido por el modelo con los valores de referencia de la model card (87 %, 91 %, 95 % y 96 % por ratón) sirve para detectar sesiones con registros degradados o con neuronas mal segmentadas.
- Línea base para nuevos decodificadores: al ser un checkpoint público con métricas reproducibles, se usa como referencia contra la que comparar arquitecturas propias en la tarea Sensorium 2022, tal como la model card hace con ridge, MLP contrastivo y POYO+.
- Estudio de la representación visual en V1: analizando qué imágenes se confunden entre sí, los investigadores pueden caracterizar qué rasgos visuales codifica la corteza visual primaria del ratón.
- Validación de pipelines de análisis: el script `examples/05_mouse_sensorium2022.py` descarga los pesos, lee las cinco grabaciones oficiales y reproduce la tabla de resultados (87/91/95/96, media 92,25 %), lo que lo convierte en una prueba de integración para entornos de análisis.
- Transferencia a nuevos animales: el rendimiento del 59 % en el ratón 23964 sin reentrenamiento permite estimar rápidamente si un decodificador compartido es suficiente para una nueva cohorte o si conviene ajustar un modelo específico por animal.
- Investigación en interfaces cerebro-máquina experimentales: el enfoque de mapear actividad neuronal a un espacio de imágenes compartido es un patrón reutilizable para tareas de decodificación en otros modelos animales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Tarea: identificación de imagen entre 100 candidatas a partir de imagen de calcio de V1 de ratón, conjunto de test oficial de Sensorium 2022.

| Metodo | Top-1 promediado | Top-1 unico ensayo |
|---|---:|---:|
| NeuroPlato (este modelo) | 92,2 % | 65,0 % |
| Ridge regression → caracteristicas de imagen NeuroPlato | 85,0 % | 53,7 % |
| MLP contrastivo → caracteristicas de imagen NeuroPlato | 79,4 % | 43,9 % |
| Ridge regression → AlexNet conv3 | 69,8 % | 49,0 % |
| Ridge regression → CORnet-S V1 | 56,8 % | 38,6 % |
| Ridge regression → ResNet-50 layer 3 | 37,0 % | 21,8 % |
| POYO+ entrenada desde cero | 19,1 % | 30,3 % |
| Ridge regression → CLIP ViT-H/14 | 7,3 % | 5,9 % |
| Azar | 1,0 % | 1,0 % |

Rendimiento por ratón:

| Raton (grabacion) | Top-1 | Top-5 | Unico ensayo | Ridge top-1 |
|---|---:|---:|---:|---:|
| 21067-10-18 | 87 % | 99 % | 57,9 % | 72 % |
| 22846-10-16 | 91 % | 99 % | 64,6 % | 92 % |
| 23343-5-17 | 95 % | 99 % | 60,9 % | 90 % |
| 23656-14-22 | 96 % | 99 % | 76,7 % | 86 % |
| Media | 92,2 % | 99,0 % | 65,0 % | 85,0 % |

Notas adicionales de la model card: tres ejecuciones de entrenamiento con semillas distintas dan 92,2 %, 91,5 % y 93,5 %; este checkpoint es la primera. En el ratón no visto 23964 se obtiene 59 % top-1 (28,6 % en un único ensayo). Como referencia, un modelo de codificación estilo Sensorium (que predice respuestas neuronales a partir de la imagen) alcanza 99,0 % promediado y 82,3 % en un único ensayo, pero requiere un codificador entrenado por ratón y solo puede ordenar un conjunto fijo de imágenes candidatas, sin ofrecer un embedding de la actividad cerebral. La model card indica que OmniMouse no se incluye en la comparación porque sus datos de preentrenamiento incluyen las respuestas de test de Sensorium 2022; en un conjunto de calcio fuera de su preentrenamiento (MTSD, 100 imágenes), un decodificador sobre el núcleo congelado de OmniMouse alcanza 32,4 % top-1 frente al 42,6 % de un decodificador NeuroPlato entrenado en MTSD (checkpoint distinto de este).

## Requisitos de hardware

- El repositorio ocupa 0,3 GB y el modelo tiene 76,6 millones de parámetros; en fp32 serían unos 0,3 GB de pesos, por lo que la inferencia cabe con holgura en cualquier GPU de consumo actual.
- El ejemplo de la model card usa `from_pretrained(device="cuda")`, lo que indica soporte de GPU mediante PyTorch.
- GPU recomendadas: no hay requisitos específicos publicados; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090, A100 o H100. La carga de las grabaciones de calcio (miles de neuronas por presentación) puede ser el factor dominante de memoria antes que los pesos.
- No se publican opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) ni cuantizaciones; el modelo se distribuye a través de la librería `neuroplato` y se instala con `python -m pip install ".[vision]"`.
- No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Top-1 promediado | Top-1 unico ensayo | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| NeuroPlato Mouse Sensorium 2022 | 76,6 M | No aplica | 92,2 % | 65,0 % | MITNC-1.0 | Pesos publicos en Hugging Face |
| Ridge regression → caracteristicas NeuroPlato | No disponible | No aplica | 85,0 % | 53,7 % | No disponible | Linea base ajustada por raton |
| MLP contrastivo → caracteristicas NeuroPlato | No disponible | No aplica | 79,4 % | 43,9 % | No disponible | Linea base compartida entre ratones |
| POYO+ entrenada desde cero | No disponible | No aplica | 19,1 % | 30,3 % | No disponible | Pesos preentrenados no publicos |
| Codificacion estilo Sensorium | No disponible | No aplica | 99,0 % | 82,3 % | No disponible | Requiere codificador por raton |
| OmniMouse (nucleo congelado, MTSD) | No disponible | No aplica | 32,4 % | No disponible | No disponible | Excluido de Sensorium 2022 por fuga de datos |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; no hay validación independiente publicada.
- El modelo está especializado en una tarea y un conjunto de datos concretos (Sensorium 2022, V1 de ratón con imagen de calcio de dos fotones); no es un modelo generalista ni transferible sin más a otras modalidades de registro o a otros modelos animales.
- En un ratón no visto en entrenamiento el rendimiento cae al 59 % top-1 (28,6 % en un único ensayo), por debajo del 85 % que consigue una regresión ridge ajustada con los datos de ese mismo animal; para cohortes nuevas conviene reentrenar.
- En un único ensayo el rendimiento es sustancialmente menor (65,0 % frente a 92,2 % promediando repeticiones), lo que limita aplicaciones en tiempo real con una sola presentación.
- La licencia MITNC-1.0 está etiquetada como `other` en el Hub; las condiciones exactas de uso comercial deben consultarse en el archivo LICENSE del repositorio, no asumirse equivalentes a MIT.
- No se documentan sesgos, límites de contexto ni idiomas porque el modelo no procesa texto ni lenguaje.
- La model card advierte de que OmniMouse no es comparable en Sensorium 2022 por incluir respuestas de test en su preentrenamiento; cualquier comparación futura debe comprobar la posible fuga de datos.
- No se especifican requisitos de versión de PyTorch, CUDA ni de la librería `neuroplato`, ni se documenta el formato de las entradas de calcio más allá de la firma `standardize(recording, responses, groups)`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuroPlato/neuroplato-mouse-sensorium2022
- Articulo (arXiv:2612.24909): https://arxiv.org/abs/2612.24909
- Articulo Sensorium 2022 (arXiv:2206.08666): https://arxiv.org/abs/2206.08666
- Pagina del proyecto: https://neuroplato.github.io
- Repositorio de codigo: https://github.com/NeuroPlato/NeuroPlato
- Licencia: https://huggingface.co/NeuroPlato/neuroplato-mouse-sensorium2022/blob/main/LICENSE
- Conjunto de datos Sensorium 2022: https://gin.g-node.org/cajal/Sensorium2022
