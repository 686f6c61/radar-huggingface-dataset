# V3SPER/sravaani-1.0-gguf

## Resumen

SraVaani 1.0 es un modelo de reconocimiento automático del habla (ASR) de unos 443 millones de parámetros desarrollado por ARTPARK y el SPIRE Lab del Indian Institute of Science (IISc) de Bangalore. Su objetivo es cubrir la transcripción de 65 lenguas y dialectos de la India, un espacio tradicionalmente mal atendido por los sistemas ASR dominantes, entrenados casi exclusivamente con inglés y unas pocas lenguas mayoritarias. La versión que nos ocupa es una conversión no oficial al formato GGUF de transcribe.cpp, realizada por el usuario V3SPER, pensada para inferencia en dispositivo (por ejemplo, Android).

El modelo emplea una arquitectura FastConformer (encoder convolucional-aumentado de tipo transformer) con decodificador TDT (Token-and-Duration Transducer), un esquema que predice simultáneamente tokens y duraciones y que reduce la latencia frente a los transductores clásicos. El encoder tiene 17 capas, dimensión de modelo 1024, 8 cabezas de atención y 128 bins mel de entrada, con un vocabulario SentencePiece de 5000 piezas.

La relevancia de esta ficha concreta es doble: por un lado, ofrece una vía práctica de ejecutar un ASR multilingüe indio en hardware móvil sin dependencias de nube; por otro, documenta con transparencia el proceso de conversión desde un grafo TorchScript FP16 (el repositorio original no incluye checkpoint NeMo), lo que permite auditar y reproducir la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT (Token-and-Duration Transducer, decoder) |
| Parametros totales | 443.657.230 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; `pos_emb_max_len` = 5000 frames en el encoder) |
| Tipos de cuantizacion | Q8_0 y Q5_K_M (GGUF); el original es FP16 TorchScript |
| Idiomas soportados | 65 lenguas y dialectos de la India; etiquetados: hi, kn, ml, te, en, gu, pa, or, bn, ta, as, sa, ne, mr |
| Licencia | MIT |
| Formato de pesos | GGUF (transcribe.cpp); origen FP16 TorchScript (`model-asr.fp16.ts`) |

## Arquitectura y entrenamiento

El encoder es un FastConformer con subsampling `dw_striding` ×8 de 256 canales, 17 capas, `d_model` 1024, 8 cabezas de atención, kernel convolucional de 9, 128 bins mel, `xscaling` activado y `pos_emb_max_len` de 5000. El decodificador es un TDT con duraciones 0–4 y `max_symbols` 10 sobre un vocabulario SentencePiece de 5000 piezas (blank = 5000). La cabeza CTC auxiliar no está presente en el grafo liberado y por tanto no se incluye en la conversión. El front-end, tomado de `preproc.pt`, aplica normalización por característica, pre-énfasis 0.97, potencia 2, `n_fft` 512, ventana 400, hop 160 y sin dither.

El modelo fue preentrenado desde cero sobre el dataset Vaani y ajustado después con aproximadamente 31.270 horas de habla transcrita. La conversión a GGUF se realizó con transcribe.cpp v0.5.2 (commit `af4ea6d`) y ggml `2ca32666`, extendiendo `convert-parakeet.py` con un cargador del grafo TorchScript que lee `state_dict()` (conservando nombres de parámetros de NeMo), promociona FP16 a F32 sin pérdida y reconstruye la configuración a partir de las formas de los tensores y constantes del grafo. Posteriormente se aplicó `transcribe-quantize` con `--quant Q8_0` o `--quant Q5_K_M`. Los pesos son idénticos a los originales salvo por el cambio de formato y la cuantización.

## Capacidades

- Transcripción de voz a texto en 65 lenguas y dialectos de la India, incluyendo hindi, kannada, malayalam, télugu, tamil, bengalí, guyaratí, panyabí, oriya, asamés, sánscrito, nepalí, maratí y árabe (según los tags del repositorio).
- Escritura automática en el alfabeto propio de cada lengua (devanagari para hindi, etc.), sin token de idioma explícito.
- Manejo de habla mezclada hindi-inglés (code-switching), aunque con mayor tasa de error que en monolingüe.
- Robustez ante clips sin habla: en las pruebas del autor no generó ninguna palabra en 7 clips de silencio, ruido, zumbido, calle y cocina.
- Inferencia en dispositivo sin conexión (diseñado para Android y hardware móvil).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Acepta una sugerencia de idioma (`language hint`) pero esta no tiene efecto sobre la salida.
- No genera puntuación y escribe los números como palabras.

## Casos de uso

- Transcripción de notas de voz en dispositivos Android: con un factor de tiempo real de aproximadamente 0,13 y un pico de memoria de 1,6 GiB en un Snapdragon 7s Gen 3, el modelo permite dictado y transcripción local sin enviar audio a la nube, lo que resulta adecuado por privacidad y por consumo de datos.
- Subtitulado y accesibilidad para contenido en lenguas indias: el soporte de 65 lenguas y dialectos permite generar pistas de texto para vídeos y reuniones en comunidades lingüísticas que los ASR comerciales cubren mal.
- Atención al cliente en centros de contacto multilingües: transcripción de llamadas en hindi, tamil, télugu o bengalí para análisis de calidad y búsqueda sobre grabaciones, con la salvedad de que la salida carece de puntuación.
- Documentación clínica o administrativa dictada: integración en aplicaciones de escritorio o móviles que conviertan dictados en texto en la lengua local del profesional, ejecutando el modelo en el propio dispositivo.
- Investigación lingüística y creación de corpus: el modelo sirve para preanotar grabaciones de campo en lenguas de bajos recursos, que después se revisan manualmente, reduciendo el coste de transcripción.
- Procesamiento por lotes en servidor con llama.cpp/transcribe.cpp: para volúmenes altos de audio en hindi o inglés, el modelo puede desplegarse en CPU con Q8_0 o Q5_K_M, dado que las dos cuantizaciones produjeron transcripciones idénticas en las pruebas del autor.
- Aplicaciones de aprendizaje de idiomas: retroalimentación de pronunciación y transcripción de ejercicios orales en lenguas indias, aprovechando el bajo consumo de memoria en móvil.

