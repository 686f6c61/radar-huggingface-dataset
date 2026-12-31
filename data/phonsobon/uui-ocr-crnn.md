# phonsobon/uui-ocr-crnn

## Resumen

`uui-ocr-crnn` es un modelo de reconocimiento óptico de caracteres (OCR) publicado por el usuario `phonsobon` en Hugging Face. Se trata de una red neuronal recurrente convolucional (CRNN) con decodificación CTC, orientada a la tarea image-to-text, es decir, a transcribir texto contenido en imágenes. El modelo se distribuye en formato ONNX y está asociado a un dataset propio del autor llamado `phonsobon/uui-ocr-captcha`, lo que sugiere un entrenamiento enfocado en la lectura de códigos de tipo captcha.

El repositorio ocupa 1,9 GB y tiene el acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. En el momento de redactar esta ficha no consta información pública sobre licencia, idiomas soportados, arquitectura detallada ni métricas de rendimiento, y el modelo registra cero descargas y cero likes.

Su relevancia es limitada pero concreta: los pipelines CRNN+CTC+ONNX son una solución clásica y ligera para OCR de líneas cortas y alfabetos reducidos, y este modelo puede servir como punto de partida para tareas de lectura de captchas o texto estructurado en imágenes pequeñas, siempre que el usuario acepte las condiciones de acceso y verifique la licencia antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificacion CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision image-to-text) |
| Tipos de cuantizacion | no disponible; el repo se distribuye en ONNX |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (tamano del repo: 1,9 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada en las etiquetas del repositorio es CRNN con decodificacion CTC. Este esquema combina una columna de capas convolucionales que extraen caracteristicas visuales de la imagen de entrada, una o varias capas recurrentes que modelan la secuencia de caracteres y una cabeza de clasificacion entrenada con la funcion de perdida CTC, que permite alinear secuencias sin necesidad de segmentar cada caracter individualmente.

No se dispone de informacion sobre el numero de parametros, la profundidad de la red, el tamano de las imagenes de entrada, el vocabulario de salida ni el volumen de datos de entrenamiento. El dataset asociado, `phonsobon/uui-ocr-captcha`, indica que el entrenamiento se ha orientado a captchas, pero no se han publicado detalles sobre su composicion, su tamano ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tampoco consta el uso de RLHF, DPO ni tecnicas de ajuste fino por preferencias, algo por otra parte poco habitual en modelos OCR.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text) mediante pipeline de OCR.
- Decodificacion de secuencias de caracteres con CTC, adecuada para lineas de texto cortas.
- Exportacion a ONNX, lo que facilita su despliegue en entornos con ONNX Runtime, incluyendo CPU.
- Orientacion probable a la lectura de captchas, segun el dataset asociado.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No consta capacidad multilingue declarada.
- No consta modo de razonamiento (thinking), vision general, audio ni otras modalidades.

## Casos de uso

- Lectura automatizada de captchas en flujos de pruebas: el modelo puede integrarse en scripts de automatizacion que necesiten transcribir imagenes de verificacion generadas por el propio sistema, aprovechando su entrenamiento sobre el dataset `uui-ocr-captcha`.
- Digitalizacion de etiquetas y tickets con texto corto: al estar orientado a lineas de texto y alfabetos reducidos, encaja en la extraccion de campos concretos (numeros de referencia, codigos) de imagenes de baja resolucion.
- Preprocesado en pipelines de documentacion: puede actuar como primer paso de OCR en un pipeline mayor, extrayendo texto de recortes para luego pasarlo a un modelo de lenguaje que estructure la informacion.
- Despliegue en entornos con recursos limitados: al distribuirse en ONNX, puede ejecutarse con ONNX Runtime en CPU o en GPUs de gama baja, lo que lo hace apto para dispositivos edge o servidores sin acelerador dedicado.
- Verificacion de calidad en procesos internos: util para comprobar que las imagenes generadas por un sistema contienen el texto esperado, comparando la transcripcion del modelo con el valor de referencia.
- Prototipado de OCR especifico de dominio: si el dominio objetivo comparte caracteristicas con los captchas (fondo ruidoso, caracteres deformados, lineas cortas), el modelo puede servir como base para ajuste fino o para comparar con alternativas genericas.
- Integracion en aplicaciones web de bajo coste: mediante un servicio ONNX expuesto por API, se puede ofrecer transcripcion de imagenes pequenas sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,9 GB en ONNX, pero no se detalla si ese tamano corresponde a un unico grafo o a varias variantes; como referencia, un modelo ONNX de ese tamano puede requerir del orden de 2 a 4 GB de memoria en funcion de la precision y del runtime.
- GPU recomendadas: no disponible. Al ser un modelo CRNN de OCR, es previsible que funcione en GPUs consumer como RTX 3060, RTX 4060 o superiores, asi como en A100 o H100, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: probablemente si, dado el formato ONNX y el tamano del repositorio, aunque no se ha verificado.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), y en general cualquier runtime compatible con ONNX. No consta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a modelos OCR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas conocidas de OCR.

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uui-ocr-crnn | CRNN + CTC | no disponible | no aplica | no disponible | Hugging Face, acceso restringido |
| Tesseract (LSTM) | LSTM + motor clasico | no disponible | no aplica | Apache 2.0 | Codigo abierto, uso libre |
| EasyOCR | Detector + reconocedor CRNN | no disponible | no aplica | Apache 2.0 | Codigo abierto, uso libre |
| PaddleOCR | Detector + reconocedor (CRNN/otros) | no disponible | no aplica | Apache 2.0 | Codigo abierto, uso libre |

La comparativa de rendimiento no esta disponible porque `uui-ocr-crnn` no publica metricas. Las alternativas citadas son proyectos ampliamente adoptados con licencias permisivas y documentacion publica, mientras que este modelo presenta acceso restringido y licencia no declarada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor o revisar las condiciones de acceso en Hugging Face.
- Acceso restringido (gated): es necesario aceptar condiciones en la pagina del modelo antes de descargarlo, lo que anade friccion a cualquier integracion automatizada.
- Sin metricas publicadas: no hay datos de exactitud, tasa de error por caracter ni evaluacion sobre conjuntos estandar, por lo que el rendimiento real es desconocido.
- Sesgos conocidos: no disponible. Al estar entrenado sobre un dataset de captchas, es probable que generalice mal fuera de ese dominio (fuentes, fondos, idiomas y longitudes de texto distintos).
- Riesgo de alucinacion: en OCR, el equivalente es la insercion de caracteres espurios o la confusion entre glifos similares; sin evaluacion publicada no se puede cuantificar.
- Limitaciones de contexto o idioma: no consta el vocabulario ni los idiomas soportados; el dataset de captchas sugiere un alfabeto reducido, probablemente latino alfanumerico, pero no esta confirmado.
- Caveat para produccion: la combinacion de licencia no declarada, acceso restringido y ausencia de benchmarks desaconseja su uso en produccion sin una evaluacion propia previa sobre datos representativos.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phonsobon/uui-ocr-crnn
- Dataset asociado: https://huggingface.co/datasets/phonsobon/uui-ocr-captcha
- Perfil del autor: https://huggingface.co/phonsobon
