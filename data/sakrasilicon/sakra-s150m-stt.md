# sakrasilicon/sakra-s150m-stt

## Resumen

`sakra-s150m-stt` es un modelo de reconocimiento automático del habla (ASR, speech-to-text) desarrollado por Sakra Silicon, entrenado íntegramente desde inicialización aleatoria (sin pesos preentrenados copiados) sobre 195,45 horas (119.580 enunciados) de audio en indonesio con acentos regionales, ruido real y code-switching indonesio-inglés. Emplea una arquitectura Conformer híbrida CTC-atención propia (`SakraConformerForASR`) con 147,83 millones de parámetros y un tokenizador BPE de 1.024 tokens para indonesio e inglés.

El modelo destaca por su eficiencia: según la model card, supera a `openai/whisper-small` (241,7 M, 1,64 veces más grande) en los cuatro benchmarks de test estrictamente no vistos y a `openai/whisper-large-v3-turbo` (808,9 M, 5,47 veces más grande) en ruido de tráfico y habla de fondo, ejecutándose a 45,1 veces tiempo real en CPU (ONNX INT8, 146 MB) y 1.913 veces en GPU. Incluye dos modos de decodificación integrados (`hybrid` con beam search y `turbo_ctc` en una sola pasada) y una función de upcycling determinista para escalar a ~267 M o ~721 M-1.000 M.

Es relevante porque cubre un nicho poco atendido (ASR indonesio con acentos regionales javanés y sondanés) con un modelo compacto, licencia MIT y despliegue viable en hardware modesto, lo que facilita aplicaciones de transcripción en producción sin depender de modelos multilingües grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer híbrido CTC-atención (`SakraConformerForASR`), con convolución depthwise de doble kernel (k=9 y k=21), RoPE, Macaron SwiGLU, Pre-Norm RMSNorm y decoder de contexto de 4 capas |
| Parametros totales | 147.828.948 (147,83 M) |
| Parametros activos | No aplica (modelo denso; la model card menciona upcycling opcional a MoE disperso SwiGLU de ~721 M-1,0 B) |
| Longitud de contexto | No disponible (modelo de audio; no se especifica ventana máxima de audio) |
| Tipos de cuantizacion | ONNX INT8 preexportado (146 MB); pesos BF16 en safetensors (282 MB) |
| Idiomas soportados | Indonesio (id), inglés (en), javanés (jv), sondanés (su) |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16) y ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer híbrida CTC-atención entrenada desde cero con inicialización aleatoria. Entre sus innovaciones técnicas destacan: convolución depthwise de doble kernel (k=9 y k=21) diseñada para los acentos regionales indonesios (oclusivas aspiradas y sonoras pesadas javanesas bh/dh/gh/jh y finales glotales), RoPE, bloques Macaron SwiGLU, Pre-Norm RMSNorm, atención con estabilización suave Q/K mediante `16·tanh(x/16)`, GroupNorm en FP32, frontend DFT implementado con `unfold+matmul` (sin cuFFT ni cuDNN) y Self-Conditioned InterCTC en las capas [5, 11] junto con un decoder de contexto de 4 capas.

