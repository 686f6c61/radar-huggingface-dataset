# tellivar/Nemotron-3-Diarization-OpenVINO

## Resumen

Nemotron 3 Diarization en OpenVINO es una conversión del modelo de diarización de hablantes de NVIDIA (`nvidia/Nemotron-3-Diarization`) a grafos de OpenVINO en precisión de 16 bits, publicada por Tellivar. El modelo identifica qué hablante interviene en cada tramo de una grabación de audio ("quién habla y cuándo"), con capacidad de distinguir hasta ocho personas y de detectar solapamientos en los que dos hablantes intervienen a la vez. La conversión elimina la dependencia de PyTorch y de una GPU NVIDIA: el grafo se ejecuta con OpenVINO y NumPy sobre CPU o GPU integrada, con un repositorio de 0,2 GB y un grafo de 199 MB.

La relevancia de esta versión radica en la portabilidad: Tellivar informa de que diez minutos de una reunión real se procesan en 5 a 8 segundos sobre un Intel Core i7-1355U con gráficos Iris Xe, y de que las decisiones de segmentación coinciden con las de la implementación de referencia de NVIDIA en `transformers` (96.000 de 96.000 decisiones idénticas en una prueba de dos minutos sobre CPU). La interfaz es un único script de Python (`nemotron_diarization.py`) que lee WAV mono a 16 kHz y devuelve turnos con inicio, fin, etiqueta de hablante y puntuación de confianza.

La licencia es dual: el código de conversión es Apache 2.0 y los pesos conservan la licencia OpenMDW 1.1 de NVIDIA. El modelo no es un producto de NVIDIA ni cuenta con su soporte. La información disponible no detalla idiomas soportados ni la arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `nvidia/Nemotron-3-Diarization`, convertido a grafos OpenVINO en precisión de 16 bits) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el modelo procesa el audio en bloques de 27 segundos a la vez |
| Tipos de cuantizacion | FP16 (16-bit); no se publican otros formatos de cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | codigo: Apache 2.0; pesos: NVIDIA OpenMDW License Agreement 1.1 |
| Formato de pesos | grafos OpenVINO; script Python (`nemotron_diarization.py`) y NumPy y OpenVINO como dependencias |

Datos adicionales del repositorio: tamano 0,2 GB, grafo de 199 MB, pipeline declarado `voice-activity-detection`, libreria `openvino`, modelo base `nvidia/Nemotron-3-Diarization`, relacion `quantized`, region `us`, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura interna del modelo base (tipo de red, numero de parametros, datos de entrenamiento, composicion del dataset, uso de RLHF o DPO) ni sobre el proceso de entrenamiento de imagenes OpenVINO. Lo que si describe la model card es el mecanismo de inferencia:

- El grafo esta definido en aproximadamente cincuenta lineas y tiene una **longitud fija**: se eligio asi porque las GPU compilan cada nueva longitud, lo que anade segundos de arranque.
- El modelo lee **27 segundos de audio a la vez** y, junto a ese bloque, recibe los momentos mas informativos de cada hablante vistos hasta el momento y los ultimos tres segundos. Esa memoria de contexto se implementa en NumPy.
- El espectrograma se calcula **en bloques de cinco minutos**, de modo que grabaciones de horas caben en un PC pequeño.
- La salida es una lista de turnos con tiempo de inicio, tiempo de fin, etiqueta de hablante (`speaker_N`) y una puntuacion de confianza (por ejemplo `286.57 288.69 speaker_0 0.99`).
- La entrada admitida es un WAV de 16 kHz, mono, 16 bits.

## Capacidades

