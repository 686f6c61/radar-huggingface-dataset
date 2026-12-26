# nliaudat/digit-recognizer

## Resumen

`nliaudat/digit-recognizer` es un conjunto de modelos de clasificación de imágenes basados en CNN de pequeño tamaño, desarrollados por el usuario nliaudat, diseñados para leer un dígito individual de un contador rotativo de servicios (agua, gas, electricidad) a partir de un recorte de 20 x 32 píxeles en color y orden de canales BGR. El problema que resuelve es la lectura automática de contadores analógicos en dispositivos con recursos muy limitados, como microcontroladores ESP32, mediante TinyML. El repositorio incluye variantes de 10 clases (dígitos 0-9) y una de 100 clases (lecturas 0.0-9.9), exportadas a múltiples formatos: TFLite cuantizado en uint8, TFLite float32, ESP-DL para ESP32, ESP32-S3 y ESP32-P4, ONNX y Keras.

El modelo es relevante porque ejemplifica el flujo completo de entrenamiento y despliegue en el borde para visión artificial: un modelo CNN compacto (entre 50,4 KB y 137,5 KB en uint8 TFLite) que puede ejecutarse en un microcontrolador sin necesidad de conexión a la nube. No se dispone de información sobre la arquitectura interna exacta (número de capas, filtros, etc.), solo que son CNN pequeñas. La licencia es `non-commercial-research`, lo que restringe su uso a investigación no comercial, en parte porque algunos conjuntos de datos de entrenamiento tienen esa misma restricción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN pequeña (no se detalla la topología interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | uint8 (TFLite), float32 (TFLite), ESP-DL, ONNX, Keras |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | non-commercial-research (uso solo para investigación no comercial) |
| Formato de pesos | TFLite (uint8 y float32), ESP-DL (.espdl), ONNX, Keras (.keras) |

## Arquitectura y entrenamiento

Los modelos son CNN pequeñas diseñadas para clasificar un recorte de 20 x 32 píxeles con 3 canales en orden BGR. La entrada para los archivos TFLite tiene forma `(1, 32, 20, 3)` y la salida es un vector de probabilidades softmax (10 o 100 clases). No se especifica el número de capas, canales ni parámetros totales en la información disponible.

El entrenamiento se realizó con imágenes procedentes de varias fuentes: el conjunto `haverland/Tenth-of-step-of-a-meter-digit` (ya no disponible desde junio de 2026), imágenes propias de contadores (`real_integra` y casos de fallo corregidos), `GWF_watermeter`, UFPR-AMR, SCUT-WMN y Dryad word-wheel water meters, además de imágenes aumentadas y mixup generadas a partir de las anteriores. No se indica el número total de tokens ni de imágenes de entrenamiento, aunque sí se menciona que la evaluación se hizo sobre 27.175 imágenes reales distintas (10 clases) y 27.188 (100 clases). Es importante señalar que el autor advierte explícitamente que **no son resultados de test retenido**: muchas de esas imágenes se usaron en entrenamiento, por lo que la precisión en contadores nuevos será menor. No se menciona uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de visión.

## Capacidades

- Clasificación de imágenes: reconoce un dígito individual (0-9) o una lectura decimal (0.0-9.9) a partir de un recorte de 20 x 32 píxeles en BGR.
- Salida con probabilidades por clase (softmax), lo que permite obtener una medida de confianza por dígito.
- Ejecución en microcontroladores: formatos TFLite Micro (uint8) y ESP-DL para ESP32, ESP32-S3 y ESP32-P4.
- Exportación a ONNX y Keras para integración en otros entornos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de imágenes).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Lectura automática de contadores de agua en campo: el modelo se integra en un dispositivo ESP32 con cámara que captura el recorte de cada dígito del contador y obtiene la lectura localmente, sin conexión a la nube, gracias a que el archivo uint8 TFLite ocupa entre 50,4 KB y 137,5 KB.
- Monitorización remota de consumo en viviendas: un nodo IoT con ESP32-S3 y ESP-DL clasifica cada dígito y envía la lectura agregada por LoRa o Wi-Fi, reduciendo el coste frente a contadores inteligentes.
- Verificación de lecturas en aplicaciones móviles: usando el archivo ONNX o Keras en un servidor o en el móvil, se puede validar la lectura introducida manualmente por el usuario a partir de una foto del contador.
- Detección de anomalías en consumo de gas o electricidad: al obtener lecturas periódicas con confianza por dígito, se pueden marcar lecturas de baja confianza para revisión humana.
- Investigación en TinyML para visión: el repositorio sirve como referencia reproducible de entrenamiento y exportación a TFLite Micro y ESP-DL para tareas de OCR restringido en el borde.
- Sistemas de facturación en comunidades rurales o países en desarrollo: dispositivos de bajo coste basados en ESP32 pueden leer contadores analógicos existentes sin reemplazarlos, con el modelo ejecutándose íntegramente en el microcontrolador.
- Clasificación de dígitos en entornos académicos: con la variante de 100 clases (91,79% de precisión sobre 27.188 imágenes) se pueden construir prototipos de lectura de décimas de contador para investigación no comercial.

