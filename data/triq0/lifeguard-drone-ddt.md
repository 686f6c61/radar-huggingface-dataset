# triq0/lifeguard-drone-ddt

## Resumen

Lifeguard Drone — DDT es un detector de objetos basado en Ultralytics YOLO11s, desarrollado por el usuario triq0 en el contexto de un proyecto de ingenieria de estudiante llamado Autonomous AI Lifeguard System. El modelo resuelve una tarea concreta: localizar personas en piscinas vistas desde camaras cenitales o montadas en altura, clasificandolas en tres categorias (`swimming`, `drowning`, `out_of_water`). Su relevancia radica en que forma parte de un pipeline de seguridad acuatica que combina deteccion, tracking (ByteTrack) y un motor de riesgo temporal.

Arquitectonicamente es una red YOLO11s de deteccion con 9.428.953 parametros, entrada fija de 640x640 y strides 8/16/32, inicializada desde `yolo11s.pt` y afinada completamente sobre un dataset de Roboflow Universe. El checkpoint publicado (`ddt_v2_final.pt`) pesa 19.183.578 bytes en FP16. No es un modelo de lenguaje ni un VLM: es exclusivamente vision por computador para una unica tarea de deteccion.

Es relevante ahora como ejemplo de aplicacion vertical de YOLO a un dominio de alto riesgo, pero el propio autor lo etiqueta como modelo de investigacion, no como dispositivo de seguridad, y su licencia esta sin resolver. El recall de `drowning` es bajo (0,462) y el modelo esta limitado a piscinas, no a aguas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s DetectionModel (escala `s`), strides 8/16/32 |
| Parametros totales | 9.428.953 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 640x640) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en FP16; no se documentan otras cuantizaciones) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | `other` con `license_name: unresolved` (estado sin resolver; no apto para uso comercial) |
| Formato de pesos | PyTorch checkpoint (`.pt`), FP16 |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11s de Ultralytics (framework 8.4.218) con 9.428.953 parametros y tres niveles de stride (8/16/32), lo que le permite detectar personas de distintos tamanos en la vista cenital de una piscina. Se inicializa desde los pesos preentrenados `yolo11s.pt` de Ultralytics y se somete a un fine-tuning completo sobre el dataset de deteccion de ahogamiento. La entrada de entrenamiento e inferencia es de 640x640 y debe coincidir con la de entrenamiento.

Sobre los datos de entrenamiento, la model card solo confirma que la fuente es el dataset *DrowningDetect* de Roboflow Universe y que cada etiqueta `drowning` fue asignada por un revisor humano, nunca de forma automatica. No se especifican el numero de imagenes de entrenamiento, la composicion exacta del dataset ni si hubo aumentos de datos, por lo que esos datos se consideran no disponibles. No se documenta RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo generativo. La innovacion destacable es de integracion: el score de la clase `drowning` se promedia en una ventana de 2 segundos para generar una pre-alerta a un operador humano, nunca una alarma autonoma.

## Capacidades

- Deteccion de personas en vistas cenitales de piscina en tres clases: `swimming`, `drowning` y `out_of_water`.
- Clasificacion de estado por fotograma individual: nadador en control, persona en apuros visible o persona fuera del agua.
- Salida de cajas delimitadoras con confianza por clase, compatible con el ecosistema Ultralytics.
- Integracion con tracking multiobjeto mediante ByteTrack para mantener identidades entre fotogramas.
- Generacion de un score de distress (confianza de la clase 1) que alimenta un motor de riesgo basado en reglas.
- Capacidad de pre-alerta tras promediar el score de `drowning` en 2 segundos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no es un modelo de lenguaje.
- No soporta vision general, audio ni modo thinking: es un detector de objetos de dominio especifico.

## Casos de uso

