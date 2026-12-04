# speech-uk/w2v-bert-v5-fixed

## Resumen

w2v-bert-v5-fixed es un modelo de reconocimiento automatico del habla (ASR) desarrollado por el usuario speech-uk, especializado en transcripcion de audio en ucraniano, ruso e ingles. Se trata de una copia corregida de speech-uk/w2v-bert-v5, con los mismos pesos, tokenizer y modelos de lenguaje, pero con un `config.json` corregido que elimina `tokenizer_class` y los identificadores BOS/EOS, ya que el tokenizer es SentencePiece y el id 1 corresponde al token `<unk>`. El modelo resuelve el problema de transcripcion multilingue en un contexto geopolitico y linguistico donde el ucraniano y el ruso comparten alfabeto cirilico pero difieren sustancialmente en vocabulario y pronunciacion.

Arquitectura wav2vec2-bert con cabeza CTC, 607 millones de parametros, entrenado sobre 807 horas de audio de YouTube en los tres idiomas. Incorpora modelos de lenguaje KenLM de 4-gramas para shallow fusion en la decodificacion beam search, lo que reduce significativamente la tasa de error. Es relevante porque ofrece un rendimiento competitivo (WER del 7,46 % agregado en FLEURS dev con LM) con licencia Apache 2.0, lo que permite uso comercial sin restricciones.

El modelo genera salida con mayusculas, puntuacion y digitos tal como aparecen en los subtitulos, lo que lo hace directamente util para generacion de subtitulos y transcripcion de contenido audiovisual sin postprocesado adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-bert con cabeza CTC |
| Parametros totales | 607.524.425 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada hasta 80 s de audio con padding durante entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ucraniano (uk), ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2-bert, que combina un extractor de caracteristicas convolucional con un transformer de tipo BERT para el modelado acustico, y una cabeza CTC para la decodificacion. La entrada son caracteristicas log-mel de 160 dimensiones extraidas mediante el modulo `asr_features` incluido en el repositorio. El tokenizer es un SentencePiece de 1801 piezas compartido para los tres idiomas, heredado de las versiones v3 y v4.

El entrenamiento parte de los pesos de w2v-bert-v4 y se extiende durante 10 epocas (196.790 pasos de optimizador) con una tasa de aprendizaje de 3e-5, 2.952 pasos de calentamiento y decaimiento lineal hasta cero. Se utilizo bf16, enmascaramiento temporal SpecAugment de 0,05 y los kernels de w2v-bert-fast sobre una unica RTX 3090. Los datos provienen de YODAS v3.1: se cortaron clips por actividad de voz y tiempos de subtitulos, se transcribieron con tinyasr y se filtraron por acuerdo con los subtitulos del video (tasa de error de caracteres ≤ 0,15, sin palabras alucinadas, sin palabras de subtitulo perdidas en bordes, proporcion de habla ≥ 0,3). El conjunto final contiene 538.213 clips (807,36 horas, 9.154 videos): 281,33 h de ucraniano, 258,41 h de ruso y 267,62 h de ingles. Se incluyen dos modelos de lenguaje KenLM de 4-gramas para shallow fusion: `lm-wiki/` (Wikipedia, 127 millones de palabras) y `lm/` (transcripciones de entrenamiento).

## Capacidades

- Transcripcion de voz a texto en ucraniano, ruso e ingles con salida que incluye mayusculas, puntuacion y digitos.
- Decodificacion CTC greedy y beam search con shallow fusion de modelos KenLM de 4-gramas.
- Manejo de audio de 16 kHz mono, con media eliminada y normalizacion de pico, tal como en entrenamiento.
- Capacidad multilingue en un unico modelo, sin necesidad de cambiar de checkpoint por idioma.
- Integracion con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- Soporte de audio de hasta 80 segundos por clip en el entrenamiento (aunque la inferencia puede procesar segmentos mas largos con el chunking adecuado).
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento explicito.

## Casos de uso

