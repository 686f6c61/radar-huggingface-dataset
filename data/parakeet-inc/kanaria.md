# Parakeet-Inc/kanaria

## Resumen
Kanaria v1.0 es un modelo de reconocimiento automático de voz (ASR) para japones desarrollado por Parakeet-Inc, con aproximadamente 262 millones de parametros. Se publica como exportacion ONNX con arquitectura RNN-T (encoder, predictor y joiner) y esta disenado de forma explicita para inferencia rapida en CPU, lo que lo sitúa en la categoria de modelos ligeros de transcripcion.

El modelo es un fine-tuning de reazon-research/reazonspeech-k2-v2 y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion tanto en proyectos personales como comerciales. Su relevancia reciente radica en que combina una precision competitiva en japones con un coste computacional muy bajo: en las pruebas del autor alcanza un RTF de 0.016 en CPU de escritorio, permitiendo transcripcion en tiempo real sin GPU.

La release incluye pesos en FP32 e INT8 dinamico para el encoder, un ejemplo de inferencia en Python y soporte para decodificacion greedy y beam search. El ecosistema asociado (la aplicacion Parapper y su demo web) muestra que el modelo esta pensado para aplicaciones de transcripcion en vivo desde microfono o audio del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer): encoder + predictor + joiner |
| Parametros totales | ~262 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (utterance de 0.09 a 60 segundos por inferencia) |
| Tipos de cuantizacion | FP32 y INT8 dinamico (encoder.q8.onnx) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder.q8.onnx, decoder.onnx, joiner.onnx) |

## Arquitectura y entrenamiento
Kanaria v1.0 emplea una arquitectura RNN-T (Recurrent Neural Network Transducer) dividida en tres componentes exportados por separado a ONNX: un encoder (con proyecciones pointwise de ConvNeXt en la version INT8), un predictor RNN-T y un joiner. El preprocesado convierte el audio a 16 kHz mono y calcula caracteristicas Kaldi filterbank, segun se describe en el archivo model.json incluido en la release.

El entrenamiento parte del modelo base reazon-research/reazonspeech-k2-v2 mediante fine-tuning. La ultima epoca utilizo aproximadamente 44.300 horas de audio en japones, compuestas por ReazonSpeech v2.0 (34.806 h), YODAS v3 japones (6.788 h), YODAS v2 japones (2.678 h) y Common Voice 26.0 japones, split de entrenamiento (24 h). No se indica en la informacion disponible si se aplicaron tecnicas de RLHF, DPO u otras etapas de alineacion.

## Capacidades
- Reconocimiento automatico de voz en japones para utterances individuales de entre 0.09 y 60 segundos.
- Decodificacion greedy y beam search (anchura 4) sobre la misma arquitectura RNN-T.
- Inferencia en CPU con bajo coste computacional (RTF de 0.016 en greedy, 0.018 en beam search).
- Exportacion ONNX compatible con sherpa-onnx y con la aplicacion Parapper.
- No se documentan capacidades de traduccion, texto-a-voz, vision, tool calling ni agentes; esas funciones residen en la aplicacion Parapper, no en el modelo.

## Casos de uso
- Transcripcion en tiempo real desde microfono: el modelo procesa audio a 16 kHz mono con un RTF de 0.016 en CPU, por lo que puede alimentar aplicaciones de dictado o subtitulado en vivo sin GPU.
- Subtitulado de reuniones y videollamadas: al soportar utterances de hasta 60 segundos y decodificacion beam search, es adecuado para segmentar y transcribir intervenciones con precision (CER estricto de 6.14 en la media ponderada de asr-ja-bench).
- Integracion en aplicaciones de escritorio o moviles: la distribucion ONNX con encoder INT8 reduce el peso y permite ejecutar la transcripcion localmente, sin enviar audio a la nube.
- Pipeline de transcripcion por lotes en servidores sin GPU: el bajo RTF en CPU permite procesar horas de audio japones en hardware convencional, con coste energetico reducido.
- Base para sistemas de accesibilidad: transcripcion de audio del sistema o del microfono en herramientas de apoyo a personas con discapacidad auditiva, aprovechando la licencia Apache 2.0 para redistribucion.
- Alimentacion de pipelines de analisis de contenido: transcripcion de podcasts, clases o archivos de audio japoneses para indexacion, busqueda o resumen posterior con modelos de lenguaje.
- Evaluacion comparativa de ASR en japones: al publicar metricas CER con jacer sobre asr-ja-bench, sirve como referencia reproducible para investigacion en reconocimiento de voz japones.

## Benchmarks y rendimiento
Resultados publicados por el autor con CER (%) en los cinco conjuntos de asr-ja-bench, medidos con jacer. La media ponderada usa la duracion total de cada conjunto como peso. CER estricto comprueba la forma escrita, flex permite variantes ortograficas y kana compara lecturas.

