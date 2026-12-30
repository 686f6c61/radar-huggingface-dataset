# ReyneX/YeahShot-Models

## Resumen

YeahShot-Models es un repositorio de pesos en formato ONNX publicado por el usuario ReyneX (organización UIRey/YeahShot) que agrupa los modelos de visión por computador que utiliza la aplicación de escritorio YeahShot para procesar imágenes de forma completamente local. El repositorio no contiene un modelo entrenado desde cero por el autor, sino conversiones y redistribuciones de dos componentes distintos: un modelo de segmentación para eliminación de fondo (InSPyReNet-768 en ONNX) y dos variantes de un pipeline OCR (PP-OCRv6 en versión small y medium, con detección, reconocimiento y diccionario compartido).

La relevancia es de tipo práctico: se trata de artefactos orientados al despliegue en una aplicación de usuario final, con un modelo de 377 MiB para matting y paquetes OCR de 25 MiB y 97 MiB, repartidos en un repositorio de 0,7 GB. El pipeline declarado en Hugging Face es image-segmentation, etiquetado con onnx, image-segmentation y ocr. La ficha no incluye datos de arquitectura detallados, número de parámetros, idiomas soportados ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (redes neuronales para segmentación y OCR; no se detalla la topología interna) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantización | No disponible (distribución en ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Other, con nombre see-model-notices y enlace a https://huggingface.co/ReyneX/YeahShot-Models#licenses |
| Formato de pesos | ONNX (archivo inspyrenet-768.onnx) y archivos ZIP con pesos de detección y reconocimiento OCR |

Desglose de artefactos declarados por el autor:

| Componente | Archivo | Tamaño | Función |
|---|---|---|---|
| Eliminación de fondo | inspyrenet-768.onnx | 377 MiB | Segmentación / matting de sujeto |
| OCR (equilibrado) | YeahShot-PP-OCRv6-small.zip | 25 MiB | Detección y reconocimiento de texto, con diccionario |
| OCR (gama alta) | YeahShot-PP-OCRv6-medium.zip | 97 MiB | Detección y reconocimiento de texto, con diccionario |
| Verificación de integridad | YeahShot-Models-SHA256.txt | no disponible | Sumas SHA-256 |
| Avisos de licencia | MATTING-NOTICES.txt, OCR-NOTICES.txt | no disponible | Atribución y condiciones |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de alineación o ajuste. Lo que sí documenta el repositorio es el origen de cada componente:

- **inspyrenet-768.onnx** es una conversión ONNX de tamaño fijo del modelo InSPyReNet, con créditos y aviso de licencia MIT en el archivo MATTING-NOTICES.txt del repositorio. El sufijo 768 indica la resolución de entrada fija del modelo.
- **PP-OCRv6-small** y **PP-OCRv6-medium** son distribuciones sin modificar procedentes del repositorio greatv/oar-ocr de ModelScope, bajo aviso de licencia Apache 2.0 recogido en OCR-NOTICES.txt. Cada paquete incluye los pesos de detección, los pesos de reconocimiento y el diccionario compartido.

El repositorio añade sumas SHA-256 para que el usuario verifique la integridad de las descargas. No hay información disponible sobre innovaciones técnicas (decodificación especulativa, atención lineal, cuantización int8 de los ONNX, etc.).

## Capacidades

- Eliminación de fondo y segmentación de sujeto sobre imágenes, mediante el archivo ONNX inspyrenet-768.onnx.
- Detección de texto en imagen y reconocimiento de caracteres mediante el pipeline PP-OCRv6 en dos niveles de calidad (small y medium).
- Ejecución completamente local: el modelo está pensado para ejecutarse dentro de la aplicación YeahShot sin envío de imágenes a servicios externos, según describe la model card.
- Dos modos de despliegue documentados: instalación de escritorio en Windows y versión portable, con rutas de destino distintas para los modelos.
- Soporte de importación manual del modelo de matting desde la interfaz de la aplicación ("Import Model" en la ventana de eliminación de fondo).
- No se documentan capacidades de generación de texto, tool calling, razonamiento agente, visión general (VQA), audio ni video.

## Casos de uso

- **Eliminación de fondo en aplicaciones de escritorio**: integrar inspyrenet-768.onnx en herramientas como YeahShot o en un front-end propio mediante el runtime de ONNX Runtime para obtener máscaras de sujeto a resolución fija 768 sin conexión a red.
- **Digitalización de documentos y recibos**: usar el paquete PP-OCRv6-small (25 MiB) para extraer texto de capturas o fotos en equipos con poca memoria o donde interesa una huella pequeña.
- **Procesado de documentos en mayor calidad**: elegir PP-OCRv6-medium (97 MiB) cuando la precisión de reconocimiento pesa más que el tamaño de descarga y el coste de inferencia, por ejemplo en tarjetas de visita, etiquetas o pantallazos con tipografías pequeñas.
- **Automatización de capturas de pantalla**: pipelines que segmentan la región de interés con el modelo de matting y después aplican OCR sobre la imagen resultante para extraer texto en entorno de escritorio sin enviar datos fuera del equipo.
- **Recorte y encuadre automático de producto**: usar la máscara de matting para recortar fondos de catálogo y generar miniaturas limpias antes de subirlas a un CMS.
- **Redistribución en aplicaciones de usuario final**: el repositorio está organizado para que un tercero descargue solo el artefacto necesario (mistting u OCR) y verifique su integridad con el archivo SHA-256 antes de instalarlo en %APPDATA%\yeahshot\YeahShot\config\models o en data\models de la versión portable.
- **Entorno sin conectividad y con requisitos de privacidad**: organismos o usuarios que no pueden subir imágenes a la nube pueden ejecutar segmentación y OCR localmente con estos ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, IoU, CER/WER, ni comparativas con otros modelos.

## Requisitos de hardware

- **Almacenamiento**: el repositorio ocupa 0,7 GB en total; cada artefacto se puede descargar por separado (377 MiB el ONNX de matting, 25 MiB u 97 MiB los paquetes OCR).
- **VRAM/RAM para inferencia**: no disponible en la información proporcionada. Como referencia, inspyrenet-768.onnx es un modelo de 377 MiB y el paquete OCR medium es de 97 MiB, pero no se declara el consumo en ejecución ni si la inferencia es CPU o GPU.
- **GPU recomendadas**: no disponible.
- **¿Cabe en GPU de consumo?**: no disponible; no se especifica el backend de ejecución (CPU, GPU o NPU) ni los requisitos gráficos.
- **Opciones de despliegue**: integración directa en la aplicación de escritorio YeahShot (Windows instalado o portable) y ejecución vía ONNX Runtime en aplicaciones propias. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos de visión de este tipo.
- **Latencia y throughput**: no disponible.
- **Checksums**: SHA-256 disponibles en YeahShot-Models-SHA256.txt para validar los artefactos descargados.

## Comparativa con modelos similares

No hay datos de benchmarks ni de arquitectura que permitan una comparación cuantitativa rigurosa. A nivel de artefacto y licencia:

| Modelo | Tipo | Formato | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YeahShot-Models (InSPyReNet-768) | Segmentación / matting | ONNX | 377 MiB | Otros (aviso MIT upstream) | Hugging Face (ReyneX/YeahShot-Models) |
| YeahShot-Models (PP-OCRv6 small / medium) | OCR (detección + reconocimiento) | ZIP con pesos | 25 MiB / 97 MiB | Apache 2.0 según aviso OCR | Hugging Face y ModelScope (greatv/oar-ocr) |
| InSPyReNet original | Segmentación / matting | según implementación upstream | no disponible | MIT (según aviso upstream) | Repositorio upstream |
| PP-OCR / greatv/oar-ocr | OCR | pesos originales | no disponible | Apache 2.0 | ModelScope |

En la práctica, YeahShot-Models es principalmente un punto de distribución empaquetado de InSPyReNet (convertido a ONNX fijo a 768) y PP-OCRv6 (sin modificar), más que un modelo nuevo. Cualquier comparación de calidad frente a otras alternativas exigiría datos que no están publicados.

## Limitaciones y advertencias

- **Licencia**: se declara "other" con nombre "see-model-notices"; las condiciones exactas no se recogen en la model card y remiten a los archivos MATTING-NOTICES.txt (MIT para InSPyReNet) y OCR-NOTICES.txt (Apache 2.0 para PP-OCRv6). Antes de uso comercial en producción hay que revisar ambos ficheros; el modelo no declara una licencia única y clara para el repositorio en su conjunto.
- **Resolución fija**: inspyrenet-768.onnx es una conversión de tamaño fijo a 768 píxeles; las imágenes de entrada deben ajustarse a esa resolución, con la pérdida de detalle que implica en imágenes de alta resolución.
- **Idiomas**: no se declara el conjunto de idiomas soportados por el diccionario OCR; no se puede asumir cobertura de castellano u otros idiomas concretos sin verificación.
- **Sin métricas**: no hay benchmarks ni garantías publicadas de precisión; cualquier decisión de producción debe basarse en una evaluación propia sobre datos reales.
- **Alucinación y errores de OCR**: no se documenta el comportamiento ante texto manuscrito, tipografías inusuales, imágenes giradas o baja iluminación; es previsible un deterioro en esos casos, pero no está medido.
- **Dependencia de terceros**: dos de los tres componentes proceden de repositorios externos (InSPyReNet y greatv/oar-ocr); los avisos de licencia y las atribuciones deben conservarse al redistribuir.
- **Sesgos**: no se ha publicado información sobre sesgos del modelo de segmentación (por ejemplo, comportamiento diferencial según tono de piel, fondo o personas).
- **Metadatos incompletos**: el repositorio no declara parámetros, arquitectura, idiomas ni requisitos de hardware; la información disponible es la de los propios archivos y la documentación de instalación de la aplicación YeahShot.
- **Repositorio recién publicado**: creado el 30 de diciembre de 2026, con 0 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia comunitaria de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ReyneX/YeahShot-Models
- Avisos de licencia del repositorio: https://huggingface.co/ReyneX/YeahShot-Models#licenses
- Aplicación YeahShot (GitHub): https://github.com/UIRey/YeahShot
- Repositorio upstream de OCR (PP-OCRv6): https://www.modelscope.cn/models/greatv/oar-ocr
- Fichero de checksums SHA-256: https://huggingface.co/ReyneX/YeahShot-Models/blob/main/YeahShot-Models-SHA256.txt
- Avisos de matting (MIT): https://huggingface.co/ReyneX/YeahShot-Models/blob/main/MATTING-NOTICES.txt
- Avisos de OCR (Apache 2.0): https://huggingface.co/ReyneX/YeahShot-Models/blob/main/OCR-NOTICES.txt
