# speech-uk/w2v-bert-v5

## Resumen

w2v-bert-v5 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por speech-uk, un autor independiente centrado en tecnologias del habla para ucraniano. Se trata de un fine-tuning de w2v-bert-v4 sobre 807 horas de audio de YouTube en ucraniano, ruso e ingles, aproximadamente cinco veces mas datos que su predecesor. El modelo resuelve el problema de transcripcion multilingue en estos tres idiomas con salida que incluye mayusculas, puntuacion y digitos tal y como aparecen en los subtitulos.

Arquitectura wav2vec2-bert (transformer convolucional con atencion) con cabecera CTC, 607,5 millones de parametros y un tokenizador SentencePiece de 1801 piezas compartido entre los tres idiomas. Es relevante ahora porque mejora de forma sustancial las cifras de su predecesor: el WER en FLEURS dev baja de 15,35 a 9,27 en modo greedy y hasta 7,46 con shallow fusion de un KenLM de Wikipedia, con mejoras en los tres idiomas.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para despliegues de transcripcion con requisitos de hardware modestos: se entreno en una unica RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert con cabecera CTC |
| Parametros totales | 607.524.425 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | clips de hasta 80 s de audio con padding (entrenamiento); no se especifica limite duro de inferencia |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de los pesos de w2v-bert-v4 y se entrena durante 10 epocas (196.790 pasos de optimizador) con learning rate 3e-5, 2.952 pasos de warm-up y decaimiento lineal hasta 0. El plan inicial era de 3 epocas (59.037 pasos), pero se extendio dos veces estirando el decaimiento: a 5 epocas en el paso 40.475 y a 10 epocas en el paso 98.395. Se uso bf16, SpecAugment con time masking de 0,05, batches de clips de longitud similar hasta 80 s de audio con padding y los kernels de w2v-bert-fast, todo sobre una unica RTX 3090.

Los datos de entrenamiento son 538.213 clips (807,36 h, 9.154 videos) extraidos de YODAS v3.1: 281,33 h de ucraniano, 258,41 h de ruso y 267,62 h de ingles. Los clips se cortan por actividad de voz (PulseVAD de extract-speech) y por tiempos de subtitulo, se transcriben con tinyasr (modelo en-ru-uk) y solo se conservan cuando la hipotesis coincide con los subtitulos del video: CER ≤ 0,15, sin palabras que tinyasr oiga y falten en los subtitulos, sin palabras de subtitulo cortadas en el borde del clip y con una proporcion de habla ≥ 0,3. El texto de entrenamiento es la hipotesis de tinyasr. Los features de entrada son los log-mel de 160 dimensiones de w2v-bert generados por el paquete `asr_features` incluido en el repo. Se probo el promediado de checkpoints (epocas 9+10 y 8+9+10) y no supero a la epoca 10 por si sola.

## Capacidades

- Transcripcion de voz a texto en ucraniano, ruso e ingles con un unico modelo y tokenizador compartido.
- Salida con mayusculas, puntuacion y digitos tal y como los escriben los subtitulos.
- Decodificacion greedy y decodificacion por beam search CTC (beam width 64) con shallow fusion de modelos de lenguaje KenLM de 4-gramas de palabras.
- Dos KenLM disponibles: `lm-wiki/` (Wikipedia, 127 M palabras) y `lm/` (transcripciones de las 807 h de entrenamiento).
- Manejo de clips de audio de hasta 80 s con padding en entrenamiento.
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidades multilingues limitadas a los tres idiomas indicados; no se documenta cambio de idioma automatico explicito.

## Casos de uso

- Transcripcion de contenido de YouTube en ucraniano, ruso e ingles: el modelo se entreno precisamente con audio de YouTube y subtitulos, por lo que su dominio objetivo son videos con habla espontanea y posible ruido de fondo; la salida con puntuacion y mayusculas reduce el postprocesado.
- Generacion de subtitulos con formato: al devolver digitos y puntuacion tal y como aparecen en subtitulos, encaja en pipelines que generan ficheros SRT o VTT sin necesidad de un paso de normalizacion de texto.
- Archivado y busqueda de audio historico en ucraniano y ruso: con 807 h de entrenamiento multilingue y KenLM de Wikipedia, permite indexar grabaciones y hacerlas buscables por texto.
- Transcripcion de reuniones y entrevistas multilingues: la ventana de clips de hasta 80 s y el beam search con LM permiten procesar segmentos de reunion con calidad razonable; requiere segmentacion previa por VAD.
- Investigacion en ASR de bajos recursos: al ser Apache 2.0 y con receta de datos reproducible (tinyasr + filtrado por CER contra subtitulos), sirve como punto de partida para fine-tuning en otras lenguas eslavas o para estudiar el efecto del filtrado de datos.
- Despliegue en hardware de consumo: con 607 M de parametros y entrenamiento en una RTX 3090, es viable para transcripcion local en estaciones de trabajo con GPU consumer, util para privacidad de datos.
- Evaluacion comparativa de ASR multilingue: su receta y sus cifras en FLEURS dev lo hacen util como baseline en comparaciones de modelos CTC frente a modelos encoder-decoder.

## Benchmarks y rendimiento

Resultados en FLEURS dev (1.075 enunciados, 3,07 h) con WER, reglas de scoring: case folded, puntuacion eliminada, ё = е, apostrofes unificados, numeros comparados tal cual se escriben.

