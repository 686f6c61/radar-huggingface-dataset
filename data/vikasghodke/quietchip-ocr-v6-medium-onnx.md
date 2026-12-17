# vikasghodke/quietchip-ocr-v6-medium-onnx

## Resumen

QuietChip OCR v6 Medium ONNX es un paquete de exportaciones FP16 en formato ONNX de los modelos PP-OCRv6 Medium de PaddleOCR, que incluye un detector de texto basado en DBNet y un reconocedor CTC. Lo mantiene Vikas Ghodke para el producto QuietChip Handwriting-to-Text, y su proposito es ofrecer OCR de escritura manual y documentos impresos ejecutandose integramente en el navegador mediante WebAssembly, sin subir imagenes a ningun servidor.

El repositorio pesa aproximadamente 0,1 GB e incluye tres ficheros: el detector (unos 31 MB), el reconocedor (unos 38 MB) y un diccionario de caracteres para la decodificacion CTC. Frente a los checkpoints originales en FP32 (unos 139 MB en total), la conversion a FP16 reduce el tamano alrededor de un 50 %, manteniendo las entradas y salidas en FP32 y las capas de normalizacion en FP32 para evitar errores de fusion de grafo en ONNX Runtime sobre CPU y WASM.

El reconocedor unificado cubre 50 idiomas: chino simplificado y tradicional, ingles, japones y 46 idiomas de escritura latina, entre ellos el espanol. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: deteccion de texto DBNet + reconocimiento CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos); entradas/salidas y capas de normalizacion en FP32 |
| Idiomas soportados | 50: chino (simplificado y tradicional), ingles, japones y 46 idiomas de escritura latina (espanol, frances, aleman, portugues, italiano, neerlandes, polaco, turco, vietnamita, indonesio, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP16), mas diccionario `ppocrv6_dict.txt` para decodificacion CTC |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de PP-OCRv6 Medium de PaddleOCR, dividida en dos redes independientes que se ejecutan en cascada. La primera es un detector de texto basado en DBNet, que localiza las regiones de texto en la imagen; la segunda es un reconocedor con decodificacion CTC que transcribe cada region usando el diccionario de caracteres incluido en el repositorio. El pipeline completo se orquesta con RapidOCR en Python o con `onnxruntime-web` en el navegador.

La conversion se realizo con `onnxconverter-common` usando `keep_io_types=True` sobre los checkpoints oficiales `PaddlePaddle/PP-OCRv6_medium_det_onnx` y `PaddlePaddle/PP-OCRv6_medium_rec_onnx`. En el reconocedor se mantuvieron en FP32 las operaciones `LayerNormalization`, `SimplifiedLayerNormalization`, `ReduceMean`, `Pow` y `Sqrt` para prevenir errores de la optimizacion `SimplifiedLayerNormFusion` de ONNX Runtime en backends CPU y WASM. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens o si hubo tecnicas de ajuste adicionales.

## Capacidades

- Deteccion y reconocimiento de texto en imagenes, tanto impresas como manuscritas.
- Reconocimiento de escritura cursiva, lineas curvas y texto con mezcla de alfabetos.
- Reconocimiento multilingue unificado en un solo checkpoint (50 idiomas, sin cambiar de modelo).
- Ejecucion 100 % en cliente en navegador mediante `onnxruntime-web` y WebAssembly.
- Inferencia en CPU sin GPU, con un tamano total de unos 70 MB.
- Integracion con RapidOCR en Python para pipelines de servidor o escritorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de imagen a texto.

## Casos de uso

- Digitalizacion de notas manuscritas en el navegador: el usuario sube una foto de sus apuntes y el modelo transcribe el texto localmente con `onnxruntime-web`, sin enviar la imagen a ningun servidor, lo que resulta adecuado para datos personales o sensibles.
- Extraccion de texto en formularios y documentos escaneados: el detector DBNet localiza los campos y el reconocedor CTC transcribe cada region; el tamano de 70 MB permite incluirlo en una aplicacion web sin penalizar la carga inicial.
- Aplicaciones de accesibilidad: conversion de texto manuscrito o impreso en una imagen a texto legible por lectores de pantalla, ejecutandose en el dispositivo del usuario.
- Procesamiento por lotes en servidor con CPU: con RapidOCR y `onnxruntime`, el paquete FP16 reduce el consumo de memoria y acelera la inferencia en entornos sin GPU.
- Digitalizacion de documentos multilingues: al cubrir 50 idiomas en un unico checkpoint, es util para archivos que mezclan espanol, ingles, chino o japones sin necesidad de seleccionar modelo por idioma.
- OCR en aplicaciones de escritorio o extensiones de navegador: el formato ONNX y el tamano reducido permiten empaquetar el modelo dentro de una extension o aplicacion Electron para reconocimiento offline.
- Prototipado rapido de pipelines OCR: la integracion con RapidOCR permite montar una demo funcional en pocas lineas de Python sin dependencias pesadas de framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para inferencia en CPU y en navegador. El consumo de memoria en ejecucion es del orden de cientos de MB, dominado por los buffers de inferencia de ONNX Runtime, no por los pesos (unos 70 MB en disco).
- GPU recomendadas: no son necesarias; el modelo se ejecuta en CPU. Puede usarse con ONNX Runtime en GPU si se configura el execution provider correspondiente, pero no es el escenario objetivo.
- Cabe en cualquier equipo consumer: portatiles, moviles y navegadores con WebAssembly.
- Opciones de despliegue: `onnxruntime-web` (WASM) en navegador, `onnxruntime` en Python con RapidOCR, y cualquier runtime compatible con ONNX (ONNX Runtime CPU, TensorRT, etc.).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Formato | Licencia | Despliegue en navegador |
|---|---|---|---|---|---|
| QuietChip OCR v6 Medium ONNX (este) | ~70 MB (FP16) | 50 (latino, chino, japones) | ONNX FP16 | Apache 2.0 | Si, via WASM |
| PP-OCRv6 Medium original (FP32) | ~139 MB | 50 | ONNX FP32 | Apache 2.0 | Si, pero mas pesado |
| Tesseract OCR | no disponible | amplio (por paquetes de idioma) | modelos propios | Apache 2.0 | Posible con compilacion WASM, menos integrado |
| EasyOCR | no disponible | amplio | PyTorch | Apache 2.0 | No nativo en navegador |

## Limitaciones y advertencias

- No incluye alfabetos no latinos como arabe, devanagari/hindi, cirilico ni coreano; solo cubre chino, japones y escritura latina.
- El reconocimiento de escritura manual puede degradarse con caligrafia muy irregular, imagenes de baja resolucion o iluminacion deficiente.
- Al ser un modelo de vision, no dispone de contexto textual ni de capacidad de razonamiento; los errores de deteccion o segmentacion se propagan directamente a la transcripcion.
- La decodificacion CTC depende del diccionario `ppocrv6_dict.txt`; si se modifica o falta el fichero, los resultados son incorrectos.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar la atribucion a PaddleOCR y al autor del empaquetado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por terceros.
- No se han publicado benchmarks ni metricas de precision en la informacion disponible; cualquier evaluacion en produccion deberia hacerse con un conjunto de validacion propio.

## Enlaces

- Hugging Face: https://huggingface.co/vikasghodke/quietchip-ocr-v6-medium-onnx
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/vikasghodke/quietchip-ocr-v6-medium-demo
- Producto QuietChip Handwriting-to-Text: https://quietchip.com/handwriting-to-text/
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Modelo base (deteccion): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx
- Modelo base (reconocimiento): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor en X: https://x.com/vikasfrontend
