# strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed

## Resumen

Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed es una cuantizacion mixta Q3_K/Q2_K del modelo de reconocimiento automatico del habla (ASR) Haas-ja v1.0, desarrollado originalmente por Third Intelligence y convertido a formato GGUF para el motor CrispASR por el usuario strangelab. El modelo realiza transcripcion de audio en japones y genera subtitulos SRT con marcas de tiempo, ejecutandose de forma local sin necesidad de conexion a servicios en la nube.

La relevancia de esta version concreta esta en su tamano: 295,1 MB, un 23,6 % menos que la cuantizacion Q4_K estandar, lo que permite desplegar ASR japones en equipos con recursos limitados, incluidos portatiles Apple Silicon. La model card reporta que la precision se mantiene en un rango comparable a Q4_K en las pruebas realizadas, con variaciones segun el tipo de grabacion.

El modelo cuenta con 615.896.096 parametros y esta empaquetado exclusivamente para el CLI de CrispASR en macOS arm64; no es compatible con otros runners GGUF como llama.cpp u Ollama, ya que la arquitectura subyacente es un encoder ASR, no un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ASR (arquitectura tipo parakeet, backend `parakeet` en CrispASR) |
| Parametros totales | 615.896.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K mixta con Q2_K en 48 matrices feed-forward de las capas 4 a 15 del encoder |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ggml) |
| Tamano del repositorio | 0,3 GB |
| Tamano del checkpoint | 295,1 MB |
| SHA-256 | f498cf80e0a7dc1efc1457daeb859a6495ec19c956f85093150a60107ca78732 |

## Arquitectura y entrenamiento

El modelo base Haas-ja v1.0 fue desarrollado por Third Intelligence y convertido a F16 GGUF por cstr; strangelab aplico despues el cuantizador oficial de CrispASR, que conserva reglas de precision especificas de la arquitectura. No se realizo ningun entrenamiento adicional: se trata exclusivamente de una cuantizacion.

La innovacion tecnica de esta exportacion es la estrategia de cuantizacion mixta. Mediante una anulacion de tipo tensor (`--tensor-type`), se asignan 48 matrices feed-forward (`ff1` y `ff2`, proyecciones `linear1` y `linear2`) de las capas 4 a 15 del encoder a Q2_K, mientras el resto del modelo permanece en Q3_K. Esto reduce el peso en un 23,6 % respecto a Q4_K manteniendo un numero de ediciones de caracteres similar en las pruebas publicadas. El comando exacto de cuantizacion esta documentado en la model card.

## Capacidades

- Transcripcion de audio en japones a texto (speech-to-text).
- Generacion de subtitulos SRT con marcas de tiempo ordenadas, de duracion positiva y dentro de rango.
- Procesamiento local sin conexion a red.
- Manejo de audio de distintas fuentes: retransmisiones de radio, lecturas de LibriVox, conversaciones espontaneas y clips leidos o actuados.
- Emision de texto vacio en segmentos de silencio aislados (comprobado en una prueba de 8 segundos).
- Salida JSON interna del motor con la que se pueden verificar las marcas de tiempo.
- No soporta tool calling, agentes, vision ni audio de entrada distinto de la transcripcion; es un modelo ASR puro.

## Casos de uso

- Subtitulado de retransmisiones de radio japonesas: el modelo transcribe directamente audio de emisoras como FM Amagasaki o J-WAVE y genera un SRT listo para publicar; en las pruebas fue ligeramente mejor que Q4_K en la emision de FM Amagasaki (201 ediciones frente a 217).
- Generacion de subtitulos para podcasts y entrevistas: con sesiones de conversacion continua (probado con IngCrowd, sesiones 04 y 05), produce cues SRT ordenadas y de duracion valida, adecuadas para publicacion en plataformas de video.
- Archivado y busqueda de contenido audiovisual: al transcribir localmente, permite indexar audio japones sin enviar datos a terceros, util en entornos con requisitos de privacidad.
- Despliegue en portatiles Apple Silicon: con 295,1 MB y el CLI de CrispASR para macOS arm64, se puede ejecutar en equipos de gama consumer sin GPU dedicada.
- Preproduccion de subtitulos para doblaje o traduccion: el SRT generado sirve como base editable para flujos de traduccion posteriores.
- Transcripcion de material de lectura (audiolibros, LibriVox): util para generar texto de referencia o para evaluar la calidad de la transcripcion en dominios concretos, aunque en este dominio la cuantizacion mixta pierde algo de precision frente a Q4_K (194 frente a 186 ediciones).
- Procesamiento por lotes en pipelines locales: al ser un binario CLI, se puede integrar en scripts de automatizacion que recorran directorios de audio y generen subtitulos de forma desatendida.

## Benchmarks y rendimiento

