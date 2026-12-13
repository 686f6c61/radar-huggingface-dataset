# StatsGary/wav2vec2-large-uk-ireland-accents

## Resumen

wav2vec2-large-uk-ireland-accents es un modelo de reconocimiento automatico del habla (ASR) en ingles obtenido por fine-tuning de facebook/wav2vec2-large-960h-lv60-self, el checkpoint wav2vec2-large auto-supervisado de Meta entrenado sobre 960 horas de LibriSpeech y 60.000 horas de audio LV-60k. Lo desarrolla StatsGary como ejemplo didactico dentro de la serie de tutoriales hug-and-tune (notebook `06_asr.ipynb`), y su objetivo es mejorar la transcripcion de acentos escoces, del norte de Inglaterra e irlandes, que el modelo base tiende a penalizar.

El modelo mantiene la arquitectura original de wav2vec2-large (encoder convolucional de features congelado mas un transformer de 24 capas y cabeza CTC) y anade una adaptacion ligera sobre 2.200 enunciados (3,521 horas) del dataset publico `ylacombe/english_dialects`. El entrenamiento se completo en 753 segundos sobre una Tesla T4 de Google Colab, lo que da una idea del caracter acotado y reproducible del experimento.

Es relevante porque demuestra que un ajuste de apenas tres horas de audio con etiquetas CTC puede reducir el WER en acentos britanicos e irlandeses concretos (de 9,6% a 8,7% en hablantes no vistos de los acentos de entrenamiento) sin degradar de forma apreciable el dominio original de LibriSpeech. No es un modelo de produccion generalista: es una referencia tecnica para quien quiera entender como se adapta un ASR a variantes dialectales con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (CNN feature encoder + transformer de 24 capas, cabeza CTC) |
| Parametros totales | 315.471.520 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; clips de 1,0 a 15,0 segundos a 16 kHz |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (ingles, con acentos escoces, norte de Inglaterra, irlandes y midlands) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un wav2vec2-large estandar: un feature encoder convolucional que procesa audio mono a 16 kHz y un transformer de 24 capas que produce representaciones contextualizadas, seguidas de una cabeza de clasificacion CTC. Durante el fine-tuning se congela el feature encoder y solo se ajusta la parte transformer y la cabeza CTC, lo que reduce el coste computacional y preserva las representaciones acusticas aprendidas en la fase auto-supervisada.

Los datos de entrenamiento son 2.200 enunciados (3,521 horas) del dataset `ylacombe/english_dialects`, en las configuraciones `scottish_female`, `scottish_male`, `northern_female`, `northern_male` e `irish_male`, con 29 hablantes en total. El schedule fue de 3 epocas, batch 4 con acumulacion 4, learning rate 1e-5, decaimiento lineal con 10% de warm-up, fp16 y SpecAugment activado. No se aplico RLHF ni DPO (no procede en ASR); la evaluacion usa decodificacion CTC greedy sin modelo de lenguaje. La innovacion principal es metodologica: separacion estricta de hablantes y de frases entre train y test (se eliminaron filas de entrenamiento que compartian frase con test o validacion), evaluacion con intervalos de confianza bootstrap y comprobacion explicita de olvido catastrofico en LibriSpeech.

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio mono a 16 kHz.
- Reconocimiento mejorado de acentos escoces, del norte de Inglaterra e irlandes frente al modelo base.
- Generalizacion parcial a un acento no visto en entrenamiento (midlands): WER 5,8% frente a 6,2% del base.
- Mantenimiento del rendimiento en el dominio original (LibriSpeech test.clean): WER 1,5%, identico al base.
- Salida en mayusculas, solo letras y apostrofos, sin puntuacion ni digitos (los numeros se escriben como palabras).
- No soporta tool calling, function calling, agentes, vision, audio de entrada mas alla de ASR ni modo thinking.
- Capacidad multilingue limitada al ingles; no se declaran otros idiomas.
- Integracion con la pipeline `automatic-speech-recognition` de transformers y con `AutoModelForCTC`.

## Casos de uso

- Transcripcion de entrevistas y grabaciones con hablantes britanicos o irlandeses: el ajuste reduce el WER entre 0,5 y 0,9 puntos en acentos escoces, norte de Inglaterra e irlandes, lo que se traduce en menos correcciones manuales en corpus de investigacion cualitativa.
- Subtitulado de contenido audiovisual regional: util para podcasts o videos con acentos del Reino Unido e Irlanda, siempre que el audio sea limpio y de un solo hablante y se acepte la ausencia de puntuacion.
- Generacion de transcripciones para corpus linguisticos: la salida en mayusculas sin puntuacion facilita el alineamiento y la normalizacion posterior en estudios de dialectologia.
- Prototipado rapido de ASR en entornos con recursos limitados: el modelo cabe en una GPU consumer y se entrena en minutos, lo que permite iterar sobre nuevos acentos con pocas horas de audio etiquetado.
- Docencia y aprendizaje de fine-tuning de wav2vec2: el repositorio incluye el notebook `06_asr.ipynb` y `predictions.jsonl` con todas las transcripciones de test, lo que lo convierte en material reproducible para cursos de NLP.
- Preprocesado de audio para pipelines de analisis de sentimiento o mineria de opiniones sobre grabaciones en ingles britanico, donde la transcripcion es un paso previo y no el producto final.
- Evaluacion comparativa de modelos ASR en dominios dialectales: sirve como linea base ajustada frente a wav2vec2-large-960h-lv60-self y otros checkpoints para medir el impacto de un fine-tuning ligero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), con decodificacion CTC greedy, sin modelo de lenguaje, y normalizacion identica de referencias y salidas:

