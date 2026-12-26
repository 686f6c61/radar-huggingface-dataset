# sonicgg/local-speech-engine

## Resumen

Local Speech Engine es un motor de reconocimiento automatico del habla (ASR) offline para mandarin, publicado por el usuario sonicgg en Hugging Face. El repositorio agrupa los datos del modelo que alimentan un motor en C++, una aplicacion local para macOS llamada Voxt, una libreria para iOS y ejemplos de inferencia con MLX y ONNX Runtime. El objetivo es reconocer voz en mandarin sin enviar audio a ningun servicio externo: la deteccion de voz, la decodificacion y el postprocesado se ejecutan en el propio dispositivo.

La red de streaming documentada consta de un codificador acustico de 24 capas, un decodificador de 12 capas y un vocabulario de 64.000 entradas. El paquete completo ocupa aproximadamente 4,12 GB repartidos en 38 archivos, de los que se pueden instalar subconjuntos segun la tarea: deteccion de pausas y transcripcion en streaming (unos 322 MiB en cinco shards de CPU), segunda pasada con puntuacion y correccion ortografica (unos 1,14 GB en 16 shards de Metal), modelos CRF para deteccion de nombres y terminos de dominio (unos 171 MB) y formato portable con 882 tensores FP32 para MLX u ONNX Runtime (unos 2,48 GB).

Su relevancia radica en el enfoque estrictamente local y en la orientacion a Apple silicon, con rutas separadas para CPU, Metal y MLX. No obstante, la informacion disponible es escasa en cuanto a parametros, datos de entrenamiento, licencia y evaluacion: la model card no publica cifras de precision ni autoriza explicitamente la redistribucion de los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento del habla con codificador acustico de 24 capas y decodificador de 12 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible; audio de 0,1 a 60 segundos por archivo y segmentos de hasta 18,5 segundos en la segunda pasada |
| Tipos de cuantizacion | no disponible; se mencionan tensores FP32 en el formato portable y valores cuantizados en los shards de streaming y segunda pasada, sin especificar niveles |
| Idiomas soportados | zh (mandarin) |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato portable), ONNX (network.onnx) y shards propios para CPU y Metal; tambien MLX |

## Arquitectura y entrenamiento

El modelo se presenta como una red de streaming con un codificador acustico de 24 capas y un decodificador de 12 capas, con un vocabulario de 64.000 entradas. La variante portable guarda 882 tensores en precision FP32 y se distribuye junto con un grafo ONNX y los ejemplos que implementan el preprocesado y la decodificacion. Los archivos de streaming para CPU y los destinados a Metal conforman dos pases diferenciados: uno orientado a transcribir y detectar pausas sobre flujo continuo y otro, opcional, que aplica puntuacion y correccion ortografica con pistas de vocabulario. Ademas se incluyen seis modelos CRF y un lexico de frecuencias de palabras para localizar nombres y terminos de dominio en texto local.

La informacion disponible no detalla los datos de entrenamiento: no se indica el numero de horas o tokens de audio, la composicion del corpus, ni si se empleo algun tipo de ajuste por preferencias. La model card advierte que el conjunto de muestra es pequeno y que las grabaciones sinteticas no permiten establecer la precision en entornos ruidosos o con microfonos alejados. El acceso a los archivos se realiza sin cuenta mediante el CLI de Hugging Face, y el propio autor verifica longitudes y digests SHA-256 frente a la revision fijada por el codigo fuente (etiqueta v1.1.0).

## Capacidades

- Reconocimiento automatico del habla en mandarin mediante archivos PCM de 16 kHz, mono y 16 bits little-endian sin cabecera, de 0,1 a 60 segundos.
- Reconocimiento en vivo sobre audio continuo, con previsualizacion mientras la persona habla y un resultado final por cada turno.
- Deteccion de voz (VAD) para segmentar pausas y cambios de hablante.
- Segunda pasada opcional para puntuacion y correccion ortografica, con segmentos de hasta 18,5 segundos.
- Localizacion de nombres propios y terminos de dominio mediante modelos CRF y lexicos de frecuencia.
- Ejecucion totalmente offline: ningun servicio recibe el audio durante el reconocimiento.
- Preparacion de pesos para MLX (Apple silicon) y ONNX Runtime en CPU mediante el formato portable.
- No se documentan capacidades de generacion de texto, codigo, razonamiento, vision, traduccion ni tool calling.

## Casos de uso

