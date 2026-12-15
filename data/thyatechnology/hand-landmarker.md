# ThyaTechnology/hand-landmarker

## Resumen

`ThyaTechnology/hand-landmarker` es un paquete de detección de puntos clave de manos (keypoint detection) empaquetado en formato `.task` de MediaPipe Tasks Vision. No es un modelo de lenguaje ni una red neuronal propia de ThyaTechnology: segun la propia model card, el archivo coincide byte a byte con el `hand_landmarker.task` original de Google (revision `74806d5014cdd5bd6ce94a80a0e4e93ae4cf2f9b` del repositorio `litert-community/MediaPipe-HandLandmarker-Full`), por lo que se trata de una redistribucion con licencia Apache 2.0.

El modelo detecta hasta dos manos por imagen y devuelve 21 landmarks por mano, junto con la clasificacion de lateralidad (handedness), coordenadas normalizadas y coordenadas 3D estimadas. Thya lo integra en su demo web (tarea "Hands") para estimar extension de dedos y gestos a partir de la geometria, comparando la distancia pulgar-indice con la anchura de la palma para detectar un pellizco (pinch). El procesamiento se ejecuta en el dispositivo del usuario mediante el runtime de navegador de MediaPipe Tasks Vision 1.4.0.

Su relevancia practica es la de un componente ligero (~7,8 MB) para pipelines de vision por computador en navegador o edge, sin dependencia de servidor. Para desarrolladores e investigadores es util como ejemplo de empaquetado reproducible (hash SHA-256 documentado) y de integracion de tareas MediaPipe en una aplicacion web offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de landmarks de MediaPipe (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float16 (segun la ruta upstream `float16/1/hand_landmarker.task`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.task` (MediaPipe Task bundle); tamano 7.819.105 bytes; SHA-256 `fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (capas, backbone, numero de parametros) ni el proceso de entrenamiento, dataset, numero de tokens o tecnicas de ajuste. Lo unico documentado es que el artefacto es un bundle `.task` de MediaPipe Tasks Vision 1.4.0, que coincide byte a byte con el `hand_landmarker.task` original de Google, y que se ejecuta mediante el runtime de navegador de MediaPipe Tasks Vision compartido con las tareas Hands, Face y BlazePose de Thya.

La innovacion destacable no es del modelo en si, sino del empaquetado: Thya documenta la procedencia exacta (revision upstream y hash SHA-256) y ofrece el runtime compartido guardado una sola vez para uso offline. La estimacion de gestos (extension de dedos, pinch) se realiza por geometria sobre los 21 landmarks devueltos, comparando la distancia pulgar-indice con la anchura de la palma.

## Capacidades

- Deteccion de hasta dos manos por imagen con 21 landmarks por mano.
- Clasificacion de lateralidad (handedness) de cada mano detectada.
- Coordenadas normalizadas en imagen y coordenadas 3D estimadas.
- Estimacion de extension de dedos a partir de la geometria de los landmarks.
- Estimacion de gesto de pellizco (pinch) comparando la distancia pulgar-indice con la anchura de la palma.
- Ejecucion en dispositivo (navegador) con procesamiento local, sin envio de imagenes a servidor.
- Soporte de imagen de ejemplo ("Try sample photo") en la demo de Thya.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades linguisticas.

## Casos de uso

- Control por gestos en aplicaciones web: usar los 21 landmarks y la estimacion de pinch para activar botones o seleccionar elementos sin raton, aprovechando que el runtime corre en el navegador y el procesamiento es local.
- Demos interactivas de vision por computador: integrar el `.task` en una pagina con MediaPipe Tasks Vision 1.4.0 para mostrar landmarks sobre la camara en tiempo real, reutilizando el runtime compartido de Thya.
- Analisis ergonomico o de postura de la mano: registrar la extension de dedos y la geometria de la palma para estudios de movimiento en entornos de investigacion con captura de video.
- Prototipado de interfaces de realidad aumentada: superponer elementos graficos sobre los landmarks de la mano en aplicaciones AR web.
- Educacion y accesibilidad: construir herramientas de ensenanza de lenguaje de signos o de reconocimiento de gestos basicos a partir de los landmarks y la lateralidad.
- Verificacion de pipelines de empaquetado: usar el hash SHA-256 documentado y la comparacion byte a byte con el artefacto upstream para auditar la reproducibilidad de despliegues de modelos MediaPipe.
- Clasificacion de gestos en edge: ejecutar el modelo en dispositivos sin GPU dedicada gracias al tamano reducido (~7,8 MB) y al formato `.task` optimizado para inferencia en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 7.819.105 bytes (~7,8 MB) en float16 y esta pensado para ejecucion en CPU/navegador.
- GPU recomendadas: no disponible; no se documenta requisito de GPU. La ejecucion es en dispositivo mediante el runtime de navegador de MediaPipe Tasks Vision 1.4.0.
- Cabe en GPU consumer: si, en la practica cualquier equipo con navegador moderno puede ejecutarlo; no se especifican modelos concretos de GPU.
- Opciones de despliegue: MediaPipe Tasks Vision 1.4.0 en navegador (runtime web de Thya), demo web de Thya en `https://demo.thya-technology.com/mobile/` (tarea "Hands"); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThyaTechnology/hand-landmarker | Keypoint detection (MediaPipe) | ~7,8 MB (float16) | no aplica | Apache 2.0 | Hugging Face, demo web de Thya |
| Google MediaPipe Hand Landmarker (`hand_landmarker.task`) | Keypoint detection (MediaPipe) | ~7,8 MB (float16) | no aplica | Apache 2.0 | Almacenamiento de MediaPipe |
| litert-community/MediaPipe-HandLandmarker-Full | Keypoint detection (MediaPipe) | no disponible | no aplica | Apache 2.0 | Hugging Face |

El artefacto de Thya coincide byte a byte con el de Google y con la revision upstream de `litert-community`, por lo que no hay diferencias de rendimiento documentadas entre ellos; la diferencia es el empaquetado, la documentacion de procedencia y la integracion en la demo de Thya.

## Limitaciones y advertencias

- El modelo no es propio de ThyaTechnology: es una redistribucion del `hand_landmarker.task` de Google, con licencia Apache 2.0; cualquier uso debe respetar esa licencia y la atribucion correspondiente.
- La estimacion de extension de dedos y de pinch se basa en geometria y puede verse alterada por escorzo (foreshortening) y por dedos ocluidos, tal como advierte la model card.
- El limite de deteccion es de hasta dos manos por imagen; no se documenta comportamiento con mas manos.
- No se documentan sesgos conocidos ni tasas de error o de alucinacion (no aplica al no ser un modelo generativo).
- No se documentan idiomas ni capacidades linguisticas; no es un modelo de lenguaje.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que no se pueden garantizar prestaciones en produccion sin medirlas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB; conviene verificar la integridad del artefacto con el SHA-256 documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/hand-landmarker
- Demo de Thya: https://demo.thya-technology.com/mobile/
- Runtime de navegador compartido (BlazePose): https://huggingface.co/ThyaTechnology/blazepose-lite
- Artefacto original de Google: https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task
- Guia web de MediaPipe Hand Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker/web_js
- Upstream en Hugging Face (revision `74806d5014cdd5bd6ce94a80a0e4e93ae4cf2f9b`): https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full/blob/74806d5014cdd5bd6ce94a80a0e4e93ae4cf2f9b/hand_landmarker.task
- Licencia Apache 2.0: ./LICENSE (incluida en el repositorio)
