# sakrasilicon/sakra-s150m-stt

## Resumen

`sakra-s150m-stt` es un modelo de reconocimiento automatico del habla (ASR) de 147,83 millones de parametros desarrollado por Sakra Silicon y entrenado integramente desde inicializacion aleatoria, sin reutilizar pesos preentrenados. Emplea una arquitectura Conformer hibrida con cabezal CTC y decodificador atencional (`SakraConformerForASR`), un tokenizador BPE propio de 1.024 tokens para indonesio e ingles, y esta orientado a voz indonesia con acentos regionales (javanés, sundanés) y cambio de codigo indonesio-ingles.

El modelo se entreno con 195,45 horas (119.580 enunciados) procedentes de YODAS, Common Voice 22, FLEURS, MSEB-SVQ, LibriVox Indonesia y LibriSpeech. Su relevancia actual radica en que, con un 39 % de los parametros de `whisper-small`, supera a este en los cuatro conjuntos de prueba no vistos reportados por el autor, y en entornos de ruido real (trafico, voz de fondo) supera incluso a `whisper-large-v3-turbo`, que es 5,47 veces mayor.

Incluye dos modos de decodificacion integrados (hibrido con haz de 3 y CTC paralelo en una sola pasada), exportacion ONNX INT8 de 146 MB y una funcion de escalado determinista (`model.upcycle()`) para ampliar el modelo a 267M o ~721M-1.0B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido CTC + atencion (`SakraConformerForASR`) |
| Parametros totales | 147,83 M (147.828.948 en el Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX INT8 (exportado); BF16 en safetensors |
| Idiomas soportados | Indonesio (id), ingles (en), javanés (jv), sundanés (su) |
| Licencia | MIT |
| Formato de pesos | Safetensors (282 MB BF16) y ONNX INT8 (146 MB) |

## Arquitectura y entrenamiento

La arquitectura es un Conformer (`SakraConformerForASR`) con convolucion depthwise de doble nucleo (`k=9` y `k=21`) disenada para los acentos regionales indonesios, incluidas oclusivas aspiradas y sonoras javanesas (`bh/dh/gh/jh`) y finales glotales. Incorpora RoPE, bloques Macaron con SwiGLU, Pre-Norm RMSNorm, atencion con suavizado Q/K `16·tanh(x/16)`, GroupNorm en FP32 y un frontend DFT implementado con `unfold+matmul` (sin cuFFT ni cuDNN). La cabeza de salida combina InterCTC autoconfigurado en las capas `[5, 11]` con un decodificador de contexto de 4 capas.

El entrenamiento parte de inicializacion aleatoria y cubre 195,45 horas (119.580 enunciados) con datos de YODAS, Common Voice 22, FLEURS, MSEB-SVQ, LibriVox Indonesia y LibriSpeech. El modelo admite dos modos de decodificacion: `mode="hybrid"` con `beam_size=3`, que produce puntuacion y mayusculas y aplica una proteccion de longitud acustica contra bucles de silencio, y `mode="turbo_ctc"` en una sola pasada paralela. Tambien incluye `model.upcycle()` para escalado de profundidad sin deriva en el paso 0 (0,00e+00) hacia ~267M o para upcycling a MoE SwiGLU disperso (~721M-1.0B).

## Capacidades

- Reconocimiento automatico del habla en indonesio, javanés, sundanés e ingles.
- Manejo de acentos regionales indonesios y fonologia local.
- Cambio de codigo indonesio-ingles en una misma locucion.
- Modo hibrido con puntuacion, mayusculas y ortografia indonesia limpia.
- Modo CTC en una sola pasada para transcripcion masiva o streaming.
- Robustez frente a ruido real: trafico, ruido de medios, voz de fondo y multitud.
- Proteccion acustica de longitud contra alucinaciones en silencios.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Transcripcion de atencion al cliente: el modo hibrido produce texto con puntuacion y mayusculas listo para registro de llamadas, con buena tolerancia a ruido de fondo y cambio de codigo indonesio-ingles frecuente en soporte tecnico.
- Subtitulado de contenido en javanés y sundanés: el modelo cubre fonologia regional que los modelos genericos en indonesio suelen transcribir con mayor tasa de error.
- Transcripcion masiva en servidor CPU: con ONNX INT8 a 45,1x RTFx, permite procesar horas de audio en hardware sin GPU, adecuado para digitalizacion de archivos o podcasts.
- Streaming en tiempo real: el modo `turbo_ctc` en una sola pasada reduce latencia y evita el coste del haz de busqueda, util para dictado o interfaces de voz.
- Analisis de llamadas en entornos ruidosos: el modelo supera a `whisper-large-v3-turbo` en ruido de trafico (33,94 % frente a 34,91 % WER) y voz de fondo (29,09 % frente a 33,08 %), por lo que es preferible en audio capturado en calle o transporte.
- Despliegue en dispositivos con recursos limitados: los 146 MB del ONNX INT8 caben en memoria de dispositivos embebidos o moviles para transcripcion offline.
- Base para ajuste fino en tareas ASR indonesias: la licencia MIT y el entrenamiento desde cero facilitan adaptaciones a dominios concretos sin restricciones de pesos derivados.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre conjuntos de prueba no vistos (6.009 clips, 8,59 horas), con normalizador alfanumerico en minusculas para WER/CER:

| Benchmark no visto | sakra-s150m-stt Hybrid (147,8M) | sakra-s150m-stt Turbo-CTC | whisper-base (72,6M) | whisper-small (241,7M) | whisper-large-v3-turbo (808,9M) |
|---|---|---|---|---|---|
| FLEURS `id_id` Test (n=665) | 15,47 % / 5,49 % | 21,53 % / 6,98 % | 38,59 % / 12,37 % | 19,37 % / 5,86 % | 7,17 % / 2,54 % |
| Common Voice 22 `id` Test (n=3.690) | 17,74 % / 6,43 % | 25,30 % / 9,06 % | 46,23 % / 20,63 % | 21,34 % / 8,11 % | 9,88 % / 3,44 % |
| MSEB-SVQ Real Noisy ID (n=1.404) | 26,00 % / 8,95 % | 36,17 % / 12,32 % | 75,40 % / 31,62 % | 38,30 % / 13,47 % | 22,17 % / 8,08 % |
| YODAS-ID Unseen Conversational (n=250) | 20,34 % / 8,05 % | 29,48 % / 10,96 % | 42,47 % / 22,34 % | 27,35 % / 16,48 % | 1,58 % / 0,82 %* |

\*El autor advierte que las transcripciones de `id101` se filtraron con `whisper-large-v3-turbo`, lo que da ventaja de autoconcordancia a ese modelo en esta prueba.

Prueba de estres acustico (MSEB-SVQ, division no vista):

| Condicion de ruido | sakra-s150m-stt Hybrid | whisper-base | whisper-small | whisper-large-v3-turbo |
|---|---|---|---|---|
| Voz limpia (n=486) | 20,08 % / 5,02 % | 68,70 % / 24,00 % | 31,26 % / 10,96 % | 13,44 % / 3,32 % |
| Ruido de medios (n=362) | 23,51 % / 6,62 % | 72,63 % / 29,22 % | 31,02 % / 8,18 % | 14,66 % / 3,55 % |
| Voz de fondo / multitud (n=147) | 29,09 % / 13,29 % | 94,38 % / 46,29 % | 32,58 % / 10,76 % | 33,08 % / 19,99 % |
| Trafico / moto (n=409) | 33,94 % / 14,05 % | 78,82 % / 37,37 % | 54,76 % / 22,03 % | 34,91 % / 13,33 % |

Velocidad y huella:

| Runtime | Parametros | Tamano en disco | RTFx GPU (A100) | RTFx CPU | Paridad vs PyTorch FP32 |
|---|---|---|---|---|---|
| ONNX INT8 Turbo-CTC | 147,83M | 146,0 MB | No disponible | 45,10x | 99,27 % |
| ONNX INT8 Hybrid | 147,83M | 146,0 MB | No disponible | No disponible | 98,90 % |
| GPU (modo turbo_ctc) | 147,83M | No disponible | 1.912,7x | No disponible | No disponible |

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita; con 147,83M de parametros, el modelo en BF16 ocupa ~282 MB y en ONNX INT8 ~146 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: el autor reporta 1.912,7x RTFx en A100; por tamano cabe en RTX 3060, RTX 4060, RTX 4090 y similares sin problema.
- CPU: el ONNX INT8 alcanza 45,1x RTFx, viable en CPU sin GPU dedicada.
- Opciones de despliegue: Transformers (con `trust_remote_code` por `custom_code`), ONNX Runtime (artefacto INT8 incluido), y exportacion a otros runtimes desde safetensors. No se mencionan integraciones especificas con vLLM, llama.cpp u Ollama.
- Latencia y throughput: 1.912,7x RTFx en GPU A100 con `turbo_ctc`; 45,10x RTFx en CPU con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en indonesio | Disponibilidad |
|---|---|---|---|---|---|
| sakra-s150m-stt | 147,83M | No disponible | MIT | FLEURS 15,47 % WER; CV22 17,74 % | Hugging Face, ONNX INT8 |
| whisper-small | 241,7M | No disponible | MIT | FLEURS 19,37 %; CV22 21,34 % | Hugging Face, amplio ecosistema |
| whisper-large-v3-turbo | 808,9M | No disponible | MIT | FLEURS 7,17 %; CV22 9,88 % | Hugging Face |
| whisper-base | 72,6M | No disponible | MIT | FLEURS 38,59 %; CV22 46,23 % | Hugging Face |

El modelo supera a `whisper-small` en los cuatro benchmarks reportados con 1,64 veces menos parametros, y supera a `whisper-large-v3-turbo` en ruido de trafico y de voz de fondo, aunque este ultimo mantiene mejor precision en audio limpio y en Common Voice.

## Limitaciones y advertencias

- Todos los benchmarks son reportados por el autor; no hay evaluaciones independientes en la informacion disponible.
- Sesgo hacia indonesio y sus variantes regionales: el rendimiento en ingles u otros idiomas fuera de los cuatro declarados no esta documentado.
- El modelo no cubre tareas de traduccion, vision, audio generativo ni tool calling.
- Riesgo de alucinacion en silencios mitigado con proteccion de longitud acustica, pero no eliminado; no hay datos de tasa de alucinacion.
- El tokenizador BPE de 1.024 tokens es pequeno, lo que puede penalizar vocabulario fuera de dominio (terminos tecnicos, nombres propios).
- La licencia MIT permite uso comercial sin restricciones, pero el modelo se distribuye con `custom_code`, por lo que requiere `trust_remote_code=True` y revision del codigo antes de produccion.
- La longitud de contexto y la duracion maxima de audio admitida no estan especificadas en la informacion disponible.
- El conjunto YODAS-ID presenta una ventaja metodologica para `whisper-large-v3-turbo` segun el propio autor, por lo que esa cifra no debe tomarse como comparacion limpia.

## Enlaces

- Hugging Face: https://huggingface.co/sakrasilicon/sakra-s150m-stt
- Datasets referenciados:
  - https://huggingface.co/datasets/espnet/yodas
  - https://huggingface.co/datasets/fsicoli/common_voice_22_0
  - https://huggingface.co/datasets/google/fleurs
  - https://huggingface.co/datasets/google/mseb_svq
  - https://huggingface.co/datasets/indonesian-nlp/librivox-indonesia
  - https://huggingface.co/datasets/openslr/librispeech_asr
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
