# Noobbbbb/whisper-small-bn-ctc

## Resumen

Whisper-small-bn-ctc es un modelo de reconocimiento automático del habla (ASR) para bengalí, publicado por el usuario Noobbbbb en Hugging Face. Se trata de una modificación del modelo Whisper-small: conserva únicamente el codificador (encoder) de `Noobbbbb/whisper-small-bn-v2` y lo remata con una cabeza CTC (Connectionist Temporal Classification) que genera el texto en una sola pasada, eliminando por completo el decodificador autoregresivo de Whisper.

El resultado es un modelo autocontenido de 102,4 M de parámetros y 205 MB en disco (frente a los 241,7 M de parámetros del Whisper-small completo con la misma profundidad de encoder), pensado para inferencia en dispositivo (on-device) y con una velocidad considerablemente mayor. Según la model card, frente al Whisper completo se obtiene aproximadamente 3,7 veces más velocidad en CPU para un clip de 5 segundos (2,03 s frente a 7,61 s).

La versión actual (v2, diciembre de 2026) se afinó conjuntamente con 450.000 clips adicionales en bengalí de la competición Bengali.AI Speech Recognition (OOD-Speech), mejorando de forma sustancial el WER respecto a la v1, que solo entrenaba la cabeza con el encoder congelado. Es un modelo monolingüe (bengalí) bajo licencia Apache 2.0, relevante para quien necesite ASR en bengalí con requisitos de latencia o de recursos muy ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder (transformer) + cabeza CTC (transformer encoder de 2 capas, 8 cabezas, dim 4x) |
| Parametros totales | 102,4 M |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Audio en tramos de 30 segundos; clips de cualquier duración se trocean en ventanas de 30 s (entrada de 16 kHz mono) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Bengalí (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,4 GB; modelo de 205 MB) |

## Arquitectura y entrenamiento

El modelo reutiliza el bloque codificador de Whisper-small de `Noobbbbb/whisper-small-bn-v2`, congelando las dos capas convolucionales de front-end y la tabla de posiciones, y sustituye el decodificador autoregresivo por una cabeza CTC de dos capas de transformer encoder (LayerNorm previa, activación GELU, dropout 0,0, proyección lineal final al vocabulario bengalí). La cabeza emite una etiqueta por frame, permitiendo decodificación greedy en una sola pasada sin autoatención autoregresiva. El vocabulario se restringe a caracteres bengalíes (rango Unicode U+0980–U+09FF).

En la v1, el encoder estaba congelado y solo se entrenó la cabeza CTC con 40.000 clips. En la v2 (actual) se entrenaron conjuntamente los bloques del encoder, la normalización final y la cabeza CTC con pérdida CTC sobre 450.000 clips nuevos extraídos del split de entrenamiento de la competición Bengali.AI Speech Recognition (fuente OOD-Speech, Rakib et al., 2023), excluyendo los 80.000 clips usados en la v1. El entrenamiento fue de una epoch con 28.125 actualizaciones, batch 16, AdamW, weight decay 0,01, learning rate 3e-5 con 300 pasos de warm-up y decaimiento coseno a 0, gradient clipping 1,0, precisión mixta fp16, sobre dos GPU T4 durante unas 7 horas, semilla 42. No se usó RLHF ni DPO; el entrenamiento es puramente supervisado con pérdida CTC. Existe una variante reducida de 8 bloques en `Noobbbbb/whisper-small-bn-ctc-lite`.

## Capacidades

- Reconocimiento automático del habla en bengalí (`bn`), con audio mono a 16 kHz.
- Transcripción de audio de cualquier duración: la utilidad incluida trocea el audio en fragmentos de 30 segundos.
- Decodificación CTC greedy en una sola pasada, sin decodificador autoregresivo (menor latencia).
- Normalización de texto bengalí incluida (normalización Unicode NFC y filtrado al rango de caracteres bengalíes).
- Uso autocontenido: el repositorio incluye encoder y cabeza, no requiere cargar el modelo base.
- No se documentan capacidades de visión, tool calling, agentes, detección de idioma ni modo thinking.

## Casos de uso

