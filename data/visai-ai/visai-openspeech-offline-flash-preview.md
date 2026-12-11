# VISAI-AI/visai-openspeech-offline-flash-preview

## Resumen

VISAI OpenSpeech (offline, research preview) es un modelo de reconocimiento automatico del habla (ASR) desarrollado por VISAI AI, orientado a transcripcion de audio en tailandes, ingles y chino. Se trata de un modelo de 337 millones de parametros con arquitectura FastConformer, compuesto por un encoder de 247M, una cabeza CTC de 16M y un decoder atencional de 74M, exportado a ONNX en fp32. Su propuesta principal es ofrecer tres configuraciones de velocidad y precision (Flash, Normal y Performance) a partir de un unico checkpoint, lo que permite ajustar el coste computacional segun la aplicacion.

El modelo resuelve el problema de la transcripcion multilingue de audio de cualquier duracion (segmentado en ventanas de hasta 30 segundos cortadas en pausas), con soporte para marcas de tiempo a nivel de token, segmento, palabra y caracter, asi como alineacion forzada de transcripciones existentes. Es relevante en el ecosistema del ASR en tailandes, donde compite con alternativas como Pathumma, Typhoon o PoopeyASR, y donde el modelo declara un indice CER ponderado de 15,61 en la configuracion Performance, el mejor de su tabla comparativa publicada.

