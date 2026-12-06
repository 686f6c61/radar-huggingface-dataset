# Thareah/ThaOCR-models

## Resumen

ThaOCR es una coleccion de seis modelos ONNX pequenos que convierten una foto o escaneo de un documento en un documento editable, con soporte nativo para jemer (khmer) e ingles. Lo desarrolla el usuario Thareah y se publica bajo una licencia mixta. El problema que resuelve es el OCR de documentos jemer, un idioma con poca cobertura en las herramientas OCR comerciales y de codigo abierto, incluyendo escritura a mano y texto bajo sellos oficiales.

La coleccion cubre todo el pipeline: dos detectores (regiones de pagina con YOLO11 nano de 2,61 M de parametros y lineas de texto con DB/PP-OCRv5 mobile de 1,17 M), un reconocedor CRNN+CTC de 4,76 M de parametros, y tres modelos auxiliares que reconstruyen tipografia, estructura y tablas. El conjunto completo pesa 55,7 MB (41,4 MB con el reconocedor int8) y esta pensado para ejecutarse en CPU de portatil, en navegador con ONNX Runtime Web o en telefono, sin GPU.

Es relevante ahora porque demuestra que un OCR de calidad para un idioma de bajos recursos puede desplegarse en hardware modesto con modelos de menos de 5 M de parametros, y porque publica cifras concretas de error (CER 0,23 % en jemer impreso, 0,84 % en ingles real, 12,8 % en escritura a mano real) sobre datos reales, no solo de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 6 modelos ONNX: YOLO11 nano (layout), DB/PP-OCRv5 mobile (deteccion de lineas), CRNN+CTC (reconocimiento), mas clasificador de fuente, modelo de estructura y detector de tablas |
| Parametros totales | 2,61 M (layout) + 1,17 M (deteccion) + 4,76 M (reconocimiento) + modelos auxiliares (parametros no disponibles individualmente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto; entrada por lineas de altura 48 px) |
| Tipos de cuantizacion | int8 disponible para el reconocedor (4,8 MB frente a 19,1 MB) |
| Idiomas soportados | jemer (km), ingles (en), digitos y puntuacion |
| Licencia | mixta (other / mixed); detalle en la seccion de licencia del README |
| Formato de pesos | ONNX (opset 17) |
| Tamano del repo | 0,4 GB |
| Opset | 17 |
| Descargas | 77 |

## Arquitectura y entrenamiento

El sistema es un pipeline modular de seis etapas, no un modelo unico. La deteccion de regiones de pagina usa YOLO11 nano afinado a 22 clases (texto, titulo, lista, tabla, sello, logo y 16 mas). La deteccion de lineas de texto usa una red DB basada en PP-OCRv5 mobile, afinada para jemer. El reconocimiento es una CRNN con decodificacion CTC sobre lineas de altura fija 48 px y anchura variable, con vocabulario propio en `crnn_m_v3_owner.vocab.json`. Los tres modelos restantes clasifican tipografia y tamano por linea, asignan rol y orden de lectura, y detectan filas y columnas de tablas.

Los datos de entrenamiento combinan datasets publicos y propios: `Thareah/khmer-handwriting`, `SoyVitou/khmer-handwritten-dataset-4.2k`, `bsmock/pubtables-1m` y `jbarrow/CommonForms`, ademas de paginas PDF jemer reales. El reconocedor se entreno sobre impreso, escritura a mano y texto bajo sellos oficiales. No se especifica en la informacion disponible el numero total de tokens ni si hubo RLHF/DPO (no aplica a un modelo de vision). La innovacion principal es la compresion extrema: todo el pipeline cabe en decenas de MB y corre en CPU, con pre y post-procesado en NumPy/OpenCV (letterbox + NMS, DB unclip, width bucketing + CTC).

## Capacidades

- Reconocimiento de texto jemer e ingles en el mismo modelo, incluyendo digitos y puntuacion.
- Lectura de texto impreso y manuscrito, tambien bajo sellos oficiales.
- Deteccion de regiones de pagina con 22 clases (texto, titulo, lista, tabla, sello, logo, etc.).
- Deteccion de lineas de texto individuales.
- Clasificacion de tipografia y tamano por linea.
- Asignacion de rol y orden de lectura por linea.
- Deteccion de estructura de tablas (filas y columnas).
- Reconstruccion de documento editable a partir de la foto o escaneo.
- Ejecucion en CPU, navegador (ONNX Runtime Web) y telefono, sin GPU.
- No soporta tool calling ni agentes: es un pipeline de vision, no un LLM.

## Casos de uso

