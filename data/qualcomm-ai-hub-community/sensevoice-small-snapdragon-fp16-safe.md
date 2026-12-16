# qualcomm-ai-hub-community/sensevoice-small-snapdragon-fp16-safe

## Resumen

SenseVoice-Small FP16-Safe es una versión recompilada del modelo de reconocimiento automático del habla SenseVoiceSmall (de FunAudioLLM / Alibaba ModelScope) empaquetada como grafo ONNX estático para ejecutarse en la NPU Hexagon HTP de Qualcomm. La comunidad qualcomm-ai-hub-community la publica para resolver un fallo concreto: al compilar el SenseVoice-Small original a FP16 en Hexagon HTP v79 (Snapdragon 8 Elite / Galaxy S25), la varianza de las capas LayerNorm y las activaciones residuales del encoder SAN-M desbordaban el rango IEEE-754 FP16 (65.504), provocando salidas corruptas en 16 de 96 enunciados de prueba.

La solución aplicada es una reescritura matemáticamente equivalente del grafo, sin reentrenamiento: se sustituyen los 142 bloques LayerNorm descompuestos por una normalización de varianza basada en max-abs y se escalan los multiplicadores de la rama residual del encoder por 0,125. El resultado es un grafo ONNX de formas estáticas (ventana de 30 s, entrada `[1, 500, 560]`) con ArgMax integrado, listo para compilar con Qualcomm AI Hub a `qnn_dlc` o `precompiled_qnn_onnx` en FP16.

El modelo reconoce voz en inglés, chino mandarín, coreano, japonés y cantonés, y está pensado para despliegue en dispositivos Snapdragon 8 Gen 3, Snapdragon 8 Elite y QCS8275. Con 195,7 ms por ventana de 30 s en Snapdragon 8 Elite (RTF 0,0065), es relevante para aplicaciones de ASR en el borde con requisitos de latencia muy estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SAN-M (SenseVoice-Small), grafo ONNX estático para Hexagon HTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30 s (entrada `x=[1, 500, 560]`, salida `ids=[1, 504]`) |
| Tipos de cuantizacion | FP16 (Hexagon HTP); grafo FP16-safe |
| Idiomas soportados | en, zh, ko, ja, yue |
| Licencia | funasr-model-license-1.1 (FunASR Model Open Source License Agreement v1.1) |
| Formato de pesos | ONNX (`model.onnx` + `model.data`, ~895 MB) + `tokens.txt` SentencePiece |

## Arquitectura y entrenamiento

El modelo base es SenseVoice-Small de FunAudioLLM, un encoder SAN-M (Self-Attention with Non-autoregressive Modeling) orientado a reconocimiento de voz no autorregresivo. La versión publicada aquí no reentrena el modelo: mantiene los pesos originales y modifica únicamente el grafo ONNX para hacerlo numéricamente estable en FP16 sobre Hexagon HTP.

Los cambios técnicos aplicados son tres. Primero, se reescriben los 142 bloques LayerNorm descompuestos usando una normalización de varianza basada en max-abs, evitando el desbordamiento de `mean((x - mean)^2)` cuando `|x| > ~256`. Segundo, se escalan los multiplicadores de la rama residual en `encoders0`/`encoders` por 0,125, lo que es invariante bajo LayerNorm y mantiene las activaciones dentro del rango FP16 (el bloque `encoders.48` llegaba a 78.800, por encima de 65.504). Tercero, se fijan formas estáticas de entrada y se integra el ArgMax en el grafo para producir directamente `ids=[1, 504]`. La reescritura de LayerNorm se ha propuesto también upstream en `qualcomm/ai-hub-models#385`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, chino mandarín, coreano, japonés y cantonés.
- Detección de idioma y normalización de texto configurables mediante las entradas `language` y `text_norm`.
- Procesamiento de ventanas de audio de hasta 30 s con formas estáticas.
- Inferencia no autorregresiva (SAN-M), lo que reduce la latencia frente a decoders autoregresivos.
- Ejecución íntegra en NPU Hexagon HTP (100 % de capas en NPU en el perfil de Snapdragon 8 Elite).
- No soporta tool calling, agentes, visión ni audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción en tiempo real en dispositivos móviles: con 80,1 ms por ventana de 20 s en Snapdragon 8 Elite y RTF 0,0065 en ventana de 30 s, el modelo permite subtitulado o dictado en vivo sin salir del dispositivo.
- Asistentes de voz on-device en smartphones Snapdragon 8 Gen 3 / 8 Elite: el grafo FP16-safe evita las salidas corruptas que el SenseVoice-Small original produce en Hexagon HTP v79, lo que lo hace apto para producción en Galaxy S24/S25.
- Transcripción multilingüe en mercados asiáticos: cubre en, zh, ko, ja y yue en un único modelo, útil para aplicaciones de notas de voz o atención al cliente en la región.
- Procesamiento de audio en dispositivos IoT y automoción con QCS8275 (VENTUNO Q): 156,8 ms por ventana de 20 s y 259 MB de memoria pico de inferencia encajan en presupuestos de recursos ajustados.
- Pipelines de voz offline con privacidad: al ejecutarse en NPU local, el audio no sale del dispositivo, adecuado para grabaciones médicas o corporativas.
- Evaluación y benchmarking de ASR en el borde: los jobs de Qualcomm AI Hub referenciados (`jgd4e4y6g`, `j5wz2z045`, `jp44k462p`) permiten reproducir las métricas WER/CER en hardware real.