El entrenamiento utilizó 195,45 horas (119.580 enunciados) procedentes de los datasets espnet/yodas, fsicoli/common_voice_22_0, google/fleurs, google/mseb_svq, indonesian-nlp/librivox-indonesia y openslr/librispeech_asr, con audio multiacento, ruido real y code-switching indonesio-inglés. La model card no detalla el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO. Incluye dos modos de decodificación (`hybrid` con beam_size=3 y `turbo_ctc` CTC paralelo en una pasada) y una función `model.upcycle()` verificada para escalado de profundidad sin deriva en el paso 0 (drift 0,00e+00) hacia ~267 M o upcycling MoE disperso hacia ~721 M-1,0 B.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en indonesio, inglés, javanés y sondanés, con soporte de acentos regionales y code-switching indonesio-inglés.
- Dos modos de decodificación: `hybrid` (beam_size=3), con ortografía indonesia limpia, puntuación, mayúsculas y guarda de longitud acústica para evitar bucles de alucinación en silencio; y `turbo_ctc`, CTC paralelo en una sola pasada para streaming en tiempo real o transcripción masiva por lotes.
- Robustería frente a ruido acústico real: ruido de medios, habla de fondo/multitud y tráfico/motocicletas.
- Inferencia eficiente en CPU mediante ONNX INT8 (paridad del 99,27 % en CTC y 98,90 % en Hybrid frente a PyTorch FP32).
- Capacidad de escalado integrada mediante upcycling determinista (Depth Up-Scaling y MoE disperso).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de llamadas de atención al cliente en indonesio: el modo `hybrid` produce puntuación y mayúsculas correctas, y su robustez ante habla de fondo (29,09 % WER en multitud) lo hace adecuado para grabaciones telefónicas con ruido ambiental.
- Subtitulado y transcripción de contenido en vídeo con acentos regionales: el entrenamiento con fonología javanesa y sondanesa permite transcribir hablantes no estándar que los modelos multilingües genéricos degradan.
- Procesamiento por lotes a gran escala en CPU: el ONNX INT8 de 146 MB a 45,1 veces tiempo real permite transcribir archivos de audio en servidores sin GPU, por ejemplo para archivado de podcasts o entrevistas.
- Streaming en tiempo real en dispositivos de borde: el modo `turbo_ctc` en una sola pasada y el reducido tamaño del modelo facilitan la integración en aplicaciones móviles o embebidas con latencia baja.
- Análisis de conversaciones con code-switching indonesio-inglés: el tokenizador BPE de 1.024 tokens y los datos de entrenamiento con habla mezclada permiten transcribir reuniones bilingües.
- Monitorización de audio urbano o de tráfico: el modelo mantiene 33,94 % WER en ruido de tráfico/motocicletas, superando a whisper-large-v3-turbo (34,91 %), lo que lo hace útil para transcripción en entornos exteriores ruidosos.
- Base para ajuste fino en tareas ASR específicas: la licencia MIT y el entrenamiento desde cero facilitan adaptar el modelo a dominios concretos (médico, legal) sin restricciones de uso comercial.

## Benchmarks y rendimiento

Datos de la model card sobre 6.009 clips estrictamente no vistos (8,59 horas), con normalizador alfanumérico en minúsculas para WER/CER:

| Benchmark no visto | sakra-s150m Hybrid (147,8 M) | sakra-s150m Turbo-CTC | whisper-base (72,6 M) | whisper-small (241,7 M) | whisper-large-v3-turbo (808,9 M) |
|---|---|---|---|---|---|
| FLEURS id_id Test (n=665) | 15,47 % / 5,49 % | 21,53 % / 6,98 % | 38,59 % / 12,37 % | 19,37 % / 5,86 % | 7,17 % / 2,54 % |
| Common Voice 22 id Test (n=3.690) | 17,74 % / 6,43 % | 25,30 % / 9,06 % | 46,23 % / 20,63 % | 21,34 % / 8,11 % | 9,88 % / 3,44 % |
| MSEB-SVQ Real Noisy ID (n=1.404) | 26,00 % / 8,95 % | 36,17 % / 12,32 % | 75,40 % / 31,62 % | 38,30 % / 13,47 % | 22,17 % / 8,08 % |
| YODAS-ID Unseen Conversational (n=250) | 20,34 % / 8,05 % | 29,48 % / 10,96 % | 42,47 % / 22,34 % | 27,35 % / 16,48 % | 1,58 % / 0,82 %* |

*La model card advierte que en YODAS-ID las transcripciones de YouTube se filtraron y puntuaron con whisper-large-v3-turbo (puerta de acuerdo CER ≤ 0,10), lo que da a ese modelo una ventaja de autoacuerdo en esa partición; FLEURS, Common Voice 22 y MSEB-SVQ son benchmarks con etiquetas humanas independientes.

Prueba de estrés de ruido real (MSEB-SVQ, partición no vista disjunta por hablante):

| Condición de ruido | sakra-s150m Hybrid | whisper-base | whisper-small | whisper-large-v3-turbo |
|---|---|---|---|---|
| Voz limpia (n=486) | 20,08 % / 5,02 % | 68,70 % / 24,00 % | 31,26 % / 10,96 % | 13,44 % / 3,32 % |
| Ruido de medios (n=362) | 23,51 % / 6,62 % | 72,63 % / 29,22 % | 31,02 % / 8,18 % | 14,66 % / 3,55 % |
| Habla de fondo / multitud (n=147) | 29,09 % / 13,29 % | 94,38 % / 46,29 % | 32,58 % / 10,76 % | 33,08 % / 19,99 % |
| Tráfico / motocicletas (n=409) | 33,94 % / 14,05 % | 78,82 % / 37,37 % | 54,76 % / 22,03 % | 34,91 % / 13,33 % |

