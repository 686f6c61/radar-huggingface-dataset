# picoxr/face-mediapipe-pipeline

## Resumen

Face MediaPipe Spatial Pipeline es un paquete precompilado de SpatialML publicado por picoxr que permite ejecutar la deteccion de caras de MediaPipe en modo espacial mediante SecureMR, el runtime de inferencia de PICO. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un artefacto de despliegue que empaqueta un modelo TFLite de deteccion facial junto con dos definiciones de pipeline en JSON, metadatos de paquete y un asset glTF para renderizado, todo ello pensado para integrarse en aplicaciones Android construidas con el Spatial SDK.

El paquete resuelve un problema de ingenieria concreto: llevar la deteccion de caras desde un flujo de vision clasico hasta una escena espacial con pose 3D, sin que el desarrollador tenga que escribir el grafo de preprocesado, inferencia y postprocesado. El pipeline `detection` lee tensores rectificados de la camara VST, preprocesa la imagen izquierda a una entrada RGB float de 256x256, ejecuta el modelo MediaPipe Face y decodifica la mejor deteccion SSD en el tensor `post_det`. El pipeline `display` consume ese tensor junto con la imagen VST, la marca temporal y la matriz de camara, proyecta el centro de la cara al espacio 3D de camara y emite `frame_pose` y `frame_gltf` para renderizar un marco sobre el rostro.

