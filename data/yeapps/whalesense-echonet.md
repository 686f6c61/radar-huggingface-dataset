# yeapps/WhaleSense-EchoNet

## Resumen

WhaleSense-EchoNet es un componente experimental de deteccion de ecos dentro de WhaleSense, una aplicacion de mapeo acustico en desarrollo por el autor yeapps. El repositorio documenta la integracion existente en Android y proporciona un ejemplo local de inferencia con ONNX Runtime, pero no incluye pesos del modelo, grabaciones ni mediciones de evaluacion en esta version de vista previa.

El modelo no es un sistema de reconstruccion de salas, clasificacion de objetos, reconocimiento de voz ni identificacion de aves. Su interfaz prevista recibe un tensor float32 llamado `env` con forma `[1, 1, N]`, que representa una ventana de envolvente de correlacion no negativa alineada respecto al camino directo detectado, junto con la magnitud del pico del camino directo. La salida es una puntuacion de eco por bin de entrada.

La relevancia actual es limitada: se trata de una vista previa que documenta la interfaz y el preprocesamiento, sin pesos distribuidos y sin licencia seleccionada. El autor declara explicitamente que no se han verificado la composicion de los datos de entrenamiento, la arquitectura ni los derechos del dataset, y que estos detalles deben documentarse antes de publicar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica que los detalles de arquitectura no han sido verificados) |
| Parametros totales | no disponible (no se distribuyen pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de deteccion de ecos, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos; el modelo no es de lenguaje) |
| Licencia | no disponible (no se ha seleccionado licencia de redistribucion) |
| Formato de pesos | ONNX (formato previsto; los pesos no estan incluidos en esta vista previa) |

## Arquitectura y entrenamiento

La arquitectura no esta documentada en la informacion disponible. El autor indica que la composicion de los datos de entrenamiento, los detalles de arquitectura, los ajustes de entrenamiento, los permisos del dataset y la procedencia de los checkpoints no han sido verificados de forma independiente para esta vista previa, y que esos detalles deben documentarse antes de una publicacion de pesos.

El preprocesamiento si esta documentado: la entrada es una ventana de envolvente de correlacion no negativa alineada respecto al camino directo detectado, junto con su magnitud de pico. Para un valor de envolvente `e` y un pico de camino directo positivo `d`, la aplicacion calcula `x = (log10(e / d + 0.0001) + 4) / 4`. Un pico directo invalido o no positivo produce una entrada todo ceros; los valores de envolvente invalidos o negativos se convierten en cero; los valores superiores a uno se conservan sin recorte. Los calculos usan entradas float32 con aritmetica intermedia float64 antes de volver a float32. La configuracion actual usa audio a 48.000 Hz y una ventana de 780 bins. La conversion de rangos y la seleccion de picos quedan fuera del ejemplo del modelo; la aplicacion tambien aplica desplazamientos de ventana y una correccion de lag al decodificar rangos.

## Capacidades

- Deteccion de ecos: produce una puntuacion de eco por bin de entrada a partir de una ventana de envolvente de correlacion.
- Interfaz ONNX Runtime: el ejemplo local valida la longitud y los valores de salida, pero no impone un umbral de deteccion.
- Preprocesamiento reproducible: el script `inference.py` implementa la normalizacion de entrada descrita y un autotest que comprueba solo el preprocesamiento.
- No realiza reconstruccion de salas, clasificacion de objetos, reconocimiento de voz ni identificacion de aves.
- No proporciona etiquetas de objetos ni direcciones de navegacion; la salida contiene `echo_scores` y el nombre de salida seleccionado.
- No descarga nada ni contacta con un servidor durante la inferencia de ejemplo.
- No hay soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de pipelines de deteccion de ecos: el ejemplo de inferencia permite validar el preprocesamiento y el formato de entrada/salida antes de disponer de pesos, integrandolo en un entorno Python 3.10 o superior con ONNX Runtime.
- Integracion en aplicaciones Android de mapeo acustico: la interfaz `env` con forma `[1, 1, N]` y la configuracion de 48.000 Hz y 780 bins sirven como contrato para conectar la captura de audio con el modelo cuando se publiquen los pesos.
- Evaluacion de preprocesamiento en entornos de investigacion: la transformacion logaritmica documentada permite reproducir la normalizacion de la envolvente de correlacion y comparar resultados con otras implementaciones.
- Desarrollo de pruebas de integracion: el autotest de `inference.py` comprueba el preprocesamiento sin realizar inferencia, lo que resulta util en pipelines de CI para detectar regresiones en la normalizacion.
- Documentacion de referencia para futuras publicaciones de pesos: el repositorio incluye `PUBLISH.md` con instrucciones de publicacion y una lista de comprobacion para la version posterior, util para equipos que quieran replicar el proceso.
- Analisis de senales acusticas experimentales: el modelo esta pensado para puntuar ventanas de envolvente de correlacion alineadas con el camino directo, un paso previo a la conversion de rangos que debe hacerse con la configuracion de adquisicion y decodificacion correspondiente.