- Subtitulado local en mandarin para material audiovisual: el motor transcribe audio de 16 kHz previamente extraido y convertido a PCM, y la segunda pasada anade puntuacion y correccion, lo que permite obtener subtitulos legibles sin conexion a internet.
- Asistentes de voz para aplicaciones de macOS en Apple silicon: la libreria iOS y la aplicacion Voxt usan los mismos archivos que la linea de comandos, de modo que se puede integrar entrada de voz continua con previsualizacion y resultado final por turno.
- Dictado en entornos sin red: al no enviarse audio a ningun servicio, resulta aplicable en equipos con requisitos de confidencialidad, como despachos o centros sanitarios, siempre que se cumpla lo indicado sobre la licencia de redistribucion.
- Transcribir reuniones o entrevistas grabadas en mandarin: el modo archivo admite fragmentos de hasta 60 segundos con la opcion portable, aunque para grabaciones largas habria que trocearlas y aceptar la limitacion de segmentos de 18,5 segundos en la segunda pasada.
- Normalizacion de terminos y entidades en transcripciones: los seis modelos CRF y el lexico de frecuencias permiten detectar nombres propios y jerga tecnica en el texto local para corregir o marcar entidades antes de almacenar la transcripcion.
- Prototipado de investigacion con MLX u ONNX: los ejemplos del repositorio implementan preprocesado y decodificacion sobre el grafo ONNX, lo que sirve como base para medir latencia y comparar cuantizaciones en distintas configuraciones de CPU y Metal.
- Deteccion de actividad de voz en grabaciones largas: el paquete minimo (`--second-pass` no activado, unos 322 MiB) incluye VAD, vocabulario y calibracion y se basta para detectar pausas y generar transcripciones preliminares en equipos con poca memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en streaming con CPU: el paquete minimo ocupa aproximadamente 322 MiB (cinco shards de CPU, vocabulario, calibracion y VAD).
- Segunda pasada con puntuacion y correccion: unos 1,14 GB en 16 shards que usan Metal, por lo que requiere un Mac con Apple silicon.
- Formato portable (MLX u ONNX Runtime en CPU): unos 2,48 GB en 882 tensores FP32, con mayor huella de memoria que las variantes cuantizadas.
- Paquete completo: aproximadamente 4,12 GB en 38 archivos.
- No se especifican GPU NVIDIA ni CUDA: la documentacion se orienta a Apple silicon (CPU y Metal) y a ONNX Runtime en CPU.
- Opciones de despliegue documentadas: motor propio en C++ compilado con `solution/build.sh`, linea de comandos `asr-engine`, aplicacion Voxt, libreria iOS y los ejemplos de MLX y ONNX (`safetensors-demo`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / segmento | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Speech Engine | no disponible (codificador de 24 capas y decodificador de 12) | 0,1 a 60 s por archivo; segunda pasada hasta 18,5 s | zh | no disponible | Hugging Face (v1.1.0), sin cuenta requerida |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos sobre otros modelos de la misma categoria en la informacion disponible, por lo que no es posible elaborar una comparativa cuantitativa.

## Limitaciones y advertencias

- Las pausas largas pueden alterar la segmentacion de las frases.
- El detector de voz puede omitir locuciones breves y de bajo volumen.
- El conjunto de muestra es pequeno y las grabaciones sinteticas no permiten establecer la precision en habitaciones ruidosas ni con microfonos alejados.
- La licencia no esta indicada y el autor advierte explicitamente que descargar un archivo no concede permiso para redistribuirlo; antes de un uso comercial o de distribucion conviene contactar con el titular.
- Expandir valores cuantizados no recupera la precision perdida durante la cuantizacion.
- La precision y el rendimiento no estan medidos con cifras publicas (no hay benchmarks).
- La etiqueta `inference: false` en la model card implica que el modelo no se ejecuta mediante la inferencia gestionada de Hugging Face, sino a traves del codigo del repositorio.
- Los archivos `network.onnx` y `weights/model.safetensors` deben mantenerse en rutas relativas correctas para funcionar.
- Solo se soporta mandarin (zh); no hay documentacion sobre otros idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sonicgg/local-speech-engine
- Archivos del modelo: https://huggingface.co/sonicgg/local-speech-engine/tree/main
- Repositorio de codigo fuente: https://github.com/nomoat/local-speech-engine
- Grafo de la red de streaming (SVG): https://github.com/nomoat/local-speech-engine/blob/main/safetensors-demo/network.svg
- Ejemplos portables (MLX y ONNX): https://github.com/nomoat/local-speech-engine/tree/main/safetensors-demo
- Modo en vivo: https://github.com/nomoat/local-speech-engine/tree/main/live
- Segunda pasada (no streaming): https://github.com/nomoat/local-speech-engine/tree/main/nonstream
