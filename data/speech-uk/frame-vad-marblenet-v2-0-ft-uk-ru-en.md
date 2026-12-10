# speech-uk/frame-vad-marblenet-v2.0-ft-uk-ru-en

## Resumen

Frame VAD MarbleNet v2.0 fine-tuned para ucraniano, ruso e inglés es un detector de actividad de voz (VAD) derivado de nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0. Lo desarrolla el usuario speech-uk y resuelve la detección de voz a nivel de trama: emite una probabilidad de habla cada 20 ms sobre audio de 16 kHz. Su relevancia radica en que mejora el ranking de tramas (AUROC) del modelo base en todos los conjuntos de prueba y reduce notablemente las falsas alarmas sobre música y ruido, aunque no es una mejora estricta en todos los escenarios.

El modelo es extremadamente ligero: 91,4K parámetros, lo que permite inferencia en CPU sin GPU y despliegue en tiempo real. Se ha ajustado durante 4 épocas sobre 100 horas de habla de YouTube en ucraniano, ruso e inglés, más música y ruido de MUSAN. Se distribuye en tres formatos equivalentes (NumPy, ONNX y PyTorch) con diferencias máximas de 1e-7 entre ellos.

Es relevante ahora para pipelines de ASR multilingües en lenguas eslavas orientales, segmentación de audio en producción y preprocesado de datasets, especialmente en entornos con recursos limitados donde un VAD ligero y preciso marca la diferencia. No obstante, el propio autor advierte que en habla leída de banda telefónica pierde más voz que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarbleNet (CNN ligera para VAD por tramas) |
| Parametros totales | 91,4K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en streaming por tramas de 20 ms) |
| Tipos de cuantizacion | no disponible (modelo ya de muy baja precision computacional; exportado a ONNX y NumPy) |
| Idiomas soportados | ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | .npz (NumPy), .onnx (ONNX Runtime), .pt (PyTorch) |

## Arquitectura y entrenamiento

MarbleNet es una red convolucional ligera disenada para clasificacion de voz trama a trama. El modelo consume caracteristicas log-mel de NeMo: 16 kHz, ventana Hann de 25 ms, salto de 10 ms, FFT de 512 puntos, 80 bandas mel, pre-enfasis 0.97 y sin normalizacion. La salida es una probabilidad de habla por cada 20 ms. La version NumPy tiene el BatchNorm plegado en las convoluciones.

El ajuste fino se realizo durante 4 epocas (de 15 planificadas, seleccionando el mejor checkpoint en validacion) con SGD, lr 0.001, momentum 0.9, weight decay 0.001 y batch de 64 x 8 s. Los datos de habla provienen de YODAS v3.1 (99,5 h: 33 h por idioma), con clips de subtitulos validados por un reconocedor independiente y sus marcas de tiempo. Los datos de no-habla son MUSAN: 27 h de musica sin voz y 5,7 h de ruido, mezclados bajo el habla a 0-20 dB SNR con probabilidad 0.6. La aumentacion incluye ganancia, ruido blanco, SpecAugment (receta de NeMo) y un canal telefonico simulado (300-3400 Hz, μ-law de 8 bits) con probabilidad 0.2.

## Capacidades

- Deteccion de actividad de voz a nivel de trama con resolucion de 20 ms.
- Generacion de probabilidad de habla continua por trama, apta para umbralizado y post-procesado.
- Segmentacion de audio en intervalos de habla mediante umbrales de onset/offset (por defecto 0.3).
- Funcionamiento multilingue en ucraniano, ruso e ingles, incluyendo mezclas y cambios de idioma.
- Robustez frente a musica sin voz y ruido ambiental (falsas alarmas reducidas al 0,57% del tiempo en MUSAN).
- Inferencia en CPU pura (NumPy) o con ONNX Runtime, sin necesidad de GPU.
- Compatible con audio de banda telefonica (300-3400 Hz) gracias a la aumentacion de canal simulado.
- No soporta tool calling, agentes, vision ni generacion de texto: es un modelo puramente acustico de clasificacion binaria por trama.

## Casos de uso

- Preprocesado de pipelines ASR multilingues: el modelo segmenta el audio antes de pasarlo a un reconocedor, eliminando silencios y musica para reducir coste computacional y errores de transcripcion en ucraniano, ruso e ingles.
- Deteccion de turnos de palabra en sistemas de diarizacion: las probabilidades por trama permiten construir segmentos de habla con umbrales de onset/offset y alimentar un motor de diarizacion con fronteras mas limpias.
- Filtrado de datasets de entrenamiento: al procesar grandes volumenes de audio de YouTube o archivos, el VAD descarta fragmentos sin voz y reduce el ruido de etiquetado en corpus multilingues.
- Telefonia y centros de contacto: el ajuste con canal telefonico simulado lo hace adecuado para detectar voz en grabaciones de 8 kHz remuestreadas, con menor tasa de falsas alarmas que el modelo base en ese dominio.
- Vigilancia de audio y deteccion de presencia de voz en dispositivos embebidos: sus 91,4K parametros y la exportacion ONNX permiten ejecucion en tiempo real en CPU de bajo consumo.
- Segmentacion para subtitulado automatico: la resolucion de 20 ms y el post-procesado con padding de 0,2 s facilitan la alineacion de subtitulos con los intervalos de habla detectados.
- Moderacion y analisis de contenido: identificar si un clip contiene voz humana antes de aplicar modelos mas costosos de transcripcion o clasificacion.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de la model card. El error de deteccion se calcula como (voz perdida + falsas alarmas) / duracion de habla, tras el post-procesado de NeMo con umbrales 0,3, padding 0,2 s y duraciones minimas 0,2 s.

