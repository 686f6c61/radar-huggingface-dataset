# shiwano/yunet-gguf

## Resumen

YuNet GGUF (`shiwano/yunet-gguf`) es una conversión al formato GGUF del detector de caras YuNet 2023mar publicado originalmente por OpenCV (`opencv/face_detection_yunet`). El artefacto está preparado específicamente para el motor `imaging.cpp` de shiwano, que interpreta la arquitectura `yunet` y expone la detección mediante una herramienta de línea de comandos (`imaging-cli`).

No se trata de un modelo de lenguaje: es un detector de objetos especializado en caras humanas que produce, por cada rostro, una caja delimitadora `[x0, y0, x1, y1]`, cinco puntos de referencia (ojos, punta de la nariz y comisuras de la boca) y una puntuación de confianza, con coordenadas en píxeles de la imagen original. Su relevancia radica en que permite ejecutar detección facial en C/C++ sin la dependencia completa de OpenCV, dentro del ecosistema GGUF/GGML que ya usa `imaging.cpp`.

El archivo publicado (`yunet-f32.gguf`) ocupa 221 760 bytes y contiene los pesos y sesgos de convolución en F32, renombrados y reempaquetados desde el ONNX original. El repositorio no incluye cuantizaciones de menor precisión ni variantes adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red convolucional de detección facial (YuNet, variante 2023mar); arquitectura `yunet` en `imaging.cpp` |
| Parámetros totales | 53.104 (según metadatos del Hub); las filas mostradas del repositorio indican 53,104 K en el total registrado por el Hub |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre imágenes) |
| Tipos de cuantización | Solo F32 (`yunet-f32.gguf`); no se publican versiones Q8, Q4 ni similares |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | MIT, copyright (c) 2020 Shiqi Yu |
| Formato de pesos | GGUF (`yunet-f32.gguf`, 221 760 bytes) |

## Arquitectura y entrenamiento

YuNet es un detector de caras basado en una red convolucional diseñada para ser ligera y rápida en CPU, orientada a la detección de rostros a múltiples escalas y a la predicción conjunta de cajas y puntos faciales. El modelo base `opencv/face_detection_yunet` se distribuye como ONNX (`face_detection_yunet_2023mar.onnx`) y corresponde a la versión de marzo de 2023. La conversión realizada en este repositorio no modifica la semántica del modelo: extrae las convoluciones en F32 y las reempaqueta con nombres adaptados al cargador de `imaging.cpp`.

No se publican detalles del entrenamiento en la información disponible: ni número de tokens (no aplica), ni composición del conjunto de datos, ni si hubo etapas de ajuste fino. El proceso de conversión está documentado en el README: descargar el ONNX de la revisión `3cc26e7f1014a5ee5d74a42acee58bafc9d0a310` y ejecutar `python scripts/convert/yunet.py face_detection_yunet_2023mar.onnx yunet-f32.gguf` desde la raíz del repositorio de `imaging.cpp` con NumPy, PyTorch y ONNX instalados. El README incluye hashes SHA-256 tanto del ONNX original como del GGUF generado.

## Capacidades