- Investigacion y docencia en vision por computador aplicada a seguridad acuatica: el modelo sirve como base reproducible para estudiar deteccion de ahogamiento en vistas cenitales, con pesos y checksum publicados.
- Demo de sistema de salvamento autonomo: se integra en el pipeline camara -> YOLO -> ByteTrack -> motor de riesgo -> panel de operador -> dron de rescate simulado, tal como describe el proyecto.
- Pre-alerta asistida a socorrista: el score de `drowning` promediado en 2 segundos genera una alerta para que un operador humano revise el fotograma o el video, manteniendo la decision final en la persona.
- Analisis forense o post-incidente de grabaciones de piscina: el detector permite localizar y etiquetar personas en fotogramas de video cenital para revision posterior por parte de un experto.
- Prototipado de sistemas de videovigilancia de piscinas en entornos controlados: util para validar arquitecturas de deteccion + tracking antes de invertir en modelos o datos propios.
- Benchmark de referencia para comparar detectores ligeros (YOLO11s y variantes) en dominios de vista aerea o cenital con clases desbalanceadas.
- Integracion en paneles de operador: la salida estructurada (clase, confianza, coordenadas) se consume facilmente en dashboards, como el demo publicado en `triq0/lifeguard-drone-demo`.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 217 imagenes de test no vistas en entrenamiento:

| Metrica | Valor |
|---|---|
| mAP50 (global) | 0,636 |
| AP50 clase `swimming` | 0,845 |
| AP50 clase `drowning` | 0,427 |
| Recall clase `drowning` | 0,462 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, al no ser un modelo de lenguaje. No se dispone de comparativas con otros detectores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un checkpoint FP16 de ~19 MB y ~9,4 M de parametros cabe holgadamente en cualquier GPU consumer con 2 GB o mas de VRAM a 640x640.
- GPU recomendadas: cualquier GPU moderna; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que puede correr incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos, y en iGPU con rendimiento limitado.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; tambien es posible servir con TorchServe o similar. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del backend de exportacion.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lifeguard Drone — DDT (YOLO11s) | 9,43 M | 640x640 | Deteccion de personas en piscina (3 clases) | `other` / unresolved | Hugging Face |
| YOLO11s base (Ultralytics) | ~9,4 M | 640x640 | Deteccion de objetos COCO (80 clases) | AGPL-3.0 / Enterprise | Ultralytics |
| Lifeguard Drone Z5CC (side-view) | no disponible | no disponible | Deteccion de personas en vista lateral de piscina | no disponible | Hugging Face (`triq0/lifeguard-drone-z5cc`) |

La comparativa con otros detectores especificos de ahogamiento no esta disponible en la informacion proporcionada. El modelo Z5CC del mismo autor cubre la vista lateral y es el complemento natural para un sistema completo de piscina.

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo de seguridad: una caja o un score alto de `drowning` en un fotograma no demuestra que alguien se este ahogando; se requiere evidencia temporal y contextual mas confirmacion humana.
- Recall de `drowning` limitado (0,462): el modelo deja escapar mas de la mitad de los casos reales de ahogamiento en el conjunto de test.
- Ambito restringido a piscinas: no es valido para aguas abiertas, playas, lagos, mar, camaras subacuaticas, footage aereo de dron ni camaras laterales de piscina.
- La clase `out_of_water` no es fiable segun el propio autor; no debe usarse como base para decisiones.
- Licencia sin resolver (`license_name: unresolved`): no esta autorizado el despliegue comercial mientras no se aclare.
- Riesgo de falsos positivos y negativos en condiciones de iluminacion, oclusion, agua turbia o aglomeracion de banistas; no se documentan evaluaciones de robustez.
- No debe usarse para identificar o perfilar individuos ni para vigilancia mas alla de la seguridad de la piscina.
- No se documentan sesgos demograficos ni de otro tipo, pero al ser un detector entrenado sobre un dataset acotado, es probable que su rendimiento varie con la poblacion y las condiciones de captura.
- No apto para alarmas o rescates automaticos sin intervencion humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/triq0/lifeguard-drone-ddt
- Modelo complementario (vista lateral): https://huggingface.co/triq0/lifeguard-drone-z5cc
- Demo con videos de test: https://huggingface.co/datasets/triq0/lifeguard-drone-demo
- Repositorio del proyecto: https://github.com/tarekmhmd/lifeguard-drone-dataset-analysis
- Estado de la licencia: https://huggingface.co/triq0/lifeguard-drone-ddt/blob/main/LICENSE_STATUS.md
- Instrucciones de inferencia: https://huggingface.co/triq0/lifeguard-drone-ddt/blob/main/INFERENCE.md
- Configuracion del runtime: https://huggingface.co/triq0/lifeguard-drone-ddt/blob/main/config.yaml
- Checksums: https://huggingface.co/triq0/lifeguard-drone-ddt/blob/main/SHA256SUMS.txt