| Configuracion | uk | ru | en | all |
|---|---:|---:|---:|---:|
| w2v-bert-v4, greedy | 10,17 | 11,48 | 22,08 | 15,35 |
| w2v-bert-v5, greedy | 8,00 | 6,55 | 12,33 | 9,27 |
| w2v-bert-v4 + `lm-wiki/` (alpha 0,4, beta -0,5) | 8,01 | 7,43 | 13,51 | 10,03 |
| w2v-bert-v5 + `lm/` (alpha 0,3, beta -0,5) | 7,55 | 6,60 | 10,82 | 8,56 |
| w2v-bert-v5 + `lm-wiki/` (alpha 0,4, beta -1) | 6,22 | 5,72 | 9,72 | 7,46 |

Beam width de 64 en todas las filas con LM. Las mejoras frente a v4 son de 2,2 puntos (uk), 4,9 (ru) y 9,8 (en) en greedy, y de 1,8, 1,7 y 3,8 con `lm-wiki/`. El optimo de pesos del LM es plano: `lm-wiki/` da 7,46-7,53 para alpha 0,3-0,5 y beta -1 a 0. No se uso FLEURS test. Antes de construir `lm-wiki/` se eliminaron las frases de Wikipedia que compartian una secuencia de 8 palabras con FLEURS dev o test. El checkpoint de la epoca 5 (commit 11b5119) es ligeramente mejor para ruso con `lm-wiki/` (5,46 frente a 5,72).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 607,5 M de parametros en bf16 los pesos ocupan aproximadamente 1,2 GB, mas activaciones y buffers de decodificacion.
- GPU recomendadas: el autor entreno en una unica RTX 3090; el modelo cabe con holgura en GPUs consumer modernas (RTX 3090, 4080, 4090) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, con margen amplio dado el tamano del modelo.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El uso previsto es con `transformers>=4.57,<5`, sentencepiece y el paquete `asr_features` (wheel Linux x86-64, glibc 2.34+, Python 3.10+). `pipeline("automatic-speech-recognition")` y `AutoProcessor` no funcionan con este modelo.
- Latencia y throughput: no disponible. El entrenamiento completo (10 epocas, unos 60 h) se hizo en una RTX 3090, lo que da una idea del orden de magnitud del coste de computo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | WER FLEURS dev (all) | Licencia |
|---|---|---|---|---|---|
| speech-uk/w2v-bert-v5 | 607,5 M | clips hasta 80 s | uk, ru, en | 9,27 greedy / 7,46 con LM | apache-2.0 |
| speech-uk/w2v-bert-v4 | no disponible | clips hasta 80 s | uk, ru, en | 15,35 greedy / 10,03 con LM | apache-2.0 |
| whisper-large-v3 | no disponible en la informacion | no disponible | multilingue amplio | no disponible | no disponible |
| Vosk / modelos Kaldi para eslavo | no disponible | no disponible | variable | no disponible | variable |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificables a partir de la informacion disponible; los unicos datos de rendimiento publicados corresponden a la propia familia v4/v5.

## Limitaciones y advertencias

- Solo cubre ucraniano, ruso e ingles; no se documenta comportamiento en otras lenguas.
- El texto de entrenamiento proviene de las hipotesis de tinyasr filtradas contra subtitulos, no de transcripciones humanas verificadas; los errores sistematicos de tinyasr pueden propagarse al modelo.
- Riesgo de alucinacion y de sustitucion de palabras en audio con ruido, musica o habla solapada; el filtrado de datos exige una proporcion de habla ≥ 0,3, lo que deja fuera clips con mucho ruido de fondo.
- El modelo no funciona con `pipeline()` ni `AutoProcessor`; requiere el paquete `asr_features` y una plataforma concreta (Linux x86-64, glibc 2.34+, Python 3.10+), lo que limita su portabilidad.
- La decodificacion con LM requiere ajustar alpha y beta; los valores optimos publicados (alpha 0,4, beta -1 para `lm-wiki/`) se eligieron sobre FLEURS dev y pueden no transferir a otros dominios.
- Los numeros se comparan tal y como se escriben, de modo que el WER penaliza discrepancias de formato entre "18" y "eighteen".
- No se han publicado resultados en FLEURS test; todas las cifras son de dev.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de origen (YODAS, FLEURS, Wikipedia) para el caso concreto de despliegue.
- El modelo tiene 134 descargas y 0 likes en Hugging Face; la validacion externa por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speech-uk/w2v-bert-v5
- Modelo base w2v-bert-v4: https://huggingface.co/speech-uk/w2v-bert-v4
- Checkpoint epoca 1: https://huggingface.co/speech-uk/w2v-bert-v5/tree/8bf39471c2e64ea382949c523f5d6036e3659a06
- Checkpoint epoca 2: https://huggingface.co/speech-uk/w2v-bert-v5/tree/1c08e679a8a4cba29a2637b483eb19d150bfc3c1
- Checkpoint epoca 3: https://huggingface.co/speech-uk/w2v-bert-v5/tree/13fcb1e81e2a28fc08e8c3050513c5763730690a
- Checkpoint epoca 4: https://huggingface.co/speech-uk/w2v-bert-v5/tree/9e52eaf211af5f3e69469dbf179beb25c3f6b4f5
- Checkpoint epoca 5: https://huggingface.co/speech-uk/w2v-bert-v5/tree/11b5119334fe3582ed521fbf26c0ee91e2d96fe6
- Dataset YODAS v3.1: https://huggingface.co/datasets/espnet/yodas3.1
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Wikipedia mensual: https://huggingface.co/datasets/omarkamali/wikipedia-monthly
- Dataset de entrenamiento de v4: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- Herramienta extract-speech (PulseVAD): https://github.com/RustedBytes/extract-speech
- tinyasr: https://github.com/dkaraush/tinyasr
- Kernels w2v-bert-fast: https://github.com/Wataru-Nakata/w2v-bert-fast
