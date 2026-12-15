# ThyaTechnology/face-landmarker

## Resumen

ThyaTechnology/face-landmarker es un repositorio de Hugging Face que distribuye el modelo MediaPipe Face Landmarker de Google, empaquetado como fichero `face_landmarker.task` para su uso con MediaPipe Tasks Vision 1.4.0. No es un modelo de lenguaje ni una red neuronal generativa: es un detector de puntos clave faciales (keypoint detection) que localiza 478 landmarks sobre un rostro, incluidas las pupilas, y calcula angulos aproximados de la cabeza a partir de la matriz de transformacion de salida. Ademas, produce 52 coeficientes de blendshape que describen movimientos visibles como parpadeo, sonrisa o apertura de mandibula.

El modelo esta pensado para ejecutarse en el dispositivo del usuario (navegador o movil), sin enviar imagenes a servidores externos. Segun la model card, el fichero es identico byte a byte al artefacto original de Google alojado en `storage.googleapis.com`, con un tamano de 3.758.596 bytes y un SHA-256 verificable. Su relevancia radica en que ofrece una alternativa ligera, con licencia Apache 2.0 y verificable criptograficamente, para tareas de seguimiento facial en tiempo real en aplicaciones web y moviles.

La informacion disponible no incluye parametros, contexto, idiomas ni benchmarks, ya que se trata de un artefacto de vision por computador empaquetado y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision MediaPipe Tasks Vision; red de deteccion de landmarks faciales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye como fichero `.task`; la model card no detalla precision interna) |
| Idiomas soportados | no disponible (no aplica; modelo de vision independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | `face_landmarker.task` (formato de tarea de MediaPipe Tasks Vision) |
| Tamano del fichero | 3.758.596 bytes |
| SHA-256 | `64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff` |
| Libreria | mediapipe |
| Pipeline | keypoint-detection |
| Runtime | MediaPipe Tasks Vision 1.4.0 (runtime de navegador compartido con Hands y BlazePose) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna de la red (capas, backbone, numero de parametros ni esquema de atencion). La model card indica unicamente que se trata del modelo MediaPipe Face Landmarker de Google, distribuido como fichero `.task` para MediaPipe Tasks Vision 1.4.0, y que el artefacto coincide byte a byte con el original de Google. No se documentan datos de entrenamiento, numero de tokens ni procesos de ajuste como RLHF o DPO, lo cual es coherente con un modelo de vision empaquetado.

Como innovacion tecnica destacable, el modelo devuelve 478 landmarks faciales (incluidas las pupilas), una matriz de transformacion de salida de la que se derivan angulos aproximados de la cabeza, y 52 coeficientes de blendshape. El runtime de navegador es compartido entre las tareas Hands, Face y BlazePose y se guarda una sola vez para uso offline. La model card advierte explicitamente de que los scores de blendshape describen movimiento visible y no identifican a una persona ni miden emociones.

## Capacidades

- Deteccion de 478 puntos clave faciales sobre un rostro, incluidas las pupilas.
- Estimacion aproximada de angulos de la cabeza a partir de la matriz de transformacion de salida.
- Generacion de 52 coeficientes de blendshape (parpadeo, sonrisa, apertura de mandibula, entre otros).
- Seguimiento de un unico rostro en la demo de Thya.
- Ejecucion en el dispositivo (navegador o movil) sin envio de imagenes a servidores.
- Uso offline mediante el runtime de navegador compartido y guardado una sola vez.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Seguimiento facial en tiempo real en aplicaciones web: la demo de Thya carga el fichero `.task` en el navegador, procesa la imagen localmente y dibuja los 478 landmarks sobre el rostro, lo que permite integrar seguimiento facial sin backend.
- Deteccion de parpadeo y apertura de mandibula en interfaces de accesibilidad: los 52 coeficientes de blendshape permiten mapear movimientos faciales visibles a controles de interfaz para usuarios con movilidad reducida.
- Estimacion de pose de cabeza para control de camara o avatares: la matriz de transformacion de salida proporciona angulos aproximados de la cabeza utiles para orientar una camara virtual o un avatar en una aplicacion de videollamada.
- Efectos y filtros AR en el navegador: los 478 landmarks y las pupilas permiten anclar elementos graficos (gafas, maquillaje virtual) sobre el rostro con procesamiento local y sin latencia de red.
- Analisis de movimiento facial en aplicaciones de rehabilitacion o fisioterapia: los scores de blendshape registran movimientos visibles como sonrisa o apertura de mandibula para seguimiento de ejercicios, siempre sin identificar a la persona ni medir emociones.
- Prototipado rapido de pipelines de vision con MediaPipe: al ser un artefacto verificable por SHA-256 y compatible con MediaPipe Tasks Vision 1.4.0, sirve como pieza base en demos y pruebas de concepto de deteccion de landmarks.
- Verificacion de integridad de artefactos en produccion: el hash SHA-256 publicado permite comprobar que el fichero desplegado coincide con el original de Google antes de usarlo en un pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero pesa 3.758.596 bytes (aproximadamente 3,6 MB), lo que sugiere un modelo muy ligero, pero la model card no publica requisitos de memoria.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecutarse en el dispositivo del navegador o movil, no se documentan GPU de servidor.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano del artefacto es previsible que se ejecute en CPU de movil y navegador, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: MediaPipe Tasks Vision 1.4.0 en navegador (Web JS) y en movil; la model card enlaza la guia web de MediaPipe para Face Landmarker. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Landmarks | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThyaTechnology/face-landmarker | MediaPipe Face Landmarker empaquetado | 478 (incluye pupilas) + 52 blendshapes | Apache 2.0 | Hugging Face (este repo) | Identico byte a byte al original de Google; SHA-256 publicado |
| Google MediaPipe Face Landmarker (original) | MediaPipe Face Landmarker | 478 (incluye pupilas) + 52 blendshapes | Apache 2.0 | storage.googleapis.com | Artefacto upstream citado en la model card |
| litert-community/MediaPipe-FaceLandmarker | MediaPipe Face Landmarker | no disponible en la informacion | no disponible en la informacion | Hugging Face | Repositorio upstream citado en la model card |

No se dispone de datos de benchmarks ni de parametros para establecer una comparativa de rendimiento entre estas opciones.

## Limitaciones y advertencias

- La model card advierte de que los scores de blendshape describen movimiento visible y no identifican a una persona ni miden emociones; no deben usarse para inferencia de estados emocionales.
- La demo de Thya sigue un unico rostro; no se documenta soporte para multiples rostros simultaneos.
- No se publican datos de sesgo, robustez ante condiciones de iluminacion, oclusiones o diversidad demografica.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el cumplimiento de las condiciones de la licencia original de Google y de MediaPipe.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La fecha de creacion y actualizacion del repositorio (diciembre de 2026) es posterior a la fecha habitual de consulta; conviene verificar la vigencia del artefacto y su correspondencia con la version actual de MediaPipe Tasks Vision.
- El rendimiento depende del runtime de navegador compartido (Hands, Face, BlazePose); un cambio de version de MediaPipe Tasks Vision podria afectar a la compatibilidad del fichero `.task`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThyaTechnology/face-landmarker
- Demo de Thya: https://demo.thya-technology.com/mobile/
- Artefacto original de Google: https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task
- Guia web de MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker/web_js
- Runtime de navegador compartido (BlazePose): https://huggingface.co/ThyaTechnology/blazepose-lite
- Upstream en Hugging Face (litert-community): https://huggingface.co/litert-community/MediaPipe-FaceLandmarker/blob/cfb66f449dc5cb9f8dada3d52174d4cdae1c9ef1/face_landmarker.task
- Licencia Apache 2.0: https://huggingface.co/ThyaTechnology/face-landmarker/blob/main/LICENSE