| Modelo | Decodificacion | Media 5 conjuntos (strict / flex / kana) | FLEURS (strict) | JSUT (strict) | JVNV (strict) | TEDxJP-10K (strict) | SpeechBSD (strict) |
|---|---|---:|---:|---:|---:|---:|---:|
| Kanaria v1.0 | Greedy | 6.19 / 3.89 / 2.65 | 5.19 | 5.99 | 5.21 | **7.48** | **4.83** |
| Kanaria v1.0 | Beam search (width 4) | 6.14 / **3.85** / **2.58** | 5.02 | 6.02 | 4.72 | 7.52 | 4.94 |
| Haas-ja-v1.0 | Greedy | **6.12** / **3.85** / 2.87 | **3.67** | **5.32** | **4.53** | 8.35 | 5.47 |
| Parakeet TDT-CTC 0.6B ja | Greedy | 7.23 / 3.91 / 2.95 | 5.50 | 6.35 | 9.24 | 8.40 | 4.92 |
| ReazonSpeech k2-v2 (int8) | Greedy | 7.99 / 4.93 / 3.80 | 7.10 | 6.63 | 8.73 | 9.70 | 6.07 |

Velocidad de inferencia en CPU (sherpa-onnx 2.0.3, Python API, cuatro P-cores de Intel Core i9-12900K, 500 utterances de asr-ja-bench, mediana de RTF):

| Modelo | RTF en CPU |
|---|---:|
| Kanaria v1.0 (greedy) | 0.016 |
| Kanaria v1.0 (beam search, width 4) | 0.018 |
| ReazonSpeech k2-v2 | 0.014 |
| Parakeet TDT-CTC 0.6B ja | 0.028 (TDT) |
| Haas-ja-v1.0 | 0.027 |

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica si se ejecuta en CPU; el modelo esta pensado para CPU. El repositorio ocupa 1.3 GB, y la release ONNX incluye encoder FP32, encoder INT8 dinamico, decoder y joiner FP32.
- GPU recomendadas: no se documentan requisitos de GPU; el autor mide exclusivamente en CPU.
- Cabe en hardware consumer: si, disenado para CPU de escritorio; las pruebas se hicieron con cuatro P-cores de un Intel Core i9-12900K.
- Opciones de despliegue: ONNX Runtime mediante el ejemplo Python incluido, sherpa-onnx 2.0.3 (API Python) y la implementacion Rust de Parapper. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo ASR RNN-T).
- Latencia y throughput estimados: RTF de 0.016 en greedy y 0.018 en beam search width 4; es decir, procesa aproximadamente 60 veces mas rapido que el tiempo real en las condiciones medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / utterance | CER medio 5 conjuntos (strict) | RTF CPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kanaria v1.0 | ~262 M | 0.09-60 s | 6.14-6.19 | 0.016-0.018 | Apache 2.0 | Hugging Face, ONNX |
| Haas-ja-v1.0 | no disponible | no disponible | 6.12 | 0.027 | no disponible | Third Intelligence |
| Parakeet TDT-CTC 0.6B ja | ~600 M | no disponible | 7.23 | 0.028 (TDT) | no disponible | no disponible |
| ReazonSpeech k2-v2 | no disponible | no disponible | 7.99 (int8) | 0.014 | no disponible | Hugging Face |

Kanaria v1.0 se situa en precision muy cercana a Haas-ja-v1.0 (6.14 frente a 6.12 en CER estricto ponderado) con un RTF notablemente menor (0.016 frente a 0.027), y supera claramente a su modelo base ReazonSpeech k2-v2 en precision (6.19 frente a 7.99 en greedy) a costa de un RTF ligeramente superior (0.016 frente a 0.014).

## Limitaciones y advertencias
- Solo soporta japones; no se documenta ningun otro idioma.
- La inferencia esta limitada a utterances individuales de entre 0.09 y 60 segundos; no se describe un mecanismo de diarizacion, segmentacion larga ni streaming nativo.
- El modelo es un ASR puro: no incluye traduccion, TTS, vision ni razonamiento; esas funciones pertenecen a la aplicacion Parapper.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio no cuantificado en la informacion disponible; los benchmarks publicados corresponden a conjuntos especificos de japones.
- La evaluacion de velocidad se realizo en un hardware concreto (i9-12900K, cuatro P-cores) y con sherpa-onnx 2.0.3; el rendimiento puede variar en otras CPU o backends.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base reazon-research/reazonspeech-k2-v2 y los datasets de entrenamiento tienen sus propias condiciones que conviene revisar antes de un despliegue comercial.
- El ejemplo Python y el archivo model.json definen el preprocesado (16 kHz mono, Kaldi filterbank); usar otra configuracion puede degradar la precision.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Parakeet-Inc/kanaria
- README en japones: https://huggingface.co/Parakeet-Inc/kanaria/blob/main/README.ja.md
- Aplicacion Parapper (ASR en tiempo real): https://github.com/Parakeet-Inc/Parapper-ASR
- Demo web de Parapper: https://huggingface.co/spaces/Parakeet-Inc/parapper-browser
- Articulo tecnico en Zenn (japones): https://zenn.dev/parakeet_tech/articles/7f823ba46b11a0
- Dataset ReazonSpeech: https://huggingface.co/datasets/reazon-research/reazonspeech
- Blog de ESPnet YODAS v3: https://huggingface.co/blog/espnet/yodasv3
- Dataset ESPnet YODAS v2: https://huggingface.co/datasets/espnet/yodas2
- Anuncio de Common Voice 26.0: https://discourse.mozilla.org/t/release-live-mcv-scripted-speech-v26-0-and-spontaneous-speech-v4-0/148687
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Metricas jacer: https://github.com/third-intelligence/jacer
- Post de lanzamiento de Haas-ja-v1.0: https://third-intelligence.com/ja/posts/haas-ja-v1-release
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base: https://huggingface.co/reazon-research/reazonspeech-k2-v2
