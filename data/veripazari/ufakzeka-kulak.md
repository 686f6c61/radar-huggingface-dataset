# veripazari/ufakzeka-kulak

## Resumen

ufakzeka-kulak ("kulak" significa "oreja" en turco) es un modelo de reconocimiento automático del habla (ASR) para turco, desarrollado originalmente por ufak AI y archivado por VeriPazarı con la documentación original intacta. Se trata de un modelo pequeño, de 31,6 millones de parámetros, entrenado desde cero y publicado bajo licencia Apache-2.0, pensado para transcribir voz en turco de forma totalmente offline sobre CPU, servidor o navegador. Su relevancia radica en que ofrece una alternativa comercialmente libre y ligera frente a los grandes modelos ASR multilingües, con un conjunto de fuentes de entrenamiento declarado y verificable.

La arquitectura combina un codificador FastConformer de 16 capas (ancho 256, 4 cabezas de atención, reducción temporal 8) con dos cabezas de salida: un decodificador transducer token-and-duration (TDT) con duraciones 0, 1, 2, 3 y 4, y una cabeza CTC. El vocabulario es SentencePiece BPE de 1.024 piezas. La entrada es audio mono a 16 kHz con 80 características log-mel, procesado una locución a la vez (no es un modelo de streaming).

El modelo se distribuye en múltiples formatos y runtimes (NeMo, transformers, sherpa-onnx, parakeet.cpp con GGUF y parakeet-mlx con MLX), lo que facilita su despliegue en entornos muy distintos, desde una CPU de portátil hasta inferencia acelerada en Apple Silicon. Declara un WER normalizado de 0,0921 en FLEURS turco (test) y 0,0916 en Common Voice 27.0 turco (test), resultados no verificados por un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (16 capas, ancho 256, 4 cabezas de atencion, reduccion temporal 8) con decodificador TDT y cabeza CTC |
| Parametros totales | 31.594.087 (31,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de una locucion a la vez, sin ventana de contexto declarada) |
| Tipos de cuantizacion | float32, int8, f32, q8_0, bfloat16 (MLX) |
| Idiomas soportados | turco (tr) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | .nemo, safetensors (transformers), ONNX (sherpa-onnx), GGUF (parakeet.cpp), MLX |

## Arquitectura y entrenamiento

El modelo es un sistema ASR híbrido construido sobre un codificador FastConformer de 16 capas con ancho 256, 4 cabezas de atención y reducción temporal de factor 8. Sobre la representación del codificador se sitúan dos salidas independientes: un decodificador transducer token-and-duration (TDT) con un conjunto discreto de duraciones (0, 1, 2, 3, 4) y una cabeza CTC. Esta doble salida permite elegir entre la precisión del TDT y la simplicidad y compatibilidad del CTC según el runtime. La entrada es audio mono a 16 kHz convertido a 80 características log-mel, y el vocabulario es un SentencePiece BPE de 1.024 piezas entrenado únicamente sobre las transcripciones de entrenamiento tras el proceso de descontaminación.

El entrenamiento se realizó desde cero sobre un conjunto de fuentes declaradas: espnet/yodas_owsmv4, espnet/yodas3, espnet/yodas2, issai/Turkish_Speech_Corpus, cloud0day3/antalia-voice-corpus y cloud0day3/alania-speech-captions-tr. Según la model card, la mayor parte del texto de entrenamiento de las grabaciones YODAS (4.326,6 de 4.696,2 horas) fue generado por un reconocedor y comprobado por otro cuando ningún subtítulo del subidor coincidía con esa transcripción; los errores en los que ambos coincidían permanecen en el texto de entrenamiento. El entrenamiento consumió 52,3 horas de sesión de GPU en A100 de 80 GB, contando configuración, pasadas de validación y guardado de checkpoints además de los pasos de entrenamiento. No se menciona el uso de RLHF ni DPO, lo cual es esperable en un modelo ASR.

## Capacidades

- Transcripción de voz en turco a texto escrito, una locución a la vez.
- Generación de puntuación básica: mayúsculas, puntos, comas, signos de interrogación, apóstrofos y guiones dentro de palabras.
- Normalización de números a palabras (por ejemplo, "iki bin yirmi ikide" en lugar de "2022'de").
- Escritura de letras con circunflejo sin el circunflejo.
- Dos modos de decodificación (TDT y CTC) según el runtime elegido.
- Ejecución totalmente offline en CPU, servidor o navegador.
- Compatibilidad con múltiples runtimes: NeMo, transformers, sherpa-onnx, parakeet.cpp (GGUF) y parakeet-mlx (MLX).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de streaming: procesa locuciones completas.
- No realiza diarización (no identifica quién habla).
- No se evaluaron marcas de tiempo por palabra.

## Casos de uso

