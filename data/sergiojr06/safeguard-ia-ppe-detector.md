# SergioJr06/safeguard-ia-ppe-detector

## Resumen

SafeGuard IA es un modelo experimental de deteccion de objetos basado en YOLOv8n, desarrollado por Sergio Eduardo Pereira Fonseca Junior (usuario SergioJr06) en el contexto de un proyecto de Ingenieria Informatica. Su proposito es detectar equipos de proteccion individual (EPI) en entornos industriales, incluyendo tanto la presencia de elementos como casco, chaleco, guantes, gafas y proteccion auditiva, como la ausencia de los mismos.

El modelo se ha entrenado mediante fine-tuning de `yolov8n.pt` con la libreria Ultralytics 8.4.30 sobre un conjunto de datos de Roboflow (EPI IA, version 1) que contiene 22.134 imagenes, de las cuales 20.175 corresponden al split de entrenamiento, 1.349 a validacion y 610 a test. La red es una CNN de deteccion en una sola etapa con 13 clases definidas en portugues, y la entrada configurada es de 640 x 640 pixeles.

Su relevancia es limitada y de caracter academico: el propio autor lo etiqueta como experimental, no ha publicado metricas sobre el split de test y las metricas de entrenamiento disponibles (mAP@0.50 del 63,66 %) indican un rendimiento moderado. Resulta util como referencia para prototipos de vision por computador en seguridad laboral, no para decisiones de seguridad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (CNN de deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 640 x 640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; etiquetas en portugues) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, checkpoint Ultralytics) |

Datos adicionales del checkpoint:

| Parametro | Valor |
|---|---|
| Checkpoint base | `yolov8n.pt` |
| Version de Ultralytics | 8.4.30 |
| Clases | 13 |
| Plataforma de entrenamiento | Kaggle |
| Epocas configuradas | 100 |
| Batch size configurado | 32 |
| Fecha del checkpoint | 28 de marzo de 2026 |

## Arquitectura y entrenamiento

SafeGuard IA emplea YOLOv8n, la variante "nano" de la familia YOLOv8 de Ultralytics. Se trata de una red neuronal convolucional de deteccion en una sola etapa que predice cajas delimitadoras y clases directamente sobre la imagen de entrada en una pasada, sin etapa de propuesta de regiones. La entrada configurada es de 640 x 640 pixeles. No se han publicado detalles sobre el numero de parametros ni sobre la composicion exacta de las capas.

El entrenamiento se realizo por fine-tuning del checkpoint `yolov8n.pt` sobre el dataset EPI IA (version 1) de Roboflow, con 22.134 imagenes en total (20.175 de entrenamiento, 1.349 de validacion y 610 de test), aunque el split de entrenamiento incluye versiones aumentadas de las imagenes originales. El preprocesamiento incluye correccion automatica de orientacion y redimensionado a 640 x 640; el aumento de datos aplica tres salidas por ejemplo de entrenamiento, brillo aleatorio entre -25 % y +25 %, desenfoque gaussiano de hasta 2,5 pixeles y ruido sal y pimienta en hasta el 1,49 % de los pixeles. Se configuraron 100 epocas con batch size 32, pero el numero exacto de epocas completadas no esta establecido por el checkpoint. No se documenta el uso de tecnicas como RLHF, DPO ni decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes mediante cajas delimitadoras y etiquetas de clase.
- Deteccion de presencia de cinco categorias de EPI: bota, capacete (casco), colete (chaleco), luvas (guantes), mascara, oculos (gafas de seguridad) y protetores auriculares (proteccion auditiva).
- Deteccion explicita de ausencia de EPI en cinco categorias: sem bota, sem capacete, sem luvas, sem oculos y sem protetor auricular.
- Deteccion de la clase persona (clase 6).
- Inferencia en imagenes individuales mediante la API de Ultralytics (`YOLO("best.pt")`).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de modelos de lenguaje.
- No dispone de modo de razonamiento (thinking mode), vision multimodal generativa, audio ni generacion de texto.

## Casos de uso

