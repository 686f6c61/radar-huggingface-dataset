# Srinjoy99/sensation-detector-small

## Resumen
SENSATION Detector Small es un modelo de deteccion de objetos basado en la arquitectura D-FINE, desarrollado por Srinjoy99 a partir del modelo base `ustc-community/dfine-small-obj365` y afinado para la aplicacion SENSATION, una asistente de voz orientada a personas ciegas o con baja vision. Su particularidad es que amplia el vocabulario de deteccion de D-FINE con once clases criticas para la navegacion urbana y de interiores: puertas, escaleras, escaleras mecanicas, pasos de cebra, bordillos, postes, bolardos, troncos de arbol, pasamanos, barreras y ascensores, que los modelos publicos D-FINE no reconocen.

El modelo cuenta con 10.731.405 parametros y se distribuye con pesos en safetensors y en formato ONNX, lo que permite inferencia en tiempo real tanto con PyTorch/transformers como con ONNX Runtime en entornos sin PyTorch. El repositorio ocupa aproximadamente 0,1 GB, lo que facilita su despliegue en dispositivos con recursos limitados.

Su relevancia actual radica en que cubre un nicho de accesibilidad poco atendido por los detectores genericos de objetos, ofreciendo un compromiso razonable entre el rendimiento en clases viales habituales (aproximadamente un punto de mAP por debajo del modelo base en las nueve clases evaluadas) y la capacidad de detectar elementos de navegacion especificos con tasas de acierto variables segun la clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos end-to-end basado en transformer de dimensiones finas, derivado de DETR) |
| Parametros totales | 10.731.405 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, imagenes de entrada de 416x416, 512x512 y 640x640 segun benchmarks) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de deteccion visual; las etiquetas estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo se basa en D-FINE Small, un detector de objetos end-to-end de la familia DETR con refinamiento de cajas en dimensiones finas. Se obtuvo mediante ajuste fino del modelo `ustc-community/dfine-small-obj365`, preentrenado sobre el conjunto Objects365. La model card indica que el ajuste anadio once clases nuevas relevantes para personas invidentes (puertas, escaleras, escaleras mecanicas, pasos de cebra, bordillos, postes, bolardos, troncos de arbol, pasamanos, barreras y ascensores), aunque no detalla el numero de tokens, la composicion exacta del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables habituales en deteccion de objetos). Tampoco se documenta el numero de imagenes de entrenamiento ni los hiperparametros utilizados.

El autor evalua el modelo sobre un conjunto de validacion de Open Images: 1.704 imagenes de calle para las nueve clases viales habituales (persona, coche, autobus, camion, bicicleta, motocicleta, semaforo, senal de stop y boca de incendios) y conjuntos independientes por clase para las once clases nuevas, sin que el entrenamiento las haya visto segun la model card. Las metricas de las clases nuevas se reportan como tasa de deteccion ("Found" y "False alarm" con limite del 50%) y AUC de ordenacion.

## Capacidades
- Deteccion de objetos en tiempo real sobre imagenes de calle e interiores, con cajas delimitadoras y puntuaciones de confianza.
- Reconocimiento de aproximadamente 376 clases de objetos, entre ellas las nueve clases viales de D-FINE y once clases nuevas orientadas a accesibilidad (puertas, escaleras, escaleras mecanicas, pasos de cebra, bordillos, postes, bolardos, troncos de arbol, pasamanos, barreras y ascensores).
- Deteccion potenciada de clases utiles para navegacion, como sillas de ruedas (85,3 AP), papeleras (94,1 AP) y senales de trafico (60,0 AP), donde mejora al modelo base.
- Inferencia sin PyTorch mediante ONNX Runtime, con un ejemplo incluido en el repositorio.
- Integracion con la aplicacion SENSATION Voice Assistant (escritorio) para describir el entorno a personas invidentes.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni otras capacidades de lenguaje: es un modelo puramente discriminativo de deteccion de objetos.

