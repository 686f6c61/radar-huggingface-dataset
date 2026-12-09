# strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed

## Resumen

Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed es una cuantizacion mixta Q3_K/Q2_K del modelo de reconocimiento automatico del habla (ASR) Haas-ja v1.0, desarrollado originalmente por Third Intelligence y convertido a formato GGUF para CrispASR por el usuario strangelab. El modelo realiza transcripcion de audio en japones y genera subtitulos SRT con marcas de tiempo, ejecutandose de forma local en macOS arm64 mediante la CLI de CrispASR. Con 615,9 millones de parametros y un peso de solo 295,1 MB, esta pensado para entornos con recursos limitados.

La relevancia de esta ficha radica en que es una cuantizacion agresiva que reduce un 23,6% el tamano respecto al Q4_K estandar manteniendo una calidad de transcripcion muy cercana, segun las mediciones del autor sobre emisiones de radio y lecturas de LibriVox. Esto lo hace atractivo para pipelines de subtitulado local en japones donde el espacio en disco y la velocidad de carga importan, aunque la precision medida empeora ligeramente en clips cortos y conversaciones con solapamiento de hablantes.

No se realizo ningun entrenamiento: es exclusivamente una conversion de pesos con reglas de precision especificas de la arquitectura. El modelo base es la conversion F16 de cstr del modelo original de Third Intelligence, y la licencia resultante es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR tipo Parakeet, segun el backend de CrispASR) |
| Parametros totales | 615.896.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K mixta con Q2_K en 48 matrices feed-forward de las capas 4 a 15 del encoder |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original, mas alla de que CrispASR lo ejecuta con el backend `parakeet`. El dato disponible es que se trata de un modelo ASR de 615,9 millones de parametros, con un encoder por capas que incluye al menos 16 capas (la cuantizacion afecta a las capas 4 a 15). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta version concreta no implica entrenamiento alguno. El autor aplico el cuantizador publicado de CrispASR, que respeta reglas de precision especificas de la arquitectura, con una sobrescritura que asigna Q2_K a las 48 matrices feed-forward (`ff1.linear1`, `ff1.linear2`, `ff2.linear1`, `ff2.linear2`) de las capas 4 a 15 del encoder, manteniendo Q3_K en el resto. El resultado es un unico fichero GGUF de 295,1 MB con SHA-256 `f498cf80e0a7dc1efc1457daeb859a6495ec19c956f85093150a60107ca78732`.

## Capacidades

- Transcripcion de audio en japones a texto.
- Generacion de subtitulos SRT con marcas de tiempo ordenadas, de duracion positiva y dentro de rango.
- Emision de texto vacio en segmentos de silencio aislados (verificado con un clip de ocho segundos).
- Ejecucion local en macOS arm64 mediante la CLI de CrispASR (version 0.8.57, probada tambien con 0.8.56).
- Soporte de entrada de audio por fichero WAV y salida a SRT mediante las opciones `-osrt` y `-of`.
- Carga del modelo desde Hugging Face (`--hf-repo`) o desde ruta local (`-m /path/to/model.gguf`).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio de entrada mas alla del propio ASR ni modo de razonamiento.

## Casos de uso

- Subtitulado local de emisiones de radio en japones: el modelo fue evaluado sobre una emision de siete minutos de FM Amagasaki y otra de seis minutos de J-WAVE, generando SRT con marcas de tiempo validas, lo que lo hace adecuado para archivos de audio hablado continuo.
- Transcripcion de audiolibros y lecturas largas: en dos lecturas ininterrumpidas de LibriVox produjo cues SRT correctas, util para digitalizar contenido hablado sin cortes.
- Pipeline de subtitulado en macOS arm64 con recursos limitados: con 295,1 MB de pesos y el backend parakeet de CrispASR, cabe en equipos Apple Silicon sin GPU dedicada y permite procesar audio de forma totalmente offline.
- Archivado y busqueda de contenido en japones: al generar texto transcrito, se puede indexar audio de entrevistas o programas para busqueda posterior.
- Prototipado de ASR japones en entornos con poco espacio en disco: la reduccion del 23,6% frente a Q4_K facilita distribuir el modelo en contenedores o repositorios pequenos.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de bajar a Q2_K en capas feed-forward del encoder frente a Q4_K o Q8_0 en tareas de ASR japones.
- Generacion de subtitulos para clips cortos de lectura o actuacion: en 48 clips de lectura y actuacion obtuvo 78 ediciones de caracteres frente a 76 de Q4_K, un coste de calidad bajo para un ahorro de tamano considerable.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Las ediciones de caracteres incluyen inserciones, eliminaciones y sustituciones tras normalizacion Unicode y eliminacion de puntuacion y espacios.

