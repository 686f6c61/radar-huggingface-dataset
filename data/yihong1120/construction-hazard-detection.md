# yihong1120/Construction-Hazard-Detection

## Resumen

Construction Hazard Detection es un conjunto de modelos de deteccion de objetos basados en la familia YOLO (Ultralytics), orientado especificamente a seguridad en obras de construccion. Lo desarrolla el usuario yihong1120 y reconoce 31 clases que cubren trabajadores, equipos de proteccion individual (cascos, chalecos, mascarillas), maquinaria pesada, camiones, vehiculos y elementos de infraestructura como postes electricos.

El modelo resuelve un problema concreto de vision por computador aplicada a entornos industriales: detectar automaticamente condiciones de riesgo (trabajadores sin casco o sin chaleco, maquinaria en zonas de obra, etc.) en fotografias e imagenes de vigilancia. Se publica en formatos PyTorch, ONNX y TensorRT, con opciones de cuantizacion INT8 (por QAT y PTQ), FP16 y FP32, lo que facilita el despliegue en distintos entornos de inferencia, desde GPUs de consumo hasta dispositivos embebidos.

Su relevancia radica en que ofrece una solucion lista para produccion con evaluacion exhaustiva de 50 configuraciones sobre 3.865 imagenes de validacion, un dataset propio (CHD-Detect-Dataset), un Space de demostracion y codigo fuente en GitHub. Es una alternativa open source (AGPL-3.0) a soluciones comerciales de deteccion de riesgos laborales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia YOLO (YOLO26 / YOLO11, Ultralytics) de deteccion de objetos; variantes x, l, m, s, n |
| Parametros totales | No disponible (tamano del repo: 5.4 GB, multiplo onboard con pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (deteccion de objetos por imagen; resoluciones de entrada evaluadas hasta 960 x 960) |
| Tipos de cuantizacion | FP32, FP16, INT8 PTQ, INT8 QAT, Partial PTQ |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX, TensorRT |

## Arquitectura y entrenamiento

Se trata de una familia de redes de deteccion de objetos de una etapa (single-stage) basadas en los detectores YOLO de Ultralytics, en concreto las variantes YOLO26 y YOLO11 (tag yolo26, yolo11). El modelo predice cajas delimitadoras y clases sobre imagenes en una sola pasada, con supresion de no maximos (NMS) durante la post-procesado (se menciona un IoU de NMS de 0.70 en los ejemplos). Se distribuyen varias escalas clasicas (nano, small, medium, large, extra-large), aunque en la informacion disponible se menciona expresamente YOLO26x en el Space de demostracion.

El entrenamiento se realizo sobre el dataset propio CHD-Detect-Dataset, con 3.865 imagenes de validacion, 34.786 cajas anotadas y 31 clases. Se evaluaron 50 configuraciones de modelos cubriendo distintos tamanos, resoluciones de entrada, epocas de entrenamiento base y epocas de QAT (quantization-aware training), combinando FP32, FP16 e INT8. El modelo se entreno en ingles y no se documenta el numero total de tokens ni un dataset textual, pues es un modelo de vision. No hay informacion sobre RLHF ni DPO, ya que no aplica a modelos de deteccion.

## Capacidades

- Deteccion de objetos en imagenes en 31 clases: personas, cascos, ausencia de casco, chalecos de seguridad, ausencia de chaleco, mascarillas, ausencia de mascarilla, conos de seguridad.
- Deteccion de maquinaria pesada: excavadoras, bulldozers, cargadoras, rodillos de carretera, extendedoras de asfalto, gruas, carretillas elevadoras, plataformas elevadoras, equipos de perforacion/hincado.
- Deteccion de vehiculos: camiones volquete, hormigoneras, camiones bomba de hormigon, camiones de plataforma, camiones de caja, semirremolques, camiones de bomberos, pickups, furgonetas, coches, autobuses, motocicletas y bicicletas.
- Deteccion de infraestructura: postes de servicios publicos (electricos y de telecomunicaciones).
- Reconocimiento de ausencia de EPI: el modelo predice directamente no_helmet, no_safety_vest y no_mask a partir de cabezas o torsos visibles, no solo por ausencia de la deteccion positiva.
- Soporte de multiples formatos de despliegue: PyTorch, ONNX (con ONNX Runtime CUDA), TensorRT.
- Soporte de cuantizacion: FP32, FP16, INT8 con PTQ y QAT.
- Capacidades multilenguaje: no aplica (modelo de vision; el unico idioma declarado es ingles para etiquetas y documentacion).
- Deteccion en imagenes de alta resolucion (hasta 960 x 960 en los ejemplos evaluados).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni thinking mode, porque es un modelo de deteccion, no un LLM.

## Casos de uso

- Seguridad laboral en tiempo real: el modelo puede procesar fotogramas de camaras de vigilancia en obra para detectar trabajadores sin casco o sin chaleco y emitir alertas. Su capacidad de predecir las clases negativas (no_helmet, no_safety_vest) directamente es adecuada para este escenario.
- Inspeccion automatizada de EPI: analizar lotes de imagenes tomadas en inspecciones para generar inventarios de incumplimientos de proteccion individual, reduciendo la revision manual.
- Control de acceso y presencia en zonas de maquinaria: detectar personas cerca de excavadoras, gruas o plataformas elevadoras para evitar accidentes por colision o atropello.
- Gestion de flotas y logistica de obra: identificar y clasificar camiones, hormigoneras, volquetes y vehiculos en imagenes de control de entrada o aparcamientos.
- Monitorizacion de infraestructura: detectar postes electricos y de telecomunicaciones en imagenes aereas o terrestres para inventario y mantenimiento.
- Analisis de riesgo en documentacion fotografica: procesar archivos historicos de imagenes de obra para etiquetar automaticamente condiciones peligrosas y priorizar revisiones.
- Despliegue en dispositivos de borde: gracias a las variantes cuantizadas en INT8 (PTQ y QAT) y a los formatos optimizados, puede ejecutarse en GPUs de consumo o hardware embebido con latencia reducida.
- Generacion de alertas en entornos con luz variable: con entrada hasta 960 x 960, se pueden detectar objetos pequenos (conos, cascos) en escenas amplias.

## Benchmarks y rendimiento

Se han publicado resultados de evaluacion sobre 3.865 imagenes de validacion (34.786 cajas, 31 clases) para 50 configuraciones de modelo, con mAP50-95 como metrica principal. Sin embargo, los valores numericos completos de cada configuracion no aparecen en el fragmento disponible de la model card (la tabla se corta tras la cabecera). Se indica que FP32 se evaluo con ONNX Runtime CUDA con TF32 desactivado y el resto con TensorRT, y que tanto el runtime como la precision afectan a las puntuaciones.

| Modelo | Entrada | Epocas base | Epocas QAT | FP32 | FP16 | INT8 PTQ | INT8 QAT | Partial PTQ |
|---|---|---|---|---|---|---|---|---|
| YOLO26 / YOLO11 (distintas variantes) | hasta 960 x 960 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible los valores numericos concretos de mAP para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; las variantes nano, small y medium de la familia YOLO suelen caber en menos de 2-4 GB en FP16, mientras que las variantes large y extra-large requieren mas memoria. Al tratarse de un repo de 5.4 GB con multiples modelos y formatos, conviene seleccionar la variante adecuada.
- GPU recomendadas: no se especifican en la informacion disponible; los ejemplos usan TensorRT en GPU y ONNX Runtime CUDA. Por familia, las variantes grandes se benefician de A100, H100 o RTX 4090; las pequenas pueden ejecutarse en RTX 3060 o inferiores.
- Compatibilidad con GPU de consumo: si, las variantes nano/small/medium son adecuadas para RTX 3060, RTX 4060, RTX 4070 y superiores en FP16.
- Opciones de despliegue: PyTorch, ONNX (con ONNX Runtime CUDA), TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de una etapa.
- Latencia y throughput: no se proporcionan numeros concretos. Se indica que se evaluaron 50 configuraciones candidatas con TensorRT y ONNX Runtime CUDA, y se ofrece un Space de demostracion con umbral de confianza 0.25 en PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Construction Hazard Detection (YOLO26 / YOLO11, 31 clases) | No disponible (variantes n, s, m, l, x) | No aplica (deteccion por imagen) | PyTorch, ONNX, TensorRT; FP32/FP16/INT8 PTQ/QAT | AGPL-3.0 | Hugging Face, GitHub, Space |
| YOLO11 estandar (Ultralytics) | No disponible (variantes n, s, m, l, x) | No aplica | PyTorch, ONNX, TensorRT; cuantizacion estandar | AGPL-3.0 / Enterprise | Ultralytics, GitHub |
| YOLO26 estandar (Ultralytics) | No disponible (variantes n, s, m, l, x) | No aplica | PyTorch, ONNX, TensorRT | AGPL-3.0 / Enterprise | Ultralytics, GitHub |
| Otros detectores de seguridad industrial open source | No disponible | No aplica | Variable (ONNX mayoritariamente) | Variable (MIT, AGPL, propietaria) | Hugging Face, GitHub |

La ventaja principal frente a los modelos YOLO estandar es el entrenamiento especifico en 31 clases de seguridad en obra, el dataset dedicado y la evaluacion de 50 configuraciones con cuantizacion. No se dispone de datos numericos para comparar mAP con otras alternativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte. Su uso en productos comerciales cerrados puede requerir adquirir una licencia diferente de Ultralytics o cumplir con obligaciones de liberar codigo fuente. Es un caveat importante para produccion.
- Sesgos conocidos: el modelo esta entrenado en un dominio muy especifico (obra de construccion) y puede fallar fuera de ese contexto. No hay informacion sobre composicion demografica ni geografica del dataset, lo que puede introducir sesgos en la deteccion de personas y EPI.
- Riesgo de falsos positivos y negativos: la model card menciona que un bulldozer puede marcarse con 32 % de confianza cuando la etiqueta de referencia solo incluye excavadora y camion volquete. La deteccion de ausencia de EPI puede ser sensible a oclusiones y luz.
- Superposicion de cajas: un trabajador y su equipo pueden solaparse; la ausencia de deteccion de casco no demuestra por si sola que el trabajador no lo lleve.
- No hay split de test independiente: la misma particion de validacion guio la seleccion de checkpoints, lo que puede sobreestimar ligeramente el rendimiento.
- Idioma: las etiquetas estan en ingles; no se documenta soporte para otros idiomas en la salida.
- Resolucion: el rendimiento puede degradarse con imagenes de muy baja resolucion o muy alta sin redimensionado adecuado.
- No disponibles: numero exacto de parametros por variante, latencias y throughput concretos, y valores mAP numericos completos por configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yihong1120/Construction-Hazard-Detection
- Dataset CHD-Detect-Dataset: https://huggingface.co/datasets/yihong1120/CHD-Detect-Dataset
- Space de demostracion (YOLO26x): https://huggingface.co/spaces/yihong1120/construction-hazard-demo
- Codigo fuente en GitHub: https://github.com/yihong1120/Construction-Hazard-Detection
- Repositorio del dataset en GitHub: https://github.com/yihong1120/CHD-Detect-Dataset
- DOI del modelo: https://doi.org/10.57967/hf/12438
- Socio industrial: https://www.changdar.com.tw/
- Lista de clases: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/models/yolo26_detect_31cls/classes.txt
- Configuracion YOLO data.yaml: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/models/yolo26_detect_31cls/data.yaml
