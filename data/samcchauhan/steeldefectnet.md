# SamCChauhan/SteelDefectNet

## Resumen

SteelDefectNet es un modelo de deteccion de objetos basado en YOLO11n (variante Nano de Ultralytics) afinado para localizar y clasificar seis tipos de defectos superficiales en acero laminado en caliente. Lo desarrollan Sam Chauhan, Jonathan Stanfill, William Churchill y Matheus Valle, y se publica en Hugging Face bajo el identificador `SamCChauhan/SteelDefectNet` con fecha de publicacion del 26 de diciembre de 2026.

El modelo resuelve un problema concreto de inspeccion visual industrial: detectar en una sola pasada cajas delimitadoras, clase de defecto y puntuacion de confianza sobre imagenes de superficies de acero. Se entrena sobre el dataset de referencia NEU-DET (1.800 imagenes en escala de grises de 200 x 200 pixeles, 300 por categoria) partiendo de pesos `yolo11n.pt` preentrenados en COCO.

Su relevancia practica radica en el equilibrio entre coste computacional y rendimiento: con 2,61 millones de parametros, 6,4 GFLOPs a 640 x 640 y un checkpoint de 5,51 MB, alcanza un 73,8 % de probabilidad de deteccion, 0,56 falsas alarmas por imagen y 66,2 % de mAP@50 en el conjunto de test de 360 imagenes. Es, por tanto, un candidato util para prototipos de control de calidad y para estudios de transferencia en vision industrial con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Nano), red de deteccion de objetos de una etapa |
| Parametros totales | 2,61 M |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 640 x 640) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, 5,51 MB), cargable con Ultralytics |

Datos adicionales de la model card: 6 clases de defecto, tarea object detection, framework Ultralytics/PyTorch, umbral de confianza seleccionado de 0,29, coste de 6,4 GFLOPs a 640 x 640 (modelo fusionado) y tiempo de inferencia de 5,1 a 6,9 ms por imagen en NVIDIA Tesla T4 (excluyendo preprocesado y postprocesado).

## Arquitectura y entrenamiento

SteelDefectNet emplea la arquitectura YOLO11n de Ultralytics, un detector de una etapa que en una unica pasada predice cajas delimitadoras, clases y confianza. El modelo parte de los pesos `yolo11n.pt` preentrenados en COCO y se afina sobre NEU-DET mediante transferencia de aprendizaje. La entrada se estandariza a 640 x 640, resolucion superior a la original del dataset (200 x 200), gestionada por el pipeline de Ultralytics con redimensionado y normalizacion automaticos.

El dataset de entrenamiento es el NEU Surface Defect Database (NEU-DET), con 1.800 imagenes en escala de grises de 200 x 200 pixeles, 300 por cada una de las seis categorias anotadas con clase y caja delimitadora. La model card menciona la evaluacion de tres estrategias de entrenamiento distintas, de las cuales la linea base seleccionada obtuvo la mayor precision y el menor numero de falsas alarmas por imagen. No se documentan en la informacion disponible el numero de tokens o epocas, la composicion exacta de los splits ni el uso de tecnicas de alineacion como RLHF o DPO (no aplicables en un detector de objetos).

## Capacidades

- Deteccion de objetos en una sola pasada con salida de cajas delimitadoras, etiqueta de clase y puntuacion de confianza.
- Clasificacion de seis categorias de defecto superficial en acero laminado en caliente: `crazing`, `inclusion`, `patches`, `pitted_surface` y las dos categorias restantes del conjunto NEU-DET (no detalladas completamente en la informacion disponible).
- Localizacion precisa mediante coordenadas `[x_min, y_min, x_max, y_max]` en pixeles referidas a la esquina superior izquierda de la imagen original.
- Umbral de confianza configurable (0,29 seleccionado como valor de referencia) y umbral de IoU ajustable (0,70 en el ejemplo de la model card).
- Procesamiento de imagenes en escala de grises, con redimensionado y normalizacion automaticos por parte de Ultralytics.
- Extraccion programatica de resultados mediante la API de Python de Ultralytics (`result.boxes`, `box.cls`, `box.conf`, `box.xyxy`).
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, vision multimodal descriptiva, tool calling, agentes ni multilingueismo.

## Casos de uso

- Inspeccion automatizada en linea de produccion: el modelo procesa imagenes de la superficie de bobinas de acero a 5,1-6,9 ms por imagen en T4, lo que permite evaluar la viabilidad de integrarlo en cadenas de inspeccion continua a velocidad industrial.
- Prototipado de control de calidad: con 2,61 M de parametros y un checkpoint de 5,51 MB, se puede desplegar en equipos de laboratorio o estaciones de inspeccion de bajo coste para validar flujos de deteccion antes de escalar a modelos mayores.
- Investigacion en deteccion de defectos superficiales: el modelo sirve como linea base reproducible sobre NEU-DET para comparar estrategias de aumento de datos, umbrales de confianza o funciones de perdida.
- Aprendizaje por transferencia: los pesos afinados pueden servir de punto de partida para nuevos dominios de inspeccion (otras aleaciones, recubrimientos, tejidos) con conjuntos de datos pequenos, aprovechando la arquitectura Nano.
- Flujos de inspeccion asistida por humano: el modelo genera cajas y etiquetas que un operario revisa, reduciendo el tiempo de cribado manual y documentando las detecciones con su confianza asociada.
- Evaluacion comparativa de detectores: al estar disponible con licencia AGPL-3.0 y pesos en PyTorch, permite reproducir experimentos de benchmarking frente a otros detectores de una etapa en el mismo dataset.
- Analisis de falsas alarmas en entorno industrial: la metrica de 0,56 falsas alarmas por imagen y el umbral de confianza de 0,29 permiten estudiar el compromiso entre sensibilidad y coste operativo de revision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de NEU-DET (360 imagenes):