## Casos de uso
- Navegacion asistida para personas ciegas o con baja vision: el modelo puede ejecutarse en tiempo real sobre la camara de un dispositivo y detectar obstaculos y elementos de paso como puertas, escaleras, bordillos o pasamanos, alimentando una descripcion por voz en la aplicacion SENSATION.
- Sistemas de alerta en movilidad urbana: integrado en una app movil o en un dispositivo vestible, el detector identifica pasos de cebra, postes y barreras con la ventana de imagen reducida (416x416 o 512x512) para mantener latencia baja en hardware modesto.
- Robotica de interior para acompanamiento: el modelo detecta puertas, escaleras mecanicas y ascensores con 47%, 64% y 0% de acierto respectivamente segun la model card; es util como componente complementario en robots que requieren reconocer accesos verticales, aunque el ascensor no es fiable.
- Analisis de accesibilidad de espacios publicos: procesado por lotes de fotografias de calles y edificios para auditar presencia de barreras, bordillos, pasamanos o escaleras, aprovechando la salida estructurada de cajas y etiquetas.
- Prototipado rapido con ONNX Runtime: al incluir un ejemplo en ONNX sin dependencia de PyTorch, puede desplegarse en entornos edge o en servidores ligeros para validar pipelines de deteccion antes de migrar a un modelo mayor.
- Investigacion en accesibilidad visual: punto de partida afinable para nuevas clases de navegacion o para comparar el impacto del ajuste fino sobre clases no vistas durante el entrenamiento, ya que la model card reporta tasas de acierto por clase.
- Deteccion de senales de trafico y elementos viales en video: el modelo mejora al base en senales de trafico (60,0 frente a 48,6 AP) y papeleras (94,1 frente a 90,0), por lo que resulta adecuado como detector de clases viales especificas en analisis de video urbano.

## Benchmarks y rendimiento

Clases habituales (1.704 imagenes de Open Images, AP a IoU 0,5, media de las nueve clases de persona a boca de incendios):

| Entrada | D-FINE small (base) | Este modelo |
|---|---:|---:|
| 640 x 640 | 86,0 | 85,0 |
| 512 x 512 | 85,8 | 84,5 |
| 416 x 416 | 84,4 | 83,7 |

Clases nuevas (Open Images, sin haber visto las imagenes durante el entrenamiento; "Found" y "False alarm" con limite del 50%, AUC de ordenacion):

| Clase | Imagenes con / sin | Found | False alarm | AUC |
|---|---:|---:|---:|---:|
| poste | 74 / 50 | 93% | 38% | 87 |
| pasamanos | 91 / 49 | 69% | 41% | 71 |
| bordillo | 83 / 62 | 64% | 18% | 79 |
| escalera mecanica | 55 / 45 | 64% | 13% | 82 |
| paso de cebra | 47 / 91 | 60% | 8% | 83 |
| puerta | 51 / 22 | 47% | 18% | 65 |
| barrera | 157 / 70 | 32% | 14% | 68 |
| escaleras | 43 / 40 | 28% | 15% | 62 |
| ascensor | 18 / 52 | 0% | 0% | 26 |

No hay numeros publicados para bolardos ni troncos de arbol porque no se han anotado suficientes imagenes.

Desglose por clase a 640 x 640 (AP a IoU 0,5, solo clases con mas de 40 cajas):

| Clase | Cajas en test | D-FINE small | Este modelo |
|---|---:|---:|---:|
| person | 1.922 | 81,3 | 81,2 |
| car | 1.053 | 79,3 | 80,9 |
| bus | 221 | 91,1 | 91,0 |
| truck | 206 | 87,3 | 84,4 |
| bicycle | 263 | 78,5 | 78,3 |
| motorcycle | 249 | 87,4 | 87,2 |
| traffic light | 225 | 70,7 | 71,0 |
| stop sign | 46 | 98,4 | 91,3 |
| fire hydrant | 74 | 100,0 | 100,0 |
| traffic sign | 210 | 48,6 | 60,0 |
| street light | 385 | 58,7 | 54,7 |
| trash can | 136 | 90,0 | 94,1 |
| wheelchair | 356 | 82,4 | 85,3 |
| table | 54 | 57,8 | 62,4 |
| door | 244 | no disponible | 54,0 |
| stairs | 133 | no disponible | 51,0 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 10,7 millones de parametros y pesos en punto flotante de 32 bits, los pesos ocupan aproximadamente 43 MB, por lo que cabe en GPUs de gama baja y en CPU.
- GPU recomendadas: no se especifican en la informacion disponible. El modelo es lo bastante pequeno para ejecutarse en cualquier GPU consumer moderna y en CPU mediante ONNX Runtime, aunque no hay latencias publicadas.
- Cabe en GPU de consumo: si, por el tamano del repositorio (0,1 GB) y por el formato ONNX incluido; el autor menciona que la variante nano "necesita una cuarta parte del trabajo", lo que sugiere que la small tambien es ligera.
- Opciones de despliegue: pipeline de transformers (`pipeline("object-detection")`), ONNX Runtime con el archivo `onnx/model.onnx` y el ejemplo `example.py` del repositorio, y despliegue compatible con inference endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La arquitectura D-FINE esta orientada a deteccion en tiempo real y el modelo base se evalua a resoluciones de 416x416, 512x512 y 640x640.

