# Synapsr/komz-max-v4

## Resumen

Komz Max v0.4 es un modelo de reconocimiento automático del habla (ASR) especializado en bretón, desarrollado por Synapsr dentro de la familia Komz. Se trata de un fine-tuning del checkpoint Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton, convertido a CTranslate2 para su uso con faster-whisper, lo que lo convierte en un reemplazo directo en producción para pipelines basados en Whisper. Resuelve el problema de la transcripción de alta precision en una lengua de bajos recursos como el bretón, donde los modelos multilingües genericos rinden de forma insuficiente.

El modelo parte de la arquitectura Whisper Large-v3-Turbo (809 millones de parametros, encoder de 128 mel y decoder de 4 capas) y se ha entrenado sobre 301,9 horas de audio en bretón de alta precision, combinando 76,2 horas de corpus humanos verificados, 220 horas de radio bretona de seis emisoras y 6 horas de frances. Se distribuye en dos variantes CTranslate2 (FP16 de 1.623 MB e int8_float16 de 819 MB) bajo licencia MIT.

Es relevante ahora porque la model card lo marca como version legacy, superada por Synapsr/komz-max-v0.5, que mantiene el mismo tamano y compatibilidad drop-in pero mejora la precision en todos los benchmarks declarados. Aun asi, v0.4 sigue siendo una referencia util para evaluar la evolucion de la familia y para despliegues que ya esten fijados a esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large-v3-Turbo (encoder 128-mel + decoder de 4 capas), convertido a CTranslate2 |
| Parametros totales | 809 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | FP16 (raiz) e int8_float16 (subcarpeta `int8/`) |
| Idiomas soportados | Breton (br), frances (fr) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (FP16 e INT8), compatible con faster-whisper |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Whisper Large-v3-Turbo, un transformer encoder-decoder con encoder convolucional sobre 128 bandas mel y un decoder reducido a 4 capas, lo que rebaja el coste computacional frente a Large-v3 completo manteniendo la calidad del encoder. Los pesos se han convertido a CTranslate2, formato que habilita inferencia optimizada con faster-whisper y cuantizacion INT8 sin perdida apreciable de precision segun los datos del autor.

El entrenamiento se realizo sobre 301,9 horas de audio en bretón de alta precision: 76,2 horas de corpus humanos verificados (multi-hablante y estudio), 220 horas de radio bretona de seis emisoras (Tier-1 Platinum) y 6 horas de frances. El autor indica pesos maestros en FP32 con AMP en BF16. La model card declara verificacion de fuga de datos (zero test leakage) respecto a los conjuntos de evaluacion Selaou, Public Gold y Common Voice 22.

## Capacidades