## Benchmarks y rendimiento

El autor publica cifras de precisión para los archivos uint8 TFLite evaluados en PC, sobre 27.175 imágenes reales distintas (10 clases) y 27.188 (100 clases). Se advierte que no son resultados de test retenido.

| Modelo | Clases | Tamano uint8 TFLite | Precision |
|---|---|---|---|
| `10cls/v16` | 10 (0-9) | 128,0 KB | 99,24% |
| `10cls/v24` | 10 (0-9) | 68,9 KB | 99,02% |
| `10cls/v40` | 10 (0-9) | 50,4 KB | 99,15% |
| `10cls/v43` | 10 (0-9) | 137,5 KB | 99,31% |
| `10cls/v46` | 10 (0-9) | 94,9 KB | 99,26% |
| `100cls/v16` | 100 (0.0-9.9) | 138,9 KB | 91,79% |

No se han publicado resultados de benchmarks en la información disponible para otros formatos (float32 TFLite, ESP-DL, ONNX, Keras) ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para ejecutarse en CPU o microcontrolador. En PC, el archivo uint8 TFLite de 50-138 KB se ejecuta sin requisitos significativos de memoria.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente para la inferencia en PC.
- Cabe en consumer GPU: sí, con un consumo de memoria insignificante (del orden de kilobytes para los pesos).
- Cabe en microcontrolador: sí, es el objetivo principal; el autor proporciona archivos ESP-DL para ESP32, ESP32-S3 y ESP32-P4 y TFLite Micro uint8. No obstante, el autor indica que **ningún archivo del repositorio ha sido probado en un microcontrolador**.
- Opciones de despliegue: TFLite (Interpreter de TensorFlow), TFLite Micro, ESP-DL, ONNX Runtime, Keras/TensorFlow. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.
- Nota técnica: el archivo `v24` uint8 ejecuta su única división (`DIV`) en float; en TFLite Micro hay que registrar `Quantize` y `Dequantize` junto al resto de operaciones. Las salidas uint8 deben de-cuantizarse con la escala y el punto cero del tensor de salida.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, este modelo se sitúa en la categoría de clasificadores TinyML para OCR restringido de dígitos de contadores, pero no se han encontrado datos de parámetros, contexto ni rendimiento de alternativas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nliaudat/digit-recognizer` | no disponible | no aplica | 99,15-99,31% (10 clases, uint8 TFLite, en PC) | non-commercial-research | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero el modelo está entrenado con contadores de determinadas marcas y tipos (agua, word-wheel); su comportamiento en otros contadores o condiciones de iluminación puede degradarse.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea con confianza alta en dígitos mal recortados o con oclusión.
- Limitaciones de contexto o idioma: el modelo está hecho para recortes de dígitos de contadores, no para escritura manual ni OCR general. La entrada debe respetar exactamente el formato (20 x 32, BGR, sin conversión de canales).
- Restricciones de licencia: los archivos de esta revisión son solo para investigación no comercial; parte de los datos de entrenamiento (UFPR-AMR, SCUT-WMN) tienen la misma restricción. Revisiones anteriores del repositorio se publicaron bajo Apache-2.0 con pesos diferentes.
- Caveat importante para producción: las precisiones publicadas no son de test retenido, ya que muchas imágenes de evaluación se usaron en entrenamiento; se espera menor precisión en contadores nuevos. Además, ningún archivo ha sido probado en microcontrolador, por lo que el despliegue en ESP32 requiere validación propia.
- El archivo `v24` uint8 necesita registrar `Quantize` y `Dequantize` en TFLite Micro por su operación `DIV` en float.
- El conjunto `haverland/Tenth-of-step-of-a-meter-digit` ya no está disponible desde junio de 2026, lo que dificulta la reproducción exacta del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nliaudat/digit-recognizer
- Dataset en Hugging Face: https://huggingface.co/datasets/nliaudat/digit-meter-dataset
- Código de entrenamiento y exportación: https://github.com/nliaudat/digit_recognizer
- Conjunto haverland (no disponible desde junio de 2026): https://github.com/haverland/Tenth-of-step-of-a-meter-digit
- UFPR-AMR: https://web.inf.ufpr.br/vri/databases/ufpr-amr/
- SCUT-WMN: https://github.com/HCIILAB/Water-Meter-Number-DataSet
- Dryad word-wheel water meters: https://doi.org/10.5061/dryad.7d7wm3860
- Licencia: archivo `LICENSE` dentro del repositorio de Hugging Face
