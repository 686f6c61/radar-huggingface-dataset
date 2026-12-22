# nliaudat/digit-recognizer

## Resumen

`nliaudat/digit-recognizer` es un conjunto de redes neuronales convolucionales (CNN) de muy pequeno tamano disenadas para leer un digito individual de un contador de agua o de servicios publicos a partir de un recorte de imagen en color de 20 x 32 pixeles en orden de canales BGR. Lo desarrolla el usuario de Hugging Face nliaudat y esta orientado explicitamente a TinyML y a microcontroladores de la familia ESP32 (ESP32, ESP32-S3 y ESP32-P4), con exportaciones a TFLite Micro, ESP-DL, ONNX y Keras.

El modelo resuelve un problema de vision muy acotado: la lectura automatica de digitos rotatorios en contadores analogicos, donde el recorte ya viene segmentado y solo hay que clasificar el simbolo. La relevancia practica esta en que las variantes uint8 de TFLite ocupan entre 50,4 KB y 138,6 KB, lo que permite ejecutar la inferencia en un microcontrolador sin conexion a la nube. Existen dos familias: una de 10 clases (digitos 0-9) y otra de 100 clases (lecturas 0.0-9.9, util para el decimo de paso).

No es un modelo de lenguaje ni un OCR general: es un clasificador de imagenes de dominio muy restringido, con licencia Apache-2.0 y publicado junto al dataset `nliaudat/digit-meter-dataset` y el repositorio de entrenamiento en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN pequena (familia de variantes v16, v24 y v40) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | uint8 (TFLite Micro), float32 (TFLite), ESP-DL por chip, ONNX y Keras |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (uint8 y float32), ESP-DL (`.espdl`), ONNX, Keras (`.keras`) |

Variantes publicadas:

| Carpeta | Clases | Tamano uint8 TFLite | Precision | Precision con ruido +/-1 px | Salida |
|---|---|---|---|---|---|
| `10cls/v16` | 10 (0-9) | 127,7 KB | 99,42 % | 99,41 % | logits |
| `10cls/v24` | 10 (0-9) | 66,8 KB | 99,25 % | 99,23 % | logits |
| `10cls/v40` | 10 (0-9) | 50,4 KB | 99,06 % | 99,03 % | softmax |
| `100cls/v16` | 100 (0.0-9.9) | 138,6 KB | 96,14 % | 96,05 % | logits |

## Arquitectura y entrenamiento

La model card describe el modelo como "small CNNs" que leen un digito rotatorio a partir de un recorte de 20 x 32 pixeles en color BGR. No se detalla la profundidad, el numero de capas ni el numero de parametros de cada variante; la informacion disponible solo identifica tres versiones de arquitectura (v16, v24 y v40) con distintos tamanos de fichero cuantizado. La entrada en los ficheros TFLite tiene forma `(1, 32, 20, 3)` (32 de alto, 20 de ancho) y orden de canales BGR, coincidiendo con el valor por defecto de OpenCV. En uint8 se usan valores de pixel 0-255 sin normalizar; en float32 se dividen por 255.

Los datos de entrenamiento combinan imagenes del repositorio `haverland/Tenth-of-step-of-a-meter-digit` (que segun la model card ya no estaba disponible en junio de 2026), imagenes reales adicionales de contadores (`real_integra`, `GWF_watermeter` y casos de fallo corregidos) e imagenes aumentadas y de mixup generadas por el propio proyecto. Las imagenes reales se publican en el dataset `nliaudat/digit-meter-dataset`, pero las aumentadas y de mixup no se incluyen. No se indica el numero de tokens ni un esquema de RLHF/DPO, por tratarse de un clasificador supervisado de imagenes; tampoco se detalla la composicion exacta del dataset ni el numero de ejemplos de entrenamiento por clase.

Una innovacion tecnica destacable es la orientacion a despliegue en microcontrolador: se ofrecen exportaciones ESP-DL especificas para ESP32, ESP32-S3 y ESP32-P4, ademas de TFLite Micro en uint8. La model card advierte de que la variante v24 ejecuta su unica division (`DIV`) en float, por lo que en TFLite Micro hay que registrar los operadores `Quantize` y `Dequantize` junto al resto, y que los ficheros v24 no se han probado en un microcontrolador.

## Capacidades

- Clasificacion de imagenes de un solo digito rotatorio de contador a partir de un recorte de 20 x 32 pixeles en BGR.
- Dos cabeceras de clasificacion: 10 clases (digitos 0-9) y 100 clases (lecturas 0.0-9.9, donde la clase `n` corresponde a `n / 10`).
- Salida en forma de logits (variantes v16 y v24, requieren softmax para obtener confianza) o de probabilidades (variante v40, softmax).
- Exportacion a TFLite Micro uint8 para microcontroladores, TFLite float32, ESP-DL por chip (ESP32, ESP32-S3, ESP32-P4), ONNX y Keras.
- Inferencia offline en dispositivo, sin dependencia de nube ni de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de imagenes de dominio especifico.
- No es un OCR general ni reconoce escritura manual; la model card lo restringe explicitamente a digitos de contador ya recortados.

## Casos de uso

