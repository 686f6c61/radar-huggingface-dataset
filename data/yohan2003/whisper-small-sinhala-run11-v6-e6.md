# Yohan2003/whisper-small-sinhala-run11-v6-e6

## Resumen

whisper-small-sinhala-run11-v6-e6 es un ajuste fino completo de openai/whisper-small (244M parametros) para reconocimiento automatico del habla (ASR) en sinhala. Lo desarrolla Yohan Jayasinghe en el marco de SinhaSpeech, una plataforma de accesibilidad para sinhala construida como proyecto del Departamento de Ingenieria de Software de la Universidad de Moratuwa (Sri Lanka). El modelo resuelve la transcripcion de audio en sinhala, un idioma con escasa representacion en los sistemas ASR multilingues genericos.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 241.734.912 parametros reales en safetensors y una ventana de procesamiento de 30 segundos por fragmento de audio. Se ha entrenado sobre la version stratified_v6 del dataset SinhaSpeech/sinhala-asr-data, que combina OpenSLR-52 con un corpus recopilado por el equipo, con particiones disjuntas por hablante.

Su relevancia actual radica en que alcanza un 16,38 % de WER y un 4,43 % de CER sobre un conjunto de test de 15.860 enunciados disjunto por hablante, con licencia Apache 2.0, lo que lo hace directamente utilizable en produccion para subtitulado, dictado y comandos por voz en sinhala sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por fragmento (generacion hasta 225 tokens) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers y conversion a CTranslate2 |
| Idiomas soportados | sinhala (si) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los pesos actualizados, sin LoRA) de openai/whisper-small, un transformer encoder-decoder con atencion estandar disenado originalmente para ASR multilingue y traduccion de voz. La entrada se procesa en ventanas de 30 segundos con espectrogramas log-Mel, y la decodificacion se realiza con `language="sinhala"`, `task="transcribe"` y `generation_max_length=225`.

El entrenamiento uso la particion stratified_v6 de SinhaSpeech/sinhala-asr-data, con 123.205 ejemplos de entrenamiento, 15.763 de validacion y 15.860 de test, todos disjuntos por hablante. Se aplico un learning rate de 3e-5 con decaimiento lineal y 500 pasos de warmup, batch efectivo de 64, 6 epocas y 11.556 pasos totales, en precision bf16 sobre una AMD Instinct MI300X con ROCm, con una duracion aproximada de 5,75 horas. La aumentacion de datos incluyo SpecAugment y, por clip con probabilidad 0,2, ruido gaussiano (SNR 20-30 dB), estiramiento temporal (0,9-1,1x) y desplazamiento de tono (+/-2 semitonos). La version v6 del dataset canonicaliza unas 2.954 instancias de palabra respecto a v5: variantes ortograficas a nivel de letra (ළ/ල, ණ/න), conjuntos con ZWJ y rakaransaya, pares de registro como la terminacion condicional -නං/-නම් y erratas en ingles en referencias con code-switching. No se menciona RLHF ni DPO; el ajuste es supervisado sobre transcripciones.

## Capacidades

- Transcripcion de voz a texto en sinhala con audio de 16 kHz mono.
- Procesamiento de audio en ventanas de 30 segundos, con `chunk_length_s=30` para grabaciones mas largas.
- Manejo de habla con code-switching parcial (terminos en ingles dentro de frases en sinhala), segun la limpieza de datos descrita.
- Robustez ante ruido y variaciones de velocidad y tono gracias a la aumentacion durante el entrenamiento.
- Generacion de transcripciones con marcas temporales a nivel de segmento propias de la pipeline de Whisper (no confirmado explicitamente en la model card).
- Conversion a CTranslate2 (faster-whisper) para inferencia de baja latencia en subtitulado en vivo.
- No soporta tool calling, agentes, vision ni audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado en vivo de clases universitarias: el modelo transcribe ventanas de 30 segundos con `chunk_length_s=30` y, convertido a faster-whisper, alimenta un pipeline de captioning en tiempo real, que es precisamente el caso de uso de la plataforma SinhaSpeech.
- Revision de transcripciones de reuniones y entrevistas: con un CER del 4,43 %, las transcripciones requieren correccion minima y son aptas para actas, subtitulos de archivo y busqueda textual posterior.
- Dictado por voz en aplicaciones de productividad: el modelo puede integrarse en editores de texto o formularios para convertir voz en sinhala a texto, con latencia baja si se sirve con CTranslate2.
- Comandos de voz manos libres: la plataforma SinhaSpeech incluye un modo de comandos por voz; el modelo transcribe la orden y un componente posterior la interpreta, lo que resulta util para accesibilidad de personas con movilidad reducida.
- Cuestionarios hablados y evaluacion oral: transcripcion de respuestas de estudiantes para su correccion automatica o semiautomatica, aprovechando la particion de test disjunta por hablante como referencia de generalizacion.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos para contenido audiovisual en sinhala, un idioma con poca cobertura en los sistemas ASR comerciales.
- Archivado y transcripcion de fondos de audio historicos o de medios: procesamiento por lotes de grabaciones de hasta 30 segundos por fragmento, con reventaneo manual para archivos largos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto | WER | CER |
|---|---|---|
| Validacion (epoca 6, 15.763 filas) | 19,61 % | 6,17 % |
| Test (15.860 filas, disjunto por hablante) | 16,38 % | 4,43 % |

