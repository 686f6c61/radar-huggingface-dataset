# zaltahir/kaptchaocr-tiny-rec

## Resumen

KaptchaOCR `ft-tiny` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la lectura de CAPTCHAs de texto. Lo desarrolla el autor zaltahir como parte del proyecto KaptchaOCR, una biblioteca en Rust con servidor HTTP que se encarga del preprocesado de la imagen, la ejecución del modelo y la conversión de la salida en texto. El modelo devuelve los caracteres contenidos en la imagen: letras, dígitos y sumas simples del estilo `5+?=8`.

Se trata de un modelo ONNX de 4,3 MB, afinado a partir del reconocedor tiny de PP-OCRv6 de PaddleOCR. Su propuesta de valor es la velocidad y el tamaño reducido: procesa una imagen en aproximadamente 9,8 ms en CPU de portátil (Intel i5-1145G7, un proceso), lo que lo hace adecuado para volúmenes altos o dispositivos con recursos limitados, a costa de una tasa de acierto exacto del 67,0 % sobre el conjunto de evaluación.

Forma parte de una familia de tres lectores (ft-tiny, ft-small y ft-medium) entrenados sobre los mismos datos y diferenciados únicamente por tamaño y precisión. La relevancia actual radica en su naturaleza ligera y desplegable en CPU, orientada a pipelines de automatización de pruebas o integración en herramientas que necesiten resolver CAPTCHAs de texto con baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor PP-OCRv6 tiny (PaddleOCR) con decodificación CTC, exportado a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto; entrada RGB de 48 px de alto y ancho variable) |
| Tipos de cuantización | no disponible (el artefacto distribuido es un ONNX de 4,3 MB) |
| Idiomas soportados | no disponible (vocabulario de 6.906 caracteres heredado del modelo base; las etiquetas de entrenamiento usan 73 caracteres: letras sensibles a mayúsculas, dígitos y algunos símbolos) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`tiny_rec.onnx`) más fichero de charset `tiny_rec.json` |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto basado en PP-OCRv6 tiny de PaddleOCR, exportado a ONNX para su ejecución con onnxruntime. La lectura se realiza mediante CTC: el modelo puntúa cada carácter en cada posición horizontal de la imagen y el pipeline de KaptchaOCR fusiona repeticiones y elimina los blanks para obtener la cadena final. La entrada es una imagen RGB redimensionada a 48 píxeles de alto, con ancho arbitrario. El vocabulario de salida consta de 6.906 caracteres, conservados del modelo base y listados en `tiny_rec.json`; sin embargo, las etiquetas de entrenamiento solo emplean 73 de ellos (letras con distinción de mayúsculas, dígitos y unos pocos símbolos).

El ajuste fino se realizó sobre el dataset `zaltahir/kaptchaocr-rec`, compuesto por 169.311 imágenes (194.355 filas de entrenamiento, con algunas imágenes repetidas) y un conjunto de validación de 5.000 imágenes. Los tres modelos de la familia se entrenaron sobre los mismos datos. No se especifica en la información disponible el número de tokens ni si se aplicaron técnicas de RLHF o DPO, algo esperable dado que se trata de un modelo OCR y no de un modelo generativo de lenguaje.

## Capacidades

- Reconocimiento de texto en imágenes de CAPTCHA: letras, dígitos y algunos símbolos, con distinción de mayúsculas y minúsculas.
- Lectura de sumas simples con incógnita, del estilo `5+?=8`, aunque el modelo solo devuelve el texto; la resolución matemática la realiza el componente de KaptchaOCR.
- Inferencia en CPU con latencia muy baja (aproximadamente 9,8 ms por imagen en un Intel i5-1145G7).
- Ejecución mediante onnxruntime, sin necesidad de GPU.
- Integración con el servidor KaptchaOCR (perfil `fast`) y con el cliente Python del proyecto.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No soporta visión general más allá del OCR de texto; no resuelve CAPTCHAs de imágenes ("selecciona todos los coches").
- Capacidades multilingües: no disponibles más allá del vocabulario heredado del modelo base.

## Casos de uso

- Automatización de pruebas de extremo a extremo: en suites de QA que deben atravesar formularios protegidos por CAPTCHA de texto propios, el modelo resuelve la imagen en milisegundos y permite que los tests continúen sin intervención manual.
- Procesamiento de alto volumen en servidores sin GPU: con 9,8 ms por imagen en CPU, un único proceso puede procesar del orden de un centenar de imágenes por segundo, adecuado para colas de trabajo intensivas donde el coste de GPU no está justificado.
- Despliegue en dispositivos de recursos limitados: los 4,3 MB del ONNX permiten incluirlo en contenedores pequeños, entornos edge o aplicaciones de escritorio sin penalizar el tamaño del artefacto.
- Extracción de texto en imágenes de formularios con tipografía simple: aunque entrenado para CAPTCHAs, el reconocedor puede leer cadenas cortas de texto en imágenes con fondo limpio y fuente legible.
- Componente de un pipeline OCR mayor: combinado con el preprocesado de KaptchaOCR, sirve como primer paso rápido para filtrar o transcribir imágenes antes de recurrir a un modelo mayor (ft-small o ft-medium) cuando se requiere más precisión.
- Monitorización y scraping ético en entornos controlados: para pruebas de accesibilidad o de robustez de los propios sistemas CAPTCHA de una organización, permitiendo medir su dificultad real frente a un lector automático.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a la tasa de acierto y a la latencia sobre 4.399 imágenes de CAPTCHA reservadas para evaluación, con tiempo medio medido en un Intel i5-1145G7 (un proceso).