- Transcripcion de voz a texto en breton con calidad de produccion, incluyendo variantes dialectales como Gwenedeg/Vannetais segun las notas del autor.
- Transcripcion bilingüe bretón-frances en el mismo pipeline.
- Reconocimiento de audio de radio, estudio y habla espontanea multi-hablante.
- Inferencia por lotes y en streaming mediante faster-whisper y CTranslate2.
- Ejecucion en CPU y GPU, con soporte de cuantizacion INT8 para despliegues ligeros.
- No dispone de tool calling, agentes, vision ni audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado automatico de archivos de radio bretona: el modelo esta entrenado con 220 horas de seis emisoras, por lo que maneja bien el habla espontanea y las condiciones acusticas de emision; se integraria en un pipeline faster-whisper que procesa los ficheros y genera subtitulos SRT.
- Transcripcion de entrevistas y corpus orales para investigacion linguistica: con 14,46 % WER en Selaou Gold Radio, es adecuado para generar transcripciones base que luego se revisan manualmente, reduciendo el coste de anotacion.
- Digitalizacion de archivos sonoros en bretón: el modelo permite convertir fondos de archivo en texto indexable para bibliotecas y medios, con la variante INT8 de 819 MB para servidores sin GPU dedicada.
- Asistentes de voz para servicios publicos en Bretaña: transcripcion en tiempo real de consultas en bretón y frances con un solo modelo bilingüe, desplegado con faster-whisper sobre GPU consumer.
- Evaluacion comparativa de ASR para lenguas de bajos recursos: sirve como referencia de la familia Komz para medir mejoras frente a v0.5 y frente al checkpoint base Bretagne.
- Accesibilidad en contenidos audiovisuales: generacion de subtitulos para videos en bretón, con la variante FP16 (66,2x tiempo real en RTX 5080) para procesamiento por lotes de alta velocidad.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Tamano | Velocidad (RTX 5080) | Selaou Gold Radio (WER / CER) | Public Gold Dev (WER / CER) | Common Voice 22 Test (WER / CER) |
|---|---:|---:|---:|---:|---:|
| Komz Max v0.4 (CT2 FP16) | 1.623 MB | 66,2x RT | 14,46 % / 7,69 % | 46,03 % / 24,14 % | 5,11 % / 1,12 % |
| Komz Max v0.4 (CT2 INT8) | 819 MB | 50,2x RT | 14,48 % / 7,65 % | 45,53 % / 24,08 % | 4,91 % / 1,10 % |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton (CT2) | 1.620 MB | 54,9x RT | 15,10 % / 8,51 % | 52,21 % / 29,79 % | ~4,52 % (card del autor) |
| Synapsr/komz-mini-v0.3 (movil) | 136,5 MB | 86,3x CPU / 1.459x GPU | 19,02 % / 10,20 % | 46,00 % / 25,42 % | 22,52 % / 10,10 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para la variante FP16 y alrededor de 1 GB para INT8, incluyendo overhead de runtime.
- GPU recomendadas: RTX 5080 (66,2x tiempo real en FP16), RTX 4090, A100 y H100 para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM; la variante INT8 funciona tambien en CPU con throughput razonable (komz-mini alcanza 86,3x en CPU, referencia orientativa de la familia).
- Opciones de despliegue: faster-whisper (recomendado, es la libreria declarada), CTranslate2 directamente; no se distribuyen pesos GGUF ni safetensors para llama.cpp u Ollama.
- Latencia y throughput: 66,2x tiempo real en FP16 y 50,2x en INT8 sobre RTX 5080, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER Selaou Gold | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Komz Max v0.4 | 809 M | segmentos de 30 s | 14,46 % (FP16) | MIT | Hugging Face |
| Komz Max v0.5 | 809 M | segmentos de 30 s | 14,09 % (Selaou-Expert-Clean, segun card) | MIT | Hugging Face, sucesor recomendado |
| Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton | 809 M | segmentos de 30 s | 15,10 % | no disponible en la informacion | Hugging Face |
| Synapsr/komz-mini-v0.3 | no disponible (136,5 MB de pesos) | segmentos de 30 s | 19,02 % | no disponible en la informacion | Hugging Face, orientado a movil |

## Limitaciones y advertencias

- Version legacy: la model card indica que v0.4 esta superada por Synapsr/komz-max-v0.5, con el mismo tamano y compatibilidad drop-in pero mejor precision en todos los benchmarks declarados.
- El WER en Public Gold Dev es alto (46,03 % FP16), lo que indica baja robustez fuera de los dominios de entrenamiento (radio y estudio); no es adecuado como unico sistema para audio muy ruidoso o dialectos no cubiertos.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- La model card menciona una errata metodologica de diciembre de 2026 sobre cifras anteriores de Common Voice 22; conviene consultar la version vigente de la card antes de citar resultados.
- Riesgo de alucinacion y bucles de repeticion inherente a Whisper, aunque el autor declara cero bucles en CV22.
- Cobertura limitada a breton y frances; no es un modelo multilingüe general.
- Licencia MIT permite uso comercial, pero no se ofrece garantia alguna sobre el rendimiento en dominios no evaluados.
- No se distribuyen pesos en safetensors ni GGUF; el despliegue esta atado al ecosistema CTranslate2/faster-whisper.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/komz-max-v4
- Version sucesora: https://huggingface.co/Synapsr/komz-max-v0.5
- Checkpoint base: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_breton-transcription_breton
- Conversion del autor del base: https://huggingface.co/Synapsr/bretagne-whisper-ct2
- Modelo movil de la familia: https://huggingface.co/Synapsr/komz-mini-v0.3
- Sitio del proyecto Komz: https://komz.synapsr.io
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
