# Veduschy/igboocr

## Resumen

IgboOCR v0.2 es un modelo OCR para tesseract 5 especializado en igbo estandar impreso, distribuido como el fichero de datos de entrenamiento `ibo.traineddata`. Lo desarrolla Veduschy en el marco del Igbo Project y cubre una carencia real: tesseract no incluye ningun modelo nativo para igbo, de modo que hasta ahora habia que recurrir al modelo yoruba (`yor`) como aproximacion, con un rendimiento deficiente en los caracteres con punto diacritico. El modelo se ha entrenado desde cero con `lstmtraining` de tesseract 5.3.4 sobre lineas sinteticas renderizadas con `text2image`.

La relevancia del proyecto esta en el tratamiento de las letras con punto del alfabeto Onwu (ị, ọ, ụ, ṅ), que son fonemas distintivos en igbo y cuya confusion degrada gravemente cualquier texto reconocido. Segun las cifras del autor, la tasa de error en el punto baja al 3,0 % frente al 23,2 % del modelo yoruba. Es una version preview: las metricas publicadas se han medido sobre lineas procedentes de los propios libros de entrenamiento, no sobre un conjunto de test reservado.

No es un modelo neuronal ni un transformer: es un clasificador LSTM integrado en el motor tesseract, con un repositorio de 0,0 GB y sin pesos en formato safetensors ni GGUF. Su interes para desarrolladores e investigadores radica en pipelines de digitalizacion de textos igbo de bajo recurso, no en tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de tesseract 5 (motor OCR, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (OCR por lineas de imagen) |
| Tipos de cuantizacion | no aplica; se distribuye un unico `ibo.traineddata` |
| Idiomas soportados | igbo (ig); incluye letras inglesas c, q, x, digitos, puntuacion y el simbolo ₦ |
| Licencia | CC BY-SA 4.0 (pesos); codigo del pipeline Apache-2.0 |
| Formato de pesos | `ibo.traineddata` (formato nativo de tesseract 5) |

## Arquitectura y entrenamiento

El modelo es un reconocedor LSTM de tesseract 5.3.4 entrenado desde cero en CPU mediante `lstmtraining`, en dos sesiones que suman la iteracion 497.200. No emplea attention, decodificacion especulativa ni ningun componente neuronal moderno: la arquitectura es la del motor OCR clasico de tesseract, con un reconocedor de lineas entrenado sobre el juego de caracteres objetivo.

Los datos de entrenamiento son lineas sinteticas generadas con `text2image` a partir de textos en igbo estandar, entre ellos la Biblia en igbo y la Wikipedia en igbo (ambos CC BY-SA), ademas de otros textos igbo. Las lineas se renderizaron con 58 fuentes de licencia abierta (Liberation, DejaVu, Noto y otras) en estilos regular, cursiva y negrita, y se genero un segundo conjunto con dano fotografico simulado: desenfoque, alteraciones de trazo y ruido. Segun el autor, no se usaron libros del conjunto de test. El SHA-256 del fichero `ibo.traineddata` es `00a732db9832af17b959b856c8bc891df325f59ccd2e990f2e3e4458d66eae90`.

## Capacidades

- Reconocimiento de texto impreso en igbo estandar: las 36 letras Onwu, incluidas las letras con punto ị, ọ, ụ y ṅ en normalizacion NFC.
- Diferenciacion correcta de los puntos diacriticos, con una tasa de error del 3,0 % declarada.
- Lectura de fotografias de paginas de libro sin paso previo de limpieza: el modelo ha aprendido a tolerar desenfoque e impresion irregular.
- Reconocimiento de letras inglesas presentes en prestamos (c, q, x), digitos, puntuacion y el simbolo de naira (₦).
- Salida de texto sin marcas de tono.
- Integracion con cualquier programa construido sobre tesseract (OCRmyPDF, gImageReader, entre otros).
- No soporta escritura manual ni texto con marcas de tono.

## Casos de uso

- Digitalizacion de libros igbo impresos: el modelo lee fotografias de paginas tal cual, sin preprocesado, lo que simplifica la captura con movil en bibliotecas y archivos con recursos limitados.
- Creacion de corpus textuales en igbo para NLP: al preservar las letras con punto, el texto resultante sirve para entrenar modelos de lengua y traduccion sin la distorsion que introduce el modelo yoruba.
- Indexacion y busqueda full-text de documentos igbo: integrado en OCRmyPDF se puede generar una capa de texto buscable sobre PDF escaneados.
- Preservacion de patrimonio documental: digitalizacion de publicaciones igbo historicas y religiosas, como los textos biblicos usados en el entrenamiento.
- Extraccion de datos de formularios y documentos administrativos impresos en igbo, incluidos importes en naira gracias al reconocimiento del simbolo ₦.
- Procesos de accesibilidad: conversion de material impreso igbo a texto para lectores de pantalla y sintesis de voz.
- Investigacion linguistica sobre el igbo: analisis de frecuencia de letras y de uso de los puntos diacriticos en corpus digitalizados.

## Benchmarks y rendimiento

Las cifras publicadas por el autor se midieron sobre 984 lineas reales de dos libros igbo fotografiados con movil. Advertencia explicita de la model card: esas lineas proceden de los libros de entrenamiento y el texto de referencia contiene errores, por lo que no constituyen una puntuacion de test.

| Modelo | Error de caracter | Error de palabra | Error de punto |
|---|---|---|---|
| IgboOCR v0.2 | 11,8 % | 28,5 % | 3,0 % |
| tesseract `yor` (yoruba) | 15,0 % | 43,1 % | 23,2 % |

No se han publicado resultados sobre un conjunto de test reservado; el autor anuncia una puntuacion de ese tipo para la version v0.3.

## Requisitos de hardware

- Inferencia en CPU: tesseract 5 funciona sin GPU; el coste depende de la resolucion de la imagen y del numero de paginas.
- VRAM: no requiere GPU; 0 GB de VRAM dedicada.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer: portatiles, mini-PC y servidores sin acelerador.
- Despliegue: binario `tesseract` con el fichero `ibo.traineddata` en la carpeta `tessdata`, o a traves de OCRmyPDF y gImageReader. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Para escaneos pequenos o de baja resolucion, el autor recomienda ampliarlos de 2 a 3 veces antes del reconocimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Error de caracter | Error de palabra | Error de punto | Licencia |
|---|---|---|---|---|---|---|
| IgboOCR v0.2 | tesseract 5 LSTM | igbo | 11,8 % | 28,5 % | 3,0 % | CC BY-SA 4.0 |
| tesseract `yor` | tesseract 5 LSTM | yoruba | 15,0 % | 43,1 % | 23,2 % | Apache-2.0 (tessdata) |
| Modelo OCR neuronal generico | no disponible | multilingue | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion disponible es frente al modelo yoruba de tesseract, usado como sustituto por ausencia de modelo igbo nativo. No hay cifras publicadas frente a motores OCR neuronales comerciales o de codigo abierto.

## Limitaciones y advertencias

- Version preview: las metricas se han medido sobre lineas de los libros de entrenamiento, no sobre paginas reservadas; el rendimiento real en documentos nuevos sera inferior.
- No alcanza aun el objetivo de menos del 5 % de error de caracter, que el autor fija para versiones posteriores.
- El texto con marcas de tono se lee mal: los acentos sobre las letras confunden al modelo y pueden provocar perdida de puntos.
- Las paginas a dos columnas pueden mezclar el contenido de ambas columnas en la salida.
- Las fuentes poco habituales, decorativas o de fantasia generan muchos mas errores.
- Los bordes de pagina en las fotografias pueden producir lineas de ruido.
- No soporta escritura manual.
- En paginas borrosas aparecen errores de letra sueltos, por ejemplo e leida como c o h como B.
- Licencia CC BY-SA 4.0 en los pesos: el uso comercial es posible, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de sustituciones silenciosas de caracteres que alteren el significado de palabras igbo.
- Sin datos de sesgo: no se han publicado evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veduschy/igboocr
- Codigo del pipeline de entrenamiento (Apache-2.0): enlace en GitHub citado en la model card, URL no disponible en la informacion proporcionada.
- Proyecto Igbo Project: no disponible.