| Evaluacion | Caracteres de referencia | Ediciones Q4_K estandar | Ediciones Q3/Q2 mixta |
|---|---:|---:|---:|
| 48 clips japoneses de lectura y actuacion | 1.809 | 76 | 78 |
| 48 clips adicionales de lectura y actuacion | 1.844 | 70 | 73 |
| Dos lecturas ininterrumpidas de LibriVox | 1.109 | 186 | 194 |
| Una emision de siete minutos de FM Amagasaki | 2.540 | 217 | 201 |
| Una emision de seis minutos de J-WAVE | 2.266 | 154 | 163 |
| Dos conversaciones continuas de IngCrowd en CrispASR 0.8.57 | 1.969 | 565 | 558 |

En el extracto de J-WAVE, el Q8_0 estandar produjo 159 ediciones. Las tres ejecuciones de J-WAVE pasaron las comprobaciones de temporizacion SRT. No se midio la precision frente a limites de subtitulo editados manualmente, y el rendimiento en bandas sonoras de anime queda sin medir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero GGUF ocupa 295,1 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el autor probo la CLI publicada para macOS arm64; no se documentan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, dado el tamano del fichero, aunque no se aportan mediciones de VRAM en GPU dedicada.
- Opciones de despliegue: CLI de CrispASR 0.8.57 (y 0.8.56) con backend `parakeet`; tambien se puede cargar con `-m` desde ruta local. WhisperJAV v1.10.3 rechazo este checkpoint compacto tanto como repositorio de Hub como fichero GGUF local, por lo que no es compatible con su validador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Haas-ja-v1.0-CrispASR Q3/Q2 mixta (este) | 615,9 M | No disponible | GGUF | Apache 2.0 | 295,1 MB; 78 ediciones en 48 clips |
| Haas-ja-v1.0 CrispASR Q4_K estandar | No disponible | No disponible | GGUF | Apache 2.0 | Referencia de comparacion; 76 ediciones en 48 clips |
| Haas-ja-v1.0 CrispASR Q8_0 estandar | No disponible | No disponible | GGUF | Apache 2.0 | 159 ediciones en el extracto de J-WAVE |
| Haas-ja-v1.0 F16 (cstr) | No disponible | No disponible | GGUF | Apache 2.0 | Conversion F16 base de la que deriva esta cuantizacion |

No se dispone de datos de otros modelos ASR japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues.
- La precision empeora ligeramente frente a Q4_K en clips cortos y lecturas (78 frente a 76, 73 frente a 70 y 194 frente a 186 ediciones), aunque mejora en las dos emisiones de radio evaluadas.
- El rendimiento en bandas sonoras de anime no se ha medido.
- En conversaciones con posible solapamiento de hablantes (IngCrowd) el numero de ediciones es alto (558 frente a 565 de Q4_K), lo que indica menor fiabilidad en audio conversacional complejo.
- No se midio la precision frente a limites de subtitulo editados manualmente; las comprobaciones de temporizacion solo verifican orden, duracion positiva y rango.
- WhisperJAV v1.10.3 rechaza este checkpoint; hay que usar la CLI independiente de CrispASR.
- Las entradas Haas estandar de Subtitle Edit usan otros ficheros; este paquete es especifico para la CLI de CrispASR.
- No se realizo entrenamiento; cualquier sesgo del modelo original de Third Intelligence se hereda sin modificacion.
- Riesgo de alucinacion en audio con ruido o silencios no verificado mas alla de un unico clip de ocho segundos.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribucion a Third Intelligence y a cstr.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Modelo base GGUF de cstr: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Modelo original de Third Intelligence: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- CrispASR 0.8.57: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.57
- Resolutor de modelos de WhisperJAV: https://github.com/meizhong986/WhisperJAV/blob/78748ca0910e7869df3022b193001fc03fd9af37/whisperjav/crispasr/manifest.py#L361
- Kokoro Speech Dataset 1.3: https://github.com/kaiidams/Kokoro-Speech-Dataset/releases/tag/1.3
- Datos de Amagasaki (Koniwa): https://github.com/koniwa/koniwa/tree/e2a6b4ff74e36805a7721342af210b4bf5b989e0/data/amagasaki
- Repositorio Koniwa (J-WAVE): https://github.com/koniwa/koniwa/tree/e2a6b4ff74e36805a7721342af210b4bf5b989e0
- Dataset Japanese themed dialogue (IngCrowd): https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