## Comparativa con modelos similares

| Modelo | Parametros | Clases relevantes de accesibilidad | mAP medio (9 clases viales, 640) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Srinjoy99/sensation-detector-small | 10,7 M | 11 clases nuevas (puertas, escaleras, etc.) | 85,0 | Apache 2.0 | Hugging Face |
| Srinjoy99/sensation-detector-nano | ~4 M | Subconjunto menor (peor en pasamanos y barreras) | no disponible | no disponible en la informacion | Hugging Face |
| ustc-community/dfine-small-obj365 | ~10 M (base) | 0 (no conoce las 11 clases) | 86,0 | no disponible en la informacion | Hugging Face |

La comparativa mas directa es con el modelo base D-FINE small: este modelo pierde aproximadamente un punto de mAP en las nueve clases viales habituales a cambio de anadir once clases de accesibilidad, con aciertos variables (muy buenos en postes y pasamanos, nulos en ascensores). La variante nano reduce parametros y coste pero pierde precisamente en clases como pasamanos, barreras y farolas de calle. No se dispone de datos comparativos con otros detectores de accesibilidad.

## Limitaciones y advertencias
- El rendimiento en las clases nuevas es muy desigual: los ascensores tienen 0% de acierto y los pasamanos, puertas, barreras y escaleras presentan tasas de deteccion por debajo del 70%. No es fiable como unico detector para esas clases.
- Falsos positivos altos en algunas clases nuevas: 38% de falsos positivos en postes y 41% en pasamanos, lo que puede generar alertas innecesarias en produccion.
- Sesgo potencial hacia imagenes de calles e interiores de Open Images; no se documenta evaluacion en condiciones de iluminacion adversa, lluvia, oclusiones o camaras de baja calidad.
- La model card indica que la aplicacion SENSATION todavia carga los modelos publicos D-FINE y que este modelo no esta integrado por defecto en la app; su uso directo requiere descarga manual y ejecucion via transformers u ONNX.
- Riesgo de alucinacion en el sentido de confusiones entre clases: el autor senala que el modelo clasifica macetas como jarrones y farolas lejanas como postes, y detecta barreras y escaleras con baja seguridad.
- No se documentan datos de entrenamiento ni proceso de cuantizacion; la licencia Apache 2.0 permite uso comercial, pero no hay garantia de idoneidad para aplicaciones criticas de seguridad.
- No disponible informacion sobre sesgos por genero, etnia o edad en las clases detectadas (por ejemplo, persona o silla de ruedas).
- El conteo de imagenes de validacion por clase nueva es pequeno (18 a 157 imagenes), de modo que las tasas reportadas tienen alta incertidumbre estadistica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Srinjoy99/sensation-detector-small
- Modelo base: https://huggingface.co/ustc-community/dfine-small-obj365
- Variante nano: https://huggingface.co/Srinjoy99/sensation-detector-nano
- Modelo de distancia: https://huggingface.co/Srinjoy99/sensation-distance
- Modelo de comandos: https://huggingface.co/Srinjoy99/sensation-commands
- Repositorio y aplicacion SENSATION: https://github.com/GhoshSrinjoy/SENSATION-Voice-assistant
- Open Images (conjunto de evaluacion): https://storage.googleapis.com/openimages/web/index.html
- Documentacion de transformers: https://huggingface.co/docs/transformers
- Fotografia de ejemplo (porch.jpg): https://www.flickr.com/photos/kaja_a/5217382812
- Video de ejemplo (stream.jpg): https://commons.wikimedia.org/wiki/File:Walking_in_Matoaka,_West_Virginia-h1YOHswXNqo.webm
