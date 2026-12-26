# SamCChauhan/SteelDefectNet

## Resumen

SteelDefectNet es un modelo ligero de deteccion de objetos de un solo paso, obtenido mediante ajuste fino de YOLO11n (variante Nano) de Ultralytics sobre el conjunto de datos NEU-DET, una base de referencia para la deteccion de defectos superficiales en acero laminado en caliente. Lo han desarrollado Sam Chauhan, Jonathan Stanfill, William Churchill y Matheus Valle, y su objetivo es localizar y clasificar seis tipos de defecto (crazing, inclusion, patches, pitted_surface, rolled-in_scale y una sexta clase no detallada en la informacion disponible) prediciendo cajas delimitadoras, clase y puntuacion de confianza en una unica pasada forward.

El interes del proyecto radica en su perfil de compromiso entre deteccion y falsas alarmas: sobre el conjunto de test de 360 imagenes de NEU-DET, la linea base seleccionada alcanza una probabilidad de deteccion del 73,8 %, 0,56 falsas alarmas por imagen y un 66,2 % de mAP@50, con la mayor precision y el menor numero de falsas alarmas por imagen entre las tres estrategias de entrenamiento evaluadas. Con 2,61 millones de parametros, 6,4 GFLOPs y un checkpoint de 5,51 MB, es un candidato realista para inspeccion industrial en tiempo real sobre hardware modesto.

