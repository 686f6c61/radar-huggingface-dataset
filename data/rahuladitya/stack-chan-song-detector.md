# Rahuladitya/stack-chan-song-detector

## Resumen

Stack-chan-song-detector es un clasificador de audio de muy pequeño tamaño desarrollado por Rahuladitya como componente del proyecto m5stack/StackChan. Su función es determinar si el micrófono de un dispositivo embebido está captando música, voz u otro tipo de sonido, y alimenta la función opcional de "baile reactivo a la canción" del robot StackChan. No es un modelo de lenguaje, sino una red convolucional de clasificación de audio optimizada para ejecutarse en un ESP32-S3 mediante TFLite-Micro.

El modelo destaca por su extrema eficiencia: el fichero `.tflite` cuantizado en int8 ocupa solo 26 KB, utiliza 5 operadores y requiere un tensor arena de 64 KB, lo que permite inferencia completamente en dispositivo sin conexión a la nube. Clasifica ventanas de audio de 1 segundo cada 500 ms en un único núcleo Xtensa.

Su relevancia radica en ser un ejemplo práctico de despliegue de machine learning en microcontroladores con paridad verificada entre PC y dispositivo (mediante un autotest de arranque) y un pipeline de fine-tuning documentado para adaptar el modelo al entorno acústico real de cada usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN depthwise-separable estilo MobileNet: Conv2D(16, stride 2) → 4 bloques DS (32, 32, 64, 64; strides 2/1/2/1) → GlobalAveragePooling → Dropout(0.2) → Dense(3, softmax), con BatchNorm y ReLU |
| Parametros totales | no disponible (el modelo ocupa 26 KB en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificador de audio; ventana de entrada de 1 s, 16 000 muestras a 16 kHz) |
| Tipos de cuantizacion | int8 completo (full-integer); entrada scale=0.05789, zero_point=28; salida scale=1/256, zero_point=-128 |
| Idiomas soportados | no disponible (clasificación de audio, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite int8 (`song_model_int8.tflite`), Keras completo (`model.keras`), metadatos JSON (`model_meta.json`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN convolucional con convoluciones depthwise-separables al estilo de MobileNet, diseñada para minimizar el coste computacional y de memoria en microcontroladores. La entrada es un espectrograma Mel de 32 bandas (fmin=20 Hz, fmax=8000 Hz) calculado con STFT de n_fft=512 (32 ms) y hop=320 (20 ms), lo que produce 49 frames y una matriz de características de forma (49, 32). Cada ventana se normaliza por media y desviación estándar con eps=1e-5. La salida es una distribución softmax sobre tres clases: `music`, `speech` y `other`.

El entrenamiento se realizó sobre el dataset MUSAN (music, speech y noise, mapeados a las tres clases), con aumentación de sala que incluye reverberación, limitación de banda y ruido aditivo. La cuantización int8 completa se calibró con un dataset representativo de 400 ventanas. El pipeline de captura en dispositivo y fine-tuning está documentado en el repositorio de StackChan; según el autor, el fine-tuning con unos 2 minutos de audio capturado por el propio dispositivo elevó el recall de música de aproximadamente un 8 % a un 82 % en su unidad.

## Capacidades

- Clasificación de audio en tres clases: música, voz y otros.
- Inferencia completamente en dispositivo (ESP32-S3 con TFLite-Micro), sin dependencia de la nube.
- Paridad PC-dispositivo verificada mediante autotest de arranque.
- Procesamiento de ventanas de 1 s cada 500 ms en un único núcleo Xtensa.
- Fine-tuning viable con datos capturados por el propio dispositivo para adaptación acústica.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Robot de escritorio reactivo a la música: el modelo permite a StackChan detectar cuándo suena música en la habitación y activar animaciones o baile, con inferencia local que evita enviar audio a la nube por privacidad.
- Detección de voz para activación por voz en dispositivos embebidos: la clase `speech` permite distinguir voz humana de música y ruido como etapa previa a un wake word más específico.
- Control de escenas de audio en el hogar: un dispositivo con ESP32-S3 puede decidir si activar iluminación reactiva o cambiar el modo de un altavoz según haya música o voz en el ambiente.
- Clasificación de contenido en grabaciones de bajo coste: el modelo cabe en 26 KB y puede desplegarse en sensores de bajo consumo para etiquetar segmentos de audio como música, voz u otros.
- Filtrado de ruido y contexto en asistentes embebidos: la clase `other` permite descartar ventanas sin contenido relevante antes de procesar el audio en etapas posteriores.
- Adaptación por entorno con fine-tuning: en instalaciones con acústica particular (cocinas, habitaciones con reverberación), el pipeline de captura y ajuste con 2 minutos de audio del propio dispositivo mejora drásticamente el recall, como demuestra el caso del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de latencia y tamaño: 26 KB de modelo, 5 operadores, 64 KB de tensor arena y clasificación de ventanas de 1 s cada 500 ms en un núcleo Xtensa. El único dato de rendimiento cualitativo es la mejora de recall de música de ~8 % a ~82 % tras fine-tuning con ~2 minutos de audio propio.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para microcontroladores, no para GPU.
- Memoria en dispositivo: 26 KB para el fichero `.tflite` y 64 KB de tensor arena en TFLite-Micro.
- Hardware objetivo: ESP32-S3 (Xtensa), con un único núcleo suficiente para la inferencia.
- En PC: ejecutable con TensorFlow/Keras o TFLite, con paridad verificada frente al dispositivo.
- Opciones de despliegue: TFLite-Micro en ESP32-S3; TFLite o Keras en PC para desarrollo y validación.
- Latencia: clasificación de ventanas de 1 s cada 500 ms en el ESP32-S3.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existen clasificadores de audio embebidos basados en TFLite-Micro (por ejemplo, modelos de keyword spotting de Google para microcontroladores), pero no se han encontrado datos comparativos específicos en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado sobre MUSAN y puede degradarse en entornos acústicos distintos; el propio autor reporta un recall de música de ~8 % sin fine-tuning en su unidad, lo que indica una sensibilidad alta al micrófono y a la sala.
- Es un clasificador de tres clases, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- La licencia Apache-2.0 permite uso comercial, pero el dataset MUSAN tiene componentes CC BY 4.0 y de dominio público de EE. UU.; si se redistribuyen derivados, debe atribuirse MUSAN.
- No se han publicado métricas de precisión, recall o F1 por clase en la model card, lo que dificulta evaluar su robustez en producción.
- No hay información sobre sesgos acústicos específicos (idiomas, géneros musicales, tipos de micrófono) más allá de la dependencia del entorno descrita por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Rahuladitya/stack-chan-song-detector
- Repositorio StackChan: https://github.com/m5stack/StackChan
- Pipeline de entrenamiento y fine-tuning: https://github.com/m5stack/StackChan/tree/main/firmware/tools/song-detector-training
- Dataset MUSAN: https://www.openslr.org/17/
