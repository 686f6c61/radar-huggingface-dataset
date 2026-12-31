# SunnyLabs/WonderMotionNet-527

## Resumen

WonderMotionNet 527 es un modelo de estimación de pose humana multi-persona desarrollado por SunnyLabs para su uso en los juegos de movimiento de Wonder Bricks. El modelo estima 17 puntos clave corporales por jugador en escenarios de hasta cuatro personas compartiendo una única cámara, con un presupuesto de 9,79 MB de activos de modelo pensado para ejecución en dispositivos móviles (on-device).

El modelo está adaptado de Google MoveNet MultiPose Lightning (TFLite float16 v1) y añade componentes propios de refinamiento y ranking de poses. Se distribuye únicamente como pesos y grafos TFLite, sin decodificador nativo incluido, y con licencia Apache 2.0. Su relevancia radica en que ofrece una alternativa dentro del presupuesto de 10 MB que supera a MoveNet 256 y MediaPipe Lite en detección de personas en escenas de cuatro jugadores, según las mediciones publicadas por el autor en un Galaxy S22.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional adaptada de MoveNet MultiPose Lightning (TFLite float16), con cabezal de pose y componentes de refinamiento y ranking |
| Parametros totales | No disponible (el paquete pesa 9.794.475 bytes en 7 archivos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 384 × 224) |
| Tipos de cuantizacion | Grafo TFLite float16 en el modelo base; parámetros companion en float32; el autor no documenta otras cuantizaciones |
| Idiomas soportados | en, ko (etiquetas declaradas; el modelo no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`wonder_motion.tflite`, float16) y archivos `.bin` companion en float32 (`wonder_motion.bin`, `region384.bin`, `group-face.bin`, `order.bin`, `wrist384.bin`) más `w384.wmn` |

## Arquitectura y entrenamiento

WonderMotionNet 527 parte de MoveNet MultiPose Lightning en formato TFLite float16 v1 de Google y le añade un cabezal de pose y parámetros de refinamiento (cara, muñecas, regiones) y de ordenación de poses. El grafo TFLite devuelve características intermedias que deben ser procesadas por un decodificador nativo propietario de SunnyLabs, no incluido en la descarga. La entrada es un lienzo RGB de 384 × 216 con relleno vertical hasta 384 × 224; el grafo ajustado se obtiene aplicando el registro de cambios `w384.wmn` (firma `WMN1`) sobre una copia del grafo base, que debe permanecer inalterado.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO, dado que es un modelo de visión. El autor indica que COCO val2017 se utilizó para el desarrollo, por lo que las mediciones son exploratorias. El paquete excluye la aplicación de inferencia y los datos de entrenamiento.

## Capacidades

- Detección de puntos clave corporales: 17 landmarks por persona, con refinamiento específico de cara y muñecas.
- Estimación de pose multi-persona para hasta cuatro jugadores en una misma cámara.
- Ranking y ordenación de poses mediante el componente `order.bin`.
- Ejecución on-device en móvil con LiteRT GPU y decodificación en CPU.
- Sin capacidades de generación de texto, visión general, tool calling, agentes ni multilingüismo textual: el modelo solo procesa imágenes y devuelve características intermedias que requieren el decodificador propietario.

## Casos de uso

- Juegos de movimiento en móvil: detección en tiempo real de hasta cuatro jugadores con una sola cámara para el motor de Wonder Bricks, donde el presupuesto de 10 MB y la latencia inferior a 16 ms (p95) son críticos.
- Seguimiento de pose en gimnasia o rehabilitación: el modelo puede registrar 17 puntos clave por persona para contar repeticiones o comprobar posturas en aplicaciones móviles sin conexión.
- Análisis de gestos para interfaces sin contacto: el refinamiento de muñecas permite controlar menús o acciones con la posición de las manos.
- Videollamadas o clases online con un solo dispositivo: al soportar cuatro personas simultáneas, permite analizar la postura de varios participantes con una única cámara cabecera.
- Evaluación de calidad en aplicaciones de captura de movimiento: el ranking de poses y el score aprendido pueden filtrar detecciones fiables antes de enviar datos a un sistema posterior.
- Integración en pipelines de visión embebida: gracias al formato TFLite y a los archivos companion en float32, se puede desplegar en dispositivos Android con LiteRT GPU y CPU para procesado en el borde sin depender de la nube.

## Benchmarks y rendimiento

Datos publicados por el autor en un Samsung Galaxy S22 (SM-S901N), sobre COCO val2017 y escenas de cuatro personas (escala 0–100):

