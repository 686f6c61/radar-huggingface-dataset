# Travor278/ict-zn-agent

## Resumen

`Travor278/ict-zn-agent` es un paquete de pesos para la deteccion de cortocircuitos en placas de electrolisis de zinc a partir de imagenes termicas infrarrojas en falso color. Lo publica el usuario Travor278 y esta vinculado a un trabajo academico (se compara con la tesis de grado de Zhou Canzong). No es un modelo de lenguaje: es un conjunto de detectores de objetos y modelos auxiliares de un sistema de inspeccion ("agente") que localiza placas en cortocircuito y las clasifica en tres niveles de gravedad (leve, medio y grave).

El nucleo es un detector YOLO11s entrenado con la libreria Ultralytics sobre 1193 fotogramas anotados de 16 cubas de una planta de zinc (mayo de 2023, un fotograma cada 30 minutos). Sobre el detector se apoyan un libro de evidencias con calibracion de probabilidad, un regrador termico y un modelo de prediccion de agravamiento. El paquete incluye ademas detectores de comparacion (Faster R-CNN, DETR, RT-DETR-L, YOLO11m) y variantes con particion aleatoria frente a particion por fechas.

Su relevancia es metodologica: documenta con detalle como la particion aleatoria por fotogramas adyacentes infla las metricas (mAP@0.5:0.95 pasa de 77,1 a 23,3 al cambiar a particion por fechas en YOLO11s), y publica resultados de test limpios. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector principal); incluye YOLO11m, RT-DETR-L, Faster R-CNN R50-FPN y DETR R50 como comparativas |
| Parametros totales | no disponible (no se indica el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (deteccion de objetos; entrada de imagen a 1280 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 (YOLO11 y RT-DETR-L); los pesos Faster R-CNN y DETR conservan BSD-3-Clause y Apache-2.0 respectivamente |
| Formato de pesos | `.pt` (PyTorch/Ultralytics), `.pkl` (pickle de scikit-learn y clases del proyecto), `.npy`, `.json` |

## Arquitectura y entrenamiento

El detector principal es un YOLO11s de Ultralytics afinado para tres clases (`slight`, `middle`, `serious`) con entrada de 1280 px. Se entrenaron dos variantes: una base y otra aumentada con 1316 imagenes sinteticas de interferencia generadas por un modulo propio llamado ElecAug; la confianza de esta segunda actua como "segundo experto" en el libro de evidencias. La particion es por fechas: entrenamiento del 1 al 16 de mayo, validacion del 17 al 19 y test del 20 al 31 (419 fotogramas). Todos los umbrales y modelos se seleccionaron solo con los primeros 19 dias.

El sistema completo anade tres componentes no neuronales o auxiliares: un libro de evidencias con cascada por etapas y calibracion de visualizacion (`ledger.pkl`), un regrador termico que reasigna la gravedad segun la evidencia de la imagen termica (`grader.pkl`) y un modelo de prediccion de agravamiento (`forecast.pkl`). Tambien se incluyen una tabla de busqueda color falso a indice de calor (`palette_lut.npy`) y el paso de placa por cuba (`pitch.json`). Para el caso del cobre (solo demostracion, sin modelo entrenado) se aportan reglas y plantillas geometricas.

## Capacidades

- Deteccion de placas en cortocircuito sobre imagenes termicas infrarrojas en falso color, con tres niveles de gravedad.
- Modo de clase unica (`short`) para localizar cortocircuitos sin clasificar gravedad.
- Reclasificacion termica de la gravedad mediante el regrador.
- Prediccion de agravamiento a corto plazo con probabilidad de visualizacion.
- Cascada de evidencias con umbrales de parada por etapa y calibracion de confianza.
- Comparativas reproducibles con Faster R-CNN, DETR y RT-DETR-L bajo el mismo protocolo.
- Reglas de demostracion para electrolisis de cobre (sin modelo entrenado, solo parametros).
- No soporta tool calling, agentes linguisticos ni capacidades multilingues: es un sistema de vision por computador.

## Casos de uso

- Inspeccion automatica de cubas de zinc: procesar fotogramas termicos cada 30 minutos y generar alertas de placas en cortocircuito con nivel de gravedad, sustituyendo la revision manual de 16 cubas.
- Priorizacion de mantenimiento: usar el modelo de prediccion de agravamiento para ordenar las placas candidatas a intervencion; en el test, la cobertura de las 3 primeras placas por fotograma sube del 22 % (azar) al 69 %.
- Triaje en planta con deteccion de clase unica: cuando solo interesa localizar el cortocircuito sin graduarlo, la variante `y11s_1cls` alcanza mAP50 de 0,85 en test.
- Auditoria de calidad de anotaciones: comparar el detector base con el aumentado (ElecAug) para detectar fotogramas donde la evidencia termica contradice la etiqueta.
- Investigacion sobre fugas de datos: reutilizar las particiones por fecha y aleatoria incluidas para cuantificar el sesgo de metricas por fotogramas adyacentes.
- Prototipado en electrolisis de cobre: aplicar la cadena de reglas y plantillas geometricas sobre las 1282 imagenes de demostracion para explorar deteccion sin entrenamiento.
- Integracion en un pipeline de inspeccion: cargar los `.pt` con Ultralytics y los `.pkl` con el codigo del proyecto para construir un servicio de alertas por cuba.

## Benchmarks y rendimiento

Resultados en los dias de test (20-31 de mayo, 419 fotogramas):

| Metrica | Deteccion sola | Sistema con agente |
|---|---|---|
| Falsos positivos de placa | 1227 | 949 |
| Recuperacion de placas | 0,823 | 0,820 |
| Recuperacion de placas graves | 0,4 % | 33,5 % |
| Cobertura de las 3 primeras placas (prediccion de agravamiento) | 22 % (azar) | 69 % |

Comparativa de detectores (mAP@0.5:0.95 / @0.75 / @0.5), protocolo de la tesis:

| Modelo | Particion aleatoria | Particion por fechas |
|---|---|---|
| Faster R-CNN | 74,2 / 78,5 / 90,8 | 19,3 / 13,1 / 40,7 |
| DETR | 48,8 / 51,9 / 80,9 | 8,2 / 4,0 / 21,3 |
| RT-DETR-L | 75,9 / 80,3 / 89,4 | 21,6 / 16,4 / 44,1 |
| YOLO11s | 77,1 / 83,4 / 92,5 | 23,3 / 18,2 / 47,6 |

El detector principal obtiene mAP50 de 0,48 en las tres clases y 0,85 en clase unica (calculo de Ultralytics). El autor advierte que el 47,6 de la tabla y el 0,48 difieren por el metodo de interpolacion de AP, y que no son comparables con la tabla 5-5 de la tesis (otro conjunto de 1000 imagenes y correccion de distorsion previa).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un YOLO11s a 1280 px es ligero y cabe con holgura en GPUs de consumo, pero el paquete no publica cifras.
- GPU recomendadas: no disponibles; por tamano del modelo, una RTX 4090 o superior permite inferencia a 1280 px con margen. Para los modelos de comparacion (Faster R-CNN, DETR, RT-DETR-L) se requiere mas memoria.
- GPU de consumo: el detector YOLO11s es apto para GPU de consumo; el resto de comparativas, no confirmado.
- Despliegue: Ultralytics (carga directa de `.pt`); los `.pkl` requieren el codigo del proyecto, que no esta publicado. No se documentan opciones como vLLM, llama.cpp ni TGI (no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | mAP@0.5:0.95 (fechas) | Licencia |
|---|---|---|---|---|---|
| YOLO11s (este paquete) | Detector de objetos | no disponible | no aplica | 23,3 | AGPL-3.0 |
| RT-DETR-L | Detector transformer | no disponible | no aplica | 21,6 | AGPL-3.0 |
| Faster R-CNN R50-FPN | Detector de dos etapas | no disponible | no aplica | 19,3 | BSD-3-Clause (pesos base) |
| DETR R50 | Detector transformer | no disponible | no aplica | 8,2 | Apache-2.0 (pesos base) |

Las cuatro alternativas se entrenaron con el mismo protocolo y conjunto de datos, por lo que la comparacion es directa dentro de este dominio.

## Limitaciones y advertencias

- El conjunto de datos no es publico; solo se distribuyen pesos y parametros, lo que impide reproducir el entrenamiento.
- El codigo del proyecto no esta publicado: los `.pkl` contienen clases propias y objetos de scikit-learn, y solo deben cargarse desde fuentes de confianza por el riesgo de ejecucion arbitraria de pickle.
- El modelo depende del paleta de color falso de una camara concreta; cambiar de camara o de paleta exige reentrenar.
- El indice de calor es una magnitud relativa, no una temperatura absoluta.
- La recuperacion de placas graves es baja (33,5 % con el sistema completo, 0,4 % sin el), por lo que no debe usarse como unico criterio de seguridad.
- El caso del cobre es solo una demostracion con reglas ajustadas sobre 100 segmentos anotados manualmente y sin validacion de campo; sus resultados estan sesgados al alza y solo pueden calificarse como "sospecha de cortocircuito".
- La particion aleatoria produce metricas infladas por fuga entre fotogramas adyacentes; cualquier evaluacion debe hacerse por fechas.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red; los pesos derivados de Faster R-CNN y DETR mantienen ademas sus licencias originales.
- No se documentan sesgos demograficos ni linguisticos (no aplica), pero si un posible sesgo de dominio: el modelo solo se ha evaluado en una planta y un periodo concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Travor278/ict-zn-agent
- Ultralytics (libreria y pesos base YOLO11): https://github.com/ultralytics/ultralytics
- RT-DETR (Ultralytics): https://docs.ultralytics.com/models/rtdetr/
- Faster R-CNN (torchvision): https://pytorch.org/vision/stable/models/faster_rcnn.html
- DETR (facebook/detr-resnet-50): https://huggingface.co/facebook/detr-resnet-50
- Tesis de referencia (Zhou Canzong): no disponible como enlace
- Codigo del proyecto: no disponible