Evolucion por epoca en validacion:

| Epoca | WER validacion | CER validacion | Perdida validacion |
|---|---|---|---|
| 1 | 29,44 % | 8,75 % | 0,2197 |
| 2 | 25,11 % | 7,50 % | 0,1771 |
| 3 | 22,60 % | 6,74 % | 0,1606 |
| 4 | 21,20 % | 6,48 % | 0,1327 |
| 5 | 20,04 % | 6,20 % | 0,1284 |
| 6 | 19,61 % | 6,17 % | 0,1316 |

Comparacion con otras ejecuciones del mismo proyecto (WER solo comparable entre ejecuciones que comparten particion de test):

| Ejecucion | Configuracion | WER test | CER test |
|---|---|---|---|
| run1 | datos v1 (particion distinta), FT completo, 4 epocas | 17,08 % | 3,49 % |
| run5 | datos v4 (disjunto por hablante), 4 epocas | 19,06 % | 4,90 % |
| run6-v5 | datos v5, 5 epocas | 17,15 % | 4,62 % |
| run10-v6 | datos v6, 5 epocas | 17,17 % | 4,71 % |
| run11-v6 (este modelo) | datos v6, 6 epocas | 16,38 % | 4,43 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 para los 241,7M parametros, en torno a 0,5 GB en fp16/bf16; la pipeline de transformers anade overhead por el procesamiento de espectrogramas y el buffer de audio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; A100, H100 o MI300X quedan sobredimensionadas para este modelo y solo se justifican para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para uso por lotes no interactivo.
- Opciones de despliegue: transformers con `pipeline("automatic-speech-recognition")`, CTranslate2/faster-whisper (usado por el proyecto para captioning en vivo), y servidores compatibles con la pipeline de transformers como TGI o vLLM con soporte de audio (no confirmado explicitamente para este checkpoint).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que la conversion a CTranslate2 se emplea para uso de baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER sinhala |
|---|---|---|---|---|---|
| whisper-small-sinhala-run11-v6-e6 | 241,7M | 30 s | si | Apache 2.0 | 16,38 % (test propio) |
| openai/whisper-small | 244M | 30 s | multilingue (99 idiomas) | Apache 2.0 | no disponible para sinhala |
| openai/whisper-large-v3 | 1,55B | 30 s | multilingue (99 idiomas) | Apache 2.0 | no disponible |
| whisper-small-sinhala-v6-e5 (run10) | 241,7M | 30 s | si | Apache 2.0 | 17,17 % (mismo test) |

No se dispone de resultados publicados de WER en sinhala para los modelos base de OpenAI en la informacion proporcionada, por lo que la comparacion cuantitativa con ellos no es posible. Frente a la ejecucion anterior del mismo autor (run10-v6), este modelo mejora 0,79 puntos de WER y 0,28 puntos de CER en el mismo conjunto de test.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con OpenSLR-52 y un corpus recopilado por el equipo; puede tener peor rendimiento en variedades dialectales, registros formales o voces infantiles poco representadas en esos datos.
- Alucinacion: como todo modelo de Whisper, puede generar texto plausible en segmentos de silencio, ruido o audio ininteligible; conviene aplicar deteccion de actividad vocal y umbrales de confianza en produccion.
- Limitacion de contexto: la ventana nativa es de 30 segundos; audios mas largos requieren fragmentacion con `chunk_length_s=30` o reventaneo manual, lo que puede introducir errores en los limites de fragmento.
- Limitacion de idioma: solo soporta sinhala; no es un modelo multilingue y no debe usarse para otros idiomas sin un ajuste adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el dataset de entrenamiento incluye OpenSLR-52 y datos propios, cuyas condiciones deben revisarse por separado si se redistribuye el modelo.
- Caveat de produccion: los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`); el WER de test inferior al de validacion se atribuye a que ambas particiones son disjuntas por hablante pero distintas, no a una mejora real.
- Divergencia leve: la perdida de validacion sube de 0,1284 a 0,1316 en la epoca 6 mientras WER y CER siguen mejorando; el autor lo describe como divergencia leve, no sobreajuste claro, pero conviene monitorizarlo en despliegues con datos propios.
- El repositorio no incluye checkpoints intermedios, solo el modelo final, lo que limita la reproducibilidad parcial del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yohan2003/whisper-small-sinhala-run11-v6-e6
- Modelo en Hugging Face (organizacion SinhaSpeech): https://huggingface.co/SinhaSpeech/whisper-small-sinhala-v6-e6-run11-best
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/SinhaSpeech/sinhala-asr-data
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- OpenSLR-52 (datos de sinhala): https://www.openslr.org/52/