- Transcripción en dispositivo (on-device) de audio en bengalí en dispositivos móviles o embebidos: los 205 MB y los 102,4 M de parámetros, junto con la inferencia CTC sin decodificador, permiten ejecutar ASR local sin GPU dedicada.
- Subtitulación y actas de reuniones en bengalí: la utilidad `transcribe` gestiona clips de cualquier duración troceándolos en ventanas de 30 s, útil para generar transcripciones de grabaciones largas.
- Atención al cliente en bengalí: integración en pipelines de voz a texto para centros de llamadas, con una latencia en CPU de ~2 s para clips de 5 s según el autor.
- Procesado por lotes en CPU de archivos de audio a gran escala: la ganancia de 3,7x en CPU reduce coste de cómputo en clústeres sin GPU.
- Investigación ASR en lenguas con pocos recursos: punto de partida reproducible para bengalí, con versiones v1 y v2 documentadas y código de carga completo en la model card.
- Sistemas de accesibilidad: dictado y transcripción local sin enviar audio a la nube, adecuado para privacidad en aplicaciones para usuarios bengalíes.

## Benchmarks y rendimiento

Resultados de la v2 en los mismos 300 clips por conjunto, decodificación greedy sin modelo de lenguaje:

| Conjunto de prueba | WER v1 | WER v2 | CER v1 | CER v2 |
|---|---|---|---|---|
| FLEURS `bn_in` test | 0,381 | 0,271 | 0,109 | 0,078 |
| Common Voice 19 Bangla test | 0,383 | 0,245 | 0,098 | 0,058 |
| Validación Bengali.AI 80k (misma fuente que el entrenamiento) | 0,352 | 0,223 | 0,084 | 0,047 |

Comparación con el Whisper-small completo (v1, 200 clips, conjunto distinto — no comparable línea a línea con la tabla anterior):

| Conjunto | WER CTC | WER Whisper completo | CER CTC | CER Whisper completo |
|---|---|---|---|---|
| Validación (200 clips) | 33,8 % | 29,1 % | 8,0 % | 8,4 % |
| FLEURS `bn_in` (200 clips) | 38,1 % | 43,4 % | 11,0 % | 25,6 % |

Velocidad en CPU (un clip de 5 s): 2,03 s frente a 7,61 s del Whisper completo (3,7x más rápido).

## Requisitos de hardware

- VRAM estimada: ~205 MB en fp32 para los pesos; inferencia en CPU viable (el autor reporta 2,03 s por clip de 5 s en CPU).
- GPU recomendadas: no críticas; el modelo usa GPU si está disponible y CPU en caso contrario. El entrenamiento se hizo en T4.
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥1 GB de VRAM (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: inferencia vía `ctc_inference.py` del propio repositorio (PyTorch + safetensors + librosa); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 2,03 s por clip de 5 s en CPU (un solo hilo/GPU indeterminado, datos del autor). No se proporciona throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto audio | Licencia | WER FLEURS bn_in |
|---|---|---|---|---|---|
| Whisper-small-bn-ctc (este) | 102,4 M | Encoder + CTC | 30 s por tramo | Apache 2.0 | 0,271 (v2) |
| Whisper-small-bn-v2 (base) | 241,7 M | Encoder + decoder | 30 s | No disponible | 0,434 (v1, ref.) |
| Whisper-small-bn-ctc-lite | No disponible (8 bloques reducidos) | Encoder + CTC | 30 s por tramo | No disponible | No disponible |

El Whisper-small completo (241,7 M) es más pesado (~967 MB en fp32) y significativamente más lento en CPU; el CTC gana en CER en FLEURS y en velocidad, pero pierde algo en WER de validación (33,8 % frente a 29,1 % en v1).

## Limitaciones y advertencias

- Solo soporta bengalí (`bn`); no es multilingüe.
- Monolingüe y sin detección de idioma ni marcas de tiempo; la normalización elimina todo lo que no sea bengalí y espacio.
- El WER en FLEURS (0,271) y Common Voice (0,245) indica una tasa de error sustancial que puede no ser aceptable en producción sin modelo de lenguaje o post-procesado.
- Riesgo de alucinación en audio ruidoso o fuera de dominio: al ser CTC sin LM, los errores son directamente errores de transcripción.
- Los datos de entrenamiento vienen de una competición de Kaggle cuyas reglas prohíben la redistribución del audio; no se incluye audio en el repositorio.
- El conjunto de validación de la tabla v2 procede de la misma fuente que el entrenamiento, por lo que es un dato optimista.
- No se documentan cuantizaciones (GGUF, INT8, etc.) ni soporte en motores de inferencia estándar; el código de carga es manual.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc
- Modelo base (v2): https://huggingface.co/Noobbbbb/whisper-small-bn-v2
- Variante lite: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc-lite
- Dataset Noobbbbb/bengali-ai-asr-80k: https://huggingface.co/datasets/Noobbbbb/bengali-ai-asr-80k
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper OOD-Speech: https://arxiv.org/abs/2305.09688
- Competición Bengali.AI Speech Recognition: https://www.kaggle.com/competitions/bengaliai-speech
