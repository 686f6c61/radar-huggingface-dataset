# wysie/parakeet-tdt-0.6b-singlish-v2-mlx

## Resumen

Parakeet-TDT-0.6B Singlish v2 (MLX) es una conversion a formato MLX del modelo de reconocimiento automatico del habla Scrya/parakeet-tdt-0.6b-singlish-v2, publicado por el usuario wysie. El modelo original de Scrya es un ajuste fino de NVIDIA Parakeet-TDT-0.6B-v3 sobre 1.386 horas de ingles de Singapur conversacional procedente del National Speech Corpus de IMDA, con enfasis en grabaciones de salas de reunion. Esta version traslada los pesos a MLX para ejecutar transcripcion en Apple Silicon (Macs), manteniendo los pesos en FP32 sin cuantizacion ni entrenamiento adicional.

El modelo resuelve la transcripcion de Singlish (ingles de Singapur) con puntuacion, una variante linguistica poco cubierta por modelos ASR genericos. La arquitectura es Parakeet-TDT (transducer con decodificacion token-and-duration), con unos 627 millones de parametros totales segun los metadatos del Hub y un tamano de repositorio de 2,5 GB. Su relevancia radica en que permite ejecutar localmente en hardware Apple una tarea de ASR especializada que de otro modo requeriria infraestructura GPU NVIDIA con NeMo.

La licencia es CC BY 4.0, la misma del modelo base y del ajuste fino, lo que permite uso comercial con atribucion. No se han publicado resultados de benchmarks especificos para esta conversion MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (transducer token-and-duration) |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (sin cuantizacion); BF16 por defecto en el runtime |
| Idiomas soportados | en (ingles de Singapur / Singlish) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX), con configuracion NeMo exportada a JSON |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Parakeet-TDT-0.6B-v3, una arquitectura transducer con decodificacion token-and-duration (TDT) en la que el decodificador predice simultaneamente el token y su duracion, lo que reduce el numero de pasos de decodificacion frente a un transducer clasico. Scrya ajusto finamente este modelo sobre 1.386 horas de ingles conversacional de Singapur del National Speech Corpus de IMDA, centrandose en habla de reunion, y el resultado produce ingles con puntuacion.

La conversion realizada por wysie no modifica los pesos: reorganiza los pesos de convolucion para MLX, mapea los parametros de la LSTM, combina los dos vectores de sesgo de cada capa y exporta la configuracion de NeMo como JSON. Se conserva el limite de tres tokens por frame impuesto por Scrya para reducir frases repetidas. Los pesos permanecen en FP32, sin cuantizacion ni entrenamiento adicional. El detalle sobre RLHF/DPO o composicion exacta del dataset de entrenamiento no esta disponible en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) de ingles de Singapur (Singlish) conversacional.
- Transcripcion con puntuacion en ingles.
- Enfoque especifico en audio de salas de reunion.
- Ejecucion local en Apple Silicon mediante la libreria MLX y la herramienta parakeet-mlx.
- Soporte de precision FP32 (opcion `--fp32`) y BF16 por defecto del runtime.
- Salida en formato de texto (`--output-format txt`).

## Casos de uso

- Transcripcion de reuniones en Singapur: el modelo esta ajustado sobre habla de reunion del National Speech Corpus y genera ingles con puntuacion, por lo que es adecuado para actas y notas de reuniones con acento local en Macs de oficina.
- Procesado local y privado de audio sensible: al ejecutarse en Apple Silicon sin enviar audio a la nube, encaja en flujos donde los datos no pueden salir del dispositivo.
- Generacion de subtitulos o transcripciones de contenido en Singlish: util para medios, podcasts y formacion grabada con hablantes de Singapur.
- Analisis de llamadas de atencion al cliente: permite transcribir conversaciones en ingles local para extraccion posterior de insights o control de calidad.
- Prototipado rapido de pipelines ASR en desarrollo: la instalacion con `uvx` y `parakeet-mlx` permite lanzar transcripciones desde linea de comandos sin infraestructura GPU.
- Transcripcion de archivos largos por lotes: puede integrarse en scripts que procesen multiples archivos WAV y generen `.txt` en el directorio de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la conversion MLX solo se probo con una muestra de habla sintetica corta y que los resultados de precision publicados corresponden a mediciones de Scrya sobre el modelo fuente, sin una tasa de error de palabras (WER) propia para esta conversion.

## Requisitos de hardware

- Disenado para Apple Silicon (Macs) mediante MLX; no esta pensado para GPUs NVIDIA en esta conversion.
- El primer uso descarga aproximadamente 2,51 GB de pesos (FP32).
- VRAM/unified memory estimada: no disponible de forma explicita; los pesos en FP32 ocupan del orden de 2,5 GB, mas overhead del runtime.
- Con `--fp32` usa precision completa; omitiendolo se usa BF16 por defecto, con menor huella de memoria.
- Opciones de despliegue: parakeet-mlx (version 0.8.2 en el ejemplo), con FFmpeg y uv instalados. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI para esta conversion MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wysie/parakeet-tdt-0.6b-singlish-v2-mlx (este) | 627.052.166 | no disponible | no disponible (sin WER propio) | CC BY 4.0 | Hugging Face, MLX |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | no disponible | no disponible | resultados publicados por Scrya (WER no detallado aqui) | CC BY 4.0 | Hugging Face, checkpoint NeMo |
| nvidia/parakeet-tdt-0.6b-v3 | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face, NeMo |

## Limitaciones y advertencias

- Puede omitir o reconocer erroneamente palabras cuando los hablantes cambian a mandarin, malayo u otros idiomas; el modelo esta orientado a ingles.
- Los resultados de precision publicados corresponden al modelo fuente de Scrya, no a esta conversion MLX, que carece de benchmark WER propio.
- Solo ha sido probado con una muestra sintetica corta en la version MLX, por lo que el comportamiento en produccion no esta validado de forma exhaustiva.
- Licencia CC BY 4.0: permite uso comercial pero exige atribucion a Scrya, NVIDIA y wysie segun corresponda.
- Depende de Apple Silicon y MLX; no es directamente desplegable en GPUs NVIDIA sin volver al checkpoint NeMo original.
- No se dispone de informacion sobre sesgos del modelo en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/wysie/parakeet-tdt-0.6b-singlish-v2-mlx
- Modelo base (ajuste fino): https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Checkpoint NeMo: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2/blob/c1cedd072ec7fdfbf43a5ac838e2fd9f3ed14b8f/nemo/parakeet-tdt-0.6b-singlish-v2.nemo
- Repositorio parakeet-mlx: https://github.com/senstella/parakeet-mlx
- Metodo de conversion: https://gist.github.com/senstella/77178bb5d6ec67bf8c54705a5f490bed
- National Speech Corpus (IMDA): https://www.imda.gov.sg/about-imda/emerging-technologies-and-research/artificial-intelligence/national-speech-corpus
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- FFmpeg: https://ffmpeg.org/
- uv: https://docs.astral.sh/uv/