- Detección de caras en imágenes con salida por rostro en orden descendente de puntuación.
- Predicción de caja delimitadora `[x0, y0, x1, y1]` en píxeles de la imagen original, con origen en la esquina superior izquierda.
- Predicción de cinco puntos de referencia faciales: ojo derecho del sujeto, ojo izquierdo, punta de la nariz, comisura derecha de la boca y comisura izquierda.
- Umbral de confianza configurable mediante el parámetro `--score-threshold` de `imaging-cli` (el ejemplo documentado usa 0,9).
- Ejecución autónoma con el binario `imaging-cli` del proyecto `imaging.cpp`, sin dependencia de OpenCV en tiempo de inferencia.
- Salida estructurada en JSON (`output/faces/faces.json`), una entrada por cara detectada.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- Anonimización de imágenes: `imaging-cli` produce las coordenadas de cada cara y las puntuaciones, de modo que un paso posterior puede aplicar desenfoque, pixelado o recorte sobre las regiones indicadas antes de almacenar o publicar la imagen.
- Control de acceso y verificación presencial: la detección de caja y los cinco puntos faciales (ojos, nariz, comisuras) sirven como etapa de alineación previa a un reconocimiento facial posterior, filtrando por un umbral de confianza alto como 0,9.
- Análisis de aforo y conteo de personas: el número de objetos en `faces.json` y sus puntuaciones permiten estimar ocupación en una imagen fija o en una secuencia de fotogramas procesada externamente.
- Catalogación de archivos de imagen: integrar `imaging-cli` en un pipeline de ingesta para etiquetar automáticamente fotografías que contienen rostros y priorizar su revisión manual.
- Verificación de calidad de dataset: ejecutar el detector sobre un conjunto de imágenes de entrenamiento para localizar caras no anotadas o anotaciones huérfanas antes de entrenar un modelo de reconocimiento.
- Integración en aplicaciones C/C++ embebidas: usar GGUF y `imaging.cpp` en sistemas donde no se quiere arrastrar la dependencia completa de OpenCV, manteniendo el formato de pesos en un único archivo de 221 760 bytes.
- Preprocesado en estudios de usabilidad o etnografía visual: obtener ojos, nariz y boca para estimar orientación aproximada del rostro y descartar imágenes con caras giradas o parcialmente ocluidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB de pesos (el archivo GGUF pesa 221 760 bytes en F32), más las activaciones de la red convolucional, que no se detallan.
- GPU recomendadas: no disponible. El proyecto `imaging.cpp` está orientado a ejecución ligera; no se documenta un backend GPU concreto en la información proporcionada.
- Cabe en cualquier GPU consumer (e incluso en CPU) por el tamaño reducido del modelo; se trata de un detector convencional, no de un modelo de lenguaje.
- Opciones de despliegue: `imaging-cli` de `imaging.cpp` con soporte de la arquitectura `yunet`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| shiwano/yunet-gguf (este) | Detector facial CNN | 53.104 | no disponible (imagen) | MIT | GGUF | Hugging Face, 0 descargas, 0 likes |
| opencv/face_detection_yunet (2023mar) | Detector facial CNN | no disponible en la información | no disponible (imagen) | MIT | ONNX | Hugging Face, modelo base del anterior |
| Otras alternativas (p. ej. detectores faciales ONNX de terceros) | Detector facial CNN | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa con información verificable en esta ficha es el modelo original de OpenCV del que deriva esta conversión: mismo modelo subyacente, distinto formato (ONNX frente a GGUF) y distinto runtime (`imaging.cpp` frente a OpenCV).

## Limitaciones y advertencias

- Producto derivado: el GGUF contiene únicamente los pesos y sesgos de convolución en F32 reempaquetados; no añade mejora alguna de precisión respecto al ONNX original.
- Solo F32: no hay cuantizaciones publicadas, por lo que no se puede reducir el tamaño más allá de los 221 760 bytes actuales.
- Uso restringido al runtime `imaging.cpp`: requiere una compilación que incluya la arquitectura `yunet`; no es un GGUF utilizable por llama.cpp ni por otras herramientas de modelos de lenguaje.
- Riesgo de falsos positivos y negativos: el comportamiento del detector en condiciones de baja iluminación, oclusión, ángulos extremos o rostros pequeños no se cuantifica en la información proporcionada.
- Sesgos conocidos: no disponible; no se documenta evaluación por demografía, etnia, edad o género.
- Sin datos de entrenamiento: se desconoce la composición del conjunto de datos y su cobertura geográfica.
- Coordenadas en píxeles de la imagen original: el orden de los puntos de referencia está fijado (ojo derecho del sujeto, ojo izquierdo, nariz, comisura derecha, comisura izquierda), lo que puede confundirse con el orden izquierda-derecha del observador.
- Licencia MIT permisiva: permite uso comercial y modificación, pero exige mantener el aviso de copyright de Shiqi Yu (2020).
- El repositorio no contiene archivo `LICENSE` en la descripción de contenido, aunque la model card lo referencia; conviene verificarlo antes de redistribuir.
- No hay información de mantenimiento del autor ni de compatibilidad con versiones futuras de `imaging.cpp`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiwano/yunet-gguf
- Modelo base OpenCV YuNet: https://huggingface.co/opencv/face_detection_yunet
- ONNX original (revisión fijada): https://huggingface.co/opencv/face_detection_yunet/resolve/3cc26e7f1014a5ee5d74a42acee58bafc9d0a310/face_detection_yunet_2023mar.onnx
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- Guía de YuNet en imaging.cpp: https://github.com/shiwano/imaging.cpp/blob/main/docs/models/yunet.md