| Metrica | Valor |
|---|---|
| Probabilidad de deteccion | 73,8 % |
| Falsas alarmas por imagen | 0,56 |
| mAP@50 | 66,2 % |
| Precision | La mas alta entre las tres estrategias evaluadas (valor numerico no disponible) |
| Recall | No disponible (valor numerico) |
| F1 | No disponible (valor numerico) |
| Tiempo de inferencia | 5,1-6,9 ms por imagen en NVIDIA Tesla T4 |
| Coste computacional | 6,4 GFLOPs a 640 x 640 (modelo fusionado) |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla. Las cifras de precision, recall y F1 figuran como metricas declaradas en los metadatos, pero solo se reporta el valor numerico de la probabilidad de deteccion, las falsas alarmas por imagen y el mAP@50.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,61 M de parametros y 5,51 MB de pesos, el modelo cabe holgadamente en cualquier GPU consumer (estimacion por debajo de 1 GB incluyendo buffers de inferencia a 640 x 640).
- GPU recomendadas: NVIDIA Tesla T4 es la referencia medida por el autor (5,1-6,9 ms por imagen). Cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU puede ejecutar la inferencia con latencias mayores no documentadas.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: Ultralytics (Python API), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, TFLite, entre otros, aunque no se documentan en la model card), y despliegue via `huggingface_hub` + `ultralytics`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: 5,1-6,9 ms por imagen en T4 (medidos en dos ejecuciones de validacion, excluyendo preprocesado y postprocesado). El throughput derivado seria de aproximadamente 145-196 imagenes por segundo en T4, calculado a partir de la latencia reportada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SteelDefectNet (YOLO11n afinado) | 2,61 M | Imagen 640 x 640 | 73,8 % probabilidad de deteccion, 0,56 FA/imagen, 66,2 % mAP@50 en NEU-DET test | AGPL-3.0 | Hugging Face (`SamCChauhan/SteelDefectNet`) |
| YOLO11n (Ultralytics, preentrenado COCO) | 2,61 M | Imagen 640 x 640 | No disponible en la informacion proporcionada | AGPL-3.0 | Ultralytics (`yolo11n.pt`) |
| Otros detectores afinados en NEU-DET | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de modelos comparables afinados sobre NEU-DET, por lo que la comparativa cuantitativa con alternativas de la misma categoria queda como no disponible. La unica referencia directa es el modelo base YOLO11n de Ultralytics, del que SteelDefectNet deriva por afinado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse exclusivamente sobre NEU-DET (acero laminado en caliente, imagenes en escala de grises de 200 x 200), el modelo puede generalizar mal a otras condiciones de iluminacion, materiales, resoluciones o tipos de defecto no representados.
- Riesgo de alucinacion: como detector de objetos, el riesgo se manifiesta como falsas detecciones. El autor reporta 0,56 falsas alarmas por imagen, lo que implica que en torno a una deteccion espuria cada dos imagenes en el conjunto de test; en produccion habria que ajustar el umbral de confianza (0,29 es el valor seleccionado) segun el coste de las falsas alarmas.
- Limitaciones de contexto o idioma: no aplica en el sentido de modelos de lenguaje; la limitacion es de dominio (solo acero laminado en caliente) y de resolucion de entrada (640 x 640 frente a originales de 200 x 200).
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte. El uso comercial es posible, pero obliga a liberar el codigo derivado bajo la misma licencia si se distribuye o se ofrece como servicio en red; conviene revisar las implicaciones antes de integrarlo en productos propietarios. Ultralytics aplica adicionalmente sus propios terminos para modelos y codigo.
- Caveat de produccion: las metricas se miden sobre 360 imagenes de test de un dataset de investigacion pequeno; no hay validacion en datos de planta real, con variabilidad de iluminacion, camaras o aceite superficial.
- Los tiempos de inferencia reportados excluyen preprocesado y postprocesado, por lo que la latencia real en un pipeline completo sera mayor.
- El repositorio figura con tamano 0,0 GB y 143 descargas en el momento de la consulta; la documentacion de las clases completas y de las tres estrategias de entrenamiento evaluadas no esta entera en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SamCChauhan/SteelDefectNet
- Demo interactiva en Colab: https://huggingface.co/SamCChauhan/SteelDefectNet/colab
- Imagen de vista previa: https://huggingface.co/SamCChauhan/SteelDefectNet/resolve/main/figures/social-preview.png
- Ejemplos de prediccion: https://huggingface.co/SamCChauhan/SteelDefectNet/tree/main/examples
- Ground truth por clase: https://huggingface.co/SamCChauhan/SteelDefectNet/tree/main/ground-truth
- Pesos del modelo: https://huggingface.co/SamCChauhan/SteelDefectNet/resolve/main/best.pt
- Repositorio Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