| Conjunto de prueba | AUROC v2.0 | AUROC este modelo | Error deteccion v2.0 | Error deteccion este modelo |
|---|---:|---:|---:|---:|
| validacion (uk/ru/en + MUSAN, 5 h) | 0,988 | 0,992 | 5,9% | 3,2% |
| YODAS, 35 videos, 3 h | 0,928 | 0,935 | 15,8% | 16,5% |
| YODAS, telefono | 0,908 | 0,920 | 20,2% | 18,3% |
| FLEURS, 30 grabaciones, 2,5 h | 0,962 | 0,969 | 2,1% | 1,8% |
| FLEURS, telefono | 0,948 | 0,954 | 4,8% | 5,7% |

Falsas alarmas sobre MUSAN retenido (1,9 h sin voz): 1,48% del tiempo para v2.0 frente a 0,57% para este modelo. En FLEURS por canal telefonico este modelo pierde un 4,8% de voz frente al 2,9% de v2.0.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo cabe en memoria RAM (menos de 1 MB de pesos) y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime o PyTorch sirve, incluidas GTX 1050, RTX 3060, RTX 4090, A100 o H100, pero no aportan ventaja significativa.
- Cabe en cualquier GPU consumer y en dispositivos embebidos (Raspberry Pi, moviles, microcontroladores con suficiente RAM).
- Opciones de despliegue: NumPy puro (.npz), ONNX Runtime (.onnx), PyTorch (.pt). No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por el tamano del modelo se espera inferencia en tiempo real o superior en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Idiomas | Licencia | AUROC (validacion) |
|---|---|---|---|---|---|
| speech-uk/frame-vad-marblenet-v2.0-ft-uk-ru-en | 91,4K | 20 ms por trama | uk, ru, en | NVIDIA Open Model License | 0,992 |
| nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0 | 91,4K | 20 ms por trama | multilingue | NVIDIA Open Model License | 0,988 |
| Silero VAD | no disponible en la informacion | no disponible | multilingue | MIT (segun conocimiento general, no verificado en esta busqueda) | no disponible |
| WebRTC VAD | no disponible | 10/20/30 ms | independiente del idioma | BSD (segun conocimiento general, no verificado) | no disponible |

La comparacion con Silero VAD y WebRTC VAD no dispone de datos de benchmark en la informacion proporcionada; se incluyen como alternativas de la misma categoria (VAD ligero) pero sin cifras verificadas.

## Limitaciones y advertencias

- No es una mejora estricta sobre v2.0: en YODAS (3 h) el error de deteccion sube de 15,8% a 16,5%, y en FLEURS telefonico de 4,8% a 5,7%. El autor recomienda revisar las cifras antes de sustituir el modelo base.
- En habla leida de banda telefonica pierde mas voz que v2.0 (4,8% frente a 2,9% en FLEURS telefonico), lo que puede afectar a transcripciones en ese dominio.
- Las etiquetas de evaluacion en YODAS y FLEURS provienen de un reconocedor CTC, por lo que la voz no transcrita se cuenta como falsa alarma; esto puede inflar el error reportado.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse con audio de YouTube, puede heredar sesgos de dominio (calidad de grabacion, acentos, tipos de contenido).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede clasificar erroneamente musica con voz o ruido vocal como habla.
- Limitaciones de idioma: solo se ha ajustado para ucraniano, ruso e ingles; su comportamiento en otras lenguas no esta garantizado.
- Restricciones de licencia: NVIDIA Open Model License; es necesario revisar los terminos para uso comercial y redistribucion, ya que la licencia no es permisiva como MIT o Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0.0 GB, lo que sugiere que los archivos pueden no estar disponibles o el repo acaba de crearse.
- Para produccion, conviene validar el umbral de onset/offset (0,3 por defecto) en el dominio concreto, ya que el rendimiento varia entre musica, ruido y telefonia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speech-uk/frame-vad-marblenet-v2.0-ft-uk-ru-en
- Modelo base: https://huggingface.co/nvidia/Frame_VAD_Multilingual_MarbleNet_v2.0
- Space de demostracion: https://huggingface.co/spaces/speech-uk/vad-marblenet
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- MUSAN: https://www.openslr.org/17/
- Repositorio de codigo de entrenamiento y exportacion: incluido en el repositorio del Space (carpeta `training/`)