## Benchmarks y rendimiento

Resultados verificados en Qualcomm AI Hub con Hexagon HTP FP16 (bucket de 20 s, 96 clips EN/ZH/KO, smoke `hexavoice-dev-v1` con 100 % PASS):

| Dispositivo / SoC | Latencia | EN WER | ZH CER | KO CER | Host Match | Job |
|---|---:|---:|---:|---:|---:|---|
| Snapdragon 8 Elite (Galaxy S25) | 80,1 ms | 5,95 % | 6,56 % | 4,99 % | 96,9 % | `jgd4e4y6g` |
| Snapdragon 8 Gen 3 (Galaxy S24) | 116,4 ms | 5,95 % | 6,56 % | 4,99 % | 96,9 % | `j5wz2z045` |
| QCS8275 (VENTUNO Q) | 156,8 ms | 5,95 % | 6,56 % | 4,99 % | 96,9 % | `jp44k462p` |

Bucket de 30 s (`fp16_safe_30s`): Snapdragon 8 Elite, 195,7 ms por ventana completa de 30 s, RTF 0,0065 (~153× más rápido que tiempo real), memoria pico de inferencia 259 MB.

## Requisitos de hardware

- Memoria pico de inferencia: 259 MB en Snapdragon 8 Elite (FP16, 100 % NPU).
- Tamaño del grafo ONNX: ~895 MB (`model.onnx` + `model.data`).
- Hardware objetivo: NPU Hexagon HTP v79 en Snapdragon 8 Elite (Galaxy S25), Snapdragon 8 Gen 3 (Galaxy S24) y QCS8275 (VENTUNO Q).
- No está pensado para GPU de escritorio (A100, H100, RTX 4090); el grafo está optimizado para `qnn_dlc` / `precompiled_qnn_onnx`.
- Despliegue mediante Qualcomm AI Hub (`hub.submit_compile_job` con `--target_runtime precompiled_qnn_onnx --quantize_full_type float16`).
- Latencia: 80,1 ms (20 s, S8 Elite), 116,4 ms (20 s, S8 Gen 3), 156,8 ms (20 s, QCS8275), 195,7 ms (30 s, S8 Elite).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| SenseVoice-Small FP16-Safe (este) | no disponible | 30 s fijo | en, zh, ko, ja, yue | funasr-model-license-1.1 | ONNX / Hexagon HTP |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | 30 s | en, zh, ko, ja, yue | funasr-model-license-1.1 | PyTorch / ONNX; falla en HTP FP16 |
| Whisper Small (OpenAI) | ~244 M | 30 s | multilingüe | MIT | PyTorch / ONNX / CTranslate2 |
| Whisper Base (OpenAI) | ~74 M | 30 s | multilingüe | MIT | PyTorch / ONNX / CTranslate2 |

La ventaja diferencial de esta versión frente al SenseVoice-Small base es la estabilidad numérica en FP16 sobre Hexagon HTP; frente a Whisper, SenseVoice-Small es no autorregresivo (menor latencia) y cubre cantonés, pero no dispone de cifras públicas de parámetros en la información proporcionada.

## Limitaciones y advertencias

- Ventana de audio fija de 30 s: no admite entradas de longitud variable sin recompilar el grafo.
- Solo ASR: no realiza traducción, diarización, resumen ni generación de texto.
- Riesgo de alucinación en audio con ruido extremo o silencios largos, habitual en modelos ASR no autorregresivos.
- Licencia funasr-model-license-1.1: revisar condiciones antes de uso comercial; no es una licencia permisiva tipo MIT o Apache.
- El grafo está optimizado exclusivamente para Hexagon HTP v79 y SoCs listados; en otros aceleradores el rendimiento no está garantizado.
- Los benchmarks se han medido con 96 clips EN/ZH/KO; no hay cifras publicadas para JA ni YUE en la información disponible.
- El modelo es una derivación comunitaria (Team HexaVoice / OneVoice AI Challenge 2026), no una publicación oficial de Qualcomm ni de Alibaba.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/sensevoice-small-snapdragon-fp16-safe
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia FunASR: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- PR upstream LayerNorm FP16-safe: https://github.com/qualcomm/ai-hub-models/pull/385
- Job AI Hub Snapdragon 8 Elite: https://workbench.aihub.qualcomm.com/jobs/jgd4e4y6g/
- Job AI Hub Snapdragon 8 Gen 3: https://workbench.aihub.qualcomm.com/jobs/j5wz2z045/
- Job AI Hub QCS8275: https://workbench.aihub.qualcomm.com/jobs/jp44k462p/