| Modelo | Preset | Tamaño | CAPTCHA completo correcto | Caracteres correctos | Tiempo por imagen |
|---|---|---:|---:|---:|---:|
| **ft-tiny (este modelo)** | `fast` | 4,3 MB | 67,0 % | 88,8 % | 9,8 ms |
| ft-small | `balanced` | 20 MB | 80,4 % | 93,0 % | 28 ms |
| ft-medium | `accurate` | 73 MB | 90,7 % | 96,0 % | 69 ms |

Acierto exacto por fuente de CAPTCHA conocida (imágenes no vistas en entrenamiento pero procedentes de las mismas seis fuentes públicas que el conjunto de entrenamiento):

| Fuente | Exacto |
|---|---:|
| `atlas` | 52 % |
| `birch` | 88 % |
| `cobalt` | 95 % |
| `dune` | 42 % |
| `ember` | 58 % |
| `fjord` | 94 % |
| **Todas (4.399 imágenes)** | **67,0 %** |

En estilos de CAPTCHA nuevos no se midió para ft-tiny; el autor indica que ft-small cae al 39–64 % de acierto exacto en generadores no vistos, por lo que cabe esperar un rendimiento inferior en ft-tiny. Normalizar mayúsculas y minúsculas reduce aproximadamente la mitad de los errores.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecución en CPU mediante onnxruntime.
- GPU recomendadas: no disponibles; no se documenta soporte GPU ni requisitos de VRAM.
- Cabe en cualquier CPU consumer moderna: el autor reporta 9,8 ms por imagen en un Intel i5-1145G7 de portátil.
- Opciones de despliegue: onnxruntime (librería nativa), servidor KaptchaOCR (`kaptchaocr --ocr --manifest model/models.json --profile fast`), cliente Python del proyecto y CLI con `--ocr-path tiny_rec.onnx` (que lee `tiny_rec.json` del mismo directorio).
- Latencia y throughput estimados: aproximadamente 9,8 ms por imagen en CPU; el throughput exacto en producción no está publicado.

## Comparativa con modelos similares

| Modelo | Tamaño | Acierto exacto | Caracteres correctos | Latencia (CPU) | Licencia |
|---|---:|---:|---:|---:|---|
| ft-tiny (este modelo) | 4,3 MB | 67,0 % | 88,8 % | 9,8 ms | Apache-2.0 |
| ft-small | 20 MB | 80,4 % | 93,0 % | 28 ms | Apache-2.0 |
| ft-medium | 73 MB | 90,7 % | 96,0 % | 69 ms | Apache-2.0 |

Los tres modelos pertenecen a la misma familia y comparten datos de entrenamiento, por lo que la comparación se limita a tamaño, precisión y latencia. No se dispone de comparación con reconocedores OCR genéricos (como PP-OCRv6 tiny sin ajustar u otros lectores de CAPTCHA) en la información proporcionada.

## Limitaciones y advertencias

- Los estilos de CAPTCHA nuevos degradan notablemente el rendimiento; el autor estima que ft-tiny queda por debajo del 39–64 % que obtiene ft-small en generadores no vistos.
- Las operaciones matemáticas con `- * / × ÷` no aparecen en las etiquetas de entrenamiento, por lo que la resta, multiplicación y división se leen mal con frecuencia; el solucionador matemático de KaptchaOCR se niega a responder cuando no encuentra operador, aunque el texto bruto se devuelve igualmente.
- Solo lee texto: no resuelve CAPTCHAs gráficos del tipo "selecciona todas las imágenes con coches".
- Aproximadamente la mitad de los errores son únicamente diferencias de mayúsculas y minúsculas; normalizar el caso mejora la tasa de acierto.
- El vocabulario de 6.906 caracteres es mucho mayor que los 73 usados en las etiquetas de entrenamiento, lo que puede producir salidas fuera del conjunto esperado en entradas atípicas.
- No hay información sobre sesgos, riesgo de alucinación en el sentido generativo (no aplica estrictamente a un OCR) ni sobre el comportamiento en idiomas distintos del conjunto de caracteres heredado.
- Licencia Apache-2.0, que permite uso comercial; el modelo base PP-OCRv6 también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El uso de lectores de CAPTCHA puede vulnerar los términos de servicio de terceros; conviene limitar su uso a sistemas propios o a entornos de prueba autorizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaltahir/kaptchaocr-tiny-rec
- Repositorio KaptchaOCR en GitHub: https://github.com/ozalt/kaptchaocr
- Colección de modelos y datasets KaptchaOCR: https://huggingface.co/collections/zaltahir/kaptchaocr
- Benchmark completo (método, tablas, gráficas): https://github.com/ozalt/kaptchaocr/blob/main/benchmarks/README.md
- Dataset de entrenamiento: https://huggingface.co/datasets/zaltahir/kaptchaocr-rec
- Modelo hermano ft-small: https://huggingface.co/zaltahir/kaptchaocr-small-rec
- Modelo hermano ft-medium: https://huggingface.co/zaltahir/kaptchaocr-medium-rec
- PaddleOCR (modelo base PP-OCRv6): https://github.com/PaddlePaddle/PaddleOCR
