# train-org/rt-detr-v2-object-detection-ade20k-things-det

## Resumen

rt-detr-v2-object-detection-ade20k-things-det es un modelo de deteccion de objetos fruto del ajuste fino de PekingU/rtdetr_v2_r18vd, un detector RT-DETR v2 con backbone ResNet-18. Lo publica la organizacion train-org en Hugging Face y esta pensado para detectar las categorias de tipo "thing" del conjunto ADE20K, un dataset de segmentacion semantica de escenas. El modelo resuelve la tarea de localizar y clasificar objetos en imagenes mediante un transformer de deteccion en tiempo real.

El modelo es relevante por su tamano reducido (20,1 millones de parametros y un repositorio de 0,2 GB), lo que lo hace apto para inferencia en hardware modesto. Se ha entrenado con Hugging Face Jobs sobre una GPU a10g-small durante 2000 pasos con un learning rate de 1e-4 y un scheduler coseno. Alcanza un mAP50-95 de 0,2791 y un mAP50 de 0,3889 en el conjunto de evaluacion.

La ficha se basa en la informacion publica disponible en Hugging Face. La model card es auto-generada y no documenta la composicion exacta del dataset ni los usos previstos, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (transformer de deteccion en tiempo real) con backbone ResNet-18 |
| Parametros totales | 20.128.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de clase dependen del dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

RT-DETR v2 es un detector end-to-end basado en transformer que elimina la necesidad de componentes post-procesado como NMS. El modelo base PekingU/rtdetr_v2_r18vd emplea un backbone ResNet-18 para extraer caracteristicas y un decoder transformer para predecir directamente las cajas y las clases. El ajuste fino conserva esta arquitectura y solo modifica los pesos para adaptarlos al dominio de ADE20K.

El entrenamiento se realizo con Hugging Face Jobs en hardware a10g-small, con AdamW fused (beta 0,9 y 0,999, epsilon 1e-8), learning rate de 1e-4, batch de entrenamiento de 16, batch de evaluacion de 32, scheduler coseno con warmup del 10 % y 2000 pasos totales (aproximadamente 6,19 epocas). La model card no especifica el numero de imagenes ni la composicion exacta del dataset de entrenamiento, y no se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica instancias de las categorias "thing" de ADE20K.
- Prediccion end-to-end sin NMS, propia de la familia RT-DETR.
- Salida con cajas delimitadoras y puntuaciones de confianza por clase.
- Integracion con la libreria transformers (pipeline object-detection).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente visual de deteccion.
- Capacidades multilingues no aplicables.

## Casos de uso

- Deteccion de objetos en escenas interiores y exteriores: el modelo se usaria para localizar objetos cotidianos en imagenes de escenas, aprovechando su entrenamiento sobre las categorias "thing" de ADE20K.
- Pre-etiquetado de datasets de vision: sirve para generar cajas candidatas que luego se revisan manualmente, reduciendo el coste de anotacion.
- Prototipado rapido de pipelines de deteccion: con 20,1 millones de parametros y pesos safetensors, se puede cargar con transformers y ejecutar en una GPU consumer para validar una idea en minutos.
- Filtrado y moderacion de contenido visual: deteccion de presencia de determinadas clases de objetos en imagenes subidas por usuarios.
- Analisis de imagenes en dispositivos con recursos limitados: el tamano reducido del modelo permite desplegarlo en GPUs de gama media o en entornos con VRAM ajustada.
- Investigacion y experimentacion con RT-DETR: sirve como punto de partida para ajustes finos adicionales sobre dominios especificos, dado que ya esta adaptado a un subconjunto de ADE20K.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model card):

| Metrica | Valor |
|---|---|
| Loss | 7,2897 |
| mAP50-95 | 0,2791 |
| mAP50 | 0,3889 |
| mAP75 | 0,3022 |

Evolucion del entrenamiento (seleccion de pasos):

| Paso | Epoca | Validation loss | mAP50-95 | mAP50 | mAP75 |
|---|---|---|---|---|---|
| 200 | 0,6192 | 9,8564 | 0,1189 | 0,1721 | 0,1287 |
| 600 | 1,8576 | 7,8490 | 0,2292 | 0,3245 | 0,2496 |
| 1000 | 3,0960 | 7,4380 | 0,2607 | 0,3669 | 0,2811 |
| 1400 | 4,3344 | 7,3365 | 0,2731 | 0,3816 | 0,2977 |
| 1800 | 5,5728 | 7,2893 | 0,2787 | 0,3883 | 0,3016 |
| 2000 | 6,1920 | 7,2897 | 0,2791 | 0,3889 | 0,3022 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precision completa dado el tamano del modelo (20,1 millones de parametros, repositorio de 0,2 GB); el consumo real depende del tamano de imagen de entrada y del batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento se realizo en una a10g-small.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers (pipeline object-detection), endpoints de Hugging Face (tag endpoints_compatible). No se documentan pesos GGUF ni soporte explicito de llama.cpp u Ollama, que no son adecuados para este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rt-detr-v2-object-detection-ade20k-things-det | 20,1 M | no aplica | 0,2791 | apache-2.0 | Hugging Face |
| PekingU/rtdetr_v2_r18vd (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros detectores de la familia RT-DETR | no disponible | no aplica | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La model card es auto-generada y no documenta la composicion del dataset ni los usos previstos; la evaluacion se limita a un unico conjunto no descrito.
- El mAP50-95 de 0,2791 es moderado; el modelo puede fallar en objetos pequenos, ocluidos o de clases poco representadas.
- Las clases detectables corresponden a las categorias "thing" de ADE20K; fuera de ese vocabulario el modelo no predice etiquetas utiles.
- Riesgo de falsos positivos y de calibracion imperfecta de las puntuaciones de confianza, habitual en detectores ajustados con pocas epocas.
- No se documentan sesgos especificos, pero al entrenarse sobre ADE20K puede heredar los sesgos de composicion de escenas de ese dataset.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y del dataset ADE20K antes de desplegar en produccion.
- No apto para tareas de texto, razonamiento, codigo ni agentes; su uso esta limitado a deteccion de objetos en imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/train-org/rt-detr-v2-object-detection-ade20k-things-det
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