- Generacion de subtitulos para contenido audiovisual en ucraniano, ruso e ingles: el modelo produce directamente texto con mayusculas, puntuacion y digitos, eliminando la necesidad de postprocesado para formato de subtitulos. Adecuado para plataformas de video que necesitan subtitulos en multiples idiomas.
- Transcripcion de reuniones y videoconferencias multilingues: al soportar los tres idiomas en un solo modelo, se puede procesar una reunion donde los participantes alternan entre ucraniano, ruso e ingles sin cambiar de modelo ni de pipeline.
- Indexacion y busqueda de archivos de audio: transcripcion de archivos historicos de audio (entrevistas, archivos de radio) para hacerlos buscables por texto, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones.
- Analisis de contenido de YouTube y redes sociales: el modelo fue entrenado especificamente con datos de YouTube (YODAS v3.1), por lo que esta optimizado para el estilo de habla y las condiciones acusticas de ese tipo de contenido.
- Sistemas de atencion al cliente con transcripcion en tiempo real: con 607 millones de parametros, el modelo es lo suficientemente ligero para inferencia en GPU de consumo (una RTX 3090 fue suficiente para el entrenamiento), lo que permite desplegarlo en entornos con recursos limitados para transcribir llamadas o chats de voz.
- Investigacion linguistica y estudios comparativos ucraniano-ruso: la capacidad de transcribir ambos idiomas con un unico modelo y un tokenizer compartido facilita estudios de variacion dialectal, code-switching y diferencias lexicas entre ambos idiomas.
- Accesibilidad: generacion de subtitulos automaticos para personas con discapacidad auditiva en contenido en ucraniano, ruso e ingles, con la ventaja de que la salida ya incluye puntuacion y mayusculas para mejorar la legibilidad.

## Benchmarks y rendimiento

Resultados en FLEURS dev (1075 enunciados, 3,07 h). WER con reglas de evaluacion: sin distincion de mayusculas, sin puntuacion, ё = е, apostrofos unificados, numeros comparados tal como se escriben.

| Modelo | uk | ru | en | all |
|---|---:|---:|---:|---:|
| w2v-bert-v4, greedy | 10,17 | 11,48 | 22,08 | 15,35 |
| w2v-bert-v5, greedy | 8,00 | 6,55 | 12,33 | 9,27 |
| w2v-bert-v4 + `lm-wiki/` (alpha 0,4, beta -0,5) | 8,01 | 7,43 | 13,51 | 10,03 |
| w2v-bert-v5 + `lm/` (alpha 0,3, beta -0,5) | 7,55 | 6,60 | 10,82 | 8,56 |
| w2v-bert-v5 + `lm-wiki/` (alpha 0,4, beta -1) | 6,22 | 5,72 | 9,72 | 7,46 |

El ancho de haz es 64 en todas las filas con LM. Todas las lenguas mejoran respecto a v4: en greedy 2,2 puntos (uk), 4,9 (ru) y 9,8 (en); con `lm-wiki/` 1,8, 1,7 y 3,8 respectivamente. El optimo de pesos del LM es plano: `lm-wiki/` da 7,46-7,53 para alpha 0,3-0,5 y beta -1 a 0. No se utilizo FLEURS test. Antes de construir `lm-wiki/`, se eliminaron las frases de Wikipedia que compartian una secuencia de 8 palabras con FLEURS dev o test.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 607 millones de parametros. En fp32 requiere aproximadamente 2,4 GB solo para pesos; en bf16/fp16 unos 1,2 GB. Con activaciones y buffers de decodificacion, se estima un uso de 2-4 GB en fp16.
- GPU recomendadas: RTX 3090 (utilizada para el entrenamiento), RTX 4090, A100, H100. Cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 3070, RTX 4060 Ti, RTX 4090, entre otras.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Hugging Face Transformers, con soporte para decodificacion CTC y shallow fusion con KenLM. El repositorio incluye el wheel de `asr_features` necesario para la extraccion de caracteristicas (requiere Linux x86-64, glibc 2.34+, Python 3.10+). No se mencionan otras opciones como vLLM, llama.cpp u Ollama, que no son aplicables a un modelo ASR de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se realizo en una unica RTX 3090 durante aproximadamente 60 horas para 10 epocas, lo que sugiere una inferencia rapida en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto audio | Licencia | WER FLEURS dev (all) |
|---|---|---|---|---|---|
| speech-uk/w2v-bert-v5-fixed | 607 M | uk, ru, en | hasta 80 s (entrenamiento) | Apache 2.0 | 7,46 (con `lm-wiki/`) |
| speech-uk/w2v-bert-v4 | 607 M (estimado) | uk, ru, en | hasta 80 s (entrenamiento) | Apache 2.0 | 10,03 (con `lm-wiki/`) |
| whisper-large-v3 | 1550 M | multilingue (99 idiomas) | 30 s | MIT | no disponible en la informacion proporcionada |

