# zaltahir/kaptchaocr-medium-rec

## Resumen

KaptchaOCR `ft-medium` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la lectura de CAPTCHAs de texto. Lo desarrolla el autor zaltahir como parte del proyecto KaptchaOCR, una biblioteca en Rust con servidor HTTP y cliente Python que prepara la imagen, ejecuta el modelo y convierte su salida en texto. El modelo resuelve un problema muy concreto: extraer las letras, dígitos y operaciones aritméticas simples (del estilo `5+?=8`) que aparecen en imágenes CAPTCHA, devolviendo la cadena de caracteres correspondiente.

Técnicamente es un fine-tune del reconocedor medio de PP-OCRv6 de PaddleOCR, exportado a ONNX y ejecutable con onnxruntime. El artefacto pesa 73 MB y procesa una imagen en aproximadamente 69 ms sobre la CPU de un portátil Intel i5-1145G7, lo que lo sitúa como la variante más precisa de la familia KaptchaOCR (frente a `ft-tiny` de 4,3 MB y `ft-small` de 20 MB). Su relevancia radica en que ofrece un 90,7 % de acierto exacto en estilos de CAPTCHA conocidos con una latencia baja y sin necesidad de GPU.

La arquitectura subyacente es un reconocedor PP-OCRv6 con decodificación CTC, entrada RGB redimensionada a 48 píxeles de alto y ancho variable, y un vocabulario de salida de 18.710 caracteres heredado del modelo base. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 medium recognizer (CNN + CTC), exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (se distribuye un único ONNX de 73 MB) |
| Idiomas soportados | no disponible (reconoce caracteres latinos, dígitos y símbolos del vocabulario base) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`medium_rec.onnx`) + fichero de charset JSON (`medium_rec.json`) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del reconocedor medio de PP-OCRv6 de PaddleOCR. La lectura se realiza mediante CTC: el modelo puntúa cada carácter en cada posición horizontal de la imagen y el pipeline de KaptchaOCR fusiona repeticiones y elimina los blancos para reconstruir el texto. La entrada es una imagen RGB redimensionada a 48 píxeles de alto y ancho arbitrario. El vocabulario de salida conserva los 18.710 caracteres del modelo base, aunque las etiquetas de entrenamiento solo emplean 73 de ellos: letras mayúsculas y minúsculas, dígitos y algunos símbolos.