## Benchmarks y rendimiento

Los datos disponibles son comprobaciones puntuales del autor de la conversión, no un benchmark formal. Se realizaron sobre un Nothing Phone (3a) Pro (Snapdragon 7s Gen 3, `SM7635`), con transcribe.cpp v0.5.2 compilado para armv8.2-a con fp16 y dot product, 4 hilos, sobre un conjunto de 34 clips.

| Medida | Resultado |
|---|---|
| WER hindi (FLEURS, 9 clips) | 7,8 % |
| WER inglés (FLEURS, 10 clips) | 29,7 % |
| WER hindi-inglés mezclado (MUCS 2021, 8 clips) | 35,4 % |
| Palabras escritas en 7 clips sin habla | 0 |
| Factor de tiempo real (clips ≥ 15 s) | ~0,13 (1 min de audio en ~8 s) |
| Memoria pico | ~1,6 GiB |

En PC, Q8_0 y Q5_K_M produjeron transcripciones idénticas en 8 clips FLEURS de hindi (WER ~7,6 %, CER ~2,9 %) y un clip FLEURS de inglés. El autor atribuye parte del alto WER en inglés a la ausencia de puntuación y a la escritura de números como palabras. No se han publicado en la información disponible resultados de benchmarks del modelo original en las 65 lenguas; se remite a la model card de ARTPARK-IISc/SraVaani-1.0.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q8_0 ocupa 524.326.080 bytes (~0,49 GiB) y el Q5_K_M 388.814.016 bytes (~0,36 GiB); el pico de memoria medido en móvil con Q8_0 fue de ~1,6 GiB, incluyendo el runtime.
- GPU recomendadas: no se han publicado pruebas con GPU en la información disponible; el modelo está pensado para CPU y dispositivos móviles.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) por tamaño, aunque no hay datos de rendimiento en GPU.
- Despliegue: transcribe.cpp v0.5.2 o build del mismo commit; compilación para armv8.2-a con fp16 y dot product en Android. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama (son runtimes de LLM, no de ASR).
- Latencia y throughput: factor de tiempo real ~0,13 en el Snapdragon 7s Gen 3 con 4 hilos; no hay cifras para PC ni GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SraVaani 1.0 (esta ficha, GGUF) | 443,7 M | audio, `pos_emb_max_len` 5000 | 65 lenguas indias | MIT | GGUF (Q8_0, Q5_K_M) | Hugging Face, transcribe.cpp |
| SraVaani 1.0 original (ARTPARK-IISc) | ~430 M | audio | 65 lenguas indias | MIT | NeMo, ONNX, TorchScript FP16 | Hugging Face |
| Whisper (variantes pequeñas/medianas) | 39 M–769 M | audio, ventana de 30 s | ~99 idiomas, cobertura desigual en lenguas indias | MIT | safetensors, GGUF, ONNX | Amplia |
| Modelos ASR indios tipo IndicWav2Vec / IndicConformer | no disponible | audio | lenguas indias | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos de WER entre SraVaani 1.0 y Whisper u otros ASR en las mismas condiciones; la comparación anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- Es una conversión no oficial: los autores originales no la han validado; cualquier problema de la cuantización o del conversor es responsabilidad del publicador de esta versión.
- El WER en inglés es alto (29,7 % en FLEURS) y el de habla mezclada hindi-inglés también (35,4 %); no es adecuado como ASR principal en inglés.
- La salida no incluye puntuación y los números se escriben como palabras, lo que complica su uso directo en pipelines que esperan texto formateado.
- La sugerencia de idioma no tiene efecto: el modelo decide el alfabeto de salida por sí mismo, lo que puede producir resultados inesperados en audio ambiguo o con acento marcado.
- No hay datos publicados sobre sesgos por género, edad, dialecto o condición del hablante; al cubrir 65 lenguas y dialectos, es previsible un rendimiento desigual entre variedades.
- Riesgo de alucinación: aunque en las pruebas no generó texto en clips sin habla, son solo 7 clips y no constituyen una garantía; conviene validar en dominios ruidosos.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright; se recomienda citar el paper de los autores.
- Requiere transcribe.cpp v0.5.2 o un build del mismo commit; otras versiones pueden no cargar los ficheros.
- No se han publicado resultados de benchmarks exhaustivos en las 65 lenguas para esta conversión; las cifras disponibles son comprobaciones puntuales en un único dispositivo.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/V3SPER/sravaani-1.0-gguf
- Modelo original: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- Paper: https://arxiv.org/abs/2608.08235
- Repositorio del proyecto SraVaani: https://github.com/ARTPARK-Speech-Models/SraVaani
- Dataset Vaani: https://huggingface.co/datasets/ARTPARK-IISc/Vaani
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia MIT: https://opensource.org/license/mit
