# vanshnawander/sapc2-streaming-fastconformer-114m

## Resumen

SAPC streaming FastConformer 114M es un modelo de reconocimiento automatico del habla (ASR) en ingles, disenado especificamente para habla disartrica y otras formas de habla atipica. Lo desarrolla el usuario de Hugging Face vanshnawander como participacion en la Speech Accessibility Project Challenge (SAPC), y parte del modelo base `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi`, sobre el que se aplica un ajuste fino exhaustivo. Su propuesta principal es ofrecer una relacion precision-latencia competitiva en un entorno de streaming real y ejecutable en CPU.

Tecnicamente es un FastConformer hibrido RNN-T/CTC de 114 millones de parametros con streaming cache-aware. Emplea un contexto izquierdo de 70 frames (5,6 s) y un contexto derecho configurable de 1 frame (chunks de 160 ms) o 6 frames (chunks de 560 ms). Los pesos publicados son un "model soup": la media uniforme de diez ejecuciones de ajuste fino, lo que mejora la robustez frente a un unico entrenamiento.

Su relevancia actual reside en que aborda un nicho poco cubierto por los modelos ASR generalistas: el habla de personas con enfermedades neurodegenerativas o discapacidades motoras, donde los sistemas convencionales degradan mucho su precision. El modelo reporta un 13,45 % de WER en el conjunto de desarrollo completo de SAPC con chunks de 160 ms, con un tiempo mediano hasta la primera palabra estable de 0,76 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo FastConformer hibrido RNN-T/CTC, streaming cache-aware |
| Parametros totales | 114 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | contexto izquierdo de 70 frames (5,6 s); contexto derecho de 1 frame (160 ms) o 6 frames (560 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (formato nativo de NeMo) |

## Arquitectura y entrenamiento

El modelo es un FastConformer hibrido que combina cabezas RNN-T y CTC, con soporte de streaming cache-aware. La decodificacion recomendada y evaluada es RNN-T voraz (greedy), sin busqueda por haces ni modelo de lenguaje externo. La configuracion de contexto multi-lookahead permite operar con chunks de 160 ms o 560 ms segun el compromiso latencia-precision deseado.

El entrenamiento parte del modelo base de NVIDIA, ya ajustado previamente en rondas anteriores del proyecto sobre SAPC Train. A partir de ahi se entrenaron diez miembros independientes de 16.000 pasos cada uno con AdamW, learning rate 5e-5 (uno a 1e-4), batch efectivo de aproximadamente 60 s x 6 y EMA 0,9995. Todos usan contextos multi-lookahead `[70, 1]` y la mayoria tambien `[70, 6]`, con una penalizacion de retardo en RNN-T (lambda entre 0,005 y 0,01, mayoritariamente 0,0075) que empuja al modelo a emitir palabras antes. Los datos de entrenamiento incluyen SAPC Train con transcripciones verbatim, el mismo audio con transcripciones de un modelo profesor offline mayor (destilacion de conocimiento a nivel de secuencia), LibriSpeech train-clean-100, muestreo por etiologia que sobremuestrea paralisis cerebral y sindrome de Down, y aumentacion de velocidad (0,8-1,2x) y volumen sobre el habla disartrica. Los pesos finales son la media simple de los diez miembros; en un subconjunto de 1.000 utterances del Dev, el soup mejoro 0,27 puntos de WER a 160 ms respecto a su mejor miembro. No se uso habla sintetica.

## Capacidades

- Reconocimiento automatico del habla en ingles con streaming real, procesando audio fragmento a fragmento mediante la API cache-aware de NeMo (`conformer_stream_step`).
- Transcripcion de habla disartrica y atipica: Parkinson, ELA, ictus, sindrome de Down y paralisis cerebral.
- Decodificacion RNN-T voraz con baja latencia, sin beam search ni LM externo.
- Dos configuraciones de chunk (160 ms y 560 ms) para ajustar el compromiso latencia-precision.
- Salida con marcas de tiempo parciales y finales (TTFT, TTFT-stable, TTLT) adecuadas para interfaces en tiempo real.
- Ejecucion en CPU: un paso de streaming de 160 ms tarda unos 49 ms con 4 hilos (aproximadamente 0,3x tiempo real).
- No soporta tool calling, agentes, vision, audio de entrada mas alla de ASR ni capacidades multilingues.

## Casos de uso

- Subtitulado en tiempo real para personas con habla atipica: el modelo transcribe con chunks de 160 ms y un TTFT mediano de 0,76 s, lo que permite mostrar texto casi simultaneo al habla en videollamadas o clases.
- Comunicacion aumentativa y alternativa (AAC): integrado en aplicaciones de asistencia, convierte el habla disartrica en texto para personas con ELA o paralisis cerebral, donde los ASR generalistas fallan.
- Transcripcion de consultas clinicas: en entornos de neurologia o rehabilitacion, permite documentar sesiones con pacientes con Parkinson o secuelas de ictus sin depender de dictado manual.
- Asistentes de voz en el hogar para movilidad reducida: al ejecutarse en CPU y en streaming, puede desplegarse en dispositivos de bajo consumo para control por voz de personas con discapacidad motora.
- Investigacion en accesibilidad del habla: sirve como linea base reproducible para comparar mejoras en ASR de habla atipica sobre el conjunto SAPC Dev.
- Prototipado rapido en entornos sin GPU: su naturaleza CPU-friendly y su tamano de 114M permiten iterar en portatiles o servidores sin acelerador, con un coste de inferencia bajo.
- Evaluacion de latencia en pipelines de voz: util para medir TTFT y TTLT en arquitecturas de streaming antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados en SAPC Dev completo (47.929 utterances, 106,6 h), decodificacion RNN-T voraz en streaming real:

| Chunk (contexto derecho) | WER % | CER % |
|---|---|---|
| 160 ms (`[70, 1]`) | 13,45 | 9,18 |
| 560 ms (`[70, 6]`) | 12,90 | 8,85 |

Desglose por etiologia (160 ms / 560 ms):

| Etiologia | Utterances | WER 160 ms | CER 160 ms | WER 560 ms | CER 560 ms |
|---|---|---|---|---|---|
| Parkinson | 14.543 | 8,34 | 4,91 | 7,96 | 4,73 |
| ELA | 10.232 | 12,37 | 8,97 | 11,83 | 8,70 |
| Ictus | 3.963 | 14,27 | 9,67 | 13,67 | 9,18 |
| Sindrome de Down | 7.719 | 18,64 | 12,72 | 18,05 | 12,31 |
| Paralisis cerebral | 11.472 | 22,53 | 16,57 | 21,63 | 15,93 |
| Todos | 47.929 | 13,45 | 9,18 | 12,90 | 8,85 |

Latencia (harness Track 2 de SAPC, CPU, 114 grabaciones del Dev en tiempo real):

| Chunk | TTFT-stable mediana | TTFT-stable p90 | TTFT mediana | TTLT mediana |
|---|---|---|---|---|
| 160 ms | 0,762 s | 1,535 s | 0,745 s | 0,110 s |
| 560 ms | 0,989 s | 1,928 s | 0,975 s | 0,110 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 114M de parametros el modelo es muy ligero y puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria para un modelo de este tamano seria valida, pero el diseno esta orientado a CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna por el reducido tamano del modelo.
- Opciones de despliegue: NeMo (`nemo.collections.asr`), con `restore_from` y la API de streaming cache-aware (`conformer_stream_step`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: un paso de streaming de 160 ms tarda unos 49 ms con 4 hilos en CPU x86 consumer (aproximadamente 0,3x tiempo real); TTFT mediana de 0,745-0,762 s y TTLT mediana de 0,110 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER SAPC Dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAPC streaming FastConformer 114M | 114M | cache-aware, chunks 160/560 ms | 13,45 % (160 ms) | CC-BY-4.0 | Hugging Face |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi (base) | no disponible | streaming multi-lookahead | no disponible en esta informacion | no disponible en esta informacion | Hugging Face (NVIDIA) |
| Otros ASR generalistas en ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye resultados comparativos de otros modelos sobre SAPC Dev, por lo que no es posible una comparacion numerica directa con alternativas.

## Limitaciones y advertencias

- El WER sigue siendo elevado en paralisis cerebral (22,5 %) y sindrome de Down (18,6 %) frente a Parkinson (8,3 %).
- Solo admite ingles y audio mono a 16 kHz.
- Esta ajustado sobre habla leida y espontanea de SAPC; no se ha evaluado en otros dominios.
- Las cifras de latencia provienen de un unico harness en CPU y dependen del hardware y del numero de hilos.
- La decodificacion evaluada es RNN-T voraz sin LM; no se reportan resultados con beam search.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base de NVIDIA y de los datos SAPC.
- No se distribuye ningun dato de entrenamiento ni de evaluacion con el modelo.
- Riesgo de alucinacion y de transcripciones erroneas en habla muy degradada, especialmente en las etiologias con mayor WER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanshnawander/sapc2-streaming-fastconformer-114m
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Speech Accessibility Project Challenge (SAPC): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