- Prototipos academicos de deteccion de EPI: el modelo se puede cargar con Ultralytics y ejecutar sobre imagenes de muestra para evaluar la viabilidad de la deteccion de casco, chaleco o guantes en un proyecto de fin de grado o trabajo de clase.
- Integracion en un backend de demostracion: el proyecto asociado combina el motor de vision en Python con un backend C# / ASP.NET Core, PostgreSQL y un panel Blazor, por lo que el modelo puede servir como componente de inferencia en ese tipo de arquitectura.
- Experimentos de comparacion de metodos: al estar basado en YOLOv8n, sirve como linea base para comparar con otros detectores o con versiones mayores de YOLOv8 en tareas de seguridad laboral.
- Analisis offline de imagenes autorizadas: el autor propone su uso en experimentos offline con imagenes no identificables y autorizadas, lo que encaja en auditorias internas de imagen fija sin datos personales.
- Generacion de conjuntos de prueba para validacion de pipelines: las 13 clases (incluidas las de ausencia) permiten construir pruebas de deteccion de incumplimientos de EPI en imagenes controladas.
- Docencia y formacion en vision por computador: por su tamano reducido (YOLOv8n) y su formato `best.pt`, es adecuado para explicar fine-tuning, aumento de datos y metricas de deteccion (precision, recall, mAP) en un aula.

## Benchmarks y rendimiento

Metricas agregadas de deteccion de cajas almacenadas en el checkpoint de entrenamiento:

| Metrica | Valor |
|---|---:|
| Precision | 65,06 % |
| Recall | 61,48 % |
| mAP@0.50 | 63,66 % |
| mAP@0.50:0.95 | 36,59 % |

Estas cifras corresponden a la ejecucion de entrenamiento/validacion registrada en el checkpoint. No se han publicado resultados sobre el split de test de 610 imagenes ni evaluaciones independientes en campo. Tampoco se proporcionan metricas por clase, intervalos de confianza ni replicaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de YOLOv8n con entrada de 640 x 640, el modelo es de tamano reducido y cabe en GPU de consumo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible; por la arquitectura YOLOv8n es esperable que funcione en GPU consumer (por ejemplo, RTX 3060 o superiores) y en CPU para inferencia puntual, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: si, previsiblemente, al ser la variante nano de YOLOv8; sin cifras oficiales de VRAM.
- Opciones de despliegue: Ultralytics / PyTorch (formato `best.pt`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integracion con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia estructural, el propio checkpoint deriva de `yolov8n.pt` de Ultralytics, pero no se aportan datos comparativos de rendimiento frente a otras variantes de YOLOv8 ni frente a otros detectores de EPI.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeGuard IA (YOLOv8n fine-tuned) | no disponible | imagen 640 x 640 | mAP@0.50 63,66 % (validacion) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo declara como experimental y destinado a experimentos educativos, prototipado y evaluacion de metodos, no a decisiones de seguridad en produccion.
- Precision y recall moderados: 65,06 % y 61,48 % respectivamente, lo que implica falsos positivos y falsos negativos relevantes.
- Sin evaluacion en test: no hay resultados publicados sobre el split de test de 610 imagenes ni evaluacion independiente en campo.
- Sin metricas por clase: no se conoce el rendimiento desagregado de cada una de las 13 clases.
- Clases de ausencia incompletas: el checkpoint detecta cinco tipos de ausencia de EPI, pero no incluye clases dedicadas de ausencia para mascara ni chaleco, aunque la aplicacion asociada soporte siete categorias de EPI. La deteccion de presencia no implica la ausencia del elemento.
- Sensibilidad al entorno: el rendimiento puede variar con iluminacion, angulo de camara, oclusion, resolucion de imagen, diseno del equipo y diferencias entre el entorno de entrenamiento y el de evaluacion.
- Representatividad del dataset no verificada: la licencia declarada del dataset compilado es dominio publico segun los metadatos de Roboflow, pero las licencias y atribuciones de los datasets originales no se han verificado.
- Ambiguedad en el split de entrenamiento: las 20.175 imagenes de entrenamiento incluyen versiones aumentadas, por lo que no equivalen a 20.175 fotografias originales unicas.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que impone obligaciones de distribucion del codigo fuente en caso de uso en red; debe revisarse antes de cualquier uso comercial.
- Privacidad: el autor recomienda usar datos autorizados y no publicar imagenes identificables ni registros laborales confidenciales sin autorizacion.
- No debe usarse como unica medida de seguridad ni como sustituto de profesionales de seguridad formados.
- Idiomas: las etiquetas estan en portugues, lo que puede requerir mapeo en aplicaciones en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioJr06/safeguard-ia-ppe-detector
- Proyecto original SafeGuard IA: https://github.com/SergioJr06/SafeGuardIA
- Proyecto academico de integracion (C# e IA): https://github.com/SergioJr06/Projeto_Integrador_C_Sharp_e_IA
- Dataset EPI IA (Roboflow, version 1): https://universe.roboflow.com/srgios-workspace-shtzf/epi-ia/dataset/1
