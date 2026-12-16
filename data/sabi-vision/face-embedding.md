# sabi-vision/face-embedding

## Resumen

SabiVision face-embedding (MOD-05-embed) es un modelo de extraccion de embeddings faciales desarrollado por sabi-vision, pensado como componente del sistema de vision asistiva SabiVision para personas ciegas y con discapacidad visual, construido con Flutter y modelos de ML en dispositivo. El modelo emplea la arquitectura MobileFaceNet, disenada para reconocimiento facial en movil, y se distribuye en formato TFLite cuantizado tras un proceso de destilacion de conocimiento.

Su relevancia radica en su orientacion a inferencia completamente local en Android y Flutter (via tflite_flutter), sin depender de la nube, lo que resulta critico en aplicaciones de accesibilidad que requieren baja latencia y privacidad. El repositorio esta practicamente vacio (0.0 GB segun Hugging Face), por lo que la model card es la unica fuente de informacion disponible sobre sus caracteristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileFaceNet |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no secuencial) |
| Tipos de cuantizacion | cuantizacion TFLite (detalle de bits no disponible) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (.tflite) |

## Arquitectura y entrenamiento

El modelo se basa en MobileFaceNet, una red neuronal convolucional compacta disenada para tareas de reconocimiento facial en dispositivos moviles, que produce un vector de embedding a partir de una imagen de rostro. La model card indica que se ha aplicado destilacion de conocimiento (knowledge distillation) y cuantizacion para reducir el tamano y el coste computacional, algo coherente con su despliegue en Android mediante Flutter.

No se dispone de informacion sobre el numero de parametros, el dataset de entrenamiento, el numero de tokens o imagenes procesadas, ni sobre si se aplicaron tecnicas de ajuste adicionales. Tampoco se detalla la dimension del embedding generado ni la metrica de similitud recomendada. La model card incluye un checksum SHA-256 del fichero TFLite (`be4bc7cfc53f7bc336d0f28b1ab92535f618c913a422b683210750f6b5354854`) que la aplicacion debe verificar antes de activar o sustituir el modelo en caliente.

## Capacidades

- Extraccion de embeddings faciales a partir de imagenes, orientada a reconocimiento e identificacion de personas.
- Inferencia en dispositivo (on-device) en Android mediante Flutter y tflite_flutter.
- Verificacion de integridad del modelo mediante checksum SHA-256 para su carga segura y hot-swapping.
- Disenado para un caso de uso de tecnologia asistiva (assistive technology) para usuarios ciegos y con discapacidad visual.
- Soporte de cuantizacion para reducir el consumo de recursos en movil.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- Reconocimiento de familiares y conocidos en la aplicacion SabiVision: el modelo genera un embedding del rostro capturado por la camara del movil y lo compara con una base local de embeddings almacenados, permitiendo anunciar por voz la identidad de la persona detectada.
- Gestion de contactos personales en dispositivo: al registrar un nuevo contacto, se extrae su embedding y se guarda localmente, de modo que el reconocimiento posterior se realiza sin conexion a internet y sin enviar imagenes a servidores externos.
- Alertas de presencia de personas conocidas en entornos cotidianos: integrado en un pipeline de vision en tiempo real, el modelo permite detectar cuando una persona familiar entra en el campo de vision y notificar al usuario mediante audio o vibracion.
- Aplicaciones de acceso y verificacion local: el embedding puede usarse para comprobar la identidad del propietario del dispositivo antes de desbloquear funciones sensibles de la aplicacion, todo ello sin salir del telefono.
- Prototipado de funciones de memoria social asistida: desarrolladores que construyen aplicaciones de accesibilidad pueden reutilizar el modelo para recordar nombres y contextos asociados a rostros vistos previamente.
- Despliegue en dispositivos de gama baja: gracias a la cuantizacion y a la arquitectura MobileFaceNet, el modelo es adecuado para telefonos Android modestos donde otros modelos de reconocimiento facial no caben en memoria o no alcanzan velocidad interactiva.
- Integracion en pipelines de vision con Flutter: el checksum SHA-256 permitido por la model card facilita la distribucion y actualizacion controlada del modelo dentro de la app, util en entornos de produccion con requisitos de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo TFLite para movil, se ejecuta en CPU/GPU/NPU del dispositivo Android, no en GPU de escritorio.
- GPU recomendadas: no aplica para el caso de uso previsto (inferencia en Android); no se especifican requisitos de GPU de servidor.
- Cabe en consumer GPU: no disponible; el destino es hardware movil, no GPU de consumo.
- Opciones de despliegue: tflite_flutter en Flutter para Android; el formato TFLite tambien puede ejecutarse con el interprete TensorFlow Lite en otros entornos, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas (parametros, contexto, benchmarks) de este modelo, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como FaceNet, ArcFace o MobileFaceNet estandar. La unica diferenciacion documentada es su empaquetado como TFLite cuantizado y su integracion en el ecosistema SabiVision para Flutter/Android.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SabiVision face-embedding | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face (repo vacio, 0.0 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio de Hugging Face ocupa 0.0 GB y no contiene ficheros de pesos visibles; la unica referencia al artefacto es el checksum SHA-256 de la model card, por lo que la disponibilidad real del modelo TFLite no esta confirmada.
- No se documentan sesgos conocidos, pero los modelos de reconocimiento facial son sensibles a sesgos de genero, edad y etnia si el dataset de entrenamiento no esta equilibrado; no hay informacion al respecto.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la identificacion facial, especialmente con condiciones de iluminacion adversas u oclusiones.
- Limitacion de idioma: la model card declara unicamente ingles (`en`), aunque al ser un modelo de vision el idioma afecta principalmente a la documentacion y a las etiquetas, no a la inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de distribucion del fichero de licencia.
- Caveat para produccion: la model card recomienda verificar el checksum SHA-256 antes de activar o sustituir el modelo; no hacerlo expone la aplicacion a ficheros manipulados.
- No se especifica la dimension del embedding ni el umbral de similitud recomendado, datos necesarios para calibrar un sistema de reconocimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sabi-vision/face-embedding
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
