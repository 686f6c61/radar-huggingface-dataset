# Sec365/sec365-epi-2

## Resumen

Sec365 EPI-2 es un detector de objetos especializado en equipos de proteccion individual (EPI) de manos, ojos y pies: guantes, gafas de proteccion y botas, junto con sus clases negativas correspondientes (mano sin guante, ojo sin gafas, pie sin bota). Lo desarrolla el equipo de SEC365 Tecnologia em Ciberseguranca Ltda., en colaboracion con investigadores de la Universidade Federal do Para, la Universidade Federal Rural da Amazonia y el Instituto Federal do Para. La model card esta documentada en portugues y busca cubrir un hueco: la mayoria de los detectores abiertos de EPI se centran en casco y chaleco, mientras que los accidentes graves mas frecuentes afectan a manos, ojos y pies.

Tecnicamente es un detector basado en RF-DETR (variante Small a resolucion 512) exportado a ONNX en FP32, con un tamano de repositorio de aproximadamente 0,2 GB y un archivo de pesos de unos 114 MB. Se entrena sobre BIDJOE/ppe-14classes (28.821 imagenes), remapeado de 14 a 6 clases, y se distribuye bajo licencia CC-BY-NC-4.0, lo que restringe el uso comercial sin licencia separada.

Su relevancia radica en que combina deteccion positiva y negativa en un unico modelo abierto, con pesos ONNX listos para inferencia sobre imagen y video, y con la posibilidad de reentrenar con el pipeline incluido. Las metricas publicadas son modestas (mAP50 de 0,599), por lo que se plantea como herramienta de apoyo al monitoreo y no como sistema de certificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (variant Small, resolucion 512) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (unico formato publicado) |
| Idiomas soportados | pt (documentacion y etiquetas de clases) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX (epi-2.onnx, ~114 MB) |

## Arquitectura y entrenamiento

El modelo se construye sobre RF-DETR, un detector basado en transformer (DETR con backbone preentrenado de tipo BERT, segun la model card) distribuido bajo Apache-2.0. La variante empleada es la Small a 512 px, exportada a ONNX en precision FP32. La salida consta de 6 clases: `luva`, `oculos`, `bota` (positivas) y `sem_luva`, `sem_oculos`, `sem_bota` (negativas).

El entrenamiento parte de BIDJOE/ppe-14classes, un conjunto de 28.821 imagenes en formato YOLO (procedente de Roboflow Universe "PPEs", CC BY), convertido a COCO y remapeado de 14 a 6 clases. El pipeline publicado incluye scripts para descargar el dataset, convertirlo, entrenar (`--size small --epochs 16`) y exportar a ONNX. El entrenamiento se realizo en una RTX 3060 de 12 GB y el checkpoint final corresponde a la epoca 2, seleccionada por mejor mAP50:95 en EMA; las epocas posteriores mostraron reflujo, atribuido a los objetos pequenos del dataset. No se indica el uso de RLHF, DPO ni tecnicas de razonamiento adicionales.

## Capacidades

- Deteccion de objetos en imagenes y video con 6 clases: guantes, gafas y botas, y sus ausencias.
- Inferencia sobre video mediante script incluido (`infer.py --input video.mp4`).
- Salida visual anotada (verde para EPI presente, rojo para EPI ausente).
- Entrenamiento y reentrenamiento reproducibles con scripts incluidos (dataset, conversion, entrenamiento, exportacion).
- Exportacion a ONNX para despliegue fuera de frameworks Python.
- No dispone de tool calling, capacidades de agente, generacion de texto ni modulo de razonamiento multi-paso: es exclusivamente un modelo de vision.
- Soporte multilingue limitado a la documentacion y las etiquetas en portugues; las clases estan en portugues.

## Casos de uso

