# yehort/yolo11s-1280-sar-person-e1-real

## Resumen

yolo11s-1280-sar-person-e1-real es un detector de objetos de una sola clase (persona) desarrollado por el usuario yehort, orientado especificamente a busqueda y rescate (SAR) con drones, tanto en entornos terrestres como maritimos. Se construye sobre los pesos base de YOLO11s de Ultralytics, reentrenado a una resolucion de entrada de 1280x1280 y especializado en la deteccion de personas en imagenes aereas de alta altitud, un dominio donde los objetos ocupan pocos pixeles y los detectores genericos rinden por debajo de lo deseable.

El modelo forma parte de una serie de experimentos autonomos del mismo autor (los modelos `yehort/*-sar-person-*`), y esta variante concreta, etiquetada como e1_real, se entrena exclusivamente con datos reales, sin mezcla sintetica. Los datos proceden de VisDrone2019-DET y SeaDronesSee v2, re-divididos por video para evitar fuga de fotogramas entre particiones. Esto lo hace relevante para investigadores que necesitan una linea base limpia y reproducible en deteccion de personas desde UAV.

La relevancia practica reside en su licencia y dominio: no es un modelo de proposito general, sino una herramienta de investigacion para SAR humanitario, con metricas publicadas sobre conjuntos de prueba reales y sin contaminacion sintetica. Su tamano (variante s de YOLO11) y su resolucion de inferencia lo situan en un punto de equilibrio entre precision sobre objetos pequenos y coste computacional asumible en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de una etapa tipo CNN, single-stage anchor-free con cabeza de deteccion |
| Parametros totales | no disponible (variante s de YOLO11; el autor no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible como artefacto publicado; los pesos se distribuyen en FP32 (best.pt) y ONNX opset 17 estatico 1280x1280 (cuantizacion INT8 posible via exportacion propia, no validada por el autor) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | other / research-only-inherited (hereda terminos de VisDrone: solo investigacion academica no comercial; SeaDronesSee acreditable a Varga, Kiefer, Messmer, Zell, Univ. Tubingen) |
| Formato de pesos | PyTorch Ultralytics (best.pt) y ONNX (best.onnx, opset 17, estatico 1280x1280, salida de cabeza cruda, requiere NMS externo) |

## Arquitectura y entrenamiento

La arquitectura es la de YOLO11s de Ultralytics, un detector de una etapa con backbone y neck convolucionales y cabeza de prediccion densa, sin mecanismos de atencion transformer. El modelo se inicializa desde los pesos preentrenados `yolo11s.pt` y se afina durante 50 epocas con batch 16, imgsz 1280, semilla 0 y optimizador automatico, manteniendo el resto de hiperparametros por defecto de Ultralytics (documentados en `args.yaml`). La resolucion de 1280 es clave para el dominio: permite resolver personas de pocos pixeles en tomas aereas que a 640 se perderian.

El entrenamiento usa 32.027 imagenes reales: 6.471 de VisDrone2019-DET train y 25.556 de SeaDronesSee v2 re-dividido por video. La proporcion de datos sinteticos es 0.000 (el tope de la serie es 0.10). El autor documenta el pipeline de sintesis (fondos cenitales de sd-turbo, recortes reales de personas con mascaras SAM2.1 solo de VisDrone-train, escalado 10-70 px, rotacion, sombras, ruido y JPEG) pero en esta variante no se emplea. No se menciona RLHF ni DPO, logicamente por tratarse de un detector. La innovacion tecnica destacable es la re-division por video de SeaDronesSee para evitar fuga de fotogramas entre train y test, lo que hace que las cifras no sean comparables al leaderboard oficial de SDS.

## Capacidades

- Deteccion de personas en imagenes aereas de dron, en escenarios terrestres y maritimos (nadadores incluidos).
- Deteccion de objetos pequenos gracias a la resolucion de entrada de 1280x1280.
- Clase unica: solo predice la categoria persona; no detecta vehiculos, animales ni otros objetos.
- Inferencia por imagen (no es un modelo de video nativo; el procesamiento de video se hace fotograma a fotograma).
- Exportacion a ONNX con cabeza cruda, lo que permite integrar NMS propio y desplegar en runtimes ligeros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision-lenguaje, audio ni generacion de texto.

## Casos de uso

- Busqueda y rescate maritimo: deteccion de nadadores y personas en el agua a partir de fotogramas 4K teselados 2x2, escenario para el que el modelo reporta mAP50 de 0.798 en el conjunto sds_test.
- Busqueda y rescate en entornos naturales: localizacion de excursionistas o personas perdidas en zonas de montana y bosque, con mAP50 de 0.537 en wisard_test (vuelo de luz visible nunca visto en entrenamiento).
- Vigilancia aerea de multitudes: conteo y localizacion de peatones en escenas urbanas densas, con mAP50 de 0.483 en VisDrone test-dev.
- Linea base de investigacion: punto de partida reproducible (codigo y semilla incluidos) para comparar tecnicas de aumento, mezcla sintetica o resoluciones alternativas en deteccion de personas desde UAV.
- Preprocesado para pipelines de triaje: primera etapa que propone regiones candidatas para que un operador humano o un modelo de mayor coste las revise, manteniendo el humano en el bucle.
- Despliegue en plataformas de bajo consumo: exportando a ONNX y aplicando cuantizacion INT8 propia, el modelo puede ejecutarse en hardware embarcado de dron, aunque el autor no valida esta ruta.
- Analisis post-mision: procesamiento por lotes de grabaciones de vuelo para generar mapas de calor de presencia de personas.

## Benchmarks y rendimiento

Resultados del autor sobre datos reales held-out (imgsz=1280, conf=0.001, IoU=0.6):

| Conjunto de prueba | mAP50 | mAP50-95 | Precision | Recall | F1 | ms/imagen (A100, incl. pre/post) |
|---|---|---|---|---|---|---|
| visdrone_test | 0.483 | 0.199 | 0.670 | 0.450 | 0.539 | 12.9 |
| sds_test | 0.798 | 0.367 | 0.831 | 0.826 | 0.829 | 8.7 |
| wisard_test | 0.537 | 0.141 | 0.652 | 0.512 | 0.574 | 10.05 |

Notas del autor: wisard_test corresponde a un vuelo de luz visible del conjunto WiSARD (Broyles, Hayner, Leung, IROS 2022), 264 imagenes y 1.022 personas, nunca usado en entrenamiento. visdrone_test es VisDrone2019-DET test-dev (1.610 imagenes) con clases pedestrian y people fusionadas en person. sds_test son 6 videos completos held-out mas el 15 % de las imagenes fijas de SeaDronesSee v2, con fotogramas 4K teselados 2x2; al re-dividir por video, las cifras no son comparables al leaderboard oficial de SDS.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32 a 1280x1280: del orden de 2-4 GB para el modelo y activaciones de una sola imagen; no confirmado por el autor.
- GPU recomendadas: A100 para las latencias publicadas (8,7-12,9 ms/imagen incluyendo pre y postproceso); H100 o L40S para mayor throughput en lote.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y probablemente en RTX 3060 de 12 GB; en tarjetas de 8 GB puede requerir reducir el tamano de lote.
- Opciones de despliegue: Ultralytics (best.pt) para inferencia directa; ONNX Runtime o TensorRT para best.onnx, anadiendo NMS externo porque la salida es cabeza cruda.
- Latencia y throughput: el autor solo publica milisegundos por imagen en A100 con pre y postproceso; no hay datos de throughput agregado ni de latencia en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yolo11s-1280-sar-person-e1-real | no disponible (YOLO11s) | 1280x1280 | no aplica | mAP50 0.483 / 0.798 / 0.537 en visdrone/sds/wisard | research-only-inherited | Hugging Face, 0 descargas |
| YOLO11s base (Ultralytics) | ~9,4 M (cifra publica de Ultralytics, no confirmada en esta ficha) | configurable, por defecto 640 | no aplica | no evaluado en estos conjuntos por el autor | AGPL-3.0 (Ultralytics) | ampliamente disponible |
| Otros runs de la serie yehort/*-sar-person-* | variantes | 1280 | no aplica | no disponible en la informacion proporcionada | research-only-inherited | Hugging Face |

No se dispone de datos de benchmarks de terceros sobre estos mismos conjuntos en la informacion proporcionada; la comparacion con YOLO11s base y con el resto de la serie queda por tanto cualitativa.

## Limitaciones y advertencias

- Licencia restrictiva: hereda los terminos de VisDrone (solo investigacion academica no comercial) y de SeaDronesSee; no apta para uso comercial sin autorizacion explicita de los titulares de los datos.
- No validada para uso operativo en seguridad de vidas: el propio autor advierte que una deteccion perdida puede costar una vida y exige mantener a un humano en el bucle.
- Clase unica: solo detecta personas; cualquier otro objeto sera ignorado.
- Recall moderado en escenas urbanas densas: 0.450 en visdrone_test, lo que implica que mas de la mitad de las personas no se detectan a IoU 0.6 en ese dominio.
- mAP50-95 bajo en todos los conjuntos (0.141-0.367), indicando localizacion imprecisa de las cajas.
- Riesgo de alucinacion en sentido amplio: falsos positivos con precision de 0.652-0.831 segun conjunto; en SAR esto puede generar movilizaciones innecesarias.
- Sesgo de dominio: entrenado con VisDrone (escenas urbanas) y SeaDronesSee (maritimo), con un unico vuelo de validacion en entorno salvaje (WiSARD); el rendimiento en otros entornos, condiciones nocturnas o climas adversos no esta evaluado.
- El ONNX exportado es estatico a 1280x1280 y entrega la cabeza cruda, por lo que requiere NMS externo y no admite entradas de otro tamano sin reexportar.
- Los conjuntos de datos originales son privados y no se redistribuyen; la reproducibilidad depende de obtener VisDrone y SeaDronesSee por los canales oficiales.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11s-1280-sar-person-e1-real
- Repositorio de codigo: incluido en el propio repo del modelo bajo `code/` (train.py, build_mix.py, compose_synth.py, convert_visdrone.py, convert_sds.py, evaluate.py)
- Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- VisDrone2019-DET: https://github.com/VisDrone/VisDrone-Dataset
- SeaDronesSee v2 (Varga, Kiefer, Messmer, Zell, Univ. Tubingen): no disponible en la informacion proporcionada
- WiSARD (Broyles, Hayner, Leung, IROS 2022): no disponible en la informacion proporcionada
