# Prankapple/ocr-ro

## Resumen

OCR-RO es un ajuste fino (fine-tune) del modelo de reconocimiento de texto PP-OCRv6_medium_rec de PaddleOCR, especializado en rumano y, en particular, en la correcta transcripcion de los diacriticos rumanos (Ă, Â, Î, Ș, Ț y sus minusculas). Lo publica el usuario Prankapple bajo licencia Apache 2.0 y se distribuye en formato ONNX y como modelo de inferencia de PaddlePaddle, con un tamano de repositorio de aproximadamente 0,5 GB.

El problema que resuelve es la baja fidelidad de los modelos OCR genericos en rumano: el modelo base obtiene una precision por linea de 0,7735 y una tasa de error de caracteres (CER) de 0,0257 sobre el conjunto de validacion sintetico, mientras que la version ajustada alcanza 0,9985 de precision y un CER de 0,0001. El ajuste se realizo sobre lineas de texto rumanas sinteticas generadas a partir de Wikipedia en rumano y vocabulario denso en diacriticos, con 161 fuentes tipograficas distintas.

Es relevante para desarrolladores que necesiten OCR en rumano en entornos web o de servidor, ya que el paquete ONNX es un reemplazo directo del tar oficial de PaddleOCR y puede usarse con PaddleOCR.js u onnxruntime-web sin cambios en el pipeline. El modelo tambien incluye un detector ajustado (PP-OCRv6_medium_det) para la fase de deteccion de lineas de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PaddleOCR (PP-OCRv6_medium_rec) y detector (PP-OCRv6_medium_det); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y formato de inferencia Paddle; no se detallan niveles de cuantizacion) |
| Idiomas soportados | rumano (ro) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (.tar con modelo ONNX + inference.yml), Paddle inference model (.tar) y pesos de entrenamiento |

## Arquitectura y entrenamiento

El modelo parte de PP-OCRv6_medium_rec, el reconocedor de texto de la familia PP-OCRv6 de PaddleOCR, y de PP-OCRv6_medium_det como detector. Ambos componentes se ajustaron sobre un conjunto de datos sintetico de lineas de texto en rumano construido a partir de Wikipedia en rumano y vocabulario con alta densidad de diacriticos, empleando 161 fuentes tipograficas. No se especifica en la informacion disponible el numero de tokens, el numero de imagenes de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo OCR).

Una innovacion relevante del ajuste es la normalizacion de etiquetas: el modelo emite las letras con virgulilla inferior correctas del alfabeto rumano (Ș, Ț, ș, ț) y, segun la model card, interpreta las variantes con cedilla (Ş, Ţ, ş, ţ) presentes en la entrada como virgulilla inferior. Esto evita la confusion frecuente entre ambos conjuntos de caracteres en textos rumanos digitalizados.

## Capacidades

- Reconocimiento de texto (OCR) en rumano sobre lineas de imagen, con salida de la cadena de texto transcrita.
- Deteccion de lineas de texto mediante el detector PP-OCRv6_medium_det ajustado.
- Transcripcion fiel de diacriticos rumanos (Ă, Â, Î, Ș, Ț, ă, â, î, ș, ț), con normalizacion de cedilla a virgulilla inferior.
- Ejecucion en navegador mediante PaddleOCR.js y onnxruntime-web gracias al paquete ONNX.
- Ejecucion en Python mediante el paquete `paddleocr` (clase `TextRecognition`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling ni agentes; es un modelo especifico de OCR.

## Casos de uso

- Digitalizacion de documentos administrativos rumanos: el modelo transcribe lineas de formularios, actas y certificados con diacriticos correctos, lo que evita errores en nombres propios y terminos legales que dependen de Ș y Ț.
- Procesamiento de archivos escaneados de Wikipedia o corpus historicos en rumano: al estar entrenado con texto de Wikipedia en rumano, es adecuado para pipelines de extraccion de texto de articulos y libros digitalizados.
- OCR en el navegador sin backend: el tar ONNX es un reemplazo directo del oficial de PP-OCRv6_medium_rec, por lo que puede integrarse en aplicaciones web con PaddleOCR.js para procesar imagenes en el cliente sin enviar datos a un servidor.
- Extraccion de texto en pipelines de Python con PaddleOCR: la clase `TextRecognition` permite cargar el modelo de inferencia y transcribir lineas en lote dentro de un flujo de procesamiento documental.
- Normalizacion de corpus rumanos: la conversion automatica de cedilla a virgulilla inferior facilita la limpieza de textos digitalizados con convenciones tipograficas antiguas.
- Sistemas de accesibilidad y lectura asistida: transcripcion de carteles, etiquetas o documentos impresos en rumano para sintetizadores de voz o interfaces de lectura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validacion sintetico de rumano:

| Metrica | Modelo original | Modelo ajustado |
|---|---|---|
| line_acc | 0,7735 | 0,9985 |
| cer | 0,0257 | 0,0001 |
| diacritic_recall | 0,8249 | 0,9997 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, sobre conjuntos reales de documentos rumanos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa aproximadamente 0,5 GB, lo que sugiere un modelo de tamano moderado ejecutable en CPU.
- GPU recomendadas: no disponible; al ser un modelo OCR de PaddleOCR en formato ONNX, puede ejecutarse en CPU y en GPU consumer sin requisitos especificos documentados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no se documentan cifras concretas.
- Opciones de despliegue: PaddleOCR en Python (`paddleocr.TextRecognition`), PaddleOCR.js y onnxruntime-web en navegador, y runtime ONNX en servidor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| OCR-RO (Prankapple) | OCR PP-OCRv6 ajustado | Rumano | Apache 2.0 | Hugging Face |
| PP-OCRv6_medium_rec (PaddlePaddle) | OCR base | Multilingue (generico) | Apache 2.0 | PaddleOCR / Hugging Face |
| Tesseract OCR | OCR clasico | Multilingue (incluye rumano) | Apache 2.0 | Repositorios oficiales |

No se dispone de datos comparativos de rendimiento frente a Tesseract ni frente a otros OCR especializados en rumano en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se evaluo unicamente sobre un conjunto de validacion sintetico; el rendimiento sobre documentos reales escaneados, con ruido, inclinacion o baja resolucion, no esta documentado.
- El modelo esta especializado en rumano; no se garantiza su comportamiento en otros idiomas.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos, aunque como todo OCR puede producir errores de transcripcion en caracteres ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion correspondiente.
- El repositorio tiene pocas descargas y likes, por lo que no existe validacion comunitaria extensa del ajuste.
- No se documentan requisitos de hardware ni latencias, lo que obliga a medir el rendimiento en el entorno de produccion antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Prankapple/ocr-ro
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- PaddleOCR (repositorio oficial): https://github.com/PaddlePaddle/PaddleOCR
- PaddleOCR.js: https://github.com/PaddlePaddle/PaddleOCR/tree/main/deploy/paddlejs (referencia de despliegue en navegador)
