# Tiendat88/EraX-WoW-Turbo-V1.0-mlx-8bit

## Resumen

EraX-WoW-Turbo-V1.0-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de reconocimiento automatico del habla (ASR) en vietnamita erax-ai/EraX-WoW-Turbo-V1.0, realizada por la comunidad (usuario Tiendat88) y no por el autor original. Su proposito es ejecutar transcripcion de audio en vietnamita sobre Mac con chip Apple Silicon mediante la libreria mlx-whisper, reduciendo el peso del repositorio a 864 MB frente a los 1,61 GB de la version MLX sin cuantizar.

El modelo base pertenece a la familia Whisper, por lo que se trata de una arquitectura encoder-decoder de transformer orientada a tareas de speech-to-text. Esta variante mantiene las capas Linear y Embedding cuantizadas en 8 bits con `group_size=64` y el resto de componentes en 16 bits, lo que permite una inferencia local con un pico de memoria medido de 1,7 GB sin apenas perdida de precision respecto a la version de 16 bits.

Su relevancia practica es doble: por un lado, ofrece una via sencilla de ASR vietnamita en hardware de consumo Apple sin GPU dedicada; por otro, publica mediciones reproducibles de WER con intervalos de confianza, lo que permite decidir entre las versiones de 8 y 4 bits segun las restricciones de memoria del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX, `group_size=64`; Linear y Embedding cuantizados, resto en 16 bits). Existe tambien version 4 bits publicada por el mismo autor |
| Idiomas soportados | vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | MLX (libreria `mlx`); tamano de repo 0,9 GB (864 MB) |

## Arquitectura y entrenamiento

La model card de esta variante no documenta detalles de entrenamiento: no indica numero de tokens, composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO. El modelo base es erax-ai/EraX-WoW-Turbo-V1.0, de arquitectura Whisper y especializado en reconocimiento de voz en vietnamita; para informacion sobre datos de entrenamiento y citas, la card remite al repositorio original de erax-ai.

La innovacion tecnica de esta conversion es la cuantizacion selectiva: se cuantizan a 8 bits las capas Linear y Embedding con `group_size=64`, mientras el resto del modelo permanece en 16 bits. Esta estrategia conserva la practica totalidad de la precision (diferencia de WER no significativa frente a 16 bits) con una reduccion de peso de aproximadamente el 46 % y del pico de memoria de 2,5 GB a 1,7 GB.

## Capacidades

- Reconocimiento automatico del habla en vietnamita, con traduccion de audio a texto.
- Transcripcion sin marcas de tiempo (`without_timestamps=True` en la configuracion de referencia), aunque la interfaz de mlx-whisper expone la opcion de timestamps.
- Ejecucion nativa en Apple Silicon mediante la libreria `mlx-whisper` (requiere `ffmpeg` para la carga de audio).
- Soporte de audio en ficheros como MP3 (ejemplo de la card) a traves del pipeline de ffmpeg.
- Control del idioma mediante el parametro `language="vi"`.
- No dispone de tool calling, function calling, capacidades de vision ni modo de razonamiento extendido documentados.
- Capacidad multilingue limitada al vietnamita segun los metadatos del repositorio.

## Casos de uso

- Transcripcion de reuniones y notas de voz en vietnamita en equipos Mac: el modelo se integra con mlx-whisper en un script local y convierte ficheros de audio en texto sin necesidad de GPU dedicada, con 1,7 GB de pico de memoria.
- Subtitulado de contenido en vietnamita: la interfaz de mlx-whisper permite generar transcripciones que, combinadas con un paso de segmentacion, alimentan flujos de subtitulado para videos, ejecutandose en un portatil Apple Silicon.
- Procesamiento por lotes de archivos de audio archivisticos en vietnamita: con 864 MB de pesos y un pico de 1,7 GB, el modelo cabe en memoria junto con el resto de herramientas del sistema y puede procesar colecciones de clips cortos en un solo equipo.
- Transcripcion de entrevistas o encuestas cualitativas: el WER medido de 8,22 % en FLEURS vi y 13,89 % en Common Voice 17 vi lo hace adecuado para audios de lectura y voz espontanea con un posterior paso de revision humana.
- Prototipado de aplicaciones de dictado local en vietnamita para desarrolladores: la API de `mlx_whisper.transcribe` acepta un repositorio de Hugging Face directamente, lo que permite integrar el modelo en una app de escritorio en un solo comando.
- Investigacion comparativa sobre cuantizacion de ASR: la publicacion de WER y de intervalos de confianza paired bootstrap entre 16, 8 y 4 bits convierte este repositorio en una referencia practica para estudiar el impacto de la cuantizacion en tareas de habla.

