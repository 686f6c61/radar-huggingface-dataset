# speech-uk/w2v-bert-v6

## Resumen

w2v-bert-v6 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el proyecto speech-uk, especializado en ucraniano, ruso e ingles. Se trata de un ajuste fino del checkpoint speech-uk/w2v-bert-v5 sobre 820 horas adicionales de audio de YouTube extraidas de YODAS v3.1, con un total de 607,5 millones de parametros y una arquitectura Wav2Vec2-BERT con cabeza CTC. El modelo transcribe audio de 16 kHz mono a texto con mayusculas, puntuacion y digitos tal como aparecen en subtitulos.

La relevancia de este checkpoint reside en su enfoque de bajo coste y alta reproducibilidad: el entrenamiento completo de 3 epocas (59.897 pasos) se ejecuto en una unica RTX 3090 en aproximadamente 17 horas, usando kernels optimizados de w2v-bert-fast. Incorpora modelos de lenguaje KenLM de 4-gramas para shallow fusion en la decodificacion CTC beam search, lo que reduce el WER de forma notable (de 9,31 a 7,12 en FLEURS dev al aplicar el KenLM de Wikipedia).

El modelo se distribuye con pesos en safetensors y ONNX, incluye una version cuantizada en int8 y un tokenizer SentencePiece de 1801 piezas compartido con las versiones v3, v4 y v5. Es un checkpoint intermedio (fin de la epoca 3 de 10), por lo que el autor indica que publicara versiones mejores en el mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT con cabeza CTC (AutoModelForCTC) |
| Parametros totales | 607.524.425 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada por ventanas; clips de entrenamiento de hasta 80 s) |
| Tipos de cuantizacion | int8 (ONNX), safetensors en bf16 |
| Idiomas soportados | ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF no disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2-BERT, un transformer que combina un extractor convolucional de caracteristicas con un encoder BERT sobre representaciones log-mel de 160 dimensiones. La cabeza de salida es CTC (Connectionist Temporal Classification) sobre un vocabulario SentencePiece de 1801 piezas (tokenizer `uk-ru-en` sin cambios respecto a v3, v4 y v5). El modelo parte de los pesos de w2v-bert-v5 (epoca 10) y se entrena durante 3 epocas adicionales (59.897 pasos de optimizador) con learning rate 1,5e-5, 2.995 pasos de warm-up y decaimiento lineal a cero, en precision bf16.

Los datos de entrenamiento consisten en 538.344 clips (820,06 horas, 9.651 videos) de YODAS v3.1, con 285,03 h de ucraniano, 267,10 h de ruso y 267,93 h de ingles. Los clips se cortan por actividad de voz (PulseVAD de extract-speech) y por tiempos de subtitulo, se transcriben con tinyasr (`en-ru-uk`) y se filtran exigiendo un CER <= 0,15 respecto a los subtitulos del video, sin palabras alucinadas ni palabras de subtitulo perdidas en los bordes, y una proporcion de habla >= 0,3. El texto de entrenamiento son las hipotesis de tinyasr. Se aplica SpecAugment con mascara temporal de 0,05. Para decodificacion se proporcionan dos KenLM de 4-gramas: `lm-wiki/` (Wikipedia, 127 M palabras) y `lm/` (transcripciones de las 807 h de entrenamiento de v5).

## Capacidades

- Transcripcion de voz a texto en ucraniano, ruso e ingles con un unico modelo multilingue.
- Salida con mayusculas, puntuacion y digitos tal como los escriben los subtitulos.
- Decodificacion greedy o beam search CTC con shallow fusion de KenLM de 4-gramas (beam width 64 en las evaluaciones).
- Dos modelos de lenguaje opcionales: `lm-wiki/` (mejor en FLEURS) y `lm/` (transcripciones de entrenamiento).
- Soporte de inferencia en CPU/GPU via ONNX y version cuantizada int8.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidades multilingues limitadas a los tres idiomas indicados; no se declaran otros.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Subtitulado automatico de videos en ucraniano, ruso e ingles: el modelo transcribe audio de 16 kHz mono con puntuacion y mayusculas, adecuado para generar subtitulos listos para publicacion sin postprocesado intensivo.
- Transcripcion de reuniones y entrevistas multilingues: con tres idiomas en un solo checkpoint se evita mantener pipelines separados por lengua, y el KenLM de Wikipedia reduce errores en vocabulario general.
- Generacion de datos de entrenamiento ASR: las transcripciones con beam search y `lm-wiki/` (WER 7,12 en FLEURS dev) sirven como pseudo-etiquetas de calidad para otros modelos.
- Archivado y busqueda de contenido audiovisual: indexacion de videos de YouTube o archivos corporativos mediante transcripcion por lotes en GPU consumer (cabe en una RTX 3090, como demuestra el entrenamiento).
- Despliegue en edge o CPU: la version ONNX int8 permite ejecutar la inferencia en servidores sin GPU para volumenes moderados.
- Investigacion en ASR de bajo recurso: el recetario completo (corte por VAD, filtrado por CER contra subtitulos, tinyasr) es replicable y esta documentado, util para adaptar el modelo a otras lenguas eslavas.
- Analisis de contenido para moderacion o compliance: transcripcion de audio en los tres idiomas para busqueda de palabras clave y clasificacion posterior.

## Benchmarks y rendimiento

Resultados en FLEURS dev (1075 enunciados, 3,07 h), WER con reglas de scoring indicadas (case folded, puntuacion eliminada, ё = е, apostrofes unificados, numeros comparados tal cual):