Es relevante ahora por su caracter de referencia abierta y reproducible para investigacion en vision artificial aplicada a control de calidad, ademas de servir como punto de partida de transferencia desde un backbone COCO a un dominio industrial muy especifico. La model card, sin embargo, esta incompleta en algunos apartados (no se detallan tipos de cuantizacion, idiomas ni el nombre de la sexta clase), por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics, variante Nano; red neuronal convolucional de deteccion de objetos de una sola etapa) |
| Parametros totales | 2,61 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable (modelo de vision; entrada de imagen 640 x 640, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |

Datos adicionales relevantes: tarea object-detection, framework Ultralytics / PyTorch, 6 clases, entrada de 640 x 640, coste computacional de 6,4 GFLOPs en modelo fusionado, umbral de confianza seleccionado 0,29, checkpoint de 5,51 MB y fecha de publicacion 26 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados `yolo11n.pt` (entrenados sobre COCO) y se ajusta por transferencia sobre el NEU Surface Defect Database (NEU-DET). NEU-DET consta de 1.800 imagenes en escala de grises de 200 x 200 pixeles, 300 por cada una de las seis clases, con anotaciones de etiqueta de clase y caja delimitadora. El pipeline de entrenamiento utiliza Ultralytics, que reescala la entrada a 640 x 640 y aplica las transformaciones estandar del framework.

Se evaluaron tres estrategias de entrenamiento distintas y se selecciono como linea base la que obtuvo mayor precision y menos falsas alarmas por imagen sobre el conjunto de test de 360 imagenes. No se especifican en la informacion disponible el numero de epocas, el optimizador, la tasa de aprendizaje, la composicion exacta del split ni si hubo aumento de datos adicional; tampoco se mencionan tecnicas como RLHF, decodificacion especulativa ni atencion lineal, que no aplican o no se describen para este tipo de modelo. Se recomienda usar el umbral de confianza 0,29 y un IoU de 0,70 para inferencia, segun los ejemplos de la model card.

## Capacidades

- Deteccion de objetos de una sola etapa: localiza defectos mediante cajas delimitadoras `[x_min, y_min, x_max, y_max]` en pixeles desde la esquina superior izquierda, con etiqueta de clase y puntuacion de confianza.
- Clasificacion en seis categorias de defecto superficial de acero laminado en caliente: `crazing`, `inclusion`, `patches`, `pitted_surface`, `rolled-in_scale` y una sexta clase cuyo nombre no se detalla en la informacion disponible.
- Inferencia de una unica pasada forward con latencia medida de 5,1 a 6,9 ms por imagen en NVIDIA Tesla T4 (sin preprocesado ni postprocesado).
- Salida estructurada accesible por API de Ultralytics (`result.boxes`), adecuada para integrarse en pipelines programaticos.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, ni capacidades multilingues, de audio o de vision generativa: es un detector puro.
- Capacidad de ajuste adicional (fine-tuning) sencilla por ser un modelo pequeno y ligero.

## Casos de uso

- Inspeccion automatica en linea de acabado: el detector corre a 5-6 ms por imagen en T4 y puede analizar la superficie de lamina de acero a la velocidad de la cadena de produccion, activando alarmas cuando la puntuacion de confianza supera el umbral de 0,29.
- Control de calidad en prototipos de fabrica: los 5,51 MB de checkpoint permiten desplegar el modelo en dispositivos edge o en GPU de gama baja para monitorizar lineas piloto y recoger estadisticas de defectos por clase.
- Investigacion sobre deteccion de defectos: sirve como linea base reproducible (66,2 % mAP@50, 73,8 % probabilidad de deteccion) para comparar nuevas tecnicas de aumento de datos, funciones de perdida o backbones.
- Sistemas de inspeccion asistida por humano: el modelo prelocaliza defectos sobre imagenes y presenta las cajas al operario, que confirma o descarta, reduciendo el esfuerzo de escaneo visual.
- Clasificacion y triaje de lotes historicos: aplicar el modelo a un archivo de imagenes de produccion para etiquetar automaticamente lotes con presencia de `inclusion`, `patches`, etc., y priorizar los que requieren revision manual.
- Transferencia a otros dominios industriales: empezar desde los pesos afinados y reentrenar con un dataset propio (por ejemplo, defectos en aluminio o textiles) aprovechando las caracteristicas ya aprendidas por el backbone YOLO11n.
- Integracion en tuberias de CI/CD de vision: pruebas de regresion que ejecutan el modelo sobre un conjunto de imagenes de referencia y validan que las predicciones siguen superando un umbral de rendimiento antes de desplegar una nueva version.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de NEU-DET (360 imagenes), linea base seleccionada:

| Metrica | Valor |
|---|---|
| Probabilidad de deteccion | 73,8 % |
| Falsas alarmas por imagen | 0,56 |
| mAP@50 | 66,2 % |
| Precision | La mayor entre las tres estrategias evaluadas (valor numerico no disponible) |
| Tiempo de inferencia | 5,1 - 6,9 ms por imagen (NVIDIA Tesla T4, excluyendo preprocesado y postprocesado) |
| Coste computacional | 6,4 GFLOPs a 640 x 640 (modelo fusionado) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre el mismo conjunto (por ejemplo, Faster R-CNN o variantes YOLOv8/YOLO11 mayores); tampoco se detallan valores numericos de recall, F1 ni mAP@50-95.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 2,61 M de parametros y un checkpoint de 5,51 MB; con una entrada de 640 x 640 el consumo de memoria es muy reducido (del orden de cientos de MB incluyendo activaciones y buffer de entrada), aunque no se proporciona una cifra exacta.
- GPU recomendadas: NVIDIA Tesla T4 (donde se midio 5,1-6,9 ms/imagen); cualquier GPU consumer con soporte CUDA es suficiente, incluida una RTX 4090 o incluso GPUs de gama de entrada.
- Cabe en GPU consumer: si, con amplio margen; el coste de 6,4 GFLOPs y 2,61 M de parametros es compatible con GTX 16xx/RTX 20xx en adelante y con dispositivos edge con CUDA o incluso CPU para inferencia de baja frecuencia.
- Opciones de despliegue: el repositorio usa el framework Ultralytics (`YOLO(weights).predict(...)`), por lo que es desplegable con `ultralytics` y PyTorch; no se confirman en la informacion disponible exportaciones a ONNX, TensorRT, OpenVINO, TFLite, GGUF ni soporte en Ollama, vLLM o TGI (que no son el entorno natural de este modelo). El propio repositorio incluye un cuaderno interactivo de Colab.
- Latencia y throughput estimados: latencia de 5,1 a 6,9 ms por imagen en Tesla T4 segun dos ejecuciones de validacion; el throughput correspondiente (del orden de 145-195 imagenes por segundo sin batching y sin preprocesado) no se publica de forma explicita.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria. Como referencia estructural, los pesos base `yolo11n.pt` de Ultralytics (entrenados en COCO) tienen 2,6 M de parametros aproximadamente, pero no estan entrenados para defectos de acero y por tanto no son comparables en rendimiento sobre NEU-DET. Otras variantes de YOLO11 (S, M, L, X) existen en Ultralytics pero no se aportan metricas de comparacion en la model card.

| Modelo | Parametros | Contexto/Entrada | Rendimiento en NEU-DET | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SteelDefectNet (YOLO11n) | 2,61 M | 640 x 640 | 66,2 % mAP@50; 73,8 % probabilidad de deteccion; 0,56 falsas alarmas/imagen | AGPL-3.0 | Hugging Face (`SamCChauhan/SteelDefectNet`) |
| YOLO11n COCO (Ultralytics) | ~2,6 M | 640 x 640 | no disponible (no entrenado en NEU-DET) | AGPL-3.0 | Ultralytics |
| Otros modelos de deteccion de defectos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conjunto de entrenamiento pequeno: NEU-DET tiene 1.800 imagenes de 200 x 200 pixeles en escala de grises; el modelo puede no generalizar bien a otras condiciones de iluminacion, camaras, resoluciones, superficies no grises o aceros con acabados distintos.
- Tasa de falsas alarmas no despreciable: 0,56 falsas alarmas por imagen en test; en produccion con miles de imagenes esto se traduce en revisiones manuales frecuentes si no se calibra el umbral de confianza.
- Probabilidad de deteccion del 73,8 %: aproximadamente uno de cada cuatro defectos reales puede quedar sin detectar, por lo que no es adecuado como unico mecanismo de control en aplicaciones criticas.
- Riesgo de alucinacion: como todo detector de objetos, puede generar cajas espurias en texturas complejas o marcas de agua, especialmente con umbrales bajos.
- Sesgos: no hay informacion disponible sobre sesgos de dominio; al entrenarse solo con imagenes en escala de grises de NEU-DET, puede fallar en imagenes en color o con defectos no representados en las seis clases.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte. El uso en productos propietarios o en servicios en red requiere cumplir con AGPL (liberar el codigo derivado y ofrecer el codigo fuente a usuarios del servicio); para uso comercial que no quiera estas obligaciones es necesario adquirir una licencia alternativa de Ultralytics.
- La model card no detalla la sexta clase de defecto (los tags y tablas de ejemplo solo listan cinco nombres completos), lo que limita la documentacion completa del etiquetado.
- No se han publicado datos de cuantizacion, exportacion a formatos de despliegue ni verificacion en otras GPU, por lo que los requisitos de hardware fuera de Tesla T4 son estimaciones.
- El modelo tiene 2 descargas y 0 likes en el momento de la consulta: es una publicacion muy reciente y no ha sido validada de forma independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamCChauhan/SteelDefectNet
- Cuaderno interactivo de Colab: https://huggingface.co/SamCChauhan/SteelDefectNet/colab
- Imagen de ejemplo de predicciones: https://huggingface.co/SamCChauhan/SteelDefectNet/blob/main/examples/steel-defect-predictions.png
- Ejemplos de anotaciones reales (ground truth) citados en la model card: https://huggingface.co/SamCChauhan/SteelDefectNet/tree/main/ground-truth (crazing.png, inclusion.png, patches.png, pitted_surface.png, rolled-in_scale.png)
- Dataset NEU-DET (referencia del autor, sin URL explicita en la informacion disponible): no disponible
- Repositorio Ultralytics YOLO11: no disponible en la informacion proporcionada