La publicacion corresponde a una vista previa de investigacion (research preview), con licencia CC BY-SA 4.0, distribuida unicamente en formato ONNX y pensada para ejecutarse mediante el servidor de inferencia propio del autor, disponible en Docker para CPU y GPU. El repositorio ocupa 3,5 GB y acumula, en el momento de la consulta, 38 descargas y 7 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + cabeza CTC + decoder atencional |
| Parametros totales | 337M (encoder 247M, CTC 16M, decoder 74M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de cualquier duracion, segmentado en ventanas de hasta 30 s cortadas en pausas |
| Tipos de cuantizacion | no disponible (exportacion publicada en ONNX fp32) |
| Idiomas soportados | tailandes, ingles, chino (deteccion automatica o seleccion por peticion en los modos con decoder) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (fp32), requiere ONNX Runtime 1.20 o superior |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura FastConformer, una variante del encoder Conformer con atencion por bloques que reduce el coste computacional en secuencias de audio largas. Sobre el encoder se situan dos cabezas: una cabeza CTC de 16M de parametros, usada en el modo Flash con decodificacion greedy, y un decoder atencional de 74M que se emplea en los modos Normal (greedy) y Performance (beam search de anchura 4). El modelo se distribuye como exportacion ONNX en fp32 y se ejecuta mediante ONNX Runtime 1.20 o superior.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada. El modelo se presenta como una vista previa de investigacion y remite al informe tecnico arXiv:2611.41102 para los detalles de entrenamiento. Entre las capacidades tecnicas destacables figuran la segmentacion automatica del audio en pausas, la produccion de marcas de tiempo a nivel de token en todas las configuraciones, marcas de segmento, numeros escritos y puntuacion en los modos con decoder, y alineacion forzada palabra/caracter con puntuacion de confianza entre 0 y 1.

## Capacidades

- Transcripcion de voz a texto en tailandes, ingles y chino, con deteccion automatica de idioma o seleccion explicita por peticion en los modos con decoder.
- Tres modos de decodificacion sobre el mismo checkpoint: Flash (CTC greedy, coste minimo y sin bucles de repeticion), Normal (decoder greedy, mejor relacion precision/coste) y Performance (decoder con beam 4, maxima precision).
- Marcas de tiempo a nivel de token en todas las configuraciones; marcas de segmento, numeros escritos y puntuacion en los modos con decoder.
- Alineacion forzada de una transcripcion dada, con tiempos de palabra y caracter a resolucion de 80 ms y una puntuacion de coincidencia entre 0 y 1.
- Refuerzo de vocabulario (word boost) en los tres modos, mediante repeticion de parametros o lista JSON codificada en URL.
- Procesamiento de audio de 16 kHz de cualquier duracion, segmentado en ventanas de hasta 30 segundos cortadas en pausas.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni vision; el modelo es exclusivamente de reconocimiento del habla.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo segmenta el audio en pausas y produce marcas de tiempo de segmento y de palabra en los modos con decoder, lo que permite generar actas con marcas temporales y atribucion de intervenciones en entornos de sala cercana y lejana.
- Subtitulado de video y audio: la salida con marcas de tiempo a nivel de token y de segmento, junto con puntuacion y numeros escritos, facilita la generacion de subtitulos sincronizados para contenido en tailandes, ingles o chino.
- Alineacion de transcripciones existentes: con el modo de alineacion forzada, un editor puede sincronizar un texto ya revisado con el audio y obtener la puntuacion de coincidencia para detectar discrepancias entre guion y locucion.
- Atencion al cliente y centros de llamadas: el modo Flash, con decodificacion CTC greedy y coste minimo, permite transcribir grandes volumenes de llamadas en tiempo de proceso por lotes sin riesgo de bucles de repeticion, y el word boost ayuda a reconocer nombres de producto y entidades propias.
- Investigacion y docencia: el modelo se evalua en un conjunto privado de clases magistrales en linea, por lo que es adecuado para transcribir material academico y generar apuntes buscables con marcas de tiempo.
- Despliegue en entornos sin conectividad: al distribuirse como ONNX y ejecutarse con el servidor de inferencia en Docker para CPU o GPU, puede operar en local o en infraestructura propia sin depender de APIs comerciales, algo relevante para datos sensibles.
- Procesamiento por lotes de archivos largos: la alineacion admite archivos largos en una sola peticion hasta el limite de memoria configurado en el servidor, lo que simplifica la transcripcion masiva de archivos de audio de gran duracion.

## Benchmarks y rendimiento

Resultados publicados por el autor. CER (%) para tailandes y chino, WER (%) para ingles; menor es mejor. Decodificacion greedy (Performance con beam 4), sin modelo de lenguaje, exportacion ONNX fp32.

Tailandes (CER %):

| Modelo | Parametros | Indice | FLEURS | Isan | TV | GigaSpeech2 | Meeting close | Meeting far | Lecture |
|---|---|---|---|---|---|---|---|---|---|
| VISAI OpenSpeech, Performance | 337M | 15,61 | 6,62 | 4,79 | 4,67 | 9,51 | 19,88 | 43,14 | 21,17 |
| VISAI OpenSpeech, Normal | 337M | 16,04 | 6,66 | 4,84 | 4,77 | 9,64 | 20,52 | 44,16 | 21,90 |
| VISAI OpenSpeech, Flash (CTC) | 337M | 17,36 | 7,36 | 5,69 | 6,21 | 10,83 | 21,74 | 48,49 | 22,80 |
| PoopeyASR-50M | 50,5M | 16,19 | 7,27 | 5,49 | 5,28 | 10,29 | 16,58 | 45,45 | 24,13 |
| Pathumma ASR RNNT 0.6B | 0,6B | 16,63 | 5,72 | 7,34 | 6,00 | 11,27 | 18,77 | 48,12 | 22,05 |
| Pathumma STT FastConformer | 114M | 18,91 | 6,13 | 7,97 | 7,73 | 13,04 | 21,97 | 53,63 | 24,49 |
| Typhoon Qwen-ASR 1.7B | 1,7B | 22,30 | 6,32 | 20,48 | 5,99 | 11,41 | 24,30 | 61,85 | 30,69 |
| Typhoon Whisper turbo | 809M | 23,45 | 7,90 | 20,23 | 6,38 | 12,12 | 25,19 | 66,50 | 32,14 |
| Lomasub-open | 166M | 23,53 | 8,66 | 18,74 | 5,50 | 11,62 | 25,72 | 76,03 | 30,38 |
| Typhoon Whisper large-v3 | 1,55B | 24,78 | 7,... (dato truncado en la informacion disponible) | | | | | | |

Los resultados de ingles y chino se presentan en la model card como graficos (imagen `assets/results.png`) y no como tablas con cifras en el texto proporcionado, por lo que no se reproducen valores numericos concretos para esos idiomas. El autor indica que las lineas base de ingles y chino son resultados publicados, salvo Chinda ASR Pro v2 y Qwen-Audio 3.1 ASR Flash (APIs comerciales), ejecutadas con su propio pipeline, y que la media de chino excluye FLEURS porque las lineas base publicadas no lo reportan.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 337M parametros en fp32, los pesos ocupan aproximadamente 1,35 GB; el consumo adicional depende del modo de decodificacion y de la longitud de las ventanas de audio.
- GPU recomendadas: no especificadas por el autor. El servidor de inferencia se ofrece en imagenes Docker para GPU (`Dockerfile.gpu`) y CPU (`Dockerfile.cpu`), sin lista de GPU validadas.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque el autor no publica requisitos minimos ni pruebas en tarjetas concretas.
- Opciones de despliegue: servidor de inferencia oficial de VISAI (`visai-ai/visai-openspeech-inference-server`) con Docker para CPU o GPU, sobre ONNX Runtime 1.20 o superior. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Indice CER tailandes | Licencia | Formato |
|---|---|---|---|---|---|
| VISAI OpenSpeech (Performance) | 337M | cualquier duracion, ventanas de hasta 30 s | 15,61 | CC BY-SA 4.0 | ONNX fp32 |
| Pathumma ASR RNNT 0.6B | 0,6B | no disponible | 16,63 | no disponible | no disponible |
| PoopeyASR-50M | 50,5M | no disponible | 16,19 | no disponible | no disponible |
| Typhoon Qwen-ASR 1.7B | 1,7B | no disponible | 22,30 | no disponible | no disponible |

En la tabla publicada por el autor, VISAI OpenSpeech obtiene el mejor indice CER ponderado en tailandes (15,61) con 337M de parametros, por delante de PoopeyASR-50M (16,19) y Pathumma ASR RNNT 0.6B (16,63), y muy por delante de Typhoon Qwen-ASR 1.7B (22,30), que tiene cinco veces mas parametros. PoopeyASR-50M supera a VISAI en el conjunto Meeting close (16,58 frente a 19,88). Los datos de licencia y formato de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es una vista previa de investigacion (research preview); el autor no garantiza estabilidad de API ni de comportamiento entre versiones.
- El rendimiento en reuniones con microfonos lejanos es notablemente peor que en condiciones cercanas (CER 43,14 en Meeting far frente a 19,88 en Meeting close en el modo Performance).
- La transcripcion se limita a tailandes, ingles y chino; no se documenta soporte para otras lenguas ni para cambios de idioma dentro de una misma ventana mas alla de la deteccion automatica.
- Los benchmarks publicados corresponden a decodificacion greedy sin modelo de lenguaje y a la exportacion fp32; no hay datos de cuantizaciones ni de aceleraciones adicionales.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez frente a ruido, acentos o audio telefónico.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones antes de integrarlo en productos comerciales cerrados.
- El modelo solo se distribuye en ONNX y depende del servidor de inferencia del autor para las funciones avanzadas (alineacion, word boost, modos de decodificacion); no hay pesos en safetensors ni GGUF.
- La alineacion de archivos largos esta limitada por el parametro de memoria `--align-max-mb` del servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VISAI-AI/visai-openspeech-offline-flash-preview
- Modelo de streaming: https://huggingface.co/VISAI-AI/visai-openspeech-streaming-flash-preview
- Servidor de inferencia (GitHub): https://github.com/visai-ai/visai-openspeech-inference-server
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.41102
- Referencia adicional citada en los tags (arXiv): https://arxiv.org/abs/2407.04051
- Leaderboard de ASR en tailandes: https://thai-asr-leaderboard.visai.ai
- Sitio del autor: https://visai.ai