| Medida | WonderMotionNet 527 | MoveNet 256 | MediaPipe Lite |
|---|---:|---:|---:|
| Activos del modelo | 9,79 MB | 9,59 MB | 5,78 MB |
| COCO keypoint AP ↑ | 26,97 | 21,41 | 7,73 |
| Person F1 en imágenes de cuatro personas ↑ | 65,25 | 45,84 | 25,87 |
| Person F1 en imágenes degradadas de cuatro personas ↑ | 43,46 | 26,40 | 9,92 |
| Tiempo de inferencia de cuatro jugadores, p95 ↓ | 15,24 ms | 31,52 ms | 37,96 ms |
| Resultados a tiempo a 30 Hz ↑ | 100,00% | 95,95% | 27,35% |

En 150 imágenes degradadas de cuatro personas, WonderMotionNet emparejó 181 de 600 personas, frente a 94 de MoveNet 256 y 33 de MediaPipe Lite. El modelo produjo 52 predicciones sin emparejar frente a 18 de MoveNet. Detectó a las cuatro personas sin extras en 24 de 150 imágenes originales y en 6 de 150 imágenes degradadas. En la repetición de diez minutos a 30 Hz, devolvió resultado antes del siguiente tick en los 18.000 lanzamientos programados (los resultados vacíos contaron como a tiempo). Estas cifras miden fotogramas individuales, no acciones de juego completadas.

## Requisitos de hardware

- VRAM estimada: no disponible. El presupuesto total de activos es de 9,79 MB (9.794.475 bytes) más bibliotecas de ejecución, decodificador y memoria de trabajo, no cuantificadas.
- GPU recomendadas: el autor validó LiteRT GPU con CPU decoding en un Samsung Galaxy S22 (SM-S901N); no se especifican GPUs de escritorio.
- Cabe en GPU de consumo: sí, por tamaño de modelo, pero el formato TFLite está orientado a móvil y no se documenta despliegue en GPU de escritorio.
- Opciones de despliegue: LiteRT (antes TFLite) con aceleración GPU y CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de visión.
- Latencia y throughput: p95 de 15,24 ms en inferencia de cuatro jugadores en Galaxy S22; 100% de resultados a tiempo a 30 Hz (18.000/18.000) en la repetición de diez minutos.

## Comparativa con modelos similares

| Modelo | Activos | Contexto/entrada | COCO AP | Person F1 (degradado) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| WonderMotionNet 527 | 9,79 MB | 384 × 224 | 26,97 | 43,46 | Apache 2.0 | Hugging Face (pesos y grafos; decodificador no incluido) |
| MoveNet MultiPose Lightning 256 | 9,59 MB | 256 × 160 | 21,41 | 26,40 | Licencia de Kaggle/Google (no detallada aquí) | Kaggle Models |
| MediaPipe Pose Landmarker Lite | 5,78 MB | no disponible | 7,73 | 9,92 | Licencia de Google (no detallada aquí) | Google AI Edge |

## Limitaciones y advertencias

- La descarga contiene solo pesos y grafos: el sistema completo requiere un decodificador nativo propietario de SunnyLabs que no se distribuye, lo que impide reproducir la inferencia completa de forma autónoma.
- Los permisos de décodificación y ranking dependen de parámetros específicos del decodificador (`group-face.bin` es big-endian; el resto, little-endian).
- Las mediciones son exploratorias: COCO val2017 se usó durante el desarrollo y las comparativas presentan diferencias de tamaño de entrada y aceleración entre sistemas (MoveNet con 256 × 160 y tres hilos XNNPACK CPU; MediaPipe en GPU IMAGE; WonderMotionNet con LiteRT GPU y CPU decoding).
- En imágenes degradadas el modelo genera más poses sin emparejar (52 frente a 18 de MoveNet), y solo detectó a las cuatro personas sin extras en 6 de 150 imágenes degradadas.
- El conjunto de prueba de cuatro personas proviene de un único grupo, lo que limita la generalización de las cifras de F1.
- Los tiempos excluyen captura de cámara, lógica de juego y renderizado; la cifra de 100% a tiempo incluye resultados vacíos.
- Riesgo de sesgos y alucinación no evaluado por el autor; el modelo no genera texto, por lo que la alucinación se limita a detecciones falsas de poses.
- No se documentan datos de entrenamiento, composición del dataset ni evaluación en otros dispositivos distintos del Galaxy S22.

## Enlaces

- Hugging Face: https://huggingface.co/SunnyLabs/WonderMotionNet-527
- Descarga de pesos: https://huggingface.co/SunnyLabs/WonderMotionNet-527/resolve/main/WonderMotionNet-527.zip?download=true
- Licencia: https://huggingface.co/SunnyLabs/WonderMotionNet-527/blob/main/LICENSE
- Cambios respecto al modelo original: https://huggingface.co/SunnyLabs/WonderMotionNet-527/blob/main/NOTICE
- MoveNet MultiPose Lightning (Kaggle): https://www.kaggle.com/models/google/movenet/tfLite/multipose-lightning-tflite-float16/1
- MediaPipe Pose Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker
