# Xylolabs/whisper-medium-Tenstorrent-Tensix

## Resumen

whisper-medium-Tenstorrent-Tensix es una version cuantizada de openai/whisper-medium (769 millones de parametros) empaquetada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix, en concreto chips Blackhole. El modelo mantiene la tarea original de reconocimiento automatico del habla (ASR) y traduccion de voz de Whisper, pero adapta los pesos al formato nativo de tiles de Tensix: proyecciones lineales del encoder y decoder en `bfloat8_b` (block floating point de 8 bits) y embeddings, convoluciones y normalizaciones en `bf16`.

El paquete ocupa 831,5 MB en el formato `bfp8-packed/`, frente a los aproximadamente 1,5 GB del checkpoint original en fp16, y se ejecuta mediante las herramientas `tensix-runner` y `tensix-kernels` del autor sobre TT-NN 0.83.0. Es relevante ahora porque demuestra inferencia de un modelo ASR de tamano medio sobre hardware NPU alternativo a GPU, con metricas publicadas de rendimiento en tiempo real (RTF) y consumo energetico en un chip Blackhole p300c.

Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent, publicado con licencia MIT heredada del modelo base. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue actualizado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), pesos empaquetados como tiles Tensix |
| Parametros totales | 769 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se indica longitud de contexto en la informacion) |
| Tipos de cuantizacion | Block floating point `bfloat8_b` en lineales de encoder/decoder; `bf16` en embeddings, convoluciones y normalizaciones |
| Idiomas soportados | no disponible en la ficha; Whisper es multilingue (el ejemplo de ejecucion usa `--language en`) |
| Licencia | MIT |
| Formato de pesos | Tiles Tensix empaquetados (`bfp8-packed/`), safetensors en el repo |
| Tamano del repo | 0,9 GB (paquete `bfp8-packed/` de 831,5 MB) |
| Hardware objetivo | Tenstorrent Blackhole (probado en p300c, TT-QuietBox 2) |
| Runtime | tensix-runner + tensix-kernels sobre TT-NN 0.83.0 |

## Arquitectura y entrenamiento

El modelo base es Whisper medium, un transformer encoder-decoder de tipo secuencia-a-secuencia entrenado por OpenAI sobre 680.000 horas de audio etiquetado mediante supervision debil a gran escala, segun el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356). Los modelos multilingues de Whisper se entrenaron tanto para reconocimiento (transcribir en el mismo idioma del audio) como para traduccion de voz (transcribir en otro idioma).

La modificacion de Xylolabs no cambia la arquitectura: reempaqueta los pesos para el formato de tiles de Tensix y aplica cuantizacion en bloque. Las proyecciones lineales del encoder y del decoder se almacenan en `bfloat8_b`, mientras que los embeddings de tokens (con pesos atados), las convoluciones y las capas de normalizacion permanecen en `bf16`. El paquete se ejecuta con kernels trazados (`--trace --kernels`) en `tensix-runner`, lo que segun la model card produce coincidencia exacta de tokens entre ejecucion eager y trazada. No se documentan datos de entrenamiento adicionales ni procesos de RLHF o DPO; el trabajo es exclusivamente de cuantizacion y empaquetado.

## Capacidades

- Reconocimiento automatico del habla (ASR) en el idioma del audio, con decodificacion greedy verificada en ingles.
- Traduccion de voz a otro idioma, heredada de los checkpoints multilingues de Whisper.
- Procesamiento de audio en ventanas de 30 s convertidas a espectrogramas log-Mel mediante el preprocesador de Whisper.
- Ejecucion en NPU Tenstorrent Blackhole con kernels trazados y bajo consumo energetico (44 W medidos en un p300c).
- No se documentan capacidades de tool calling, agentes, vision ni audio nativo adicional; es un modelo exclusivamente ASR/traduccion de voz.
- Soporte multilingue no detallado en la informacion disponible; el ejemplo proporcionado usa ingles.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo real: el modelo alcanza un RTF de 0,0468 en ventana caliente de 30 s sobre un chip Blackhole, lo que permite transcribir audio mas rapido que el tiempo real con un unico chip y 44 W de consumo.
- Procesamiento por lotes de archivos de audio en servidores con aceleradores Tenstorrent: en 40 clips de LibriSpeech test-clean (362 s de audio) el tiempo total fue de 25,59 s (RTF 0,0707), adecuado para pipelines offline de transcripcion masiva.
- Despliegue en entornos con restricciones termicas o de energia: el consumo medido de 44 W por chip frente a GPUs de consumo alto lo hace apto para equipos compactos como TT-QuietBox 2.
- Subtitulado y generacion de transcripciones en aplicaciones de accesibilidad: la licencia MIT y la herencia de Whisper medium permiten integrarlo en productos comerciales sin restricciones de uso.
- Traduccion de voz en flujos multilingues: al derivar de Whisper medium multilingue, puede transcribir audio en un idioma y generar texto en otro, aunque el rendimiento multilingue no se ha publicado para el paquete cuantizado.
- Evaluacion e investigacion en hardware NPU abierto: el paquete y las herramientas `tensix-runner` y `tensix-kernels` permiten reproducir la medicion de WER (1,80 % en LibriSpeech test-clean) y comparar cuantizacion `bfloat8_b` frente a `bf16` en la misma plataforma.
- Integracion en pipelines de analisis de audio en ingles con requisitos de precision: el WER medido de 1,80 % en LibriSpeech test-clean con decodificacion greedy es competitivo con Whisper medium en precision fp16, aunque solo se reporta ese conjunto.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| RTF ventana caliente de 30 s | 0,0468 | 1 chip Blackhole p300c, 1,403 s para 94 tokens, limites 180 W de placa |
| RTF en 40 clips LibriSpeech test-clean | 0,0707 | 362,0 s de audio procesados en 25,59 s, greedy, ingles |
| WER LibriSpeech test-clean | 1,80 % | 945 palabras, greedy, ingles |
| Consumo energetico | 44,0 W | Medido en p300c |
| Coincidencia de tokens eager vs trazado | Exacta | 94 tokens en ventana de 30 s |

