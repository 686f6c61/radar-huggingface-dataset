# ozankaraali/qitv-asr-tr-conformer

## Resumen

QiTV ASR Turkish Conformer es un modelo de reconocimiento automatico del habla (ASR) en turco disenado especificamente para subtitulado en directo sobre CPU y sin conexion. Lo desarrolla ozankaraali como parte del proyecto QiTV, una aplicacion de subtitulos con IA en el dispositivo, y deriva del modelo ingles de NVIDIA `stt_en_fastconformer_hybrid_large_streaming_multi`, sobre el que se ha realizado un ajuste fino con aproximadamente 7.700 horas de habla turca, mayoritariamente conversacional.

Tecnicamente es un FastConformer cache-aware en configuracion hibrida transducer + CTC, con 115 millones de parametros y una ventana de look-ahead de 1.040 ms en los ficheros ONNX publicados. Su rasgo diferencial es el enfoque en habla espontanea de ficcion televisiva: segun el autor, obtiene un 16,5 % de WER en su conjunto Drama A frente al 19,2-26,2 % de otros cuatro modelos abiertos de turco comparados, y tambien va por delante en letras cantadas, aunque pierde frente a alternativas como mihu-v2 en habla leida y noticias.

El modelo es relevante ahora porque demuestra un caso de uso practico de ASR streaming cuantizado a int8 que corre en CPU de consumo, con licencia CC BY 4.0 para uso comercial, pesos NeMo y ONNX publicos y scripts de entrenamiento y evaluacion abiertos. Es, por tanto, una pieza util para quien necesite subtitulado offline en turco en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware hibrido transducer + CTC (NeMo) |
| Parametros totales | 115 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo streaming; look-ahead configurable de 0, 80, 480 o 1.040 ms en NeMo, fijado a 1.040 ms en ONNX) |
| Tipos de cuantizacion | int8 (ficheros ONNX publicados); pesos NeMo en precision original |
| Idiomas soportados | turco (tr) unicamente |
| Licencia | CC BY 4.0 |
| Formato de pesos | NeMo (`.nemo`, 460 MB) y ONNX int8 (encoder, decoder, joiner; 137 MB + 4 MB + 1 MB) |
| Vocabulario | SentencePiece unigram de 1.024 piezas, con mayusculas y puntuacion |
| Entrada de audio | 16 kHz mono, muestras en [-1, 1] |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura FastConformer de NVIDIA en su variante cache-aware streaming, que combina un encoder convolucional-aumentado con atencion por bloques y cache de estados para permitir inferencia incremental. Sobre ese encoder se monta una cabeza hibrida: un transducer (encoder, predictor y joiner) y una cabeza CTC auxiliar, lo que facilita el entrenamiento y permite decodificacion greedy o modified beam search. El modelo base es `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi`, de 115 M de parametros, originalmente entrenado en ingles.

El ajuste fino se realizo sobre aproximadamente 7.700 horas de habla turca, con predominio de habla conversacional, segun indica el autor. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). El vocabulario se reconstruyo como SentencePiece unigram de 1.024 piezas con mayusculas y puntuacion, y el modelo produce numeros escritos en palabras (por ejemplo, "on yedi" en lugar de "17"), con un conversor aparte en el repositorio de scripts para mostrarlos como digitos. La decodificacion en sherpa-onnx requiere `normalize_samples=False`, ya que el encoder espera la escala de caracteristicas propia de NeMo.

## Capacidades

- Reconocimiento de habla en turco en modo streaming: emite texto mientras la persona habla, con look-ahead de 1.040 ms en los ficheros ONNX.
- Reconocimiento de habla espontanea y dialogada, con buen rendimiento declarado en ficcion televisiva y letras de canciones.
- Texto con mayusculas y puntuacion, apto para subtitulos.
- Numeros escritos en palabras; el repositorio de scripts incluye el conversor a digitos que usa QiTV.
- Transcripcion literal de tacos tal como se pronuncian.
- Inferencia offline en CPU con los ficheros ONNX int8, sin enviar audio a ningun servidor.
- Compatibilidad con NeMo (transcripcion greedy por defecto) y con sherpa-onnx (modified beam search, `max_active_paths=4`, `blank_penalty=0.5`).
- No soporta ingles ni otros idiomas; no se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Subtitulado en directo de television y video bajo demanda en turco: el modelo emite palabras mientras se habla, con look-ahead de 1.040 ms, lo que permite generar subtitulos casi sincronizados en un reproductor o receptor sin conexion.
- Accesibilidad para personas sordas o con discapacidad auditiva: al correr en CPU int8 en el dispositivo del espectador, se pueden ofrecer subtitulos sin coste por minuto ni dependencia de un servicio en la nube.
- Aplicaciones de aprendizaje de turco: la salida con mayusculas, puntuacion y numeros en palabras facilita la lectura a estudiantes, y el texto puede convertirse a digitos con el conversor incluido.
- Transcripcion de archivos de ficcion y entretenimiento: el modelo esta ajustado especificamente para dialogo de series y letras cantadas, por lo que es adecuado para catalogar o indexar contenido de television.
- Despliegue en dispositivos de bajos recursos: los 137 MB del encoder int8 mas decoder y joiner caben en equipos modestos y permiten integracion en aplicaciones de escritorio o embedded mediante sherpa-onnx.
- Prototipado e investigacion en ASR turco: al publicarse pesos NeMo, ONNX y scripts de entrenamiento y evaluacion, sirve como base para ajuste fino con datos propios o para reducir el modelo.
- Generacion de borradores de transcripcion para postproduccion: la salida literal, incluidos tacos, reduce la correccion manual en contenido de entretenimiento.