- Diarizacion de hablantes: separa hasta **ocho personas** en una grabacion.
- Deteccion de intervenciones solapadas: senala tramos donde dos personas hablan al mismo tiempo.
- Segmentacion temporal con marcas de inicio y fin y puntuacion de confianza por tramo.
- Procesamiento por lotes sobre archivos completos, con soporte para grabaciones de varias horas gracias al calculo del espectro en bloques de cinco minutos.
- Inferencia sin PyTorch, con OpenVINO y NumPy, sobre CPU o GPU integrada (seleccion automatica del dispositivo disponible).
- API de programacion en Python: `diarizer()` y `read_wav()`, con iteracion sobre turnos.
- Script de linea de comandos (`python nemotron_diarization.py meeting.wav`).
- Script de verificacion frente a la implementacion de NVIDIA en `transformers` (`check_against_nvidia.py`).

## Casos de uso

- **Actas de reuniones en equipos sin GPU NVIDIA**: el modelo procesa grabaciones completas en minutos sobre portatiles con CPU o graficos integrados; diez minutos de reunion en 5-8 segundos en un i7-1355U, lo que permite generar actas con hablante atribuido sin salir del equipo.
- **Transcripcion con atribucion de hablante**: combinado con un ASR que produzca marcas temporales, los turnos del diarizador permiten etiquetar cada frase transcrita con `speaker_N` y separar deliberaciones multipersona.
- **Edicion de video y podcast**: generacion automatica de archivos de subtitulos o pistas por hablante a partir del WAV extraido con `ffmpeg -ar 16000 -ac 1 -c:a pcm_s16le`, con sobrecoste de tiempo minimo.
- **Analisis de entrevistas y grupos focales**: contar cuantas personas intervienen y cuanto habla cada una, con marcas de confianza para descartar tramos dudosos.
- **Cumplimiento y privacidad de datos**: el procesamiento local sobre CPU o graficos integrados evita enviar audio de reuniones a servicios externos, lo que encaja con entornos con requisitos de residencia de datos.
- **Investigacion en procesamiento de voz**: validacion de pipelines propios frente a la referencia de NVIDIA mediante `check_against_nvidia.py`, sin instalar el stack completo de `transformers`.
- **Analisis de audio archivado en lotes**: el calculo del espectro en bloques de cinco minutos permite procesar fondos historicos de grabaciones de varias horas en un PC.
- **Deteccion de solapamientos en reuniones**: los tramos donde dos personas hablan a la vez se identifican explicitamente, util en analisis de dinamica de grupos.

## Benchmarks y rendimiento

Evaluacion sobre seis reuniones de cuatro personas del corpus AMI (un microfono en la mesa, diez minutos de cada reunion, conteo por fotograma de 10 ms, incluidos solapamientos y sin margen de collar):

| Reunion | Personas detectadas | Confusion entre hablantes | Omisiones | Falsos | Errores totales |
|---|---|---|---|---|---|
| 1 | 4 de 4 | 1,1 % | 23,9 % | 1,3 % | 26,2 % |
| 2 | 3 de 4 | 0,5 % | 35,6 % | 0,5 % | 36,5 % |
| 3 | 4 de 4 | 0,4 % | 17,0 % | 0,6 % | 17,9 % |
| 4 | 4 de 4 | 1,5 % | 21,0 % | 0,8 % | 23,2 % |
| 5 | 4 de 4 | 0,1 % | 22,2 % | 0,5 % | 22,8 % |
| 6 | 4 de 4 | 1,7 % | 12,7 % | 3,8 % | 18,2 % |

Metricas de rendimiento y fidelidad publicadas por el autor:

| Prueba | Resultado |
|---|---|
| Diez minutos de reunion sobre GPU integrada (Iris Xe) | 5 a 8 segundos |
| Coincidencia con la implementacion de NVIDIA en `transformers` sobre CPU (prueba de dos minutos) | 96.000 de 96.000 decisiones identicas; probabilidades con diferencia maxima de 0,00002 (hasta 0,1 en el ultimo tramo con relleno de 80 ms) |
| Coincidencia sobre GPU integrada con precision de 16 bits | misma decision en el 99,96 % de los fotogramas de 10 ms y hablantes |
| Arranque inicial sobre GPU integrada | aproximadamente 20 segundos, solo la primera vez (se cachea) |
| Hardware de la medicion | Intel Core i7-1355U con graficos Iris Xe, sin GPU NVIDIA, 31 de diciembre de 2026 |