Los datos de la model card miden ediciones de caracteres (inserciones, borrados y sustituciones tras normalizacion Unicode y eliminacion de puntuacion y espacios); menos es mejor.

| Evaluacion | Caracteres de referencia | Ediciones Q4_K estandar | Ediciones Q3/Q2 mixta |
|---|---:|---:|---:|
| 48 clips japoneses leidos y actuados | 1.809 | 76 | 78 |
| 48 clips adicionales leidos y actuados | 1.844 | 70 | 73 |
| Dos lecturas de LibriVox sin interrupcion | 1.109 | 186 | 194 |
| Emision de FM Amagasaki (7 min) | 2.540 | 217 | 201 |
| Emision de J-WAVE (6 min) | 2.266 | 154 | 163 |
| Dos conversaciones IngCrowd (CrispASR 0.8.57) | 1.969 | 565 | 558 |

En la emision de J-WAVE, el Q8_0 estandar realizo 159 ediciones. Las tres ejecuciones de J-WAVE pasaron las comprobaciones de temporizacion SRT. No se midio la precision frente a fronteras de subtitulos editadas manualmente, ni el rendimiento en bandas sonoras de anime.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 295,1 MB en disco; el consumo en memoria es bajo y cabe en cualquier equipo que ejecute el CLI de CrispASR, aunque la cifra exacta de VRAM no esta publicada.
- GPU recomendadas: no se especifican; el entorno probado es macOS arm64 (Apple Silicon) con el CLI oficial.
- Cabe en GPU consumer: si, por el reducido tamano del modelo; no se documentan requisitos minimos de GPU.
- Opciones de despliegue: exclusivamente el CLI de CrispASR (version 0.8.57 recomendada, probado tambien con 0.8.56) mediante `--backend parakeet`, `--hf-repo` o `-m /path/to/model.gguf`. No es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed (este) | 615.896.096 | no disponible | GGUF (295,1 MB) | Apache 2.0 | Hugging Face, CLI CrispASR |
| Haas-ja-v1.0-GGUF (Q4_K estandar, cstr) | mismo modelo base | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Haas-ja-v1.0 original (Third Intelligence) | mismo modelo base | no disponible | no disponible | Apache 2.0 | Hugging Face |
| WhisperJAV v1.10.3 (con modelos Haas F16/Q8 listados) | no disponible | no disponible | varios | no disponible | GitHub |

La comparativa se limita a variantes del mismo modelo base y al ecosistema WhisperJAV, que usa los pesos Haas en formato F16 o Q8. No se dispone de datos de modelos ASR japoneses alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- La precision varia notablemente segun la fuente: en conversaciones espontaneas el numero de ediciones es alto (565-558 sobre 1.969 caracteres), muy superior al de clips leidos.
- En LibriVox y en clips leidos, la cuantizacion mixta pierde ligeramente frente a Q4_K; no es una mejora universal.
- No se ha medido el rendimiento en bandas sonoras de anime ni en dominios con musica o solapamiento de voces.
- Las dos conversaciones IngCrowd pueden contener hablantes solapados, lo que afecta a la calidad de la transcripcion.
- El validador de WhisperJAV v1.10.3 rechaza este checkpoint tanto como repositorio de Hub como archivo GGUF local; solo funciona con el CLI independiente de CrispASR.
- No es compatible con runners GGUF genericos; el uso esta restringido al ecosistema CrispASR.
- No se midio la precision frente a fronteras de subtitulos editadas por humanos, por lo que la calidad del SRT como subtitulo final no esta validada.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion a Third Intelligence, cstr y strangelab.
- Riesgo de alucinacion en segmentos de silencio o ruido: aunque la prueba de 8 segundos de silencio devolvio texto vacio, no se documenta el comportamiento en silencios mas largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Modelo base en Hugging Face: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Modelo original de Third Intelligence: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Repositorio CrispASR: https://github.com/CrispStrobe/CrispASR
- Release CrispASR 0.8.57: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.57
- Resolutor de modelos de WhisperJAV: https://github.com/meizhong986/WhisperJAV/blob/78748ca0910e7869df3022b193001fc03fd9af37/whisperjav/crispasr/manifest.py#L361
- Dataset Kokoro Speech Dataset 1.3: https://github.com/kaiidams/Kokoro-Speech-Dataset/releases/tag/1.3
- Datos de Amagasaki (Koniwa): https://github.com/koniwa/koniwa/tree/e2a6b4ff74e36805a7721342af210b4bf5b989e0/data/amagasaki
- Repositorio Koniwa: https://github.com/koniwa/koniwa/tree/e2a6b4ff74e36805a7721342af210b4bf5b989e0
- Dataset Japanese themed dialogue (IngCrowd): https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