## Benchmarks y rendimiento

El model-index oficial esta vacio (`[]`). El autor no declara resultados de benchmarks, precision de distancia, recall de deteccion, latencia ni rango operativo soportado. La model card incluye una seccion sobre el video de EchoNet 0.22 con resultados de simulacion nominal y dura:

| Escenario | Metrica | EchoNet 0.22 | Baseline de umbral simple |
|---|---|---|---|
| Simulacion nominal | Lecturas dentro de 10 cm | 99,39 % | 92,60 % |
| Simulacion nominal | Retornos falsos observados | 0 % | 6,39 % |
| Simulacion dura | Lecturas dentro de 10 cm | 99,34 % | no disponible |

El autor indica que la precision en telefono real sigue sin verificarse. Estos datos provienen de la seccion de video de la model card y no estan acompanados de un procedimiento de evaluacion reproducible en esta vista previa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se distribuyen pesos ni se documenta el tamano del modelo).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime en local, con Python 3.10 o superior y las dependencias de `requirements.txt`. No se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible; el autor no declara latencia ni rango operativo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria, y el autor no reclama afiliacion con otros proyectos que usen el nombre EchoNet.

## Limitaciones y advertencias

- Vista previa sin pesos: no se distribuyen pesos, grabaciones, mediciones de evaluacion, identificadores personales ni material de firma.
- Licencia no seleccionada: no se reclama licencia de codigo abierto ni de pesos abiertos; antes de distribuir pesos debe confirmarse la titularidad del modelo y de los datos de entrenamiento y anadir una licencia y metadatos adecuados.
- Calibracion no establecida: la integracion Android describe las puntuaciones como probabilidades, pero su calibracion no se ha establecido en esta vista previa.
- Sin umbral de deteccion: el ejemplo valida la longitud y los valores de salida, pero no impone un umbral.
- Dependencia del preprocesamiento: la entrada debe ser una envolvente de correlacion alineada con el camino directo; no es PCM en bruto, un espectrograma ni un fichero WAV. El ejemplo no implementa la captura de audio ni la extraccion de la envolvente.
- Conversion de rangos fuera del modelo: no debe convertirse un bin de salida a metros sin coincidir con la configuracion de adquisicion y decodificacion.
- Multipath: las reflexiones multiples pueden generar picos enganosos; una deteccion ausente no implica espacio libre.
- Sin validacion para seguridad: el componente no esta validado para navegacion, asistencia a la accesibilidad, evitacion de colisiones ni otras decisiones criticas para la seguridad.
- Una puntuacion del modelo no es una medicion calibrada de distancia ni un mapa 3D completo.
- El rendimiento dependera del hardware de audio, la alineacion del camino directo, las reflexiones, el ruido, el movimiento del dispositivo y el preprocesamiento.
- Detalles de entrenamiento no verificados: composicion de datos, arquitectura, ajustes de entrenamiento, permisos del dataset y procedencia de checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/yeapps/WhaleSense-EchoNet
- Video de EchoNet 0.22: https://huggingface.co/yeapps/WhaleSense-EchoNet/resolve/main/echonet022/media/WhaleSense-EchoNet022-Original-Updated.mp4
- Evaluacion de EchoNet 0.22: https://huggingface.co/yeapps/WhaleSense-EchoNet/blob/main/echonet022/evaluation.json
