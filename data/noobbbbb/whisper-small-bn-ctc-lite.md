# Noobbbbb/whisper-small-bn-ctc-lite

## Resumen

whisper-small-bn-ctc-lite (v2.1) es un modelo de reconocimiento automatico del habla (ASR) para bengali (codigo `bn`), desarrollado por el usuario Noobbbbb a partir de un fine-tuning de `Noobbbbb/whisper-small-bn-ctc`. Su objetivo es ofrecer transcripcion offline de bangla en CPU y telefonos Android, sin GPU ni conexion a internet en tiempo de ejecucion, con un peso muy reducido: 56 MB en ONNX int8 y 93 MB en PyTorch fp16.

El modelo combina un encoder Whisper-small (46,5 millones de parametros) con una cabeza CTC en un unico pase y sin modelo de lenguaje externo. Ademas de texto, genera puntuacion bengali (`।`, `,`, `?`), marcas de tiempo de inicio y fin por palabra, segmentos de linea y ficheros `.srt` y `.json`, lo que lo hace adecuado para subtitulacion y segmentacion de datos.

Es relevante porque ocupa un nicho poco cubierto: ASR bengali de calidad razonable en dispositivos de recursos limitados. Segun las mediciones del autor, el modelo int8 corre unas 51 veces mas rapido que el tiempo real con 4 hilos de CPU (RTF 0,019) y obtiene un WER de 23,6 % y CER de 6,4 % en FLEURS `bn_in`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-small + cabeza CTC (un solo pase, sin modelo de lenguaje externo) |
| Parametros totales | 46,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper-small; valor no declarado en la model card) |
| Tipos de cuantizacion | int8 (ONNX Runtime) y fp16 (PyTorch) |
| Idiomas soportados | bengali (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8, 56 MB), PyTorch fp16 (93 MB), safetensors |
| Tamano del repositorio | 0,5 GB |
| Modelo base | Noobbbbb/whisper-small-bn-ctc (finetune) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `whisper-small` con decodificacion CTC. Se compone de un encoder que procesa el audio y una cabeza CTC que emite la secuencia de caracteres bengali en un solo pase, sin decodificador autoregresivo ni modelo de lenguaje externo. Esta forma reduce el coste computacional y el consumo de memoria frente a un Whisper completo con decoder, a costa de la precision de los modelos conformer mas grandes.

El autor indica que se entreno sobre los datasets `Sanjidh090/Lipi-Ghor-bn-882-SSTT` y `openslr/openslr`. La model card no detalla el numero de tokens, la composicion exacta del dataset ni el uso de RLHF o DPO, datos que figuran como no disponibles. Las versiones v2 y v2.1 mejoran respecto a v1 en WER y CER, y v2.1 anade marcas de tiempo por palabra, segmentacion en lineas y exportacion a `.srt` y `.json`. En precision completa (fp16), el modelo v2.1 alcanza un WER de 0,368 en las 15 grabaciones de Lipi-Ghor reservadas para evaluacion, frente a 0,438 en v2, y un WER de 0,196 en OpenSLR 53, frente a 0,294 en v2. Los datos de entrenamiento de los modelos comparados no fueron verificados por el autor.

## Capacidades

- Reconocimiento automatico del habla en bengali, con salida de texto con puntuacion bengali (`।`, `,`, `?`).
- Generacion de marcas de tiempo de inicio y fin por palabra y segmentos por linea.
- Exportacion directa a ficheros de subtitulos `.srt` y `.json`, util para transcribir audio largo y trocear datasets.
- Inferencia offline en CPU y en telefonos Android con ONNX Runtime; no requiere GPU ni red.
- Ejecucion en un unico pase con un fichero int8 de 56 MB, pensada para dispositivos con pocos recursos.
- No soporta tool calling, agentes, vision ni audio a traves de texto; las etiquetas think no estan presentes en la model card.

## Casos de uso