## Benchmarks y rendimiento

Los datos publicados por el autor se expresan como tasa de error de palabras (WER) y comparan con otros modelos abiertos de turco. La informacion disponible solo incluye parcialmente la tabla; se recogen los datos explicitamente citados.

| Conjunto | Modelo | WER |
|---|---|---|
| Drama A (ficcion TV) | qitv-asr-tr-conformer | 16,5 % |
| Drama A (ficcion TV) | mihu-v2 | 19,2 % - 26,2 % (rango de los cuatro modelos comparados) |
| Drama A (ficcion TV) | zipformer-asr-turkish-v1 | dentro del rango 19,2-26,2 % |
| Drama A (ficcion TV) | ufakzeka-kulak | dentro del rango 19,2-26,2 % |
| Drama A (ficcion TV) | balbal-v2 | dentro del rango 19,2-26,2 % |

Segun el autor, el modelo tambien supera a los cuatro modelos citados en letras cantadas, mientras que en habla leida (FLEURS, Common Voice), telediarios y charlas de YouTube los mejores modelos abiertos de turco van por delante, con mihu-v2 como el mas preciso en cada uno de esos conjuntos. No se han publicado en la informacion disponible resultados numericos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo principal; el modelo esta pensado para CPU. Los ficheros ONNX int8 suman aproximadamente 142 MB en disco y se cargan en memoria RAM del orden de unos cientos de MB.
- GPU recomendadas: no se especifican; el autor indica CPU como destino principal. En GPU, NeMo puede ejecutar el modelo en tarjetas como A100, H100 o RTX 4090, aunque no se documentan cifras de latencia o throughput.
- GPU de consumo: el modelo cabe sobradamente en cualquier GPU de consumo por tamano, pero el caso de uso declarado es CPU int8.
- Opciones de despliegue: sherpa-onnx 2.0.1 (streaming, con `normalize_samples=False`, silencio inicial de 0,16 s y final de 3 s) y NeMo 3.0.0 (transcripcion por fichero).
- Latencia y throughput: no se publican cifras concretas; el look-ahead de 1.040 ms marca el retardo minimo de emision en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | WER en Drama A | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qitv-asr-tr-conformer | 115 M | streaming, look-ahead 1.040 ms | 16,5 % | CC BY 4.0 | Hugging Face, ONNX + NeMo |
| mihu-v2 (turkish-stt-66m-v2) | 66 M | no disponible | 19,2-26,2 % (rango) | no disponible en la informacion | Hugging Face |
| zipformer-asr-turkish-v1 | no disponible | no disponible | 19,2-26,2 % (rango) | no disponible en la informacion | no disponible |
| ufakzeka-kulak | no disponible | no disponible | 19,2-26,2 % (rango) | no disponible en la informacion | no disponible |
| balbal-v2 | no disponible | no disponible | 19,2-26,2 % (rango) | no disponible en la informacion | no disponible |
| qitv-asr-tr-moonshine-mid / small | no disponible | lectura por enunciados completos, turco e ingles | mejor que este modelo en drama, segun el autor | no disponible en la informacion | Hugging Face |

En habla leida y noticias, mihu-v2 es el mas preciso segun el autor. Los modelos Moonshine del mismo autor superan a este modelo en drama y ademas escriben ingles, pero no son streaming.

## Limitaciones y advertencias

- Solo turco: no transcribe ingles ni otros idiomas.
- Peor rendimiento que alternativas abiertas en habla leida (FLEURS, Common Voice), telediarios y charlas de YouTube; mihu-v2 es mas preciso en esos dominios.
- En ficcion televisiva, los modelos Moonshine del mismo autor superan a este.
- El look-ahead de 1.040 ms en ONNX implica un retardo perceptible; no es adecuado para aplicaciones que exijan latencia inferior.
- Requiere `normalize_samples=False` en sherpa-onnx; con la configuracion por defecto no emite texto.
- Necesita un silencio inicial de 0,16 s para no perder la primera palabra y 3 s de silencio final para liberar las ultimas palabras.
- Riesgo de alucinacion y de errores en nombres propios, numeros y terminos tecnicos, comun en modelos ASR; no se documentan evaluaciones de sesgo.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero no se detallan condiciones adicionales sobre los datos de entrenamiento.
- No se han publicado cifras de latencia, throughput ni consumo de memoria en produccion.
- El repositorio tiene pocas descargas (93) y ningun "like", lo que limita la validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ozankaraali/qitv-asr-tr-conformer
- Modelo base de NVIDIA: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Repositorio de scripts de entrenamiento y evaluacion: https://github.com/ozankaraali/qitv-asr
- Proyecto QiTV: https://github.com/ozankaraali/QiTV
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo hermano Moonshine mid: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-mid
- Modelo hermano Moonshine small: https://huggingface.co/ozankaraali/qitv-asr-tr-moonshine-small
- Modelo comparado mihu-v2: https://huggingface.co/mihuai/turkish-stt-66m-v2