Su relevancia es acotada pero clara para el nicho de realidad extendida: estandariza en un solo ZIP la integracion de deteccion facial en gafas PICO con el cargador de paquetes de SpatialML, de modo que la aplicacion solo tiene que extraer el paquete en los assets y encadenar los pipelines por fotograma. El repositorio es de tamano practicamente nulo (0.0 GB) y tiene un uso muy minoritario (3 descargas, 0 likes), lo que refleja que es una pieza de infraestructura mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision espacial sobre MediaPipe Face (detector SSD) en TFLite, orquestado por SpatialML con SecureMR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `face_detector.tflite`) |
| Idiomas soportados | no disponible (deteccion facial independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (`model/face_detector.tflite`), mas JSON de pipeline, `manifest.json` y `gltf/frame.gltf` |
| Entrada del modelo | Imagen RGB float de 256x256 preprocesada desde la camara VST izquierda |
| Salida | Tensor `post_det` (mejor deteccion SSD) y `frame_pose` / `frame_gltf` para renderizado |
| Runtime declarado | `spatial` (modo espacial de SecureMR) |
| Libreria | spatialml |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El artefacto no entrena nada: empaqueta un modelo de deteccion facial de MediaPipe ya existente en formato TFLite y lo inserta en un grafo de ejecucion declarativo de SpatialML. La arquitectura subyacente es la del detector facial de MediaPipe, un detector tipo SSD con postprocesado especifico de MediaPipe, que recibe una imagen de 256x256 en RGB float y devuelve detecciones con sus cajas y puntuaciones. El pipeline `detection` encadena acceso a la camara VST, preprocesado afin, conversion de color, inferencia LiteRT y decodificacion SSD; el pipeline `display` toma la deteccion y realiza la proyeccion geometrica del centro de la cara al espacio 3D usando la matriz de camara y la marca temporal.

La innovacion tecnica no esta en el modelo sino en el empaquetado y el contrato de ejecucion. El `manifest.json` usa esquema v2 y declara explicitamente `runtime.supported_modes` con `spatial`, lo que permite al cargador validar la compatibilidad antes de construir los pipelines. El cargador `SpatialMLSession.loadPipelinePackageFromAssets` lee el manifiesto, construye cada pipeline declarado, materializa o reutiliza tensores globales para entradas y salidas, y devuelve un `PipelinePackageBundle` con los pipelines indexados por id, los tensores globales por nombre y el manifiesto parseado. El paquete incluye ademas un asset glTF (`frame.gltf`) que el pipeline de display usa como marco visual anclado a la cara, con propiedades de escena configurables como `CameraAnchor.Follow`, escala y visibilidad.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion tipo RLHF o DPO, porque no se trata de un modelo generativo entrenado por el autor del repositorio.

## Capacidades

- Deteccion de caras en tiempo real sobre imagenes de camara VST en un entorno de realidad extendida.
- Preprocesado integrado: acceso a camara, transformacion afin, conversion de color y normalizacion a una entrada RGB float de 256x256.
- Inferencia LiteRT del detector MediaPipe Face dentro del grafo SpatialML, sin codigo de inferencia propio por parte del desarrollador.
- Postprocesado SSD de MediaPipe para seleccionar la mejor deteccion y escribirla en el tensor `post_det`.
- Proyeccion geometrica del centro de la cara desde coordenadas de imagen a espacio 3D de camara mediante la matriz de camara.
- Generacion de una pose (`frame_pose`) para anclar una escena glTF al rostro detectado.
- Renderizado de un asset glTF (`frame.gltf`) como marco visual sobre la cara, con control de anclaje, escala y visibilidad mediante propiedades de escena.
- Encadenamiento de pipelines por fotograma con dependencias explicitas entre tareas (`detection` -> `display` -> pipeline de escena).
- Integracion con el ciclo de vida del Spatial SDK: creacion de `SpatialMLInstance`, espera a `ready`, creacion de sesion volumetrica con portal de camara y carga del paquete desde assets.
- No incluye generacion de texto, razonamiento, codigo, matematicas, audio ni tool calling; es exclusivamente un componente de vision espacial.

## Casos de uso

- Aplicaciones de realidad aumentada con seguimiento facial: el pipeline `display` proyecta el centro de la cara a espacio 3D y emite `frame_pose`, lo que permite anclar un marco glTF al rostro en una sesion volumetrica con portal de camara, sin escribir geometria de proyeccion propia.
- Efectos sociales y filtros en gafas PICO: el paquete entrega una deteccion por fotograma y una pose lista para renderizar, de modo que un equipo de contenido puede sustituir `frame.gltf` y ajustar escala y anclaje sin tocar el grafo de inferencia.
- Telepresencia y avatares: la deteccion facial en la imagen VST izquierda sirve como senal de presencia y posicion de la cara para colocar elementos de interfaz o avatares en el espacio del usuario.
- Prototipado rapido de experiencias espaciales: al ser un ZIP con manifiesto y pipelines ya validados para el modo `spatial`, un equipo puede integrar deteccion facial en una app Spatial SDK extrayendo el paquete en `app/src/main/assets/SpatialML/face-mediapipe-pipeline/` y encadenando los pipelines, reduciendo el trabajo a la capa de aplicacion.
- Analitica de atencion en entornos controlados: la salida `post_det` y la pose permiten registrar si hay una cara presente y donde se situa en el espacio de camara, util para estudios de usabilidad en XR con consentimiento explicito.
- Base para pipelines de vision espacial mas complejos: el patron de paquete con manifiesto esquema v2, tensores globales y dependencias entre tareas sirve como plantilla para anadir etapas posteriores, como seguimiento o clasificacion, reutilizando el mismo cargador.
- Demostracion tecnica de SecureMR en modo espacial: util para verificar que el runtime `spatial` esta disponible en un dispositivo PICO y que el cargador de paquetes resuelve correctamente los tensores globales y las dependencias de tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo PICO compatible con Spatial SDK y SecureMR en modo `spatial`; el manifiesto declara unicamente ese modo de ejecucion.
- El modelo es un TFLite de deteccion facial de MediaPipe con entrada de 256x256, por lo que su huella de memoria es reducida en comparacion con modelos generativos; no se publican cifras exactas de VRAM ni de memoria.
- No se especifican GPU recomendadas; el despliegue esta pensado para el hardware integrado de las gafas PICO, no para A100, H100 ni RTX 4090.
- No cabe plantearlo en GPU de consumo porque no es un modelo de lenguaje ni se distribuye en formatos GGUF o safetensors.
- Opciones de despliegue: Spatial SDK con `SpatialMLInstance`, `SpatialMLSession` y `loadPipelinePackageFromAssets`; el paquete se extrae en los assets de la app Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa una sesion volumetrica con `imageWidth = 580`, `imageHeight = 326`, contenedor de 1000x1000x10 y `.addPortal()`, y encadena las tareas por fotograma, pero no se aportan medidas de rendimiento.

## Comparativa con modelos similares

| Criterio | Face MediaPipe Spatial Pipeline | MediaPipe Face Detection (TFLite original) | Detectores faciales genericos en ONNX/TFLite |
|---|---|---|---|
| Naturaleza | Paquete SpatialML con pipelines y assets | Modelo TFLite suelto | Modelo suelto |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no aplica | no aplica | no aplica |
| Entrada | RGB float 256x256 desde camara VST | Imagen RGB | Variable segun modelo |
| Salida espacial 3D | Si, `frame_pose` y `frame_gltf` | No | No |
| Integracion XR | Si, via Spatial SDK y SecureMR | Requiere codigo propio | Requiere codigo propio |
| Licencia | Apache 2.0 | Apache 2.0 (MediaPipe) | Variable |
| Disponibilidad | Hugging Face, 3 descargas | Amplia | Amplia |

La comparacion directa con modelos de lenguaje no procede: este artefacto compite con integrar manualmente un detector facial en una app XR, no con un LLM. Frente al TFLite original de MediaPipe, la diferencia esta en el empaquetado, la validacion de runtime y la proyeccion a espacio 3D; frente a otros detectores, en que aqui el contrato de entrada, postprocesado y renderizado ya viene resuelto para el modo espacial de PICO.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no escribe codigo y no soporta tool calling ni agentes.
- Solo declara soporte para el modo `spatial`; no se indica compatibilidad con otros modos de ejecucion de SecureMR.
- Depende del ecosistema PICO y del Spatial SDK; no es portable a otros cascos o plataformas sin reescribir la integracion.
- El ejemplo de la model card menciona que el SDK 6.1.9 requiere una escena explicita para el tensor canonico `is_gltf`, lo que indica acoplamiento a versiones concretas del SDK y riesgo de incompatibilidad al actualizar.
- La deteccion se realiza sobre la imagen de la camara VST izquierda; no se documenta comportamiento con oclusiones, iluminacion adversa, caras multiples ni sesgos demograficos del detector subyacente.
- Riesgo de falsos positivos y negativos propio del detector MediaPipe Face; no se publican metricas de precision o recall en este repositorio.
- Uso de camara y deteccion facial en produccion exige consentimiento explicito y cumplimiento de la normativa de proteccion de datos aplicable; el paquete no incluye mecanismos de privacidad.
- La licencia Apache 2.0 permite uso comercial, pero el detector MediaPipe subyacente y el runtime SecureMR tienen sus propias condiciones que conviene verificar.
- El repositorio tiene 3 descargas y 0 likes, sin senales de validacion por parte de la comunidad; conviene tratarlo como material de referencia y probarlo en el dispositivo objetivo antes de produccion.
- No hay informacion sobre cuantizaciones alternativas, versiones del modelo ni actualizaciones futuras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/picoxr/face-mediapipe-pipeline
- Paquete principal: https://huggingface.co/picoxr/face-mediapipe-pipeline/blob/main/face-mediapipe-pipeline.zip
- MediaPipe Face Detection (modelo subyacente): https://developers.google.com/mediapipe/solutions/vision/face_detector
- MediaPipe en GitHub: https://github.com/google-ai-edge/mediapipe
- LiteRT (runtime TFLite): https://ai.google.dev/edge/litert
- Documentacion de PICO Spatial SDK: no disponible en la informacion proporcionada.