- Transcripcion offline en disponibilidad movil: aplicaciones Android que convierten notas de voz o reuniones en texto bengali sin conexion, usando el fichero ONNX int8 de 56 MB y ONNX Runtime en Termux o nativo; en un Snapdragon 680 con 4 hilos, 10 segundos de audio se procesan en 0,52 s (RTF 0,05-0,06).
- Subtitulacion automatica: generar `.srt` con tiempos por linea; segun el autor, en un video de YouTube de 2 min 17 s el error mediano es de 0,03 s al inicio de linea y 0,08 s al final, con el 90 % y el 93 % de las lineas dentro de 0,5 s respectivamente.
- Segmentacion de datasets de voz: cortar grabaciones largas en segmentos anotados con `.json` y marcas de tiempo por palabra, reduciendo el trabajo manual en la preparacion de corpus bengali.
- Atencion al cliente y toma de notas en call centers locales: transcripcion en CPU de conversaciones en bengali con puntuacion y tiempos; el modelo esta pensado para desplegarse en servidores sin GPU donde el coste por minuto de audio importa.
- Sistemas de accesibilidad: dictado y lectura de voz en aplicaciones de apoyo para usuarios bengaliparlantes en dispositivos de gama baja, con un modelo de 56 MB que cabe en el almacenamiento y la memoria disponibles.
- Procesado por lotes en servidores CPU: el RTF de 0,019 (unas 51 veces mas rapido que el tiempo real con 4 hilos) permite transcribir grandes volumenes de audio archivado en hardware commodity sin acelerador grafico.
- Diccionario o busqueda sobre audio grabado: indexacion de archivos historicos con transcripcion automatica y marcas de tiempo que permiten localizar fragmentos concretos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre FLEURS `bn_in` test, 300 clips:

| Metrica | Valor |
|---|---|
| WER (int8 ONNX, v2.1) | 23,6 % |
| CER (int8 ONNX, v2.1) | 6,4 % |

Comparativa del autor con otros modelos bengali, ejecutada con v2 sobre 200 clips de FLEURS `bn_in` y 200 clips de Common Voice 19, CPU de Kaggle con 4 hilos, un clip cada vez y sin modelo de lenguaje:

| Modelo | Parametros (M) | Fichero (MB) | RTF FLEURS | RAM pico (MB) | WER FLEURS | CER FLEURS | WER CV | CER CV | Puntuacion |
|---|---|---|---|---|---|---|---|---|---|
| Este modelo, v2 int8 | 46,5 | 56 | 0,019 | 922 | 0,269 | 0,083 | 0,208 | 0,047 | si |
| Este modelo, v2 fp16 | 46,5 | 93 | 0,028 | 1000 | 0,256 | 0,079 | 0,195 | 0,045 | si |
| hishab/titu_stt_bn_fastconformer | 115,6 | 463 | 0,070 | 2197 | 0,322 | 0,109 | 0,320 | 0,122 | no |
| Sanjidh090/moonshine-base-bn, greedy | 61,2 | 245 | 0,071 | 1245 | 0,348 | 0,142 | 0,480 | 0,230 | no |
| kazalbrur/Bangla-asr-fastconformer-116m-dialects | 115,6 | 463 | 0,073 | 2173 | 0,247 | 0,082 | 0,259 | 0,080 | no |
| Sanjidh090/moonshine-base-bn, 5 beams | 61,2 | 245 | 0,141 | 1438 | 0,344 | 0,137 | 0,463 | 0,223 | no |
| Este modelo, v1 int8 | 74,0 | 78 | 0,143 | 1243 | 0,385 | 0,114 | 0,361 | 0,096 | no |
| hishab/titu_stt_bn_conformer_large | 121,5 | 487 | 0,149 | 2519 | 0,179 | 0,055 | 0,108 | 0,020 | no |
| kazalbrur/bangla-asr-conformer-120m-dialects | 121,5 | 487 | 0,155 | 2383 | 0,185 | 0,055 | 0,110 | 0,024 | no |
| Este modelo, v1 fp16 | 74,0 | 148 | 0,164 | 1374 | 0,350 | 0,105 | 0,306 | 0,076 | no |

El autor advierte de que los resultados en Common Voice estan inflados: 212 de 300 frases de test de CV aparecian en sus clips de entrenamiento de Bengali.AI (5 como la misma grabacion), frente a 0 de FLEURS. Las mediciones comparativas se hicieron con v2 y no se repitieron para v2.1. En movil (vivo V2206, Snapdragon 680, Android 14, solo CPU, ONNX Runtime 1.32 en Termux) el int8 obtiene RTF de 0,16-0,19 con 1 hilo, 0,09-0,10 con 2 hilos y 0,05-0,06 con 4 hilos.

## Requisitos de hardware