Entorno de medicion: TT-NN 0.83.0, `tensix-runner` fuente del 2026-12-16 y `tensix-kernels` fuente del 2026-12-14. No se publican comparativas con el modelo base sin cuantizar ni con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete `bfp8-packed/` ocupa 831,5 MB, por lo que cabe holgadamente en la memoria de un chip Blackhole; no se especifica la VRAM equivalente en GPU.
- Hardware objetivo: Tenstorrent Blackhole, probado en un chip p300c dentro de un TT-QuietBox 2 con limite de placa de 180 W.
- No se documenta soporte para GPUs de consumo (RTX 4090, etc.) ni para Wormhole en esta ficha; los pesos estan empaquetados para Tensix y dependen de kernels especificos.
- Despliegue: `tensix-runner` con el subcomando `transcribe`, usando `--trace --kernels /path/to/tensix-kernels`; descarga del paquete con `hf download`.
- No se indican opciones de despliegue en vLLM, llama.cpp, Ollama o TGI; son formatos y runtimes de GPU/CPU que no corresponden al empaquetado Tensix.
- Latencia y rendimiento: 1,403 s para 30 s de audio en ventana caliente y 25,59 s para 362 s de audio en lote de 40 clips, con 44 W de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-Tenstorrent-Tensix (este) | 769 M | Ventanas de 30 s | WER 1,80 % en LibriSpeech test-clean; RTF 0,0468 en 1 chip Blackhole | MIT | Hugging Face, pesos Tensix |
| openai/whisper-medium | 769 M | Ventanas de 30 s | No disponible en la informacion proporcionada | MIT | Hugging Face, pesos originales |
| openai/whisper-small | 244 M | Ventanas de 30 s | No disponible en la informacion proporcionada | MIT | Hugging Face |
| openai/whisper-large-v2 | 1550 M | Ventanas de 30 s | No disponible en la informacion proporcionada | MIT | Hugging Face |

La comparativa se limita a la familia Whisper porque no se han proporcionado datos de modelos ASR alternativos (por ejemplo, wav2vec2 o Conformer) en la informacion disponible.

## Limitaciones y advertencias

- Solo se han publicado resultados de WER en ingles (LibriSpeech test-clean con decodificacion greedy); el rendimiento multilingue del paquete cuantizado no esta documentado.
- El paquete esta ligado al hardware y al runtime: requiere Tenstorrent Blackhole, `tensix-runner` y `tensix-kernels` con TT-NN 0.83.0; no es un checkpoint generico cargable en transformers sin conversion.
- La cuantizacion `bfloat8_b` en lineales puede introducir degradacion frente al modelo original en dominios con ruido o acentos; no se aportan datos de ese escenario.
- Riesgo de alucinacion textual propio de Whisper en audio de baja calidad, silencios o musica; la cuantizacion no mitiga este comportamiento y no se reportan evaluaciones especificas.
- No se detallan sesgos demograficos o linguisticos del paquete; los del modelo base Whisper son aplicables.
- Proyecto comunitario con 0 descargas y 0 likes en el momento de la consulta y creado el 16 de diciembre de 2026; el soporte y el mantenimiento dependen de un unico autor (Xylolabs) y las versiones de kernels referenciadas son de hace pocos dias.
- La licencia MIT se hereda del modelo base; los cambios deben atribuirse segun el archivo NOTICE del repositorio.
- Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.; el proyecto no cuenta con su respaldo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-medium
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/whisper-medium-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Documentacion de WhisperProcessor en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
