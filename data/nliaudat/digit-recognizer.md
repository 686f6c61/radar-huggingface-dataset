# nliaudat/digit-recognizer

## Resumen

`nliaudat/digit-recognizer` es una colección de redes neuronales convolucionales (CNN) muy pequenas, desarrolladas por el usuario nliaudat, para el reconocimiento de un unico digito rotativo de contador de agua a partir de un recorte de 20 x 32 pixeles en color y orden de canal BGR. El modelo resuelve el problema de la lectura automatizada de contadores analogicos (AMR) en dispositivos de borde, exportando versiones cuantizadas en uint8 para TFLite Micro, ESP-DL (Espressif) y ONNX, con tamanos que oscilan entre 50,4 KB y 138,9 KB, y tambien un modelo Keras en float.

El repositorio agrupa seis variantes: cinco de 10 clases (digitos 0-9) con precisiones declaradas entre el 99,02 % y el 99,31 %, y una de 100 clases (lecturas 0,0-9,9) con un 91,79 %. Es relevante en el ambito TinyML porque demuestra el despliegue de clasificacion de imagen en microcontroladores ESP32 con menos de 140 KB de huella, aunque el propio autor advierte de que las cifras no son sobre un conjunto de test independiente y de que ningun archivo se ha validado en un microcontrolador real.

La licencia es `non-commercial-research`: el uso comercial esta prohibido porque parte de los datos de entrenamiento (UFPR-AMR, SCUT-WMN) estan restringidos a investigacion no comercial. La version actual tiene 709 descargas y 1 like en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequena (Keras/TensorFlow); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada de 20 x 32 x 3 pixeles) |
| Tipos de cuantizacion | uint8 entera (TFLite Micro); float32 (TFLite); ESP-DL por chip (ESP32, ESP32-S3, ESP32-P4); ONNX |
| Idiomas soportados | no disponible (tarea de imagen, no de texto) |
| Licencia | other / non-commercial-research (revisiones anteriores bajo Apache-2.0) |
| Formato de pesos | `.tflite` (uint8 y float32), `.espdl`, `.onnx`, `.keras` |
| Clases | 10 (digitos 0-9) en `10cls/v16, v24, v40, v43, v46`; 100 (0,0-9,9) en `100cls/v16` |
| Entrada | tensor `(1, 32, 20, 3)`, orden BGR, valores 0-255 (uint8) o /255 (float32) |
| Salida | softmax por clase; en 100 clases, la clase `n` corresponde a `n/10` |
| Tamano de los modelos | de 50,4 KB (`10cls/v40`) a 138,9 KB (`100cls/v16`) |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

El repositorio agrupa seis variantes de red convolucional pequena que operan sobre un recorte de 20 x 32 pixeles en BGR. No se publica el detalle de capas, el numero de parametros ni la profundidad de las CNN; solo se especifican las variantes, el tamano del archivo uint8 y la precision declarada. La variante `10cls/v24` realiza una division (`DIV`) en float, por lo que en TFLite Micro requiere registrar los operadores `Quantize` y `Dequantize` junto con el resto.

Los datos de entrenamiento combinan imagenes de `haverland/Tenth-of-step-of-a-meter-digit` (ya no disponible desde junio de 2026, con copia archivada en Wayback Machine), imagenes propias del autor (`real_integra` y casos de error corregidos), `GWF_watermeter`, el dataset academico UFPR-AMR, SCUT-WMN y los contadores de rueda de palabras de Dryad. Se aplicaron aumento de datos y mixup. No se menciona RLHF, DPO ni tecnicas de alineacion (no aplicable a una tarea de vision). Parte del material real esta publicado en `nliaudat/digit-meter-dataset`, aunque con etiquetas previas a una correccion de `GWF_watermeter` y sin incluir UFPR-AMR, SCUT-WMN, Dryad ni los datos aumentados.

Una innovacion practica es la exportacion multiformato: cada carpeta incluye `*_quantized_integer_quant_uint8.tflite`, `*_float32.tflite`, `*_esp32.espdl`, `*_esp32s3.espdl`, `*_esp32p4.espdl`, un `.onnx` y `best_model.keras`. Las precisiones reportadas solo se midieron para el archivo uint8 TFLite en PC.

## Capacidades

- Clasificacion de imagen de un unico digito de contador a partir de un recorte de 20 x 32 x 3 (BGR).
- Variante de 10 clases: prediccion de un digito 0-9.
- Variante de 100 clases: prediccion de una decima (0,0-9,9).
- Salida con probabilidad softmax por clase (adecuada para aplicar umbral de confianza por digito).
- Inferencia entera uint8 compatible con TFLite Micro (sin aceleracion float) y con ESP-DL en ESP32, ESP32-S3 y ESP32-P4.
- Exportacion ONNX y Keras para integracion en pipelines de escritorio o servidor.
- No dispone de generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Lectura de contadores de agua en dispositivo de borde: el modelo se despliega en un ESP32 junto a una camara y ejecuta la inferencia uint8 (50-139 KB) para clasificar cada digito del contador, con una confianza por digito para descartar lecturas dudosas.
- Telemetria de consumo con TinyML: el microcontrolador procesa los recortes localmente y envia por red solo la lectura final y la confianza, reduciendo el ancho de banda y los requisitos de nube.
- Control de calidad de lecturas automaticas (AMR) en back-end: las variantes ONNX o Keras se integran en un servidor para clasificar digitos en lotes de imagenes capturadas por instaladores o lectores manuales y validar lecturas discrepantes.
- Filtrado previo a reenvio al pipeline pesado: la variante de 100 clases (138,9 KB) permite estimar la decima directamente y descartar recortes con alta incertidumbre antes de aplicar un modelo mayor.
- Prototipado de medidores con ESP-DL: los archivos `.espdl` especificos por chip (ESP32, ESP32-S3, ESP32-P4) facilitan la integracion en proyectos existentes de Espressif sin conversiones intermedias.
- Investigacion academica en reconocimiento de digitos de contadores: el modelo sirve de baseline reproducible para comparar con UFPR-AMR o SCUT-WMN sobre recortes de 20 x 32, dentro de los terminos no comerciales de la licencia.