## Benchmarks y rendimiento

WER (%) sobre 300 clips aleatorios por conjunto de test; menor es mejor. Metodo: decodificacion greedy (`temperature=0`), `language="vi"`, `without_timestamps=True`, minusculas, sin puntuacion y unificacion de colocacion de marcas tonales; las diferencias de formato numerico cuentan como errores.

| Version | Tamano | FLEURS vi | Common Voice 17 vi | Pico de memoria |
|---|---|---|---|---|
| Original (PyTorch) | no disponible | 7,52 | 13,39 | no disponible |
| 16 bits (MLX sin cuantizar) | 1,61 GB | 8,20 | 13,80 | 2,5 GB |
| 8 bits (esta version) | 864 MB | 8,22 | 13,89 | 1,7 GB |
| 4 bits | 463 MB | 9,23 | 15,19 | 1,3 GB |

Diferencia de WER frente a 16 bits con intervalo de confianza del 95 % (paired bootstrap):

| Version | FLEURS vi | Common Voice 17 vi |
|---|---|---|
| 8 bits | -0,09 a +0,11 | -0,14 a +0,36 |
| 4 bits | +0,50 a +1,66 | +0,05 a +3,26 |

El intervalo del 8 bits cruza cero en ambos conjuntos, por lo que la perdida de precision frente a 16 bits no es estadisticamente significativa en estas mediciones.

## Requisitos de hardware

- Pico de memoria medido para esta version: 1,7 GB (frente a 2,5 GB en 16 bits y 1,3 GB en 4 bits).
- Hardware objetivo: Mac con chip Apple Silicon, ya que la libreria `mlx-whisper` requiere el framework MLX de Apple.
- No se han documentado requisitos para GPU NVIDIA, AMD o CPU x86; el formato MLX no es directamente desplegable en esas plataformas.
- Cabe con holgura en cualquier Mac con Apple Silicon dado el pico de 1,7 GB, incluso en configuraciones de 8 GB de memoria unificada.
- Opciones de despliegue documentadas: unicamente `mlx-whisper` (instalable con `pip install mlx-whisper`, requiere `ffmpeg`). No se menciona soporte para vLLM, llama.cpp, TGI ni Ollama, que no cargan el formato MLX de Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS vi / CV17 vi | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EraX-WoW-Turbo-V1.0-mlx-8bit | no disponible | no disponible | 8,22 / 13,89 | 864 MB | MIT | MLX (Apple Silicon) |
| EraX-WoW-Turbo-V1.0-mlx-16bit | no disponible | no disponible | 8,20 / 13,80 | 1,61 GB | MIT | MLX (Apple Silicon) |
| EraX-WoW-Turbo-V1.0-mlx-4bit | no disponible | no disponible | 9,23 / 15,19 | 463 MB | MIT | MLX (Apple Silicon) |
| erax-ai/EraX-WoW-Turbo-V1.0 (original) | no disponible | no disponible | 7,52 / 13,39 | no disponible | MIT | PyTorch |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor de la conversion; no se dispone de datos de otros modelos ASR en vietnamita en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion comunitaria: la card indica explicitamente que no esta afiliada a erax-ai; para soporte o informacion de entrenamiento hay que remitirse al modelo original.
- No evaluado con audio largo, ruidoso, con hablantes solapados ni grabaciones telefonicas, por lo que el rendimiento fuera de condiciones limpias es desconocido.
- Idioma unico: los metadatos declaran solo vietnamita; el comportamiento en otros idiomas no esta documentado.
- WER con Common Voice 17 (13,89 %) es sensiblemente peor que en FLEURS (8,22 %), lo que sugiere mayor dificultad en audio espontaneo.
- Las diferencias de formato numerico (cifras frente a palabras) cuentan como errores en la evaluacion, lo que puede sobreestimar el WER en textos con cifras.
- Dependencia de plataforma: al estar en formato MLX, solo es utilizable en Apple Silicon mediante `mlx-whisper`; no es portatil a otros runtimes sin conversion.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos sin voz o con ruido; no se han publicado mediciones especificas para esta variante.
- Licencia MIT heredada del modelo original: permite uso comercial, pero conviene verificar los terminos del repositorio base.
- En produccion conviene fijar `language="vi"` y `condition_on_previous_text=False` como en la configuracion de referencia para reproducir las metricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/EraX-WoW-Turbo-V1.0-mlx-8bit
- Modelo base: https://huggingface.co/erax-ai/EraX-WoW-Turbo-V1.0
- Variante 4 bits: https://huggingface.co/Tiendat88/EraX-WoW-Turbo-V1.0-mlx-4bit
- Libreria mlx-whisper: https://pypi.org/project/mlx-whisper/