| Configuracion | uk | ru | en | all |
|---|---:|---:|---:|---:|
| w2v-bert-v5, greedy | 8,00 | 6,55 | 12,33 | 9,27 |
| w2v-bert-v6, greedy | 8,03 | 6,40 | 12,52 | 9,31 |
| w2v-bert-v5 + `lm/` (alpha 0,3, beta -0,5) | 7,55 | 6,60 | 10,82 | 8,56 |
| w2v-bert-v6 + `lm/` (alpha 0,2, beta -1) | 7,64 | 6,15 | 10,56 | 8,34 |
| w2v-bert-v5 + `lm-wiki/` (alpha 0,4, beta -1) | 6,22 | 5,72 | 9,72 | 7,46 |
| w2v-bert-v6 + `lm-wiki/` (alpha 0,4, beta 0) | 6,15 | 5,29 | 9,25 | 7,12 |

El beam width es 64 en todas las filas con LM. En greedy, v6 esta a la par de v5; con `lm-wiki/` mejora en todos los idiomas (0,34 puntos en global: uk 0,07, ru 0,43, en 0,47). El optimo de alpha/beta es plano para `lm-wiki/` (7,12-7,25 con alpha 0,3-0,5 y beta -1 a 0). No se uso FLEURS test. Antes de construir `lm-wiki/`, se eliminaron de Wikipedia las frases que compartian una secuencia de 8 palabras con FLEURS dev o test.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-2,5 GB en bf16 para los 607,5 M de parametros, mas el coste de activaciones segun la longitud del audio; la version int8 ONNX reduce el uso a menos de 1 GB.
- GPU recomendadas: RTX 3090 (validada por el autor para entrenamiento), RTX 4090, A100 y H100 para lotes grandes o baja latencia.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM (RTX 3060, RTX 4060, etc.); en CPU via ONNX int8.
- Opciones de despliegue: transformers con `AutoModelForCTC` (requiere `transformers>=4.57,<5`), ONNX Runtime para la version int8, y el paquete `asr_features` (wheel Linux x86-64, glibc 2.34+, Python 3.10+) para la extraccion de features log-mel. No es compatible con `pipeline("automatic-speech-recognition")` ni con `AutoProcessor`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (3 epocas, 59.897 pasos) tardo unas 17 horas en una RTX 3090 con kernels w2v-bert-fast, lo que da una idea del orden de magnitud del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | WER FLEURS dev (all) |
|---|---|---|---|---|---|
| speech-uk/w2v-bert-v6 | 607,5 M | audio 16 kHz, clips hasta 80 s en entrenamiento | uk, ru, en | Apache 2.0 | 7,12 (con `lm-wiki/`) |
| speech-uk/w2v-bert-v5 | no disponible (mismo tamano de repo) | idem | uk, ru, en | Apache 2.0 | 7,46 (con `lm-wiki/`) |
| whisper-large-v3 | 1.550 M | audio 16 kHz, ventanas de 30 s | multilingue (99 idiomas) | MIT | no disponible en la informacion |
| Vosk / Kaldi uk-ru | no disponible | audio 16 kHz | uk, ru | Apache 2.0 | no disponible en la informacion |

La comparacion con alternativas de la misma categoria (Whisper, Vosk) no puede completarse con datos de benchmark porque la informacion proporcionada solo incluye resultados frente a w2v-bert-v5. El modelo se posiciona como una alternativa ligera (607 M de parametros) y de licencia permisiva para el trio uk/ru/en, con la ventaja de un recetario de entrenamiento reproducible en una sola GPU consumer.

## Limitaciones y advertencias

- Checkpoint intermedio: es el fin de la epoca 3 de 10; el autor indica que publicara checkpoints mejores en el mismo repositorio y que este quedara disponible por revision. No debe tratarse como la version final.
- En decodificacion greedy, v6 no mejora a v5 (9,31 frente a 9,27 en global); la mejora solo aparece con el KenLM `lm-wiki/`. Sin LM, el modelo no aporta ganancia sobre su predecesor.
- El WER en ingles es el mas alto de los tres idiomas (9,25 con LM), lo que limita su uso en produccion para ingles frente a modelos especializados.
- Riesgo de alucinacion y errores en vocabulario especifico: el texto de entrenamiento son hipotesis de tinyasr filtradas por CER <= 0,15 contra subtitulos, por lo que persisten errores sistematicos del transcriptor auxiliar.
- Dependencia de un paquete binario propietario del formato (`asr_features`, wheel Linux x86-64, glibc 2.34+, Python 3.10+): no hay soporte para macOS, Windows nativo ni otras arquitecturas declarado en la model card.
- Incompatibilidad con la API estandar de transformers (`pipeline`, `AutoProcessor`): requiere codigo manual de extraccion de features y decodificacion CTC.
- Sesgos no documentados: no se declaran evaluaciones de sesgo por acento, genero o dialecto; el corpus YODAS (YouTube) puede sobrerrepresentar ciertos registros y acentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los KenLM derivados de Wikipedia pueden arrastrar obligaciones de atribucion de Wikipedia (CC BY-SA) que el autor no detalla.
- El modelo solo cubre uk, ru y en; no es multilingue mas alla de esos tres idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speech-uk/w2v-bert-v6
- Modelo base v5: https://huggingface.co/speech-uk/w2v-bert-v5
- Dataset YODAS v3.1: https://huggingface.co/datasets/espnet/yodas3.1
- Dataset de transcripciones v4 (50 h): https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- Repositorio extract-speech (PulseVAD): https://github.com/RustedBytes/extract-speech
- Repositorio tinyasr: https://github.com/dkaraush/tinyasr
- Repositorio w2v-bert-fast (kernels): https://github.com/Wataru-Nakata/w2v-bert-fast