- Monitoreo de linea de produccion: deteccion continua de manos sin guantes o pies sin botas en video industrial, usando el modelo en ONNX para analizar fotogramas a razon fija y generar alertas al operador.
- Auditoria de cumplimiento de EPI en cante de obra: analisis de fotos de inspeccion para marcar casos de ausencia de gafas, guantes o botas, reduciendo revision manual.
- Integracion con sistemas de videovigilancia existentes: el formato ONNX permite incrustar el detector en pipelines de CCTV con backend de inferencia (ONNX Runtime, OpenCV DNN) sin dependencias de framework de entrenamiento.
- Prevencion de riesgos en almacenes y logistica: deteccion de guantes y botas en zonas de manipulacion de mercancias, usando las clases negativas para disparar avisos en tiempo real.
- Generacion de evidencias para informes de seguridad laboral: el modelo anota imagenes con etiquetas verdes y rojas, produciendo material visual reutilizable en reportes internos.
- Prototipado de soluciones de seguridad para PYMES: al ser un modelo pequeno (~114 MB ONNX) y ejecutable en GPU consumer, permite validar casos de uso antes de invertir en soluciones propietarias.
- Base para fine-tuning especifico: el pipeline incluido y la separacion en 6 clases permiten entrenar una version adaptada a un entorno concreto (chon de fabrica, luz baja) con fotos propias.

## Benchmarks y rendimiento

Metricas publicadas en el split de validacion (segun la model card):

| Metrica | Valor |
|---|---|
| mAP50 | 0,599 |
| mAP50:95 | 0,301 |
| Precision | 0,678 |
| Recall | 0,591 |
| Tamano de pesos | ~114 MB (ONNX, FP32) |
| Hardware de entrenamiento | RTX 3060 12 GB |

No se han publicado resultados comparativos con otros modelos de deteccion de EPI en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por tamano de pesos (114 MB FP32) es esperable que quepa en cualquier GPU con al menos unos pocos GB libres, aunque no se confirma una cifra concreta.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en una RTX 3060 12 GB, por lo que esta GPU es suficiente como referencia para entrenamiento.
- Cabe en GPU consumer: si, segun el tamano del modelo; se recomienda al menos una GPU con 6-8 GB de VRAM para inferencia holgada, sin dato confirmado por el autor.
- Opciones de despliegue: ONNX (ONNX Runtime, OpenCV DNN); scripts propios incluidos (`infer.py`); no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sec365 EPI-2 | RF-DETR Small @512, ONNX | 6 (guantes, gafas, botas y ausencias) | CC-BY-NC-4.0 | Hugging Face |
| Sec365 EPI-1 | Detector de EPI (casco/chaleco) | no disponible | no disponible | Hugging Face (modelo complementario citado en la model card) |
| Modelos abiertos genericos de deteccion de EPI | no disponible | no disponible | varian | no disponible |

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de la misma categoria, ni de parametros, contexto o licencias de terceros.

## Limitaciones y advertencias

- Dataset mayoritariamente de cante de obra e industria generica; en chon de fabrica real (luz baja, EPI sucio) puede requerir fine-tuning con imagenes propias.
- Las clases "sem X" dependen de que la mano, el rostro o el pie esten visibles en el fotograma; si no se ve el miembro, no se emite la clase negativa.
- Las imagenes del dataset fueron redimensionadas a 416 px; detalles pequenos (guante fino en fotogramas 4K) pueden requerir recorte previo.
- Rendimiento modesto: mAP50 de 0,599 y mAP50:95 de 0,301; no apto como sistema de certificacion regulatoria, solo como apoyo al monitoreo.
- Reflujo observado tras la epoca 2, atribuido a los objetos pequenos del dataset; el modelo publicado es un checkpoint temprano.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial salvo licenciamiento separado con los titulares de los derechos.
- Componentes upstream (RF-DETR, BERT, dataset BIDJOE/ppe-14classes) mantienen sus licencias originales; la licencia CC-BY-NC-4.0 del repositorio no concede derechos sobre ellos.
- Riesgo de alucinacion o falsos positivos/negativos en imagenes con oclusion, luz adversa o angulos extremos; no se han publicado estudios de robustez.
- No se autoriza el uso de datos personales o protegidos por sigilo en el proceso de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-epi-2
- Modelo complementario Sec365 EPI-1: https://huggingface.co/Sec365/sec365-epi-1
- Dataset BIDJOE/ppe-14classes: https://huggingface.co/datasets/BIDJOE/ppe-14classes
- DOI del repositorio (indicado en los tags): 10.57967/hf/12693
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
- ORCID autores: 0000-0002-4542-3926, 0000-0002-7068-8889, 0009-0006-6665-536X, 0009-0002-4479-1337, 0009-0007-7839-0749, 0009-0004-4840-0932, 0009-0002-9263-4299, 0009-0003-2352-5942, 0009-0008-9204-9122