El ajuste fino se realizó sobre el dataset `zaltahir/kaptchaocr-rec`, compuesto por 169.311 imágenes (194.355 filas de entrenamiento, ya que algunas aparecen repetidas), con un conjunto de validación de 5.000 imágenes. Las imágenes de entrenamiento provienen de seis fuentes públicas de CAPTCHA identificadas por nombre en clave (`atlas`, `birch`, `cobalt`, `dune`, `ember`, `fjord`). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de texto en imágenes CAPTCHA: letras (mayúsculas y minúsculas), dígitos y símbolos simples.
- Lectura de sumas aritméticas simples del tipo `5+?=8`.
- Salida de texto plano a partir de una imagen, con pipeline de preprocesado incluido en la biblioteca KaptchaOCR.
- Ejecución en CPU sin GPU, gracias a la exportación ONNX y onnxruntime.
- Integración vía servidor HTTP, CLI y cliente Python (`kaptchaocr.Client`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente image-to-text.
- No soporta visión general ni audio; su dominio es exclusivamente el reconocimiento de caracteres en CAPTCHAs.

## Casos de uso

- Automatización de pruebas de extremo a extremo: en pipelines de QA que necesitan resolver CAPTCHAs de un entorno de staging propio, el modelo lee la imagen en unos 69 ms por CPU y devuelve el texto para continuar el flujo.
- Monitorización de disponibilidad de servicios propios: comprobar que el CAPTCHA de un formulario interno sigue generándose y leyéndose correctamente, usando el preset `accurate` para maximizar el acierto exacto.
- Extracción de texto en imágenes con tipografía de CAPTCHA: cuando se dispone de un corpus de imágenes con caracteres deformados o con ruido de líneas, el modelo sirve como OCR especializado con 96 % de acierto a nivel de carácter en estilos conocidos.
- Integración en herramientas de accesibilidad o de investigación sobre robustez de CAPTCHAs: evaluar qué generadores resisten mejor la lectura automática, comparando los resultados entre `ft-tiny`, `ft-small` y `ft-medium`.
- Servicio HTTP ligero de resolución de CAPTCHA: desplegar el servidor KaptchaOCR con `--profile accurate` en una máquina sin GPU y exponer un endpoint que reciba la imagen y devuelva el texto.
- Procesamiento por lotes de imágenes CAPTCHA en un pipeline de datos: al ser un ONNX de 73 MB ejecutable en CPU, se puede procesar en paralelo con múltiples procesos sin depender de hardware especializado.
- Lectura de sumas en CAPTCHA aritméticos: el modelo devuelve la expresión textual (por ejemplo `5+?=8`) y el solucionador matemático de KaptchaOCR la resuelve, aunque conviene validar que el operador se ha leído correctamente.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 4.399 imágenes CAPTCHA no vistas en entrenamiento (mismos seis estilos que el conjunto de entrenamiento):

| Modelo | Preset | Tamaño | CAPTCHA completo correcto | Caracteres correctos | Tiempo por imagen |
|---|---|---:|---:|---:|---:|
| `ft-tiny` | `fast` | 4,3 MB | 67,0 % | 88,8 % | 9,8 ms |
| `ft-small` | `balanced` | 20 MB | 80,4 % | 93,0 % | 28 ms |
| `ft-medium` (este modelo) | `accurate` | 73 MB | 90,7 % | 96,0 % | 69 ms |

Desglose por fuente de CAPTCHA conocida (coincidencia exacta):

| Fuente | Exacto |
|---|---:|
| `atlas` | 82 % |
| `birch` | 98 % |
| `cobalt` | 99 % |
| `dune` | 74 % |
| `ember` | 97 % |
| `fjord` | 100 % |
| Todas (4.399 imágenes) | 90,7 % |

Rendimiento en generadores de CAPTCHA no vistos durante el entrenamiento:

| Generador no visto | Exacto | Exacto ignorando mayúsculas/minúsculas |
|---|---:|---:|
| Librería Python `captcha` | 53,0 % | 77,0 % |
| PIL: glifos rotados, líneas, moteado | 54,3 % | 76,7 % |

Las mediciones de tiempo corresponden a la CPU de un Intel i5-1145G7 con un solo proceso.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU vía onnxruntime.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo de consumo: el artefacto pesa 73 MB y el repo completo 0,1 GB.
- Opciones de despliegue: servidor KaptchaOCR (`kaptchaocr --ocr --manifest model/models.json --profile accurate`), CLI con `--ocr-path medium_rec.onnx`, cliente Python, o carga directa del ONNX con onnxruntime.
- Latencia: aproximadamente 69 ms por imagen en un Intel i5-1145G7 (un proceso); el throughput escala añadiendo procesos en paralelo al no depender de GPU.

## Comparativa con modelos similares

| Modelo | Tamaño | CAPTCHA completo correcto | Caracteres correctos | Tiempo/imagen | Licencia |
|---|---:|---:|---:|---:|---|
| KaptchaOCR `ft-tiny` | 4,3 MB | 67,0 % | 88,8 % | 9,8 ms | Apache-2.0 |
| KaptchaOCR `ft-small` | 20 MB | 80,4 % | 93,0 % | 28 ms | Apache-2.0 |
| KaptchaOCR `ft-medium` | 73 MB | 90,7 % | 96,0 % | 69 ms | Apache-2.0 |
| PP-OCRv6 medium (base, PaddleOCR) | no disponible | no disponible (no especializado en CAPTCHA) | no disponible | no disponible | Apache-2.0 |

La comparación con el modelo base PP-OCRv6 no está publicada en la información disponible; el autor solo indica que `ft-medium` deriva de él mediante fine-tune. No se dispone de datos de otros lectores de CAPTCHA de terceros para comparar.

## Limitaciones y advertencias

- Los estilos de CAPTCHA nuevos reducen drásticamente el acierto: alrededor del 53 % exacto en generadores no vistos, frente al 90,7 % en estilos conocidos.
- Aproximadamente la mitad de los errores en estilos nuevos son solo de mayúsculas/minúsculas; normalizar el caso sube el acierto hasta el 77 % en esos generadores.
- Las etiquetas de entrenamiento no contienen los operadores `-`, `*`, `/`, `×` ni `÷`, por lo que las restas, multiplicaciones y divisiones se leen mal con frecuencia.
- Solo lee texto: no resuelve CAPTCHAs de imágenes (por ejemplo, "selecciona todos los coches").
- Riesgo de alucinación inherente a la decodificación CTC: puede devolver caracteres plausibles aunque la imagen sea ambigua o esté corrupta.
- El vocabulario de salida es amplio (18.710 caracteres) pero las etiquetas de entrenamiento solo cubren 73; la salida fuera de ese subconjunto no está garantizada.
- No se documentan sesgos demográficos ni lingüísticos; el dominio es acotado y no procesa lenguaje natural.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base PP-OCRv6 de PaddleOCR (también Apache-2.0) y las de las fuentes de datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de la información, por lo que no hay validación independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaltahir/kaptchaocr-medium-rec
- Repositorio del proyecto KaptchaOCR: https://github.com/ozalt/kaptchaocr
- Colección de modelos y datasets KaptchaOCR: https://huggingface.co/collections/zaltahir/kaptchaocr
- Benchmark completo (método, tablas, gráficas): https://github.com/ozalt/kaptchaocr/blob/main/benchmarks/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/zaltahir/kaptchaocr-rec
- Modelo variante `ft-tiny`: https://huggingface.co/zaltahir/kaptchaocr-tiny-rec
- Modelo variante `ft-small`: https://huggingface.co/zaltahir/kaptchaocr-small-rec
- PaddleOCR (modelo base PP-OCRv6): https://github.com/PaddlePaddle/PaddleOCR
