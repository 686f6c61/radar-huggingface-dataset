# Serkan007/PaddleOCR_v6_small_rec

## Resumen

PaddleOCR_v6_small_rec es el submodelo de reconocimiento de texto (text recognition) perteneciente a la familia PP-OCRv6 desarrollada por el equipo PaddlePaddle. Se distribuye como un repositorio de espejo bajo la cuenta de usuario Serkan007, aunque el modelo original reside en la organizacion oficial PaddlePaddle. Su funcion es convertir recortes de imagen que contienen una linea de texto en la cadena de caracteres correspondiente, formando la segunda etapa del pipeline clasico de OCR (deteccion de cajas, recorte, reconocimiento).

La propuesta central de PP-OCRv6 es la eficiencia extrema: el articulo asociado (arXiv:2606.13108) plantea un rango de 1,5M a 34,5M de parametros y afirma superar a modelos de vision-lenguaje de escala billonaria en tareas de OCR. Este checkpoint "small" se situa en el extremo ligero de esa familia, lo que lo hace apto para despliegue en CPU, dispositivos edge y entornos de alto volumen donde el coste por pagina importa mas que la tolerancia a dominios dificiles.

Es relevante ahora porque demuestra que para una tarea acotada como el reconocimiento de texto, un modelo especializado de decenas de millones de parametros puede competir con VLMs genericos cientos de veces mayores, reduciendo drasticamente los requisitos de VRAM y la latencia. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente especializada en reconocimiento de texto (familia PP-OCRv6); detalles internos no disponibles |
| Parametros totales | Dentro del rango 1,5M-34,5M declarado para la familia PP-OCRv6; valor exacto de este checkpoint small no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento por linea, no generativo de contexto largo) |
| Tipos de cuantizacion | No disponible en la model card; la familia PP-OCR suele ofrecer variantes cuantizadas, pero no se confirma para este checkpoint |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PaddlePaddle; el repositorio oficial ofrece tambien Safetensors y ONNX, aunque el tamano del repo de este espejo es 0.0 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de este checkpoint concreto. PP-OCRv6 es una familia de modelos de reconocimiento de texto derivada del framework PaddleOCR, orientada a extraer secuencias de caracteres a partir de imagenes recortadas de lineas de texto. El articulo asociado describe el diseno de la familia en torno a la reduccion agresiva de parametros (de 1,5M a 34,5M) manteniendo precision competitiva frente a VLMs de gran escala en benchmarks de OCR.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones especificas como decodificacion especulativa o atencion lineal para este checkpoint. La informacion publica se limita a la pertenencia a la familia PP-OCRv6 y a la referencia al paper arXiv:2606.13108.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text) sobre recortes de lineas de texto.
- Soporte de alfabetos ingles y chino.
- Integracion nativa con el pipeline PaddleOCR (deteccion + reconocimiento).
- Exportacion a formatos Safetensors y ONNX en el repositorio oficial, lo que habilita despliegue fuera del ecosistema Paddle.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multimodales mas alla del reconocimiento de texto en imagen (sin vision general, audio ni modo de razonamiento).
- No se documentan capacidades de agentes.

## Casos de uso

- Digitalizacion masiva de documentos: el modelo reconoce lineas de texto recortadas por un detector previo, lo que permite procesar lotes de facturas, formularios y escaneos a gran velocidad con un coste computacional muy bajo.
- Extraccion de texto en moviles y dispositivos edge: al situarse en el rango de decenas de millones de parametros, puede ejecutarse en CPU o en GPUs integradas, habilitando OCR offline en aplicaciones moviles.
- Lectura de matriculas y senalizacion: reconocimiento de cadenas cortas y alfanumericas en imagenes de camaras de trafico o vigilancia, donde la latencia por fotograma es critica.
- Procesamiento de tickets y recibos: extraccion de importes, fechas y lineas de producto en imagenes de baja calidad, combinando el detector de cajas con este reconocedor.
- Indexacion de archivos escaneados para busqueda: conversion de PDFs e imagenes a texto indexable en sistemas de gestion documental, aprovechando el bajo coste por pagina.
- Preprocesado para pipelines de NLP: alimentar modelos mayores de lenguaje con texto limpio extraido de imagenes, reduciendo la carga de los VLMs genericos en la etapa de OCR.
- Digitalizacion de documentos bilingues ingles-chino: el soporte nativo de ambos alfabetos lo hace adecuado para entornos empresariales con documentacion mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona de forma cualitativa que la familia PP-OCRv6 supera a VLMs de escala billonaria en tareas de OCR, pero no se proporcionan cifras concretas (precision, F1, CER/WER) para este checkpoint small.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; por el rango de parametros de la familia (1,5M-34,5M), la huella en memoria es del orden de decenas a pocos cientos de MB en precision completa, y menor aun cuantizado.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una T4, L4 o incluso una GPU integrada es suficiente. A100 o H100 no aportan ventaja practica para este modelo.
- Consumer GPU: si, cabe holgadamente en cualquier GPU de consumo (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: PaddleOCR (framework nativo), Paddle Inference, ONNX Runtime mediante la exportacion ONNX del repositorio oficial, y potencialmente TensorRT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR_v6_small_rec (este) | Rango 1,5M-34,5M (familia) | en, zh | Apache 2.0 | Paddle, Safetensors, ONNX | Especializado en reconocimiento de lineas |
| PaddleOCR PP-OCRv6 (variantes mayores) | Hasta 34,5M en la familia | en, zh | Apache 2.0 | Paddle, Safetensors, ONNX | Mas precision, mayor coste |
| Tesseract LSTM | No disponible | Multiples | Apache 2.0 | Propio | OCR clasico, sin GPU necesaria |
| VLMs genericos de OCR (escala billonaria) | Miles de millones | Multiples | Variable | Safetensors, GGUF | Mayor flexibilidad, mucho mayor coste |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; otros alfabetos (cirilico, arabe, devanagari, etc.) no estan cubiertos.
- Es un modelo de reconocimiento por linea: requiere un detector de cajas previo y no realiza deteccion ni layout por si mismo.
- No hay datos publicados de benchmarks, por lo que la calidad real en dominios dificiles (manuscrito, ruido, baja resolucion) no puede verificarse a priori.
- Riesgo de confusion en caracteres visualmente similares (O/0, l/1) inherente a los reconocedores de texto; no se documenta mitigacion especifica.
- El repositorio tiene 8 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o el espejo esta incompleto; conviene usar el repositorio oficial PaddlePaddle/PP-OCRv6_small_rec.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del repositorio oficial y del paper asociado.
- Al ser un modelo especializado, no debe esperarse razonamiento, generacion libre ni comprension semantica del texto reconocido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/PaddleOCR_v6_small_rec
- Repositorio oficial del modelo: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec
- Version Safetensors oficial: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_safetensors
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Paper de referencia: https://arxiv.org/abs/2606.13108
- Cuenta oficial en X: https://x.com/PaddlePaddle
