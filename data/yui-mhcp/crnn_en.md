# yui-mhcp/crnn_en

## Resumen

`yui-mhcp/crnn_en` es un modelo de reconocimiento óptico de caracteres (OCR) en inglés implementado como red neuronal convolucional recurrente (CRNN). Se trata de la conversión a Keras 3 del modelo `english_g2` de EasyOCR, cuyos pesos originales estaban en PyTorch y se distribuyen bajo licencia Apache 2.0. El modelo resuelve la tarea de image-to-text: recibe un recorte de imagen con texto y devuelve la transcripción correspondiente.

Este modelo forma parte del proyecto [ocr](https://github.com/yui-mhcp/ocr) del autor `yui-mhcp` y está pensado para combinarse con el detector [EAST](https://huggingface.co/yui-mhcp/east) del mismo autor: el detector localiza las regiones de texto y este CRNN las transcribe. El repositorio tiene un tamaño de 0.0 GB, sin descargas ni likes registrados en el momento de la consulta (creado y actualizado el 2026-12-29), por lo que se trata de un artefacto recién publicado y de nicho.

Su relevancia práctica radica en ofrecer una alternativa ligera y en formato Keras 3 para pipelines de OCR en inglés, sin dependencia de PyTorch, lo que facilita la integración en entornos de producción basados en TensorFlow/Keras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) para reconocimiento de texto |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo de imagen a texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras 3 (según `library_name: keras`); no se detalla formato de fichero |

## Arquitectura y entrenamiento

El modelo es una CRNN, es decir, una combinación de capas convolucionales para la extracción de características visuales seguida de capas recurrentes que modelan la secuencia de caracteres y una capa de salida de tipo CTC para la decodificación sin segmentación previa. Se corresponde con la arquitectura `english_g2` de EasyOCR, convertida a Keras 3.

No se dispone de información sobre los datos de entrenamiento utilizados (número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO). Tampoco se documentan innovaciones técnicas adicionales más allá de la conversión de los pesos originales de PyTorch (bajo licencia Apache 2.0) a Keras 3. El modelo está diseñado para operar en tándem con el detector EAST, de modo que el pipeline completo de OCR consta de detección de regiones de texto y posterior reconocimiento.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text) para inglés.
- Transcripción de recortes de imagen con líneas o palabras de texto.
- Integración con el detector EAST para construir un pipeline completo de OCR sobre imágenes con múltiples regiones de texto.
- Uso mediante la función `ocr` del proyecto `yui-mhcp/ocr`, que descarga el modelo automáticamente en el primer uso.
- No se documentan capacidades de tool calling, agentes, razonamiento o multilingüismo.

## Casos de uso

- Digitalización de documentos escaneados en inglés: el modelo transcribe los recortes de texto detectados por EAST en facturas, formularios o contratos, permitiendo extraer contenido estructurado sin depender de PyTorch.
- Extracción de texto en capturas de pantalla: combinado con el detector, permite recuperar el texto de interfaces o imágenes de aplicaciones para indexación o búsqueda.
- Pipelines de OCR sobre lotes de imágenes: al estar en Keras 3, se integra en entornos TensorFlow/Keras existentes para procesar lotes de imágenes en producción con una sola pila tecnológica.
- Preprocesado para sistemas de búsqueda documental: transcripción automática de imágenes de archivo para alimentar índices de texto o motores de búsqueda interna.
- Lectura de carteles o etiquetas en inglés: reconocimiento de texto en fotografías de señalética o etiquetas en aplicaciones de visión artificial.
- Automatización de ingesta de datos en aplicaciones móviles o web: extracción de texto de imágenes subidas por usuarios en inglés para completar campos de formularios o validar información.
- Investigación y experimentación con OCR en Keras: base ligera para reproducir o fine-tunear un reconocedor de texto en inglés dentro del ecosistema Keras 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamaño de los pesos ni el número de parámetros).
- GPU recomendadas: no disponible; el modelo es un reconocedor ligero derivado de EasyOCR y, por su naturaleza CRNN, es probable que sea ejecutable en CPU y GPU de gama baja, pero no hay datos oficiales.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: Keras 3 (nativo), mediante el proyecto `yui-mhcp/ocr`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de OCR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| `yui-mhcp/crnn_en` | CRNN (Keras 3) | en | Apache 2.0 | Hugging Face, proyecto ocr | no disponible |
| EasyOCR `english_g2` | CRNN (PyTorch) | en | Apache 2.0 | repositorio EasyOCR | no disponible |
| Tesseract (OCR en inglés) | Motor OCR clásico | múltiples | Apache 2.0 | repositorio Tesseract | no disponible |
| PaddleOCR (reconocedor en inglés) | CRNN / otros | múltiples | Apache 2.0 | repositorio PaddleOCR | no disponible |

No se han encontrado datos de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Es un reconocedor de líneas o palabras de texto, no un detector: requiere el detector EAST (`yui-mhcp/east`) u otro equivalente para localizar las regiones de texto.
- No hay información sobre sesgos, tasas de error ni fiabilidad en condiciones de imagen degradada.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero un CRNN puede producir transcripciones incorrectas en texto borroso o fuentes poco habituales; no hay análisis publicado.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos de licencia; se recomienda conservar el crédito a EasyOCR (pesos originales Apache 2.0) y a `yui-mhcp` (conversión).
- Modelo recién publicado (0 descargas, 0 likes): no cuenta con validación comunitaria ni documentación exhaustiva de rendimiento; en producción conviene validarlo con propio dataset.
- No se detalla el formato exacto de los ficheros de pesos ni el tamaño del repositorio (0.0 GB), lo que dificulta estimar recursos de forma previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yui-mhcp/crnn_en
- Detector EAST del mismo autor: https://huggingface.co/yui-mhcp/east
- Proyecto OCR: https://github.com/yui-mhcp/ocr
- EasyOCR (pesos originales): https://github.com/JaidedAI/EasyOCR
