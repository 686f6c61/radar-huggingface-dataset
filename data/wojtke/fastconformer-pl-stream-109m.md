# wojtke/fastconformer-pl-stream-109m

## Resumen

fastconformer-pl-stream-109m es un sistema de reconocimiento automatico del habla (ASR) en polaco disenado para inferencia en streaming. Lo desarrolla el usuario wojtke a partir del modelo ingles stt_en_fastconformer_hybrid_large_streaming_multi de NVIDIA, adaptado y reentrenado sobre 880,1 horas de habla polaca publica. El modelo se presenta a la Polish ASR Leaderboard V2 y resuelve el problema de transcribir audio en tiempo real con baja latencia en un idioma con menos recursos que el ingles.

Tecnicamente es un encoder FastConformer cache-aware de 17 bloques y anchura 512, con salida CTC sobre 512 piezas SentencePiece. El checkpoint original era hibrido (CTC y transducer, 113,8 M de parametros); el autor lo convirtio a CTC puro porque la rama transducer nunca se entreno para polaco, quedando en 109,2 M de parametros. La grafica ONNX de streaming avanza 1,12 s por paso, lee una ventana de 121 tramas y atiende 70 tramas a la izquierda y 13 a la derecha, manteniendo cache de activaciones.

Su relevancia actual radica en que ofrece un sistema ASR polaco completo y empaquetado (grafo ONNX de 112,1 MB mas un modelo de lenguaje de palabras de 3-gram) con licencia CC BY-NC 4.0, pensado para prototipos y evaluacion, no para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder) con salida CTC; originalmente hibrido CTC + transducer |
| Parametros totales | 109,2 M (solo encoder CTC); 113,2 M contando el 3-gram (3,96 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de streaming: 121 tramas de entrada, 70 a la izquierda y 13 a la derecha; 1,12 s por paso, una trama de salida cada 80 ms |
| Tipos de cuantizacion | pesos de 8 bits en parte de las capas del grafo ONNX (model.mixed.onnx) |
| Idiomas soportados | polaco (pl) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | .nemo (NeMo) y ONNX (system/model.mixed.onnx, 112,1 MB) |

## Arquitectura y entrenamiento

El encoder es un FastConformer cache-aware de 17 bloques de anchura 512, con entrada log-mel de 80 bandas y una trama de salida cada 80 ms. La grafica de streaming procesa 112 tramas de caracteristicas por paso sobre una ventana de 121 tramas, guarda las activaciones previas en cache y nunca ve audio mas alla de la ventana que esta decodificando. La salida son 512 piezas SentencePiece polacas mas un token blank. El checkpoint hibrido original (CTC y transducer) se convirtio a CTC puro; la rama transducer nunca se entreno para polaco.

El entrenamiento se hizo en tres etapas continuadas sobre 880,8 h de habla polaca (880,1 h tras el filtro de longitud del entrenador). La etapa 1 uso 380,4 h de Multilingual LibriSpeech, VoxPopuli, FLEURS, Common Voice, CLARIN-PL Studio, subconjuntos PWr y YouTube filtrado; la etapa 2 sustituyo el YouTube filtrado por las 312,4 h completas; la etapa 3 anadio SpokesBiz, SpokesMix, DiaBiz y CLARIN Mobile. El autor documenta la exclusion de las grabaciones de validacion y test de la leaderboard y de solapamientos textuales conocidos. El sistema de streaming combina el modelo acustico con un modelo de lenguaje de palabras de 3-gram (692.819 palabras, 3,96 M de probabilidades y pesos de back-off) y busqueda prefix beam de anchura 32, con peso de 3-gram 0,3, bonus de palabra 1,0 y penalizacion de palabra desconocida -10,0.

## Capacidades

- Reconocimiento de voz en polaco en modo streaming y en modo offline (greedy CTC sobre la grabacion completa).
- Salida en minusculas, sin puntuacion y sin normalizacion de numeros (los numeros aparecen mayoritariamente como palabras, aunque pueden aparecer digitos).
- Eliminacion de tokens de vacilacion ("yyy", "eee", "mmm") en el sistema de streaming.
- Decodificacion con modelo de lenguaje de palabras de 3-gram integrado en el pipeline de streaming.
- Inferencia via ONNX Runtime y via NVIDIA NeMo.
- No soporta tool calling, agentes, vision, audio de entrada mas alla del ASR ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado en directo de reuniones y eventos en polaco: el grafo de streaming emite una trama cada 80 ms y avanza en pasos de 1,12 s, lo que permite generar subtitulos con latencia de aproximadamente un segundo sin esperar al final del audio.
- Transcripcion de notas de voz y mensajes de voz en aplicaciones moviles: el modelo de 109,2 M y el grafo ONNX de 112,1 MB caben en dispositivos con recursos limitados y permiten transcripcion local sin enviar audio a la nube.
- Indexacion y busqueda de contenido audiovisual en polaco: el modo offline (greedy CTC sobre la grabacion completa) sirve para transcribir archivos por lotes y alimentar indices de busqueda.
- Prototipado de asistentes de voz para polaco: el pipeline incluye modelo acustico y 3-gram con parametros de decodificacion fijados, lo que reduce el trabajo de integracion inicial.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible para comparar tecnicas de adaptacion de modelos ingleses a otros idiomas sobre 880,1 h de datos publicos.
- Evaluacion comparativa en la Polish ASR Leaderboard V2: el autor publica dos sistemas con nombres concretos (fastconformer-pl-109m-ctc-greedy-offline y fastconformer-pl-stream-109m) que pueden reproducirse con el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo ONNX pesa 112,1 MB y el 3-gram 45,0 MB; en la practica la huella en memoria es de unos cientos de MB incluyendo buffers de cache y activaciones, muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime, incluidas GTX 1060, RTX 3060, RTX 4090, A100 y H100; el modelo no requiere aceleradores de gran capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (via `python -m pl_stream_asr.transcribe`, segun RUNNING.md) y NVIDIA NeMo para el checkpoint `.nemo` (`EncDecCTCModelBPE`).
- Latencia y throughput: el streaming avanza 1,12 s de audio por paso con una trama de salida cada 80 ms; no se han publicado cifras de throughput ni de latencia extremo a extremo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastconformer-pl-stream-109m | 109,2 M (+3,96 M del 3-gram) | Streaming cache-aware, ventana de 121 tramas | Polaco | CC BY-NC 4.0 | Hugging Face |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi (modelo base) | 113,8 M (hibrido CTC + transducer) | Streaming cache-aware | Ingles | CC BY 4.0 | Hugging Face, NGC |
| Otros modelos ASR polacos de la Polish ASR Leaderboard V2 | no disponible | no disponible | Polaco | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion del autor.
- Solo reconoce polaco; no es multilingue.
- Salida sin puntuacion, sin mayusculas y sin normalizacion de numeros, lo que limita su uso directo en productos que requieran texto formateado.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados en el corpus de entrenamiento o vocabulario tecnico fuera del 3-gram.
- El modelo deriva de un checkpoint ingles y la rama transducer original nunca se entreno para polaco; el autor la descarto, lo que puede afectar a la calidad frente a sistemas nativos híbridos.
- El archivo `.nemo` conserva rutas de entrenamiento de NVIDIA y de la maquina del autor en su configuracion; NeMo no las usa en inferencia, pero conviene revisarlas antes de desplegar.
- El 3-gram se entreno con transcripciones que incluyen parte de los prompts de validacion de CLARIN Mobile (94 de 242), segun documenta el autor; tenerlo en cuenta al interpretar resultados en ese subconjunto.
- El sistema de streaming elimina tokens de vacilacion, lo que puede alterar transcripciones literales cuando se necesite fidelidad palabra por palabra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wojtke/fastconformer-pl-stream-109m
- Modelo base: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Polish ASR Leaderboard V2: https://huggingface.co/spaces/michaljunczyk/pl-asr-leaderboard-v2
- Dataset Multilingual LibriSpeech: https://huggingface.co/datasets/facebook/multilingual_librispeech
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice (scripted speech 26): https://huggingface.co/datasets/Peacockery/common-voice-scripted-speech-26
- Dataset CLARIN-PL Studio: https://huggingface.co/datasets/danijelkorzinek/ClarinStudioPL
- Dataset pl-asr-bigos-v2: https://huggingface.co/datasets/amu-cai/pl-asr-bigos-v2