| Test set | Enunciados | WER base | WER fine-tuned | CER base | CER fine-tuned | Cambio WER (IC 95%) |
|---|---|---|---|---|---|---|
| Hablantes no vistos, acentos de entrenamiento | 300 | 9,6% | 8,7% | 3,2% | 2,9% | -0,9 (-1,5 a -0,4) |
| Acento no visto (midlands) | 200 | 6,2% | 5,8% | 1,7% | 1,6% | -0,5 (-1,0 a +0,0) |
| LibriSpeech test.clean (muestra) | 100 | 1,5% | 1,5% | 0,5% | 0,5% | -0,1 (-0,4 a +0,3) |

Desglose por acento en el conjunto de test visto:

| Acento | Enunciados | WER base | WER fine-tuned |
|---|---|---|---|
| scottish | 155 | 10,2% | 9,4% |
| northern | 112 | 7,9% | 7,1% |
| irish | 33 | 12,8% | 10,6% |
| midlands (no visto) | 200 | 6,2% | 5,8% |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos mas activaciones; en fp16 alrededor de 0,7 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), RTX 3060, RTX 4090, A100 o H100 para lotes grandes. Para inferencia individual basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM; en CPU la latencia es mayor pero viable para audio corto.
- Opciones de despliegue: transformers con `AutoModelForCTC` y `AutoProcessor`, pipeline `automatic-speech-recognition`, y exportacion a ONNX. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la model card. El entrenamiento completo (414 pasos) tardo 753 segundos en una T4, lo que da una referencia del coste de reentrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StatsGary/wav2vec2-large-uk-ireland-accents | 315 M | clips 1-15 s a 16 kHz | 8,7% (acentos vistos), 5,8% (midlands), 1,5% (LibriSpeech) | cc-by-sa-4.0 | Hugging Face |
| facebook/wav2vec2-large-960h-lv60-self | 315 M | clips a 16 kHz | 9,6% / 6,2% / 1,5% en los mismos test sets | MIT (modelo base) | Hugging Face |
| facebook/wav2vec2-base-960h | 95 M | clips a 16 kHz | no disponible en esta ficha | MIT | Hugging Face |
| Whisper large-v3 (OpenAI) | no disponible | 30 s por ventana | no disponible en esta ficha | MIT | Hugging Face / OpenAI |

La comparacion directa mas fiable es con el modelo base, ya que comparte arquitectura, tokenizer y protocolo de evaluacion. Frente a Whisper, el modelo aqui descrito es mucho mas pequeno y ligero, pero no ofrece puntuacion, digitos ni deteccion de idioma, y su cobertura de acentos es limitada a los grupos entrenados.

## Limitaciones y advertencias

- Solo habla leida: el corpus son frases preparadas en salas silenciosas; audio conversacional, con ruido o de campo lejano degradara el WER de forma significativa.
- Pocos acentos y hablantes: 29 hablantes de entrenamiento en tres grupos de acento; muchos acentos del Reino Unido e Irlanda no estan representados y no se puede asumir un rendimiento homogeneo.
- El acento irlandes es el mas dificil para el modelo ajustado (WER 10,6%), y el WER por hablante oscila entre 4,1% y 15,3%, con alta varianza en muestras pequenas.
- Sin modelo de lenguaje, sin puntuacion y sin digitos: los nombres propios y las palabras poco frecuentes son fuentes frecuentes de error.
- Etiquetas de hablante no verificadas de forma independiente: el `speaker_id` del corpus se reutiliza entre configuraciones, por lo que la separacion se hizo por configuracion mas id.
- Clips limitados a 1,0-15,0 segundos: hay que dividir el audio largo antes de transcribir.
- No apto para transcripcion de grabaciones privadas, clinicas o legales sin evaluacion propia y consentimiento de los hablantes.
- Licencia cc-by-sa-4.0: permite uso comercial pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar la compatibilidad con el producto.
- Riesgo de alucinacion acustica: como todo ASR CTC, puede producir palabras plausibles donde el audio es ambiguo, sin senal de confianza calibrada.
- Resultados de benchmarks no verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/wav2vec2-large-uk-ireland-accents
- Modelo base: https://huggingface.co/facebook/wav2vec2-large-960h-lv60-self
- Repositorio del tutorial hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Dataset de dialectos: https://huggingface.co/datasets/ylacombe/english_dialects
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
