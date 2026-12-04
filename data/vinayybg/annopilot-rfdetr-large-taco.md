# Vinayybg/annopilot-rfdetr-large-taco

## Resumen

RF-DETR Large fine-tuned on TACO es un modelo de deteccion de objetos desarrollado por el usuario Vinayybg como componente "especialista" de AnnoPilot, una herramienta de anotacion de imagenes asistida por IA creada para el curso AI Vision de la SRH University Heidelberg. Se trata de un fine-tuning del checkpoint RF-DETR Large de Roboflow (licencia Apache-2.0) sobre el dataset TACO de residuos, especializado en nueve clases de basura.

El modelo resuelve un problema acotado: detectar y localizar residuos de nueve categorias concretas (botella, tapon, lata metalica, envase de cup, carton-papel, bolsa-envoltorio, cigarrillo, plastico miscelaneo y otros) para asistir en el etiquetado automatico de imagenes. No es un detector generalista: solo conoce esas nueve clases y, para cualquier otra, AnnoPilot recurre a otro modelo.

Es relevante por su caracter practico y reproducible: publica pesos (~135 MB), particiones de datos con semilla fija, metricas sobre un conjunto de test reservado y comandos de reproduccion. Su rendimiento medido (mAP@[.5:.95] de 0.342 sobre 300 imagenes de test) lo situa por encima del especialista Small previo (0.299) en ocho de las nueve clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), checkpoint base rf-detr-large-2026 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | .pth (checkpoint_best_total.pth, ~135 MB) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Large de Roboflow, un detector basado en transformer (DETR) disenado para deteccion en tiempo real, y se somete a fine-tuning supervisado sobre el dataset TACO de residuos (Proenca y Simoes, 2020). El entrenamiento se realizo en una GPU Tesla T4 en Kaggle con la libreria rfdetr 1.12.0, a resolucion 704, con un maximo de 50 epocas y parada temprana anticipada. El mejor mAP de validacion EMA fue 0.3627 en la epoca 13.

Las particiones de datos (825 imagenes de entrenamiento, 150 de validacion, 225 de calibracion y 300 de test) se generaron con el script del repositorio usando semilla 42. Las imagenes de test y calibracion no se usaron ni para entrenar ni para seleccionar la epoca, lo que da validez a las metricas reportadas. No se documentan detalles sobre aumento de datos, funcion de perdida especifica ni tecnicas de RLHF/DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en imagenes para nueve clases de residuos: bottle, cap_lid, can_metal, cup_container, carton_paper, bag_wrapper, cigarette, plastic_misc y other.
- Localizacion con cajas delimitadoras (bounding boxes) y puntuaciones de confianza.
- Integracion como detector "especialista" dentro de AnnoPilot, que descarga los pesos automaticamente y verifica su SHA256.
- Inferencia en CPU funcional (3-4 segundos por imagen), ademas de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision por computador.
- No dispone de modo thinking, vision generativa, audio ni procesamiento de texto.

## Casos de uso

- Anotacion asistida de imagenes de residuos: preetiquetar automaticamente objetos en fotos de basura para que un humano revise y corrija, reduciendo el tiempo de etiquetado manual en flujos de AnnoPilot.
- Construccion de datasets de deteccion de basura: generar cajas candidatas sobre imagenes nuevas de TACO o dominios similares y filtrar por umbral de confianza antes de la revision humana.
- Clasificacion y localizacion en proyectos de reciclaje: identificar botellas, latas, cartones y plasticos en imagenes para sistemas de triaje o analisis de residuos.
- Investigacion academica en vision artificial: servir como baseline reproducible para comparar fine-tunings de RF-DETR sobre TACO, gracias a las particiones con semilla fija y las metricas publicadas.
- Prototipado rapido en CPU: al requerir solo 3-4 segundos por imagen en CPU, permite desplegar demos o validaciones en entornos sin GPU.
- Auditoria de calidad de anotaciones: cruzar las detecciones del modelo con etiquetas existentes para detectar objetos omitidos o mal etiquetados en un dataset.
- Educacion: usado como ejemplo practico en el curso AI Vision de la SRH University Heidelberg para ilustrar fine-tuning de detectores y evaluacion con conjuntos reservados.

## Benchmarks y rendimiento

Resultados sobre 300 imagenes de test reservadas de TACO (896 objetos), no usadas para entrenamiento ni calibracion:

| Medida | Large (este modelo) | Small (especialista previo) |
|---|---|---|
| mAP@[.5:.95] | 0.342 (IC 95%: 0.315-0.385) | 0.299 (0.271-0.344) |
| AP50 | 0.445 | 0.392 |
| AP75 | 0.358 | 0.320 |
| IoU medio de cajas emparejadas (score >= 0.3) | 0.882 | 0.884 |

Diferencia pareada sobre las mismas imagenes: +0.042 mAP (IC 95%: 0.019-0.064). Large es mejor en ocho de las nueve clases; carton_paper rinde mejor con el modelo Small. El modelo es debil en clases vagas o muy pequenas (other, cigarette, plastic_misc). No se publican comparaciones con otros detectores generalistas (YOLO, DETR estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa ~135 MB y el entrenamiento se hizo en una Tesla T4, lo que sugiere que cabe en GPUs de gama media.
- GPU recomendadas: Tesla T4 (usada en entrenamiento), H100, A100 o RTX 4090 como opciones de mayor rendimiento; no se documentan cifras de throughput en GPU.
- Cabe en GPU consumer: probablemente si, dado el tamano del checkpoint y el uso de T4; no se confirma VRAM minima exacta.
- Opciones de despliegue: libreria rfdetr 1.12.0; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector).
- Latencia: aproximadamente 3-4 segundos por imagen en CPU; throughput en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@[.5:.95] en TACO test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Large TACO (este) | no disponible | no aplica | 0.342 | Apache-2.0 | Hugging Face (Vinayybg) |
| RF-DETR Small TACO (especialista previo) | no disponible | no aplica | 0.299 | no disponible | no disponible |
| RF-DETR Large base (Roboflow) | no disponible | no aplica | no evaluado en TACO | Apache-2.0 | Roboflow |

No se dispone de datos comparativos con otros detectores (YOLOv8, YOLO11, DETR, DINO) sobre el mismo conjunto de test en la informacion proporcionada.

## Limitaciones y advertencias

- Solo conoce nueve clases; cualquier objeto fuera de ellas no sera detectado correctamente y requiere otro modelo en el pipeline de AnnoPilot.
- Rendimiento debil en clases vagas o de objetos muy pequenos: other, cigarette y plastic_misc.
- Sesgos potenciales derivados del dataset TACO (composicion, condiciones de captura, geografia), no documentados en detalle.
- Riesgo de falsos positivos y negativos inherente a un mAP moderado (0.342); se recomienda revision humana en flujos de anotacion.
- El uso del dataset TACO puede estar sujeto a los terminos propios de tacodataset.org, independientes de la licencia Apache-2.0 del modelo.
- Latencia en CPU de 3-4 segundos por imagen, poco adecuada para aplicaciones en tiempo real sin GPU.
- No hay informacion sobre cuantizacion, por lo que el despliegue en hardware muy limitado no esta caracterizado.
- Proyecto academico con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Vinayybg/annopilot-rfdetr-large-taco
- Repositorio de codigo AnnoPilot: https://github.com/Vinayybg/annopilot
- Dataset TACO: https://tacodataset.org
- RF-DETR (Roboflow): no disponible enlace directo en la informacion proporcionada
