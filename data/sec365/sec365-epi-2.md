# Sec365/sec365-epi-2

## Resumen

Sec365 EPI-2 es un modelo de deteccion de objetos especializado en equipos de proteccion individual (EPI) para manos, ojos y pies: guantes, gafas de proteccion y botas. Lo desarrolla Sec365, un autor independiente, y se publica como segundo modelo de una serie abierta de vision por computador orientada a seguridad laboral, complementaria a Sec365 EPI-1 (casco y chaleco). El modelo resuelve un hueco concreto: la mayoria de detectores abiertos de EPI se centran en el casco, mientras que los accidentes graves mas frecuentes afectan a manos, ojos y pies. EPI-2 no solo detecta la presencia del EPI, sino tambien su ausencia (mano sin guante, ojo sin gafas, pie sin bota).

Tecnicamente es un detector RF-DETR en variante Small, exportado a ONNX en FP32 a resolucion de 512 px, con un peso de aproximadamente 114 MB. Se entrena sobre el dataset BIDJOE/ppe-14classes (28.821 imagenes), remapeado de 14 a 6 clases. La documentacion, las etiquetas y el pipeline estan en portugues, lo que lo hace directamente util para entornos de seguridad laboral en Brasil y Portugal.

Es relevante ahora porque ofrece una licencia Apache-2.0 sin restricciones, un formato ONNX listo para despliegue en produccion y una documentacion honesta de sus limites, algo poco habitual en modelos de nicho con cero descargas y cero likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (variante Small, transformer de deteccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 512 px) |
| Tipos de cuantizacion | FP32 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | portugues (documentacion y etiquetas de clase) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`epi-2.onnx`) |
| Tarea | object-detection |
| Clases | luva, oculos, bota, sem_luva, sem_oculos, sem_bota |
| Resolucion de entrada | 512 px |
| Tamano del repo | 0,2 GB (~114 MB el modelo ONNX) |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR, un detector transformer con licencia Apache-2.0 que combina un backbone de extraccion de caracteristicas con un decoder DETR para prediccion de cajas y clases. La variante empleada es Small a 512 px de resolucion de entrada, exportada a ONNX en precision FP32. No se detallan en la informacion disponible el numero de parametros, la composicion exacta del backbone ni innovaciones adicionales de atencion o decodificacion.

El entrenamiento parte del dataset BIDJOE/ppe-14classes, con 28.821 imagenes en formato YOLO procedentes de Roboflow Universe ("PPEs", CC BY). Las 14 clases originales se remapean a 6 clases centradas en manos, ojos y pies, y se convierten a COCO. El pipeline de entrenamiento es reproducible mediante scripts (`download_dataset.py`, `yolo_to_coco.py`, `train.py`, `export_onnx.py`), con 16 epocas configuradas y entrenamiento sobre una RTX 3060 de 12 GB. El checkpoint final se selecciona en la epoca 2 por mejor mAP50:95 EMA, ya que las epocas posteriores muestran reflujo, atribuido a objetos pequenos (guantes y gafas en frames completos). No se documenta uso de RLHF, DPO ni tecnicas de aumento mas alla del remapeo y redimensionado a 416 px del dataset original.

## Capacidades

- Deteccion de objetos en imagenes y video con seis clases: `luva`, `oculos`, `bota`, `sem_luva`, `sem_oculos`, `sem_bota`.
- Deteccion de ausencia de EPI (mano sin guante, ojo sin gafas, pie sin bota), no solo de presencia.
- Inferencia sobre imagenes individuales (`foto.jpg`) y sobre video (`video.mp4`) mediante `infer.py`.
- Salida visual con codificacion por color: verde para EPI presente, rojo para EPI ausente.
- Exportacion a ONNX para despliegue en entornos con runtime ONNX (no requiere PyTorch en produccion).
- Capacidad multilingue limitada al portugues en documentacion y etiquetas; las clases son terminos en portugues.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision multimodal generativa ni audio.

## Casos de uso

