# zaltahir/kaptchaocr-small-rec

## Resumen

KaptchaOCR `ft-small` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la lectura de CAPTCHAs de texto. Lo desarrolla el autor zaltahir como parte del proyecto KaptchaOCR, una librería en Rust con servidor HTTP que prepara la imagen, ejecuta el modelo y convierte su salida en texto. El modelo resuelve un problema muy concreto: dado un CAPTCHA de texto con letras, dígitos y sumas simples del tipo `5+?=8`, devuelve los caracteres contenidos en la imagen.

Técnicamente se trata de un fine-tuning del reconocedor pequeño de PP-OCRv6 de PaddleOCR, exportado a ONNX y pensado para ejecutarse con onnxruntime. Ocupa unos 20 MB y procesa una imagen en aproximadamente 28 ms sobre la CPU de un portátil (Intel i5-1145G7), lo que lo convierte en la opción intermedia de una familia de tres modelos (tiny, small y medium) que solo difieren en tamaño y precisión.

Su relevancia actual es práctica: ofrece un lector de CAPTCHAs ligero, con licencia Apache-2.0 y desplegable en CPU sin GPU, con métricas publicadas de exactitud por fuente y por generador no visto. No es un modelo de lenguaje general, sino un componente de visión especializado dentro de un pipeline mayor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor PP-OCRv6 small (PaddleOCR) con decodificación CTC, exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen, no texto) |
| Tipos de cuantización | no disponible (se distribuye como ONNX de 20 MB) |
| Idiomas soportados | no disponible; el vocabulario de salida cubre 18.710 caracteres, pero las etiquetas de entrenamiento usan 73 (letras con distinción de mayúsculas, dígitos y algunos símbolos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`small_rec.onnx`) más fichero de charset JSON (`small_rec.json`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto basado en PP-OCRv6 small de PaddleOCR, adaptado mediante fine-tuning. La lectura se realiza con decodificación CTC: el modelo puntúa cada carácter en cada posición horizontal de la imagen y posteriormente se fusionan las repeticiones y se eliminan los blancos para obtener la cadena final. La entrada es una imagen RGB redimensionada a 48 píxeles de alto y anchura variable. El vocabulario de salida conserva los 18.710 caracteres del modelo base, aunque el entrenamiento solo emplea 73 de ellos.

El conjunto de entrenamiento es el dataset `zaltahir/kaptchaocr-rec`, con 169.311 imágenes (algunas repetidas, hasta 194.355 filas de entrenamiento) y una validación de 5.000 imágenes. Los tres lectores de la familia (tiny, small y medium) se ajustaron sobre los mismos datos y difieren únicamente en tamaño. No se documentan detalles sobre uso de RLHF, DPO ni innovaciones de decodificación especulativa, ya que no es un modelo generativo de lenguaje.

## Capacidades

- Reconocimiento de texto en imágenes de CAPTCHA: letras mayúsculas y minúsculas, dígitos y algunos símbolos.
- Lectura de sumas simples del tipo `5+?=8` a partir de los caracteres presentes en la imagen.
- Procesamiento de imágenes de anchura variable con altura fija de 48 píxeles.
- Inferencia en CPU mediante onnxruntime, sin necesidad de GPU.
- Integración con el servidor KaptchaOCR (preset `balanced`), que incluye el modelo y expone una API HTTP y un cliente Python.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión general más allá del reconocimiento de texto ni audio.
- No se documentan capacidades multilingües específicas; el alcance real son los caracteres del conjunto de entrenamiento.

## Casos de uso

- Automatización de pruebas de extremo a extremo: en pipelines de QA que necesitan superar formularios protegidos por CAPTCHAs de texto propios, el modelo lee la imagen en unos 28 ms por CPU y permite continuar el flujo sin intervención manual.
- Extracción de texto en imágenes sintéticas de laboratorio: para investigadores que generan CAPTCHAs con librerías como `captcha` de Python o PIL y necesitan medir la robustez de sus propios sistemas, el modelo sirve como línea base con métricas publicadas.
- Monitorización de servicios de terceros: en entornos donde se dispone de autorización para automatizar el acceso a un servicio con CAPTCHA de texto, el modelo actúa como lector dentro del servidor KaptchaOCR, que gestiona el preprocesado y la conversión a texto.
- Componente de un pipeline OCR especializado: al ser un modelo ONNX pequeño, puede incrustarse en aplicaciones Rust o Python que ya usan onnxruntime y necesitan leer cadenas cortas de caracteres en imágenes de baja resolución.
- Evaluación comparativa de lectores OCR: la familia tiny/small/medium permite elegir el equilibrio entre tamaño y exactitud (4,3 MB / 20 MB / 73 MB) según los requisitos de latencia y precisión del despliegue.
- Docencia y experimentación: su tamaño reducido y su licencia Apache-2.0 facilitan su uso en entornos educativos para ilustrar arquitecturas CTC y decodificación en OCR sin requerir hardware especializado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 4.399 imágenes de CAPTCHA reservadas para validación (nunca usadas en entrenamiento, pero procedentes de las mismas seis fuentes públicas que los datos de entrenamiento). El tiempo es la media en una CPU Intel i5-1145G7, un proceso.

| Modelo | Preset | Tamaño | CAPTCHA completo correcto | Caracteres correctos | Tiempo por imagen |
|---|---|---:|---:|---:|---:|
| `ft-tiny` | `fast` | 4,3 MB | 67,0% | 88,8% | 9,8 ms |
| **`ft-small`** | `balanced` | 20 MB | **80,4%** | **93,0%** | **28 ms** |
| `ft-medium` | `accurate` | 73 MB | 90,7% | 96,0% | 69 ms |

Exactitud por fuente conocida (coincidencia exacta, distinguiendo mayúsculas y minúsculas):

| Fuente | Exacto |
|---|---:|
| `atlas` | 68% |
| `birch` | 95% |
| `cobalt` | 94% |
| `dune` | 61% |
| `ember` | 82% |
| `fjord` | 93% |
| **Todas (4.399 imágenes)** | **80,4%** |

Rendimiento en generadores no vistos durante el entrenamiento:

| Generador no visto | Exacto | Exacto ignorando mayúsculas |
|---|---:|---:|
| Librería `captcha` de Python | 39,3% | 70,7% |
| PIL: glifos rotados, líneas, ruido | 63,7% | 78,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU mediante onnxruntime.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso previsto.
- Cabe en cualquier CPU de consumo; el tiempo de referencia es de 28 ms por imagen en un Intel i5-1145G7.
- Opciones de despliegue: onnxruntime (librería nativa), servidor KaptchaOCR (`kaptchaocr --ocr --manifest model/models.json --profile balanced`) y cliente Python de KaptchaOCR.
- Latencia y throughput: 28 ms por imagen en CPU de portátil, un proceso; el throughput escalaría con procesos paralelos, aunque no se publican cifras agregadas.

## Comparativa con modelos similares

Comparación dentro de la propia familia KaptchaOCR, que comparte datos de entrenamiento y solo varía en tamaño:

| Modelo | Tamaño | CAPTCHA completo correcto | Caracteres correctos | Tiempo por imagen | Licencia |
|---|---:|---:|---:|---:|---|
| `ft-tiny` | 4,3 MB | 67,0% | 88,8% | 9,8 ms | Apache-2.0 |
| **`ft-small`** | 20 MB | 80,4% | 93,0% | 28 ms | Apache-2.0 |
| `ft-medium` | 73 MB | 90,7% | 96,0% | 69 ms | Apache-2.0 |

No se dispone de datos publicados que comparen este modelo con alternativas externas de reconocimiento de CAPTCHAs o de OCR genérico en la información proporcionada.

## Limitaciones y advertencias

- Los estilos de CAPTCHA nuevos son más difíciles: la exactitud cae al 39,3% en la librería `captcha` de Python y al 63,7% en CAPTCHAs generados con PIL con glifos rotados, líneas y ruido. La solución indicada por el autor es reentrenar con el nuevo estilo, algo que no se incluye.
- Aproximadamente la mitad de los errores en estilos no vistos son solo de mayúsculas y minúsculas; normalizar el caso eleva notablemente la exactitud (70,7% y 78,0% respectivamente).
- Limitación matemática: las etiquetas de entrenamiento no contienen `- * / × ÷`, por lo que la resta, multiplicación y división suelen leerse mal. El solucionador matemático de KaptchaOCR se niega a responder si no encuentra operador, pero el texto bruto se devuelve igualmente.
- Solo lee texto: no resuelve CAPTCHAs de imágenes del tipo "selecciona todos los coches".
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre seis fuentes públicas concretas, su rendimiento está fuertemente condicionado por la similitud con esas fuentes.
- Riesgo de alucinación: al ser un modelo CTC de reconocimiento, puede producir caracteres plausibles pero incorrectos en imágenes ambiguas; no se han publicado tasas de confianza calibradas.
- Licencia Apache-2.0, permisiva para uso comercial, heredada del modelo base PP-OCRv6 de PaddleOCR (también Apache-2.0).
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se indica como 0.0 GB, lo que conviene verificar antes de integrarlo en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/zaltahir/kaptchaocr-small-rec)
- [KaptchaOCR en GitHub (librería, servidor, CLI y cliente Python)](https://github.com/ozalt/kaptchaocr)
- [Colección de todos los modelos y datasets de KaptchaOCR](https://huggingface.co/collections/zaltahir/kaptchaocr)
- [Benchmark completo: método, tablas y gráficas](https://github.com/ozalt/kaptchaocr/blob/main/benchmarks/README.md)
- [Dataset de entrenamiento zaltahir/kaptchaocr-rec](https://huggingface.co/datasets/zaltahir/kaptchaocr-rec)
- [Modelo tiny (preset `fast`)](https://huggingface.co/zaltahir/kaptchaocr-tiny-rec)
- [Modelo medium (preset `accurate`)](https://huggingface.co/zaltahir/kaptchaocr-medium-rec)
- [PaddleOCR (modelo base PP-OCRv6)](https://github.com/PaddlePaddle/PaddleOCR)
