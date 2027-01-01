# paysan/cohere-meetings-2b

## Resumen

paysan/cohere-meetings-2b es un adaptador de rango 8 publicado por el usuario paysan sobre el modelo base congelado CohereLabs/cohere-transcribe-2.0, orientado a transcripcion de reuniones en ingles con etiquetado anonimo de hablantes (diarizacion). El adaptador anade una red de actividad objetivo (*target-activity network*) y actualizaciones de atencion, y contiene 3.213.312 parametros en 6.443.176 bytes. Su pipeline declarado es `automatic-speech-recognition` y la licencia es Apache 2.0.

El modelo no es un modelo generativo de texto ni un LLM al uso: es un modulo de post-procesado/inferencia que requiere probabilidades de actividad de hablante externas (ocho probabilidades independientes cada 10 ms, o una fuente compatible como NVIDIA Nemotron 3 Diarization) para producir transcripciones con etiquetas de hablante anonimas. La model card indica explicitamente que no reconoce identidades y que los numeros de hablante se reinician en cada grabacion.

Es relevante porque demuestra una via de bajo coste (un adaptador de ~3,2 M de parametros sobre un backbone congelado) para mejorar la diarizacion de reuniones: en 16 grabaciones adicionales de NOTSOFAR, el pipeline de investigacion reporta 20,94 % de cpWER normalizado frente a 31,43 % del mismo base congelado. El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de rango 8 sobre CohereLabs/cohere-transcribe-2.0 congelado (red de actividad objetivo y actualizaciones de atencion); backbone no detallado en la informacion disponible |
| Parametros totales | 3.213.312 parametros en el adaptador (6.443.176 bytes); parametros del modelo base no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en los tensores evaluados; el autor indica que los tensores publicados coinciden con el adaptador FP16 evaluado; otros formatos no disponibles |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors) |

## Arquitectura y entrenamiento

El adaptador aplica actualizaciones de atencion y una red de actividad objetivo de rango 8 sobre un backbone con transcribidor congelado (CohereLabs/cohere-transcribe-2.0). Requiere, ademas del audio de 16 kHz mono, ocho probabilidades independientes de actividad de hablante cada 10 ms; el autor advierte que PEFT generico y los pipelines ASR alojados no suministran esas probabilidades, por lo que debe usarse el cargador incluido (`python -m meetings.infer 2b input.wav words.json --weights adapter.safetensors --activity speakers.npy`) o la alternativa `--nemotron LIBRARY GGUF`.

Los datos de entrenamiento incluyeron AMI y mezclas simuladas de LibriSpeech. La evaluacion del pipeline de investigacion se realizo sobre 16 grabaciones adicionales de NOTSOFAR, con 12 hablantes que ya aparecian en grabaciones de evaluacion anteriores. No se menciona RLHF/DPO ni datos sobre numero de tokens, composicion completa del dataset o regimen de entrenamiento.

## Capacidades