- Monitorizacion de linea de produccion: el modelo procesa el flujo de video de una camara fija y marca en rojo las manos sin guante en puestos de manipulacion, permitiendo alertas al supervisor cuando se detecta `sem_luva` de forma sostenida.
- Control de acceso a zonas de riesgo: en la entrada a areas con riesgo ocular o de pisada, se ejecuta inferencia sobre la imagen de la camara de acceso y se bloquea o registra el paso si aparece `sem_oculos` o `sem_bota`.
- Auditoria de cumplimiento de EPI: procesamiento por lotes de grabaciones historicas para generar informes de incidencia por turno, usando las seis clases para cuantificar exposiciones sin proteccion.
- Analitica de seguridad y formacion: extraccion de estadisticas de frecuencia de ausencia de EPI por puesto y franja horaria, para dirigir sesiones de formacion y ajustar la dotacion de equipos.
- Integracion en sistemas de videovigilancia existentes: al ser ONNX y ligero (~114 MB), se puede desplegar en el mismo servidor de grabacion o en un mini PC con GPU de gama media, sin rehacer la infraestructura de camaras.
- Prototipado rapido en obra o planta: el pipeline reproducible (`download_dataset.py`, `train.py`) permite hacer fine-tuning con fotos propias del centro de trabajo cuando el rendimiento del modelo base cae por iluminacion baja o EPI sucio.
- Deteccion combinada con Sec365 EPI-1: ejecutar ambos modelos en paralelo para cubrir casco, chaleco, guantes, gafas y botas en un unico pipeline de seguridad.

## Benchmarks y rendimiento

Metricas reportadas por el autor en el split de validacion (imagenes no vistas en entrenamiento):

| Metrica | Valor |
|---|---|
| mAP50 | 0,599 |
| mAP50:95 | 0,301 |
| Precision | 0,678 |
| Recall | 0,591 |
| Tamano del modelo | ~114 MB (ONNX, FP32, RF-DETR Small @512) |
| Hardware de entrenamiento | RTX 3060 12 GB |

No se han publicado resultados comparativos con otros detectores en la informacion disponible. Como referencia del mismo autor, Sec365 EPI-1 reporta un mAP50 de 0,938, pero sobre clases distintas (casco y chaleco), por lo que no es directamente comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (~114 MB en FP32) y la resolucion de 512 px, el consumo es bajo y cabe en GPUs consumer de gama baja.
- GPU recomendadas: RTX 3060 12 GB (usada para entrenamiento); para inferencia es suficiente una GPU consumer de 4-8 GB o incluso CPU con runtime ONNX, aunque no se documentan latencias.
- Cabe en GPU consumer: si, por tamano y formato ONNX.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), con el script `infer.py` incluido; no se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Clases EPI | Licencia | Formato | mAP50 | Contexto / entrada |
|---|---|---|---|---|---|---|
| Sec365 EPI-2 | Deteccion de objetos | guantes, gafas, botas + ausencias | Apache-2.0 | ONNX | 0,599 | 512 px |
| Sec365 EPI-1 | Deteccion de objetos | casco, chaleco + ausencias | no disponible | no disponible | 0,938 | no disponible |
| RF-DETR (base) | Deteccion de objetos generica | no aplica | Apache-2.0 | safetensors / ONNX | no disponible | no disponible |

No se dispone de datos de otros detectores de EPI abiertos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset es mayoritariamente de obra e industria generica; en planta real con luz baja o EPI sucio puede requerir fine-tuning con fotos propias.
- Las clases `sem_luva`, `sem_oculos` y `sem_bota` solo funcionan si la mano, el rostro o el pie estan visibles en el encuadre; si el objeto no aparece, no hay deteccion de ausencia.
- Las imagenes del dataset se redimensionaron a 416 px; los detalles pequenos (guante fino en un frame 4K) exigen recorte previo.
- Riesgo de falsos negativos y positivos: precision 0,678 y recall 0,591, valores moderados que desaconsejan uso como unico mecanismo de control.
- El autor indica explicitamente que el modelo es una ayuda de monitorizacion y no una certificacion regulatoria; no debe usarse como base unica para sanciones o decisiones laborales.
- El entrenamiento se detuvo en la epoca 2 por reflujo posterior; el margen de mejora con mas datos o ajustes no esta documentado.
- Sesgos conocidos: no se documentan analisis de sesgo por tono de piel, genero o tipo de EPI; el dataset de origen puede introducir sesgos de dominio (industria generica).
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el dataset de origen (Roboflow Universe, CC BY) tiene su propia atribucion que debe respetarse.
- Documentacion y etiquetas solo en portugues; la integracion en sistemas en castellano requiere mapeo de clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-epi-2
- Modelo complementario Sec365 EPI-1: https://huggingface.co/Sec365/sec365-epi-1
- Modelo Sec365 SAC-1 (SLM con MoE): https://huggingface.co/Sec365/sec365-sac-1
- Dataset BIDJOE/ppe-14classes: https://huggingface.co/datasets/BIDJOE/ppe-14classes
- Dataset original PPEs en Roboflow Universe: https://universe.roboflow.com/personal-protective-equipment/ppes-kaxsi
- Sitio del autor: https://Sec365.ia.br