La comparativa se limita a los modelos mencionados en la informacion disponible. No se han proporcionado datos de benchmarks de otros modelos ASR comparables en la informacion. El modelo v5-fixed mejora sustancialmente a su predecesor v4 en los tres idiomas, especialmente en ingles (de 22,08 a 12,33 en greedy). Frente a alternativas multilingues mas grandes como Whisper large-v3, este modelo es mas ligero (607 M frente a 1550 M) y esta especializado en tres idiomas concretos, lo que puede ofrecer ventajas en terminos de eficiencia y precision para esos idiomas, aunque no se dispone de datos comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta tres idiomas (ucraniano, ruso e ingles). No es adecuado para otros idiomas sin reentrenamiento.
- La salida incluye mayusculas, puntuacion y digitos, pero los numeros se comparan tal como se escriben: "18" y "eighteen" se consideran diferentes en la evaluacion, lo que puede afectar a la consistencia en la transcripcion de numeros.
- El modelo fue entrenado con datos de YouTube (YODAS v3.1), lo que puede introducir sesgos hacia el estilo de habla y las condiciones acusticas de esa plataforma. El rendimiento en otros dominios (audio telefonico, reuniones con ruido, habla espontanea) puede degradarse.
- Riesgo de alucinacion: como todo modelo ASR, puede generar texto que no corresponde al audio, especialmente en segmentos con ruido o silencio. El filtrado de datos de entrenamiento mitiga parcialmente este riesgo, pero no lo elimina.
- La decodificacion con shallow fusion requiere los modelos KenLM incluidos en el repositorio (`lm-wiki/` y `lm/`) y ajustar los hiperparametros alpha y beta. Sin LM, el WER es notablemente peor (9,27 frente a 7,46 en agregado).
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero se recomienda verificar el cumplimiento de las licencias de los datos de entrenamiento subyacentes (YODAS v3.1, FLEURS, Wikipedia) para aplicaciones comerciales.
- El modelo requiere el wheel `asr_features` incluido en el repositorio, que solo esta disponible para Linux x86-64 con glibc 2.34+ y Python 3.10+, lo que limita su despliegue en otros entornos sin adaptacion.
- No se han publicado resultados en FLEURS test, solo en dev, por lo que el rendimiento en datos no vistos puede diferir.
- El modelo no dispone de capacidades de tool calling, agentes ni razonamiento multi-paso, al ser un modelo puramente ASR.

## Enlaces

- Hugging Face: https://huggingface.co/speech-uk/w2v-bert-v5-fixed
- Modelo base: https://huggingface.co/speech-uk/w2v-bert-v5
- Modelo predecesor v4: https://huggingface.co/speech-uk/w2v-bert-v4
- Dataset YODAS v3.1: https://huggingface.co/datasets/espnet/yodas3.1
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Wikipedia monthly: https://huggingface.co/datasets/omarkamali/wikipedia-monthly
- Dataset de entrenamiento v4: https://huggingface.co/datasets/speech-uk/yodas-tinyasr-50h
- Repositorio extract-speech: https://github.com/RustedBytes/extract-speech
- Repositorio tinyasr: https://github.com/dkaraush/tinyasr
- Repositorio w2v-bert-fast: https://github.com/Wataru-Nakata/w2v-bert-fast
- Checkpoint epoca 1: https://huggingface.co/speech-uk/w2v-bert-v5/tree/8bf39471c2e64ea382949c523f5d6036e3659a06
- Checkpoint epoca 2: https://huggingface.co/speech-uk/w2v-bert-v5/tree/1c08e679a8a4cba29a2637b483eb19d150bfc3c1
- Checkpoint epoca 3: https://huggingface.co/speech-uk/w2v-bert-v5/tree/13fcb1e81e2a28fc08e8c3050513c5763730690a
- Checkpoint epoca 4: https://huggingface.co/speech-uk/w2v-bert-v5/tree/9e52eaf211af5f3e69469dbf179beb25c3f6b4f5
- Checkpoint epoca 5: https://huggingface.co/speech-uk/w2v-bert-v5/tree/11b5119334fe3582ed521fbf26c0ee91e2d96fe6