- VRAM: no requiere GPU; ejecucion en CPU con ONNX Runtime. El pico de RAM medido por el autor en CPU de Kaggle fue de 922 MB con int8 (v2) y 1000 MB con fp16 (v2).
- GPU recomendadas: no aplica para el flujo de inferencia previsto; podria ejecutarse en GPU con PyTorch u ONNX Runtime, aunque el autor no publica datos en GPU.
- Dispositivos de consumo: cabe en CPU de escritorio y en telefonos Android; probado en Snapdragon 680 con 4 hilos y ONNX Runtime 1.32 en Termux.
- Opciones de despliegue: ONNX Runtime (fichero int8 de 56 MB), PyTorch fp16 (93 MB); no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, que son herramientas de LLM y no se aplican a este ASR.
- Latencia y throughput: RTF 0,019 con 4 hilos en CPU de Kaggle (unas 51 veces mas rapido que el tiempo real); en el movil de referencia, 0,52 s para 10 s de audio y 0,85 s para 15 s con 4 hilos.
- Precision de marcas de tiempo: error mediano de 0,03 s al inicio de linea y 0,08 s al final, con el 90 % y el 93 % de las lineas dentro de 0,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fichero | Rendimiento (FLEURS WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-bn-ctc-lite v2.1 (int8) | 46,5 M | 56 MB ONNX | 0,236 (v2.1, 300 clips) | Apache 2.0 | Hugging Face |
| kazalbrur/bangla-asr-conformer-120m-dialects | 121,5 M | 487 MB | 0,185 (v2, 200 clips) | no disponible | Hugging Face |
| hishab/titu_stt_bn_conformer_large | 121,5 M | 487 MB | 0,179 (v2, 200 clips) | no disponible | Hugging Face |
| hishab/titu_stt_bn_fastconformer | 115,6 M | 463 MB | 0,322 (v2, 200 clips) | no disponible | Hugging Face |
| Sanjidh090/moonshine-base-bn | 61,2 M | 245 MB | 0,348 (v2, 200 clips, greedy) | no disponible | Hugging Face |

La comparativa se basa en las ejecuciones del autor con v2; los modelos Conformer de 120 M tienen menor WER pero son de 4 a 9 veces mas grandes y de 3,6 a 8 veces mas lentos que el int8 de este modelo. Las mediciones de v2.1 no se repitieron frente a los otros modelos.

## Limitaciones y advertencias

- Solo soporta bengali (`bn`); no se declaran otros idiomas.
- Los resultados en Common Voice estan sesgados por solapamiento con el conjunto de entrenamiento (212 de 300 frases presentes); el propio autor recomienda confiar mas en FLEURS.
- Las metricas de v2.1 se eligieron tras observar los resultados de test, por lo que pueden ser algo optimistas segun el autor.
- No hay verificacion independiente de los benchmarks; las cifras son declaradas por el autor.
- La model card no publica tamano de ventana de audio, composicion exacta del dataset de entrenamiento ni detalles de regimen de entrenamiento (no disponibles).
- Las marcas de tiempo solo se validaron en un video de YouTube de 2 min 17 s y unicamente sobre palabras transcritas correctamente.
- La decodificacion CTC en un solo pase sin modelo de lenguaje puede ofrecer menor precision en habla ruidosa o acentos no representados frente a conformer mas grandes.
- La licencia Apache 2.0 permite uso comercial; las licencias de los modelos comparados no estan disponibles en la informacion proporcionada.
- El modelo no incorpora tool calling ni capacidades de agente; su uso en produccion queda limitado a transcripcion y segmentacion.

## Enlaces

- Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc-lite
- Modelo base: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc
- Dataset Lipi-Ghor: https://huggingface.co/datasets/Sanjidh090/Lipi-Ghor-bn-882-SSTT
- Dataset OpenSLR: https://huggingface.co/datasets/openslr/openslr
- Modelos comparados:
  - https://huggingface.co/hishab/titu_stt_bn_fastconformer
  - https://huggingface.co/hishab/titu_stt_bn_conformer_large
  - https://huggingface.co/Sanjidh090/moonshine-base-bn
  - https://huggingface.co/kazalbrur/Bangla-asr-fastconformer-116m-dialects
  - https://huggingface.co/kazalbrur/bangla-asr-conformer-120m-dialects
- Articulos referenciados (etiquetas arxiv): arxiv:2602.23070, arxiv:2305.09688, arxiv:2212.04356, arxiv:2205.12446