- Transcripción offline de reuniones y notas de voz en turco: el modelo puede procesar grabaciones divididas en locuciones mediante detección de actividad de voz (VAD), conservando unos cientos de milisegundos de audio alrededor de cada segmento, tal como hace la demo oficial, y ejecutarse en un portátil sin conexión.
- Subtitulado de vídeo en turco: integrado en un pipeline que segmenta el audio con VAD y aplica el modelo por fragmentos, permite generar subtítulos con puntuación básica y mayúsculas, adecuado para contenido grabado (no en directo, al no ser streaming).
- Aplicaciones de accesibilidad en navegador: al disponer de pesos ONNX y ejecutarse en CPU, puede desplegarse en una página web para dictado o transcripción en vivo de fragmentos cortos, con licencia Apache-2.0 que permite uso comercial.
- Archivado y búsqueda de audio en turco: transcripción masiva de un corpus de grabaciones para indexación y búsqueda textual, aprovechando el reducido tamaño del modelo (31,6 M de parámetros) para procesar grandes volúmenes en CPU.
- Asistentes de voz para dominio público o administración: transcripción de consultas ciudadanas o llamadas grabadas en turco, con la ventaja de una licencia permisiva y un listado de fuentes de entrenamiento declarado, relevante en entornos con requisitos de trazabilidad.
- Investigación en ASR de bajos recursos: modelo de referencia pequeño y reproducible para experimentos de ajuste fino, comparación de decodificadores TDT frente a CTC, o evaluación de cuantizaciones (int8, q8_0) en distintos runtimes.
- Prototipado en Apple Silicon: los pesos MLX permiten ejecutar el modelo en un Mac con aceleración, útil para demos y desarrollo local sin GPU dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados por un tercero):

| Dataset | Metrica | Valor |
|---|---|---|
| FLEURS Turkish (test) | WER normalizado | 0,0921 |
| FLEURS Turkish (test) | CER normalizado | 0,0335 |
| Common Voice Scripted Speech 27.0 Turkish (test) | WER normalizado | 0,0916 |
| Common Voice Scripted Speech 27.0 Turkish (test) | CER normalizado | 0,0242 |
| Real-TurnTurk (conversacional, 6 hablantes) | WER normalizado | 0,3807 |
| FLEURS Turkish (test) | Recall de comas | 0,359 |
| Common Voice 27.0 Turkish (test) | Recall de comas | 0,612 |
| FLEURS Turkish (test) | Recall de puntos | 0,839 |
| Common Voice 27.0 Turkish (test) | Recall de puntos | 0,939 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en los benchmarks citados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 31,6 M de parametros en float32 el modelo ocupa aproximadamente 127 MB (el fichero NeMo son 126.955.520 bytes), y las versiones int8 o q8_0 son aún menores.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para entrenamiento o ajuste fino se usaron A100 de 80 GB, pero la inferencia no necesita acelerador.
- Cabe en cualquier GPU consumer, e incluso en CPU y en navegador.
- Opciones de despliegue: NeMo 3.0.0, transformers 5.20.1, sherpa-onnx 1.13.8, parakeet.cpp v0.6.1 (GGUF) y parakeet-mlx 0.5.3 con mlx 0.32.4.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo turco. No se midieron otros idiomas ni turco mezclado con ellos.
- Procesa una locucion a la vez; no es un modelo de streaming. Las grabaciones largas deben segmentarse con VAD conservando unos cientos de milisegundos de audio alrededor de cada segmento; un corte ajustado al habla puede producir salida sin mayúsculas ni puntuación.
- No realiza diarización (no indica quién habla) y no se evaluaron marcas de tiempo por palabra.
- Los numeros se emiten como palabras; una aplicacion que necesite digitos debe convertirlos.
- Las comas se pierden con frecuencia (recall de 0,359 en FLEURS y 0,612 en Common Voice 27.0), frente a un recall de puntos de 0,839 y 0,939.
- El habla conversacional es mucho mas dificil: WER normalizado de 0,3807 en Real-TurnTurk frente a 0,0921 en FLEURS; con solo 6 hablantes el intervalo es amplio.
- La mayor parte del texto de entrenamiento de YODAS (4.326,6 de 4.696,2 horas) fue generado por un reconocedor y comprobado por otro; los errores en los que ambos coincidieron permanecen en el texto de entrenamiento.
- No se midio la precision por genero, edad o acento regional del hablante.
- Uso previsto limitado: identificar, rastrear o perfilar a las personas que hablan queda fuera del alcance, al igual que actuar sobre una transcripcion relativa a una persona sin revision humana.
- Cada runtime tiene sus propias limitaciones, recogidas en la seccion "Known limitations" de la model card.
- Licencia Apache-2.0, que permite uso comercial; los pesos y creditos de cada fuente de datos se recogen en LICENSE y ATTRIBUTION.md.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/ufakzeka-kulak
- Fuente original: https://huggingface.co/ufakai/ufakzeka-kulak
- Plataforma VeriPazari: https://veripazari.com.tr
- Demo: https://kulak.ufakzeka.com
- Paper citado (arXiv:2311.17741): https://arxiv.org/abs/2311.17741
- Paper citado (arXiv:2310.02943): https://arxiv.org/abs/2310.02943
- Paper citado (arXiv:2611.03605): https://arxiv.org/abs/2611.03605