No se publican resultados de benchmarks estandar (DER con collar, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- **Almacenamiento**: repositorio de 0,2 GB; grafo de 199 MB en precision de 16 bits.
- **GPU NVIDIA**: no es necesaria; el modelo esta disenado para equipos sin tarjeta NVIDIA.
- **Aceleradores compatibles**: GPU integrada (se cita Intel Iris Xe) y CPU. El codigo elige la GPU grafica cuando existe y, si no, el procesador.
- **Equipo de referencia**: Intel Core i7-1355U con graficos Iris Xe: de 5 a 8 segundos para diez minutos de audio.
- **Cabe en PC de consumo**: si, incluidos portatiles ultraligeros de gama actual con graficos integrados.
- **Memoria**: el autor indica que el modelo cabe en un PC pequeno; no se publica una cifra de RAM o VRAM.
- **Despliegue**: tiempo de ejecucion OpenVINO; dependencias `pip install openvino numpy`; sin PyTorch; script Python y CLI.
- **Latencia**: no hay procesamiento en tiempo real; solo funciona sobre grabaciones completas.
- **Arranque**: unos 20 segundos la primera vez en GPU grafica (compilacion y cache del grafo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de proceso | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron 3 Diarization (OpenVINO, este) | no disponible (grafo 199 MB) | bloques de 27 s, grabacion completa | Apache 2.0 (codigo) + OpenMDW 1.1 (pesos) | Hugging Face; script unico con OpenVINO y NumPy |
| nvidia/Nemotron-3-Diarization (original) | no disponible | no disponible en la informacion | OpenMDW 1.1 | Hugging Face; requiere `transformers` y PyTorch |
| Errores en seis reuniones AMI | Confusion 0,1-1,7 %; omisiones 12,7-35,6 % | — | — | Medido por el autor |

No se han encontrado en la informacion proporcionada otros modelos comparables (por ejemplo, sistemas basados en pyannote o WhisperX) con datos cuantitativos que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- **Solo grabaciones completas**: la model card indica explicitamente que no soporta microfono en directo.
- **Alta tasa de omisiones**: entre 12,7 % y 35,6 % de fotogramas omitidos en las reuniones AMI evaluadas; el autor lo atribuye a habla baja lejos del microfono y a palabras bajo otra voz.
- **Sensibilidad al microfono**: con un solo microfono en la mesa los errores de omision suben; un microfono mas cercano a las personas mejora el resultado.
- **Deteccion incompleta de hablantes**: en una de las seis reuniones solo se detectaron 3 de 4 personas.
- **Idiomas**: no se especifica que idiomas cubre ni si el rendimiento varia por idioma.
- **Sesgos y alucinacion**: no se publica informacion sobre sesgos; al ser un modelo de segmentacion, el riesgo principal es de atribucion incorrecta de hablante y de tramos omitidos, no de generacion de texto.
- **Contexto y precision**: precision fija de 16 bits en el grafo; no se ofrecen variantes int8 ni FP32.
- **Restriccion de longitud**: el grafo usa longitudes fijas; no admite entrada de longitud arbitraria sin recompilacion.
- **Licencia de pesos**: OpenMDW 1.1 impone condiciones sobre el uso de los pesos; el codigo de conversion es Apache 2.0, pero la redistribucion de pesos debe revisarse conforme a OpenMDW 1.1.
- **Soporte**: la conversion la realiza Tellivar y no es un producto de NVIDIA ni cuenta con su soporte.
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento de la consulta; publicado y actualizado el mismo dia (1 de enero de 2027).
- **Validez de la medicion**: todos los numeros de rendimiento y fidelidad proceden del autor de la model card, con un unico equipo de prueba y sin replicacion externa documentada; los scripts `check_against_nvidia.py` y la evaluacion AMI permiten verificarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tellivar/Nemotron-3-Diarization-OpenVINO
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Corpus AMI: https://groups.inf.ed.ac.uk/ami/corpus/
- Tellivar: https://tellivarai.com
