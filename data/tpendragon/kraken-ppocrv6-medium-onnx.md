# tpendragon/kraken-ppocrv6-medium-ONNX

## Resumen

kraken-ppocrv6-medium-ONNX es un paquete de exportaciones ONNX de las dos redes que componen el pipeline de OCR de pagina por defecto de kraken 7.2: el modelo de segmentacion de lineas base `blla` y un reconocedor de lineas multi-escritura derivado de `small-models-for-glam/kraken-ppocrv6-medium` (basado a su vez en PP-OCRv6). Lo publica el usuario tpendragon con el objetivo explicito de poder ejecutar kraken en un navegador web mediante onnxruntime-web y Pyodide, eliminando la dependencia de PyTorch en tiempo de inferencia.

El repositorio no contiene un modelo de lenguaje ni un transformer generativo, sino dos redes convolucionales de vision: una segmentadora que produce un mapa de calor de 4 clases a resolucion H/4 x W/4 y una reconocedora CTC que emite logits sobre un vocabulario de 1623 etiquetas. El interes practico esta en que traslada un pipeline OCR/HTR de referencia (kraken, orientado a manuscritos historicos) a un entorno 100 % cliente, con paridad numerica verificada frente a la version nativa en torch.

El modelo pesa aproximadamente 0,1 GB en el repositorio, se distribuye bajo licencia Apache-2.0 y su caso de uso principal es la transcripcion de documentos historicos y material impreso directamente en el navegador, sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos CNN: segmentador de lineas tipo U-Net (modelo `blla` de kraken) y reconocedor de lineas PP-LCNetV4 con cabeza CTC (PP-OCRv6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de segmentacion 1x3x1800xW, entrada de reconocimiento Nx3x96xW |
| Tipos de cuantizacion | exportacion ONNX float32; cuantizacion adicional no documentada |
| Idiomas soportados | no disponible (reconocedor multi-escritura segun la model card; no se enumeran idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`blla.onnx`, `ppocr_medium.onnx`) con JSON auxiliares de codec y especificacion de entrada |

## Arquitectura y entrenamiento

El paquete contiene dos redes independientes. La primera, `blla.onnx`, es el modelo de segmentacion de lineas base por defecto de kraken: recibe una imagen RGB redimensionada con Lanczos a altura 1800, normalizada a /255 e invertida, y devuelve logits de mapa de calor de 1x4x(H/4)x(W/4) que codifican las clases de segmentacion de pagina. La segunda, `ppocr_medium.onnx`, es el reconocedor de lineas multi-escritura `kraken-ppocrv6-medium`: recibe lineas ya enderezadas (dewarped) e invertidas con forma Nx3x96xW y emite logits CTC de forma Nx1623x1xT, donde la etiqueta 0 es el caracter en blanco.

La logica geometrica que une ambas redes (vectorizacion de lineas base, orden de lectura, extraccion y dewarping de lineas, decodificacion CTC y BiDi) no forma parte de este repositorio: es el codigo Python propio de kraken, reescrito sin dependencias de torch para poder ejecutarse bajo Pyodide, y reside junto al runner de navegador. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens o paginas, composicion del corpus, uso de RLHF/DPO), que corresponden al modelo base `small-models-for-glam/kraken-ppocrv6-medium`.

La innovacion tecnica documentada es la de exportacion: la funcion `forward` de PP-LCNetV4 calcula un kernel de `avg_pool2d` a partir de la forma de entrada, lo que no exporta con anchura dinamica; el script `export_rec.py` lo parchea a un kernel constante (height, 2), equivalente para lineas de 96 px. Se verifica paridad numerica frente a kraken 7.2 con torch: las probabilidades del mapa de calor de segmentacion difieren como maximo 0,03 y los logits de reconocimiento en torno a 2e-4.

## Capacidades

