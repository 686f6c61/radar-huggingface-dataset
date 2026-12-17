# zencastr/nemotron-3.5-asr-streaming-0.6b-hindi

## Resumen

`zencastr/nemotron-3.5-asr-streaming-0.6b-hindi` es un modelo de reconocimiento automático del habla (ASR) en hindi, obtenido mediante ajuste fino completo de `nvidia/nemotron-3.5-asr-streaming-0.6b`. Lo publica Zencastr, empresa de podcasting, con el objetivo de mejorar la transcripcion de audio conversacional en hindi grabado en su plataforma, un dominio con caracteristicas propias (turnos de habla, solapamientos, pistas separadas por hablante) que los modelos genericos de ASR suelen resolver con mayor tasa de error.

El modelo emplea una arquitectura FastConformer con decodificador RNNT, disenada para inferencia en streaming con control explicito del contexto de atencion ("look-ahead"). Cuenta con 648.268.960 parametros y se distribuye en formato NeMo (`.nemo`) y en GGUF cuantizado para ejecucion local con el runtime nativo NeMo-Speech.cpp. Su relevancia radica en que combina un tamano pequeno (0,6B) con un WER competitivo en hindi conversacional, lo que permite desplegarlo en CPU o GPU de consumo con baja latencia.

El ajuste fino se realizo con entrenamiento "noisy student" y filtro de acuerdo frente a un modelo profesor de mayor tamano (Indic-Transcribe Core), sobre un pool de 32.843 horas de conversacion en hindi con 37,84 millones de enunciados de 3.113 hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT (streaming ASR) |
| Parametros totales | 648.268.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica como ventana de texto; contexto de atencion configurable: `[56, 0]` (look-ahead de 80 ms) a `[56, 13]` (look-ahead de 1.120 ms) |
| Tipos de cuantizacion | GGUF `q8_0` (disponible en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Indic Open Model License 1.0 (`other`) |
| Formato de pesos | `.nemo` (NeMo) y `.gguf` |
| Modelo base | `nvidia/nemotron-3.5-asr-streaming-0.6b` |
| Tamano del repositorio | 5,0 GB |
| Libreria | NeMo |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es un encoder FastConformer acoplado a un decodificador RNNT (Recurrent Neural Network Transducer), un diseno habitual en ASR en streaming porque permite emitir tokens de forma incremental sin necesidad de reprocesar todo el audio. El parametro `att_context_size` controla el contexto de atencion del encoder y, por tanto, el compromiso entre latencia y precision: `[56, 0]` ofrece el look-ahead mas corto (80 ms) y `[56, 13]` el mas preciso de los probados (1.120 ms). El checkpoint viene configurado por defecto para hindi.

El entrenamiento parte del modelo base de NVIDIA y aplica un ajuste fino de todos los parametros en rondas sucesivas, siguiendo un esquema de "noisy student training" con filtro de acuerdo. En cada ronda, el estudiante (Nemotron 3.5 ASR) transcribe audio no etiquetado generando candidatos con varios haces y configuraciones de look-ahead, mientras un profesor de mayor tamano especializado en lenguas indias (Indic-Transcribe Core) transcribe los mismos enunciados. Solo se conservan como objetivos de entrenamiento los candidatos del estudiante que coinciden con el profesor tras normalizar mayusculas, puntuacion y espaciado. El pool de datos sin etiquetar comprende 32.843 horas de conversacion en hindi grabada en pistas separadas por hablante en Zencastr, con 37,84 millones de enunciados de 3.113 hablantes, con limites por hablante y por transcripcion unica para evitar sobrerrepresentacion.

## Capacidades

- Reconocimiento automatico del habla en hindi, con enfasis en audio conversacional (podcast, entrevistas, dialogos multi-hablante).
- Inferencia en streaming con latencia configurable mediante el parametro de look-ahead (`att_context_size`).
- Transcripcion por lotes de ficheros WAV mono a 16 kHz.
- Ejecucion en GPU o CPU con NeMo Speech, y en local con el runtime nativo C++ NeMo-Speech.cpp.
- Decodificacion RNNT con busqueda por haces (beam search) y multiples look-aheads durante la generacion de candidatos.
- No dispone de tool calling, capacidades de agente, vision, audio generativo ni modo de razonamiento: es un modelo puramente de transcripcion.

## Casos de uso

- Transcripcion de podcasts en hindi: el modelo se ajusto especificamente sobre conversaciones grabadas en Zencastr con pistas separadas por hablante, por lo que es adecuado para generar transcripciones de episodios completos con calidad superior a la de modelos genericos en este dominio.
- Subtitulado y accesibilidad en tiempo real: con `att_context_size=[56, 0]` (look-ahead de 80 ms) puede alimentar un pipeline de subtitulos en directo con latencia muy baja, a costa de un WER algo mayor.
- Actas y resumenes de reuniones en hindi: la transcripcion por lotes con `[56, 13]` (1.120 ms de look-ahead) maximiza la precision y sirve como entrada para un LLM posterior que genere resumenes o extraiga acciones.
- Moderacion y busqueda de contenido en plataformas de audio: al ser un modelo de 0,6B ejecutable en CPU via NeMo-Speech.cpp, permite indexar y buscar grandes catalogos de audio hindi sin depender de GPU.
- Investigacion en ASR para lenguas indias: el modelo y su metodologia de destilacion con filtro de acuerdo sobre datos no etiquetados son una referencia reproducible para experimentos de "noisy student" en hindi.
- Integracion en aplicaciones de grabacion y edicion: el runtime C++ ligero permite incrustar la transcripcion en herramientas de escritorio o moviles sin infraestructura de servidor.
- Evaluacion comparativa en benchmarks hindi: util como linea base open-weight de 0,6B para medir mejoras frente a modelos mayores en conjuntos como Voice Arena o IndicVoices.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Voice Arena Hindi (test, revision `a4b7375`) | OI-WER | 7,42 |
| IndicVoices Hindi, clips conversacionales (valid, revision `c96f908`) | WER | 20,3 |
| Vaani Hindi (test, revision `fd0c16b`) | WER | 18,6 |
| DAIS-2 Hindi, conjunto publico (revision `b04d0ef`) | WER | 11,4 |

El autor afirma que el modelo es el mas preciso entre los modelos open-weight en streaming para hindi conversacional de los que comparo, segun la figura 1 de la model card (OI-WER en Voice Arena frente a numero de parametros activos, donde se menciona a Nemotron 3.5 Transcribe con 34B totales y 4,3B activos como referencia). No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparativas numericas completas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 648M de parametros, en FP32 el peso ocupa aproximadamente 2,6 GB; en el GGUF `q8_0` disponible en el repo, alrededor de 0,65-0,7 GB, mas el overhead del runtime y del buffer de audio.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cualquier GPU con al menos 3-4 GB de VRAM deberia ser suficiente en FP32; el repo no lista GPU concretas.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,6B) y la existencia de un GGUF `q8_0`; el runtime NeMo-Speech.cpp permite ademas ejecucion en CPU.
- Opciones de despliegue: NVIDIA NeMo Speech (Python, `ASRModel.restore_from` con el checkpoint `.nemo`), NeMo-Speech.cpp (runtime nativo C++ con el GGUF `q8_0`), y la demo Space de Zencastr en el navegador.
- Latencia y throughput estimados: no disponibles. El look-ahead minimo es de 80 ms con `[56, 0]` y el maximo probado de 1.120 ms con `[56, 13]`; no se publican cifras de RTF ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / look-ahead | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zencastr/nemotron-3.5-asr-streaming-0.6b-hindi` | 648.268.960 | Configurable, 80 ms a 1.120 ms | OI-WER 7,42 en Voice Arena Hindi; WER 11,4 en DAIS-2 | Indic Open Model License 1.0 | Hugging Face (`.nemo`, GGUF `q8_0`) |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| `bodhan-ai/indic-transcribe-core` (profesor usado en destilacion) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Nemotron 3.5 Transcribe (mencionado en la figura 1) | 34B totales, 4,3B activos | no disponible | OI-WER representado en la figura 1, sin valor numerico en el texto | no disponible | no disponible |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a lo que cita la model card.

## Limitaciones y advertencias

- Solo soporta hindi (`hi`); no es multilingue ni cubre otras lenguas indias.
- Es un modelo de ASR puro: no genera texto libre, no razona, no hace tool calling ni procesa imagenes.
- Los resultados de benchmarks estan marcados como `verified: false` en el model-index; son cifras declaradas por el autor y no verificadas de forma independiente.
- La licencia Indic Open Model License 1.0 es una licencia "other" con terminos propios; es necesario revisar el texto completo antes de uso comercial.
- El WER en IndicVoices Hindi conversacional (20,3) es notablemente superior al de Voice Arena (7,42), lo que sugiere sensibilidad a la variabilidad de dominio y de condiciones de grabacion.
- El ajuste fino se realizo sobre audio grabado en Zencastr con pistas separadas por hablante; el rendimiento puede degradarse en audio con ruido, canales telefonicos o mezclas de hablantes no vistas en entrenamiento.
- La cuantizacion disponible en el repo es solo `q8_0`; no se han publicado otras variantes GGUF.
- El modelo base y el profesor empleados en la destilacion pueden arrastrar sesgos presentes en sus datos de entrenamiento, no cuantificados en la informacion disponible.
- No se publican cifras de latencia, throughput ni consumo de memoria, por lo que los requisitos de hardware deben validarse en el entorno de despliegue concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zencastr/nemotron-3.5-asr-streaming-0.6b-hindi
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia Indic Open Model License 1.0: https://huggingface.co/zencastr/nemotron-3.5-asr-streaming-0.6b-hindi/blob/main/licenses/Indic-Open-Model-License-1.0.md
- Demo Space: https://huggingface.co/spaces/zencastr/hindi-transcription
- NeMo Speech (repositorio): https://github.com/NVIDIA-NeMo/Speech/tree/99c252a77e7a1f57319618539882faa0d9c1abd2
- NeMo-Speech.cpp (runtime C++): https://github.com/NVIDIA/NeMo-Speech.cpp/tree/abb0523d8c9cd47737ebf0f6cbe389e5537ff0f8
- Ejemplo de streaming en el modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b#streaming-inference
- Modelo profesor Indic-Transcribe Core: https://huggingface.co/bodhan-ai/indic-transcribe-core
- Zencastr: https://zencastr.com/
- Centro de ayuda de Zencastr: https://support.zencastr.com/en