- Transcripcion automatica de reuniones en ingles con marcas cronologicas y etiquetas de hablante anonimas.
- Diarizacion asistida mediante probabilidades de actividad de hablante suministradas externamente (8 canales, cada 10 ms, audio 16 kHz mono).
- Integracion con NVIDIA Nemotron 3 Diarization como fuente de actividad (argumento `--nemotron LIBRARY GGUF`).
- Reintento selectivo de repeticiones (*selective repetition retry*), segun la model card, usado en las puntuaciones reportadas.
- Soporte de tool calling / function calling: no disponible (el modelo no es generativo de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo ingles.
- Capacidades especiales (modo thinking, vision, audio): audio; modo thinking y vision no disponibles.

## Casos de uso

- Actas de reuniones en ingles: transcribir audio de 16 kHz mono y obtener texto con etiquetas de hablante anonimas para generar actas estructuradas; adecuado cuando el objetivo es separar intervenciones sin identificar personas.
- Analisis de grabaciones de investigacion (NOTSOFAR, AMI): reproducir la evaluacion del autor y comparar cpWER frente al backbone congelado, dado que el autor publica receta y contadores en `research/RECIPE.rst` y `research/counts.csv`.
- Preguntas y respuestas sobre reuniones: combinar la transcripcion diarizada con un LLM posterior para resumir o responder preguntas; el adaptador aporta la attribucion de hablante, que los ASR sin diarizacion no ofrecen.
- Integracion en pipelines de escucha de reuniones corporativas en ingles: el cargador incluido permite ejecutar localmente con Python 3.13 y `adapter.safetensors`, sin depender de servicios alojados.
- Preprocesado de datos de entrenamiento: generar transcripciones etiquetadas para construir datasets de diarizacion o de resumen de reuniones; el requisito de probabilidades de actividad externas se cubre con Nemotron 3 Diarization.
- Investigacion en adaptadores eficientes: servir como ejemplo reproducible de adaptador de rango 8 (~3,2 M de parametros) sobre un backbone congelado para mejorar tareas especificas sin reentrenar el modelo completo.
- Auditoria de calidad de transcripcion: comparar la atribucion de hablante con la transcripcion base en una muestra escuchando el audio, para detectar solapamientos omitidos o atribuidos a otro hablante.

## Benchmarks y rendimiento

| Metrica | cohere-meetings-2b | Base congelado (mismo backbone) |
|---|---|---|
| WER cronologico (16 grabaciones NOTSOFAR) | 24,95 % | no disponible |
| cpWER bruto | 23,05 % | no disponible |
| cpWER normalizado | 20,94 % | 31,43 % |
| DiPCo | empeora respecto al base (el autor no da cifra) | no disponible |

Las cifras corresponden al pipeline de investigacion del autor, sobre 16 grabaciones adicionales de NOTSOFAR, con 12 hablantes presentes en grabaciones de evaluacion previas e incluyendo reintento selectivo de repeticiones. El autor indica que los tensores publicados coinciden con el adaptador FP16 evaluado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no realiza esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa 6.443.176 bytes, pero el consumo vendra del backbone CohereLabs/cohere-transcribe-2.0, cuyo tamano y requisitos no se detallan.
- GPU recomendadas: no disponible; el autor solo indica requisitos de software (Python 3.13, `requirements.txt`, audio 16 kHz mono).
- Compatibilidad con GPU de consumo: no disponible; al tener un backbone ASR de la familia "transcribe", es esperable que quepa en GPUs de consumo, pero no hay dato verificado en la informacion.
- Opciones de despliegue: cargador propio del repositorio (`meetings.infer`), con el argumento `--activity` (archivo `.npy` con 8 probabilidades cada 10 ms) o `--nemotron LIBRARY GGUF`. El autor advierte que PEFT generico y pipelines ASR alojados no son compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Contexto | Rendimiento diarizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paysan/cohere-meetings-2b | 3.213.312 (rango 8) | no disponible | cpWER normalizado 20,94 % en 16 grabaciones NOTSOFAR | Apache 2.0 | Hugging Face, 0 descargas |
| paysan/cohere-meetings-nano | no disponible | no disponible | no disponible | no disponible | Hugging Face (enlace en la model card) |
| CohereLabs/cohere-transcribe-2.0 (base congelado) | n/a (modelo completo; tamano no disponible) | no disponible | cpWER normalizado 31,43 % en el mismo conjunto | no disponible | Hugging Face |
| Multi-Talker Parakeet | no disponible | no disponible | el autor menciona una comparacion local en `research/RECIPE.rst`, sin cifras en la informacion disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no reconoce identidades: las etiquetas de hablante son anonimas y los numeros se reinician en cada grabacion.
- Requiere probabilidades de actividad de hablante externas (8 canales cada 10 ms) o NVIDIA Nemotron 3 Diarization; sin ellas no funciona, y los pipelines ASR alojados y PEFT generico no las suministran.
- El solapamiento de voz puede omitirse o atribuirse a hablantes distintos; el autor recomienda verificar atribuciones importantes contra el audio.
- Solo ingles; no hay soporte multilingue declarado.
- Todos los 12 hablantes de la evaluacion habian aparecido en grabaciones de evaluacion anteriores, por lo que la generalizacion a hablantes nuevos no esta verificada en esos datos.
- Las cifras reportadas incluyen reintento selectivo de repeticiones, de modo que no son directamente comparables con un decodificado de una sola pasada.
- En DiPCo, ambos modelos empeoran el WER cronologico respecto al base, segun el autor.
- Aunque la licencia es Apache 2.0, el modelo base CohereLabs/cohere-transcribe-2.0 tiene su propia licencia no detallada en la informacion disponible; conviene revisarla para uso comercial.
- El repositorio figura con 0 descargas y 0 likes, y no se han publicado resultados de benchmarks fuera del propio autor.
- Riesgo de alucinacion: propio de los modelos ASR en segmentos con ruido o solapamiento; no hay datos especificos en la informacion proporcionada.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/paysan/cohere-meetings-2b
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/tree/e7a14c47621a0b2f905fe22e42f601ac0e218201
- Otro adaptador: https://huggingface.co/paysan/cohere-meetings-nano
- Codigo fuente y benchmarks: https://github.com/PaysanCorrezien/cohere-meetings
- Receta de investigacion: research/RECIPE.rst (en el repositorio de GitHub anterior)
- Contadores de evaluacion: research/counts.csv (en el repositorio de GitHub anterior)