- Segmentacion de pagina: deteccion de regiones y lineas base sobre imagenes de documentos, con salida de mapa de calor de 4 clases.
- Reconocimiento de texto de linea (OCR/HTR): transcripcion de lineas individuales con decodificacion CTC y soporte BiDi para escrituras de derecha a izquierda.
- Multi-escritura: el reconocedor esta descrito como multi-script, adecuado para documentos con varias escrituras en la misma pagina.
- Manuscritos historicos: el pipeline esta disenado para material manuscrito ademas de impreso.
- Ejecucion en navegador: inferencia via onnxruntime-web y Pyodide, sin backend Python ni GPU dedicada.
- Entrada y salida estandarizadas: especificaciones de entrada documentadas en JSON (`blla.json`) y mapeo etiqueta-caracter en `ppocr_medium.codec.json`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Digitalizacion de archivos historicos en el navegador: un investigador puede cargar imagenes de manuscritos en una aplicacion web y obtener transcripciones sin enviar el material a un servidor, gracias a la ejecucion local con onnxruntime-web.
- Plataformas de edicion colaborativa de transcripciones: el pipeline segmenta y reconoce lineas en cliente, lo que permite corregir sobre la marcha y reduce costes de infraestructura.
- Procesamiento por lotes en entornos sin Python: al ser ONNX puro, puede integrarse en servicios Node.js o en pipelines de datos que no dispongan de un entorno torch.
- Aplicaciones de accesibilidad y lectura de documentos: conversion de imagenes de paginas escaneadas a texto en el propio dispositivo, con la privacidad que ello implica.
- Investigacion en HTR: el paquete permite reproducir el pipeline de kraken 7.2 con paridad numerica verificada (desviacion maxima de 0,03 en segmentacion y 2e-4 en reconocimiento) para experimentos comparativos.
- Despliegue en entornos con recursos limitados: el repositorio ocupa unos 0,1 GB y no requiere GPU, por lo que encaja en portatiles y dispositivos de gama media.
- Digitalizacion de documentos multilingues con mezcla de escrituras: el reconocedor multi-script cubre paginas con varias escrituras en la misma digitalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de paridad frente a kraken 7.2 nativo:

| Metrica | Resultado |
|---|---|
| Diferencia maxima en probabilidades del mapa de calor (segmentacion) | 0,03 |
| Diferencia en logits de reconocimiento | ~2e-4 |
| CER en evaluacion de 319 paginas multi-escritura (pipeline navegador vs. kraken nativo) | dentro de ~1 punto en cada categoria |

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para ejecucion en CPU (navegador) y el repositorio completo ocupa unos 0,1 GB.
- GPU recomendadas: no aplica para el caso de uso principal; en servidor puede ejecutarse en cualquier GPU compatible con ONNX Runtime, pero no se documentan requisitos.
- GPU de consumo: el pipeline esta disenado para funcionar sin GPU, directamente en el navegador del usuario.
- Opciones de despliegue: onnxruntime-web (navegador, via Pyodide), ONNX Runtime nativo en Python, Node.js u otros lenguajes con bindings ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kraken-ppocrv6-medium-ONNX | OCR/HTR CNN (ONNX) | no disponible | no aplica | Apache-2.0 | Hugging Face |
| kraken 7.2 nativo (torch) | OCR/HTR CNN | no disponible | no aplica | Apache-2.0 | Repositorio GitHub de kraken |
| small-models-for-glam/kraken-ppocrv6-medium | OCR/HTR CNN (modelo base) | no disponible | no aplica | Apache-2.0 | Hugging Face |
| Tesseract OCR | OCR clasico (LSTM) | no disponible | no aplica | Apache-2.0 | Repositorio oficial |

La comparativa se limita a la categoria OCR/HTR; no se dispone de datos de rendimiento comparativos entre estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta instrucciones; cualquier expectativa en ese sentido es incorrecta.
- Dependencia del codigo de kraken: la logica geometrica (vectorizacion, orden de lectura, dewarping, decodificacion CTC, BiDi) no esta incluida en este repositorio y debe obtenerse del runner de navegador correspondiente.
- Idiomas no documentados: la model card no enumera los idiomas o escrituras cubiertos, por lo que no puede garantizarse cobertura para una escritura concreta sin evaluacion previa.
- Paridad no exacta: aunque las diferencias son pequenas (0,03 en segmentacion, 2e-4 en logits), no es una replicacion bit a bit, y el CER puede variar en torno a un punto frente a la version nativa.
- Sin datos de sesgo ni de alucinacion: al ser un modelo discriminativo de OCR, el riesgo principal es el error de reconocimiento de caracteres, no la generacion de contenido inventado, pero no se documentan tasas de error por escritura.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de kraken, tambien Apache-2.0 segun la model card.
- Sin cuantizacion documentada: solo se distribuyen pesos float32; no hay versiones cuantizadas listas para usar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tpendragon/kraken-ppocrv6-medium-ONNX
- Modelo base: https://huggingface.co/small-models-for-glam/kraken-ppocrv6-medium
- Repositorio de kraken: https://github.com/mittagessen/kraken