- Digitalizacion de documentos oficiales jemer: el pipeline detecta regiones, lineas y sellos, y reconstruye el documento editable; adecuado para administraciones que manejan comunicados del Ministerio de Asuntos Exteriores de Camboya, como el ejemplo del README (905x1280 px, 13 bloques, 28 lineas, 1,71 s en CPU de portatil).
- Conversion de formularios escaneados a datos estructurados: el detector de tablas y el modelo de estructura permiten extraer filas y columnas de tablas escaneadas, como el ejemplo del ICDAR 2013 table competition incluido en el README.
- OCR en navegador sin instalacion: la app web descarga los modelos una vez, los cachea y ejecuta todo en el dispositivo con ONNX Runtime Web, util para usuarios que no pueden subir documentos a un servidor por privacidad.
- Digitalizacion en telefono: con 55,7 MB (41,4 MB int8) el conjunto cabe en un dispositivo movil y permite capturar documentos con la camara y obtener texto editable al instante.
- Procesamiento por lotes en servidor modesto: el backend expone un endpoint `/process` que devuelve bloques, documento y tiempos por etapa, util para pipelines de digitalizacion masiva sin GPU.
- Preservacion de patrimonio documental jemer: el reconocimiento de escritura a mano (CER 12,8 % en datos reales) permite transcribir manuscritos y archivos historicos que las herramientas comerciales no cubren.
- Extraccion de texto bajo sellos: el reconocedor lee texto bajo sellos oficiales, escenario frecuente en documentos administrativos de Camboya.

## Benchmarks y rendimiento

| Modelo / etapa | Metrica | Resultado |
|---|---|---|
| Layout (YOLO11 nano, 22 clases) | mAP50-95 | 0,843 |
| Deteccion de lineas (DB, PP-OCRv5 mobile) | F1 en paginas PDF jemer reales | 0,877 |
| Reconocedor (CRNN+CTC) | CER jemer impreso | 0,23 % |
| Reconocedor (CRNN+CTC) | CER ingles real | 0,84 % |
| Reconocedor (CRNN+CTC) | CER escritura a mano real | 12,8 % |
| Pipeline completo (ejemplo README) | Tiempo en CPU de portatil | 1,71 s por pagina |
| Pipeline completo (ejemplo README) | Confianza media de lectura | 97,9 % |

## Requisitos de hardware

- VRAM: no aplica; los modelos estan disenados para CPU y no requieren GPU.
- GPU recomendadas: no necesarias; cualquier GPU puede acelerar ONNX Runtime, pero no es requisito.
- Cabe en GPU consumer: si, aunque el diseno objetivo es CPU, navegador y telefono.
- Tamano en disco: 55,7 MB el conjunto completo; 41,4 MB con el reconocedor int8.
- Opciones de despliegue: `onnxruntime` en Python, ONNX Runtime Web en navegador, backend propio con endpoint `/process`, y descarga via `huggingface_hub`.
- Latencia: 1,71 s por pagina de 905x1280 px en CPU de portatil (ejemplo del README); throughput no disponible.
- Memoria: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThaOCR | 2,61 M + 1,17 M + 4,76 M (+ auxiliares) | jemer, ingles | lineas de 48 px de alto | mixta | Hugging Face, ONNX |
| PP-OCRv5 mobile (base de deteccion) | 1,17 M (detector) | multilingue | variable | Apache 2.0 (PaddlePaddle) | Hugging Face / PaddleOCR |
| Tesseract | no disponible | multilingue | variable | Apache 2.0 | open source |
| EasyOCR | no disponible | multilingue | variable | Apache 2.0 | open source |

No se dispone de datos de benchmarks comparativos directos con Tesseract o EasyOCR en la informacion proporcionada; las cifras de ThaOCR son sobre sus propios conjuntos de evaluacion.

## Limitaciones y advertencias

- El CER en escritura a mano real es alto (12,8 %), muy superior al de impreso (0,23 %); no es fiable para manuscritos sin revision humana.
- El reconocimiento esta limitado a jemer e ingles; no cubre otros idiomas.
- La licencia es mixta y requiere revisar la seccion de licencia del README antes de uso comercial; no es una licencia estandar como Apache o MIT.
- El pipeline depende de varios modelos y de codigo de pre/post-procesado del backend (`backend/app/services/stages/`); no es un unico modelo autonomo.
- Riesgo de alucinacion en el sentido de errores de reconocimiento (caracteres mal leidos), especialmente en imagenes de baja calidad o bajo sellos.
- Los benchmarks publicados son sobre conjuntos propios y ejemplos concretos; no hay evaluacion independiente disponible.
- El modelo de layout tiene 22 clases; clases no representadas en entrenamiento pueden clasificarse mal.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un pipeline OCR.

## Enlaces

- Hugging Face: https://huggingface.co/Thareah/ThaOCR-models
- Ejemplo visual del pipeline: https://huggingface.co/Thareah/ThaOCR-models/resolve/main/docs/hero.webp
- Modelo de layout: https://huggingface.co/Thareah/ThaOCR-models/blob/main/layout/layout_v3_n_22cls.onnx
- Detector de lineas: https://huggingface.co/Thareah/ThaOCR-models/blob/main/textdet/db_v2.onnx
- Reconocedor: https://huggingface.co/Thareah/ThaOCR-models/blob/main/rec/crnn_m_v3_owner.onnx
- Reconocedor int8: https://huggingface.co/Thareah/ThaOCR-models/blob/main/rec/crnn_m_v3_owner_int8.onnx
- Modelo base de deteccion: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det
- Modelo base de layout: https://huggingface.co/Ultralytics/YOLO11
- Dataset de escritura a mano: https://huggingface.co/datasets/Thareah/khmer-handwriting
- Dataset de escritura a mano 4.2k: https://huggingface.co/datasets/SoyVitou/khmer-handwritten-dataset-4.2k
- Dataset de tablas: https://huggingface.co/datasets/bsmock/pubtables-1m
- Dataset de formularios: https://huggingface.co/datasets/jbarrow/CommonForms