- Lectura automatica de contadores de agua en campo: el modelo clasifica cada digito de un recorte segmentado del contador y, combinando las 10 clases con la variante de 100 clases para el decimo de paso, permite reconstruir la lectura completa en un dispositivo ESP32 sin conectividad.
- Telelectura de contadores de gas o electricidad con camara integrada: al ocupar entre 50,4 KB y 138,6 KB en uint8, cabe en la memoria flash de un microcontrolador y permite enviar solo la lectura, no la imagen, reduciendo el consumo de red.
- Sistemas de bajo consumo alimentados por bateria: la inferencia local en ESP32-P4 o ESP32-S3 evita el coste energetico de transmitir imagenes a un servidor y permite ciclos de lectura periodicos.
- Deteccion de anomalias en consumo: al obtener una lectura por digito con su confianza (aplicando softmax a los logits), se pueden marcar digitos dudosos o lecturas incoherentes frente a la serie historica.
- Validacion en pipelines de vision industrial: la exportacion ONNX y Keras permite integrar el clasificador en un pipeline de OpenCV o TensorFlow en PC para preprocesar y verificar lecturas antes de enviarlas a un sistema de facturacion.
- Prototipado rapido en TinyML: las variantes v16, v24 y v40 con distintos compromisos de tamano y precision (de 127,7 KB y 99,42 % a 50,4 KB y 99,06 %) permiten elegir el punto de operacion segun la memoria disponible del microcontrolador.
- Investigacion sobre robustez a ruido de segmentacion: la model card reporta precision con ruido de +/-1 pixel (99,41 %, 99,23 % y 99,03 % en las variantes de 10 clases), lo que sirve como referencia para evaluar tecnicas de aumento y mixup en clasificacion de digitos.

## Benchmarks y rendimiento

Los unicos datos publicados son las precisiones de la tabla de variantes, medidas en el modelo uint8 de TFLite ejecutado en PC. La propia model card advierte de que **no son resultados de test held-out**: se midieron sobre la coleccion completa de imagenes del proyecto (111.646 imagenes para 10 clases y 115.055 para 100 clases), que incluye imagenes de entrenamiento y copias aumentadas, por lo que cabe esperar una precision menor en contadores nuevos. Las cifras de precision no se midieron en los demas formatos (float32 TFLite, ESP-DL, ONNX, Keras).

| Variante | Clases | Precision (coleccion completa) | Precision con ruido +/-1 px |
|---|---|---|---|
| `10cls/v16` | 10 | 99,42 % | 99,41 % |
| `10cls/v24` | 10 | 99,25 % | 99,23 % |
| `10cls/v40` | 10 | 99,06 % | 99,03 % |
| `100cls/v16` | 100 | 96,14 % | 96,05 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador de imagenes de dominio especifico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal; el modelo esta pensado para ejecutarse en CPU de microcontrolador. En PC, el modelo uint8 de TFLite ocupa entre 50,4 KB y 138,6 KB, por lo que la huella de memoria es minima.
- GPU recomendadas: no se requieren GPU; la model card reporta ejecucion en PC con TFLite y no menciona aceleracion por GPU.
- Cabe en consumer GPU: si, aunque es innecesario; tambien cabe en CPU y en microcontroladores ESP32, ESP32-S3 y ESP32-P4 mediante ESP-DL.
- Opciones de despliegue: TFLite Micro (uint8), TFLite (float32), ESP-DL (`.espdl` por chip), ONNX Runtime y Keras/TensorFlow.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card no publica tiempos de inferencia ni throughput, ni en PC ni en microcontrolador.
- Nota de despliegue: la variante v24 ejecuta su operacion `DIV` en float, por lo que en TFLite Micro hay que registrar `Quantize` y `Dequantize` ademas del resto de operadores; los ficheros v24 no se han probado en microcontrolador.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa de la misma categoria (clasificacion de digitos de contador en TinyML), la model card cita el repositorio `haverland/Tenth-of-step-of-a-meter-digit` como fuente de parte de los datos de entrenamiento, pero no se aportan cifras de precision ni tamanos de modelo de esa alternativa. Cualquier comparacion con OCR general (por ejemplo, modelos de reconocimiento de texto) no seria homogenea, ya que este modelo solo clasifica digitos previamente recortados de contadores.

## Limitaciones y advertencias

- Dominio muy restringido: hecho para digitos de contador ya recortados, no para escritura manual ni OCR general.
- Las precisiones publicadas no son de test held-out: se midieron sobre la coleccion completa del proyecto, que incluye imagenes de entrenamiento y aumentadas; cabe esperar una precision inferior en contadores nuevos.
- Las cifras de precision solo se midieron en el formato uint8 de TFLite; no hay datos para float32 TFLite, ESP-DL, ONNX ni Keras.
- La variante v24 ejecuta una division en float y no se ha probado en microcontrolador; requiere registrar `Quantize` y `Dequantize` en TFLite Micro.
- El orden de canales debe ser BGR (valor por defecto de OpenCV); usar RGB sin conversion produce entradas incorrectas.
- En uint8 la entrada son pixeles 0-255 sin normalizar; en float32 deben dividirse por 255. Las salidas uint8 deben desnormalizarse con la escala y el punto cero del tensor de salida.
- Los modelos con salida en logits (v16 y v24) no devuelven probabilidades; hay que aplicar softmax para obtener confianza.
- La model card no detalla sesgos, composicion del dataset ni numero de ejemplos por clase, lo que limita la evaluacion de posibles sesgos en tipos de contador no representados.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrecen garantias de precision en produccion; conviene validar con imagenes reales del parque de contadores objetivo.
- Parte de los datos de entrenamiento proviene de un repositorio que ya no estaba disponible en junio de 2026, y las imagenes aumentadas y de mixup no se publican, lo que dificulta la reproducibilidad exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nliaudat/digit-recognizer
- Dataset: https://huggingface.co/datasets/nliaudat/digit-meter-dataset
- Codigo de entrenamiento y exportacion: https://github.com/nliaudat/digit_recognizer
- Repositorio de datos original (no disponible a junio de 2026): https://github.com/haverland/Tenth-of-step-of-a-meter-digit
