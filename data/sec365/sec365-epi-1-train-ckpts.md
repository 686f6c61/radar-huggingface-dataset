# Sec365/sec365-epi-1-train-ckpts

## Resumen

Sec365 EPI-1 es un detector de objetos especializado en equipos de proteccion individual (EPI) en entornos laborales, desarrollado por Sec365 dentro de su campana de seguridad en el trabajo. El repositorio contiene los checkpoints brutos de entrenamiento del modelo, no el modelo de inferencia listo para usar, que se publica por separado en `Sec365/sec365-epi-1`. La arquitectura base es RF-DETR Nano, un transformer de deteccion con licencia Apache-2.0, ajustado sobre el dataset `jhboyo/ppe-dataset`.

El modelo resuelve una tarea acotada y bien definida: detectar tres clases (casco de proteccion, ausencia de casco y chaleco reflectante) en imagenes. Con 15.500 imagenes y 60.991 anotaciones COCO, el entrenamiento se completo en 20 epocas sobre una unica RTX 3060 de 12 GB en aproximadamente tres horas y media, lo que lo convierte en un ejemplo de ajuste eficiente de un detector moderno en hardware de consumo.

Su relevancia practica esta en el ambito de la seguridad laboral: permite automatizar la verificacion del uso de EPI en obra, planta industrial o almacen mediante vision por computador. El export ONNX FP32 de unos 108 MB facilita el despliegue en entornos de produccion sin dependencia del ecosistema PyTorch. La model card esta redactada en portugues y declara ese idioma como unico, aunque al tratarse de un detector de imagenes el idioma no afecta a la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (transformer de deteccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | ONNX FP32; no se documentan otras variantes |
| Idiomas soportados | portugues (segun model card); irrelevante para la tarea de vision |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch Lightning (.ckpt), PyTorch (.pth) y ONNX (.onnx) |
| Clases detectadas | capacete, sem_capacete, colete |
| Resolucion de entrada | no disponible |
| Tamano del repo | 1,9 GB |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Nano, un detector de objetos construido sobre un transformer con mecanismo de atencion (DETR, Detection Transformer) en su variante ligera. RF-DETR combina un backbone de extraccion de caracteristicas con un decoder transformer que predice directamente las cajas y las clases, eliminando la necesidad de anclas o de supresion no maxima compleja. La variante Nano esta disenada para inference en tiempo real en hardware modesto.

El ajuste se realizo sobre el dataset `jhboyo/ppe-dataset`, compuesto por 15.500 imagenes con 60.991 objetos anotados en formato COCO, distribuidos en tres clases: casco presente, casco ausente y chaleco. Se entrenaron 20 epocas con batch size 8 y acumulacion de gradiente 2 (batch efectivo 16), learning rate 1e-4, sobre una RTX 3060 de 12 GB durante aproximadamente 3 horas y 30 minutos. El repositorio incluye checkpoints intermedios (epocas 9 y 19), el ultimo checkpoint, variantes EMA y best, y un export ONNX FP32 de unos 108 MB. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes con tres clases: casco de proteccion, ausencia de casco y chaleco reflectante.
- Prediccion de cajas delimitadoras y etiquetas de clase en una sola pasada (arquitectura DETR, sin NMS).
- Export ONNX para despliegue multiplataforma e integracion en pipelines de inferencia.
- Inferencia sobre imagenes individuales mediante el script `infer.py` incluido en la model card.
- Checkpoints EMA y best para seleccionar el mejor estado del entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de la vision.
- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones.

## Casos de uso

- Monitorizacion de seguridad en obra: el detector se aplica sobre camaras fijas para verificar en tiempo real si los operarios llevan casco y chaleco, generando alertas cuando se detecta la clase `sem_capacete`.
- Auditoria de imagenes historicas: procesamiento por lotes de fotografias de inspeccion para cuantificar el cumplimiento de EPI por turno o por zona mediante el export ONNX.
- Control de acceso a zonas de riesgo: integracion del modelo en un pipeline de vision que valida el EPI antes de permitir la entrada a areas de maquinaria o altura.
- Analitica de cumplimiento normativo: generacion de informes agregados de uso de EPI a partir de las detecciones, utiles para auditorias de prevencion de riesgos laborales.
- Despliegue en dispositivos de borde: el tamano reducido del ONNX (108 MB) y la variante Nano permiten ejecutar la inferencia en equipos con GPU modesta o incluso CPU en escenarios de baja frecuencia.
- Prototipado rapido de sistemas de seguridad: el repositorio de checkpoints permite reanudar el entrenamiento o ajustar el modelo a nuevas clases de EPI partiendo de los pesos EMA/best.
- Investigacion en deteccion de EPI: los checkpoints brutos y las metricas de validacion sirven como linea base reproducible para comparar tecnicas de aumento de datos o arquitecturas alternativas.

## Benchmarks y rendimiento

Metricas de validacion declaradas por el autor en la model card:

| Metrica | Valor |
|---|---|
| mAP50 | 0,938 |
| mAP50:95 | 0,677 |
| Precision | 0,912 |
| Recall | 0,888 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una RTX 3060 de 12 GB fue suficiente para completar las 20 epocas en aproximadamente 3 h 30 min con batch 8 y acumulacion 2.
- Inferencia: el export ONNX FP32 ocupa unos 108 MB; la VRAM necesaria es modesta y no se documenta de forma explicita. Por el tamano del modelo, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de alto throughput. La variante Nano esta pensada para hardware de gama media.
- Despliegue: ONNX Runtime para el export `.onnx`; PyTorch para los `.pth`; PyTorch Lightning para reanudar el entrenamiento desde los `.ckpt`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia de categoria, el modelo compite con otros detectores de EPI basados en YOLO (YOLOv8, YOLOv11) y con variantes mayores de RF-DETR, pero no se aportan metricas de esos sistemas para una comparacion rigurosa.

| Modelo | Parametros | Contexto | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 EPI-1 (RF-DETR Nano) | no disponible | no aplica | 0,938 | Apache-2.0 | Hugging Face |
| Alternativas YOLO para EPI | no disponible | no aplica | no disponible | varía (AGPL/GPL en YOLO) | multiple |
| RF-DETR Nano base | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene checkpoints de entrenamiento, no un modelo listo para produccion; para inferencia debe usarse `Sec365/sec365-epi-1`.
- El modelo solo detecta tres clases; no cubre otros EPI como guantes, gafas, calzado de seguridad o proteccion auditiva.
- El dataset de entrenamiento (`jhboyo/ppe-dataset`) puede introducir sesgos de iluminacion, angulo de camara, geografia o demografia que afecten a la generalizacion.
- Riesgo de falsos negativos en la clase `sem_capacete`: un recall de 0,888 implica que aproximadamente un 11 % de las instancias positivas podrian no detectarse, algo critico en un contexto de seguridad.
- No se documentan pruebas en condiciones adversas (lluvia, poca luz, oclusiones, cascos de colores atipicos).
- El modelo no es un sistema de seguridad certificado; cualquier uso en prevencion de riesgos laborales debe acompanarse de supervision humana y validacion en el dominio concreto.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que los pesos derivados de RF-DETR y del dataset de origen mantengan compatibilidad.
- El idioma declarado es portugues, aunque al ser un detector de imagenes no afecta a la inferencia; la documentacion y las etiquetas estan en portugues.
- No se publican resultados de benchmarks comparativos ni pruebas de robustez.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/Sec365/sec365-epi-1-train-ckpts
- Modelo de inferencia listo para usar: https://huggingface.co/Sec365/sec365-epi-1
- Dataset de entrenamiento: https://huggingface.co/datasets/jhboyo/ppe-dataset
- RF-DETR (arquitectura base): no disponible en la informacion proporcionada
- Paper de RF-DETR: no disponible en la informacion proporcionada
