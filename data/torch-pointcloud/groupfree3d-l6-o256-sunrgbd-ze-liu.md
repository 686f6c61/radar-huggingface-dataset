# torch-pointcloud/groupfree3d-l6-o256.sunrgbd.ze-liu

## Resumen

Group-Free 3D es un detector de objetos 3D sobre nubes de puntos presentado por Ze Liu, Zheng Zhang, Yue Cao, Han Hu y Xin Tong en ICCV 2021. Este repositorio concreto, publicado por la organización torch-pointcloud, contiene los pesos convertidos del modelo Group-Free 3D con backbone L6 y 256 candidatos de objeto, entrenado sobre el dataset SUN RGB-D y empaquetado en formato safetensors para su uso con la librería torch-pointcloud.

El modelo aborda la detección de objetos 3D en interiores a partir de nubes de puntos, sin depender de agrupamiento geométrico previo: en lugar de generar propuestas mediante clustering, mantiene un conjunto de candidatos aprendidos y los refina iterativamente con un decoder transformer. La innovación central del paper es precisamente esa eliminación del paso de agrupación, sustituyéndolo por atención entre candidatos y puntos.

Con 14,4 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo ligero orientado a investigación y prototipado en percepción 3D. Su relevancia actual radica en que ofrece una implementación reproducible y verificable de un método de referencia para detección 3D en interiores, con licencia MIT y una API sencilla de tres líneas para cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer detector sobre candidatos de objeto (Group-Free 3D), backbone L6 |
| Parametros totales | 14.384.672 (14,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 8.192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clases | 10 |
| Dimension de caracteristicas | 288 |
| Dataset de entrenamiento | SUN RGB-D |
| Numero de candidatos | 256 |
| Tarea | Deteccion de objetos 3D (3d-object-detection) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Group-Free 3D: un backbone de extraccion de caracteristicas por puntos (variante L6) que produce descriptores de 288 canales, seguido de un decoder transformer que mantiene 256 candidatos de objeto. Cada capa del decoder aplica atencion de los candidatos hacia los puntos de la nube y autoatencion entre candidatos, de modo que las propuestas se refinan de forma iterativa sin necesidad de agrupar puntos ni de generar semillas geometricas. La prediccion final incluye caja 3D, clase y puntuacion para cada candidato.

El entrenamiento se realizo sobre SUN RGB-D, un benchmark de comprension de escenas RGB-D en interiores con 10 clases de objetos. La model card indica que el modelo se entreno y evaluo con el protocolo de los autores para SUN RGB-D, en el que cada caja de referencia se dimensiona segun la extension alineada con los ejes de la caja orientada, conservando su heading. Este detalle es importante: las puntuaciones no son directamente comparables con detectores evaluados contra las cajas orientadas originales. No se dispone de informacion sobre el numero de tokens, composicion exacta del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Deteccion de objetos 3D en nubes de puntos de escenas de interiores, con 10 clases de SUN RGB-D.
- Prediccion de cajas 3D con clase y puntuacion de confianza por candidato (256 candidatos).
- Extraccion de caracteristicas por punto de 288 canales mediante `forward_features`, util para tareas downstream.
- Procesamiento de nubes de puntos con coordenadas y color (entrada `pos` y `color`).
- Integracion con PyTorch mediante la libreria torch-pointcloud (`tp.create_model`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision 2D, audio ni modo thinking.

## Casos de uso

- Deteccion de objetos en escenas de interior para robotica movil: el modelo procesa nubes de puntos de 8.192 puntos y devuelve cajas 3D con clase, lo que permite a un robot identificar sillas, mesas o camas en su entorno inmediato.
- Prototipado de pipelines de percepcion 3D: al cargarse con `tp.create_model` en tres lineas y pesar solo 0,1 GB, sirve para validar rapidamente una etapa de deteccion antes de invertir en modelos mayores.
- Extraccion de caracteristicas para aprendizaje por transferencia: `forward_features` devuelve descriptores de 288 canales por punto que pueden alimentar clasificadores o segmentadores propios.
- Reproduccion de resultados academicos: permite verificar los valores de mAP@0.25 (63,86) y mAP@0.5 (46,38) declarados por el autor sobre SUN RGB-D con el protocolo original.
- Benchmarking de nuevos detectores 3D: actua como linea base ligera contra la que comparar arquitecturas propias en el mismo dataset y protocolo de evaluacion.
- Docencia y experimentacion con transformers para nubes de puntos: el tamano reducido (14,4 M de parametros) permite ejecutar el modelo en una GPU de consumo y estudiar el mecanismo de candidatos sin agrupamiento.
- Analisis de escenas RGB-D en investigacion de vision artificial: util para estudiar el efecto del protocolo de evaluacion (cajas alineadas a ejes frente a cajas orientadas) en las metricas reportadas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| mAP@0.25 | SUN RGB-D | 63,86 |
| mAP@0.5 | SUN RGB-D | 46,38 |

Nota: el autor advierte que las puntuaciones se obtuvieron con el protocolo de SUN RGB-D que dimensiona cada caja de referencia segun la extension alineada con los ejes de la caja orientada, conservando su heading. Por tanto, no son comparables con detectores evaluados contra las cajas orientadas originales. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que ademas no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (14,4 M de parametros, unos 58 MB), mas el espacio de activaciones para una nube de 8.192 puntos; en la practica cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: la libreria torch-pointcloud sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset | mAP@0.25 | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| groupfree3d-l6-o256.sunrgbd.ze-liu | 14,4 M | SUN RGB-D | 63,86 | 46,38 | MIT | Hugging Face (torch-pointcloud) |
| Group-Free 3D original (zeliu98) | no disponible | SUN RGB-D | no disponible en esta ficha | no disponible en esta ficha | MIT | GitHub |
| Alternativas de deteccion 3D en interiores (VoteNet, H3DNet, etc.) | no disponible | SUN RGB-D | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados numericos de modelos comparables para establecer una comparativa cuantitativa fiable. La unica comparacion posible es cualitativa: este repositorio es una conversion de los pesos originales de Group-Free 3D al ecosistema torch-pointcloud, por lo que su rendimiento deberia coincidir con el del modelo original bajo el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Las metricas declaradas no estan verificadas (`verified: false`) y usan un protocolo de evaluacion especifico (cajas alineadas a ejes) que impide compararlas directamente con otros detectores 3D.
- El modelo esta entrenado exclusivamente en SUN RGB-D (escenas de interior, 10 clases); no generaliza a exterior, conduccion autonoma ni clases fuera de ese dataset.
- No es un modelo linguistico: no procesa texto, no soporta tool calling ni agentes, y las filas de idiomas y contexto no aplican.
- Riesgo de falsos positivos y negativos en escenas con oclusiones o puntos escasos, comun en detectores sobre nubes de puntos; no se documentan analisis de sesgo.
- La entrada de ejemplo usa 8.192 puntos; variaciones en el numero de puntos o en la normalizacion pueden degradar el rendimiento si no se aplica la transformacion `info["transform"]` incluida.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda citar el paper original y el repositorio de conversion.
- El repositorio tiene muy poca traccion (87 descargas, 0 likes) y fue creado en 2026; no hay garantias de mantenimiento continuo.
- No se documentan requisitos de preprocesado mas alla de la transformacion incluida; usarlo fuera de torch-pointcloud requiere adaptar los pesos manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-l6-o256.sunrgbd.ze-liu
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio original Group-Free 3D: https://github.com/zeliu98/Group-Free-3D
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- DOI de torch-pointcloud: https://doi.org/10.5281/zenodo.22159632
- Dataset SUN RGB-D (paper): https://arxiv.org/abs/1506.05456