Velocidad y huella:

| Modelo / runtime | Params | Tamaño en disco | RTFx GPU (A100) | RTFx CPU | Paridad vs PyTorch FP32 |
|---|---|---|---|---|---|
| sakra-s150m ONNX INT8 Turbo-CTC | 147,83 M | 146,0 MB | No disponible | 45,10× | 99,27 % |
| sakra-s150m ONNX INT8 Hybrid | 147,83 M | 146,0 MB | No disponible | No disponible | 98,90 % |

La model card cita además 1.912,7 veces tiempo real en GPU para el modo Turbo-CTC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 147,83 M de parámetros en BF16 (~282 MB de pesos) el modelo cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre.
- GPU recomendadas: la model card cita A100 para las pruebas de RTFx; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada.
- Cabe en GPU consumer y en CPU: el ONNX INT8 de 146 MB funciona en CPU a 45,1 veces tiempo real, por lo que también es viable en portátiles y dispositivos de borde.
- Opciones de despliegue: biblioteca `transformers` con código personalizado (`sakra_conformer_stt`, requiere `trust_remote_code`), ONNX Runtime con el export INT8 incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje).
- Latencia y throughput: 1.912,7× RTFx en GPU (Turbo-CTC) y 45,1× RTFx en CPU con ONNX INT8; no se detallan latencias por utterance.

## Comparativa con modelos similares

| Modelo | Params | Idiomas | Licencia | FLEURS id_id WER | Common Voice 22 id WER | Disponibilidad |
|---|---|---|---|---|---|---|
| sakra-s150m-stt Hybrid | 147,8 M | id, en, jv, su | MIT | 15,47 % | 17,74 % | Hugging Face (safetensors + ONNX) |
| openai/whisper-small | 241,7 M | multilingüe | MIT | 19,37 % | 21,34 % | Hugging Face / OpenAI |
| openai/whisper-base | 72,6 M | multilingüe | MIT | 38,59 % | 46,23 % | Hugging Face / OpenAI |
| openai/whisper-large-v3-turbo | 808,9 M | multilingüe | MIT | 7,17 % | 9,88 % | Hugging Face / OpenAI |

Frente a whisper-small, sakra-s150m obtiene mejor WER en indonesio con un 39 % menos de parámetros; frente a whisper-large-v3-turbo, que gana en audio limpio, sakra-s150m es competitivo o superior en condiciones de ruido de tráfico y habla de fondo, con una huella 5,5 veces menor en parámetros y 146 MB en ONNX INT8. La model card no incluye comparativas con otros modelos ASR indonesios específicos (por ejemplo, wav2vec2 o modelos de la comunidad indonesia), por lo que esa comparación no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; el entrenamiento se centra en indonesio con acentos javaneses y sondaneses, por lo que el rendimiento en otras variantes regionales o dialectos no está caracterizado.
- Riesgo de alucinación: el modo `hybrid` incluye una guarda de longitud acústica para evitar bucles de alucinación en silencio, pero no se cuantifica la tasa de alucinación en otras condiciones; el modo `turbo_ctc` no menciona dicha guarda.
- Limitaciones de contexto o idioma: soporte declarado para id, en, jv y su; no se especifica la ventana máxima de audio ni el rendimiento en inglés fuera de code-switching.
- Restricciones de licencia: MIT, sin restricciones para uso comercial; el código personalizado requiere `trust_remote_code` en `transformers`, lo que implica ejecutar código del autor.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; la evaluación en YODAS-ID está parcialmente contaminada por el filtrado con whisper-large-v3-turbo; no se documentan pruebas con audio de más de cierta duración ni con muestras de 8 kHz (telefonía) de forma explícita; la licencia MIT cubre los pesos, pero conviene revisar la licencia de los datasets de entrenamiento (Common Voice, FLEURS, YODAS, LibriSpeech) para usos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/sakrasilicon/sakra-s150m-stt
- Repositorio de código o paper: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