## Benchmarks y rendimiento

Datos publicados en la model card (precision del archivo uint8 TFLite medida en PC):

| Variante | Clases | Tamano uint8 TFLite | Precision |
|---|---|---|---|
| `10cls/v16` | 10 (0-9) | 128,0 KB | 99,24 % |
| `10cls/v24` | 10 (0-9) | 68,9 KB | 99,02 % |
| `10cls/v40` | 10 (0-9) | 50,4 KB | 99,15 % |
| `10cls/v43` | 10 (0-9) | 137,5 KB | 99,31 % |
| `10cls/v46` | 10 (0-9) | 94,9 KB | 99,26 % |
| `100cls/v16` | 100 (0,0-9,9) | 138,9 KB | 91,79 % |

Las cifras se obtuvieron sobre 27.175 imagenes reales distintas (10 clases) y sobre 27.188 (100 clases), pero **no son resultados de un conjunto de test independiente**: muchas de esas imagenes se usaron para entrenar. La precision no se midio para los formatos float32 TFLite, ESP-DL, ONNX ni Keras. No hay comparativas de MMLU, HumanEval, GSM8K ni similares, por lo que no aplica.

## Requisitos de hardware

- Inferencia en microcontroladores: las variantes uint8 (50,4-138,9 KB) estan pensadas para ESP32, ESP32-S3 y ESP32-P4 mediante ESP-DL, o para cualquier plataforma con TFLite Micro.
- VRAM en GPU: no aplica para los modelos uint8; al ser CNN de menos de 140 KB, la captura de memoria es minima. Para las variantes Keras/float32 se puede usar GPU/CPU convencional, sin datos concretos de VRAM publicados.
- GPU recomendadas: no hay datos especificos; el modelo cabe en cualquier CPU o GPU de consumo moderno, y en tarjetas embedidas con soporte ONNX o TFLite.
- Despliegue: TFLite (interprete `tf.lite.Interpreter`), TFLite Micro (con `Quantize`/`Dequantize` para `10cls/v24`), ESP-DL, ONNX y Keras/TensorFlow.
- Latencia y throughput: no disponible (no se publican tiempos de inferencia).
- Advertencia: ningun archivo del repositorio se ha probado en un microcontrolador real, segun el autor.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible modelos comparables concretos. Las alternativas docentes tipicas (MNIST CNN) no son directamente equiparables porque el modelo trabaja con digitos rotativos de contadores en color (BGR) y ventanas de 20 x 32, y los datos se restringen a investigacion no comercial.

| Criterio | `nliaudat/digit-recognizer` | Alternativas de la misma categoria |
|---|---|---|
| Tarea | Clasificacion de digito de contador (10/100 clases) | no disponible |
| Tamano | 50,4-138,9 KB (uint8 TFLite) | no disponible |
| Formatos | TFLite uint8/float32, ESP-DL, ONNX, Keras | no disponible |
| Precisión | 91,79-99,31 % (sobre datos con mezcla de entrenamiento) | no disponible |
| Licencia | non-commercial-research | no disponible |

## Limitaciones y advertencias

- Las precisiones reportadas no son sobre un conjunto de test independiente; muchas imagenes se usaron en entrenamiento, por lo que cabe esperar una precision inferior en contadores nuevos.
- Licencia no comercial: el uso comercial esta prohibido porque parte de los datos (UFPR-AMR, SCUT-WMN) solo permiten investigacion no comercial. Las revisiones antiguas del repo, publicadas bajo Apache-2.0, tienen pesos distintos.
- Disenado exclusivamente para recortes de digitos de contador: no sirve para escritura manual ni OCR general.
- Ningun archivo se ha probado en un microcontrolador real; los archivos ESP-DL y TFLite Micro son exportaciones sin validacion fisica documentada.
- La variante `10cls/v24` necesita registros de `Quantize` y `Dequantize` en TFLite Micro por una division en float.
- El orden de canales es BGR (formato OpenCV): una entrada RGB o un prefiltro que convierta color provoca errores.
- En la variante uint8 las salidas deben deconvolucionarse con el scale y zero point del tensor de salida.
- El dataset publicado `nliaudat/digit-meter-dataset` tiene etiquetas previas a una correccion de `GWF_watermeter`, por lo que puede contener errores.
- `haverland/Tenth-of-step-of-a-meter-digit` ya no esta disponible desde junio de 2026; solo hay copia archivada.
- No se dispone del detalle de capas ni del numero de parametros, lo que dificulta estimar el coste de inferencia en cada chip sin medirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nliaudat/digit-recognizer
- Codigo de entrenamiento y exportacion: https://github.com/nliaudat/digit_recognizer
- Dataset: https://huggingface.co/datasets/nliaudat/digit-meter-dataset
- Dataset original haverland/Tenth-of-step-of-a-meter-digit (copia archivada): https://web.archive.org/web/20260418144420/https://github.com/haverland/Tenth-of-step-of-a-meter-digit
- UFPR-AMR: https://web.inf.ufpr.br/vri/databases/ufpr-amr/
- SCUT-WMN: https://github.com/HCIILAB/Water-Meter-Number-DataSet
- Dryad word-wheel water meters: https://doi.org/10.5061/dryad.7d7wm3860
- Licencia: https://huggingface.co/nliaudat/digit-recognizer/blob/main/LICENSE
