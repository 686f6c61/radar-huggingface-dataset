# sakasegawa/vap_jp_kyoto-GGUF

## Resumen

`sakasegawa/vap_jp_kyoto-GGUF` es una conversión al formato GGUF propio de speech.cpp del modelo MaAI VAP v3 Kyoto Japanese, un clasificador de audio especializado en Voice Activity Projection (VAP) y gestión de turnos de conversación (turn-taking) para japonés. Lo publica el usuario sakasegawa a partir del checkpoint original de maai-kyoto, y su función es predecir, cada 80 ms, la actividad futura de dos hablantes con hasta 2,4 segundos de antelación, lo que permite construir sistemas de diálogo hablado que anticipan cuándo debe intervenir cada interlocutor.

El repositorio agrupa cinco variantes con distintos tamaños y precisiones (desde 59M en F32 hasta 4,1B en F16), e incluye los codificadores de voz necesarios (entre ellos Mimi de Kyutai y componentes derivados de Nemotron streaming ASR y Voxtral Mini Realtime). Es relevante ahora porque los ficheros usan un layout GGUF específico de speech.cpp 0.20.1 o superior, incompatible con llama.cpp, LM Studio y Ollama, lo que lo convierte en una pieza de infraestructura para pipelines de voz en tiempo real más que en un modelo de texto convencional.

La conversión está pensada para audio sincronizado a 16 kHz mono, una pista por hablante, y las variantes "mc" incorporan entrenamiento con ruido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red VAP (Voice Activity Projection) con codificadores de voz; detalles internos no disponibles |
| Parámetros totales | 4.133.816.663 (metadatos del Hub, suma del repo); por variante: 59M (medium), 674M (mediump) y 4,1B (large) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de predicción de hasta 2,4 s hacia delante, paso de 80 ms |
| Tipos de cuantización | F32 (medium, mediump y sus variantes mc) y F16 (large) |
| Idiomas soportados | japonés (ja) |
| Licencia | other, `maai-vap-and-encoder-licenses` (cuatro ficheros de licencia por componente) |
| Formato de pesos | GGUF con layout propio de speech.cpp (no compatible con llama.cpp, LM Studio ni Ollama) |

## Arquitectura y entrenamiento

El modelo original es una red VAP que opera sobre representaciones de audio extraídas por codificadores de voz. El conversor de speech.cpp reempaqueta la red VAP y únicamente las capas del codificador utilizadas para la predicción, de modo que cada fichero GGUF contiene el checkpoint de Kyoto Japanese junto con sus codificadores. El modelo base declarado es `maai-kyoto/vap_jp_kyoto`, con dependencias de `kyutai/mimi`, `nvidia/nemotron-3.5-asr-streaming-0.6b`, `maai-kyoto/nemotron-streaming-onnx` y `mistralai/Voxtral-Mini-4B-Realtime-2602`, todos fijados a commits concretos en la model card.

La tarea es de clasificación de audio: con una grabación sincronizada de 16 kHz mono por hablante, el modelo emite cada 80 ms una predicción de actividad para ambos hablantes hasta 2,4 segundos en el futuro. Las variantes con sufijo `mc` se entrenaron con ruido. El fichero large se obtuvo aplicando `speech quantize --type f16` sobre el checkpoint en F32; el resto se distribuye en F32. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Predicción de actividad de voz (VAP) para dos hablantes simultáneos, con horizonte de hasta 2,4 s y resolución de 80 ms.
- Gestión de turnos de conversación (turn-taking): anticipa cuándo va a hablar o dejar de hablar cada interlocutor.
- Clasificación de audio en streaming sobre pistas sincronizadas a 16 kHz mono.
- Variantes robustas al ruido (`mc`) entrenadas con ruido, orientadas a entornos reales.
- Ejecución mediante CLI (`speech vap`) y servidor (`speech serve`) de speech.cpp.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües más allá del japonés.

## Casos de uso

- Agentes de voz en tiempo real: el modelo predice la actividad futura de ambos hablantes con 2,4 s de antelación, lo que permite decidir cuándo el asistente debe tomar la palabra sin solaparse con el usuario.
- Atención al cliente telefónica: con dos pistas sincronizadas (cliente y agente), el modelo detecta pausas y solapamientos para gestionar barge-in y evitar cortes incómodos en la conversación.
- Sistemas de diálogo con interrupción (barge-in) en japonés: la predicción a 80 ms permite reaccionar a la intención de hablar del usuario antes de que termine la frase.
- Evaluación de grabaciones de call center: ejecutando el modelo sobre pares de pistas se obtienen marcas de actividad y turnos que sirven para analizar solapamientos y tiempos de respuesta.
- Robots sociales y kioscos interactivos: la variante medium (0,236 GB en F32) ofrece RTFx de 4,64 a 5,06 en Apple M5, adecuada para dispositivos con recursos limitados que necesitan latencia de frame de unos 14-15 ms.
- Investigación en análisis de conversación: los ficheros JSON con la salida de `speech info --json` permiten reproducir y comparar resultados frente a la implementación de referencia de MaAI.
- Pipelines de voz embebidos con requisitos de privacidad: al ejecutarse localmente con speech.cpp, el audio no sale del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión de la tarea en la información disponible. La model card incluye medidas de concordancia numérica frente a la implementación de MaAI (SNR, no evalúan decisiones de cuándo hablar) y medidas de velocidad en Apple M5 con 32 GB, macOS 26.2 y Metal:

| Checkpoint | Tipo | M5 CPU | M5 Metal | Mayor diferencia absoluta en Metal |
|---|---|---|---|---|
| `vap_v3_medium_jp_kyoto` | F32 | 106,0 dB | 99,4 dB | 2,16e-05 |
| `vap_v3_medium_mc_jp_kyoto` | F32 | 113,7 dB | 107,6 dB | 3,84e-05 |
| `vap_v3_mediump_jp_kyoto` | F32 | 107,6 dB | 102,1 dB | 2,52e-05 |
| `vap_v3_mediump_mc_jp_kyoto` | F32 | 109,0 dB | 103,2 dB | 4,14e-05 |
| `vap_v3_large_jp_kyoto` | F16 | 64,9 dB | 72,3 dB | 3,61e-04 |

| Nombre de catálogo | Tipo | RTFx | Latencia mediana por frame |
|---|---|---|---|
| `vap-medium-mc-jp-kyoto` | F32 | 4,64 | 15,3 ms |
| `vap-medium-jp-kyoto` | F32 | 5,06 | 14,2 ms |
| `vap-mediump-mc-jp-kyoto` | F32 | 1,74 | 39,6 ms |
| `vap-mediump-jp-kyoto` | F32 | 1,12 | 66,2 ms |
| `vap-large-jp-kyoto` | F16 | 0,75 | 102,0 ms |

El modelo large en F16 queda por debajo del umbral de la comprobación en CPU (diferencia absoluta máxima de 0,000744), atribuido al redondeo a media precisión de las matrices de Voxtral y a los productos escalares en CPU. Los valores de velocidad son medianas de tres ejecuciones en una máquina compartida y no deben usarse para ordenar checkpoints.

## Requisitos de hardware

- Tamaños de fichero: 0,236 GB (medium F32), 2,696 GB (mediump F32) y 8,480 GB (large F16); el repo completo ocupa 14,3 GB.
- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más los búferes de streaming; no se publican cifras de VRAM.
- GPU recomendadas: no disponibles; las únicas mediciones publicadas son en Apple M5 con 32 GB mediante Metal.
- Cabe en GPU de consumo: las variantes medium (0,236 GB) y mediump (2,696 GB) son compatibles con GPUs de consumo; la variante large (8,480 GB) requiere una GPU con al menos 10-12 GB de memoria libre, aunque no hay datos publicados de ejecución en GPU NVIDIA.
- Despliegue: exclusivamente con speech.cpp 0.20.1 o superior (comandos `speech info`, `speech vap` y `speech serve`); no es compatible con vLLM, llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: RTFx de 0,75 a 5,06 y latencia mediana por frame de 14,2 a 102,0 ms en Apple M5; un RTFx inferior a 1 implica que el modelo tarda más que el audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sakasegawa/vap_jp_kyoto-GGUF` | 59M, 674M y 4,1B por variante | Predicción hasta 2,4 s, paso 80 ms | Japonés | Other (`maai-vap-and-encoder-licenses`) | GGUF para speech.cpp |
| `maai-kyoto/vap_jp_kyoto` | no disponible | no disponible | Japonés | no disponible | Checkpoint original en Hugging Face |
| `kyutai/mimi` | no disponible | no disponible | no disponible | no disponible | Hugging Face (codificador de voz usado aquí) |

No se dispone de datos suficientes para comparar rendimiento frente a alternativas de la misma tarea (detección de actividad de voz y turn-taking); la model card solo compara numéricamente con la implementación de referencia de MaAI.

## Limitaciones y advertencias

- Solo japonés: los checkpoints en japonés e inglés de otros repositorios requieren conversión local.
- Es un clasificador de audio, no un modelo generativo: no produce texto ni mantiene conversaciones.
- Requiere una grabación sincronizada de 16 kHz mono por hablante; entradas no ajustadas a ese formato no están cubiertas.
- Las métricas publicadas miden concordancia numérica (SNR), no la calidad de las decisiones de cuándo hablar; no hay evaluación de precisión de la tarea.
- El layout GGUF es propio de speech.cpp: no se puede cargar en llama.cpp, LM Studio ni Ollama.
- La licencia es "other" con cuatro ficheros por componente (`maai-vap-and-encoder-licenses`); debe revisarse cada término antes de uso comercial, en particular los de los codificadores base (Mimi, Nemotron y Voxtral).
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí de predicciones erróneas de actividad; el entrenamiento con ruido solo está presente en las variantes `mc`.
- La variante large en F16 pierde precisión numérica frente a la referencia (64,9 dB en CPU) y su RTFx de 0,75 la hace no apta para streaming en tiempo real en el hardware medido.
- Las mediciones de velocidad son medianas en una máquina compartida y no deben usarse para ordenar checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sakasegawa/vap_jp_kyoto-GGUF
- Licencia (ancla en la model card): https://huggingface.co/sakasegawa/vap_jp_kyoto-GGUF#license
- speech.cpp (repositorio): https://github.com/nyosegawa/speech.cpp
- Guía de instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/install.md
- Documentación del modelo MaAI VAP en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/maai-vap.md
- Referencia CLI (`speech vap`): https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md#speech-vap
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Conversor de referencia: https://github.com/nyosegawa/speech.cpp/tree/main/reference/maai-vap
- Checkpoint base `maai-kyoto/vap_jp_kyoto`: https://huggingface.co/maai-kyoto/vap_jp_kyoto/tree/0a81610bd83cb6d286bd6a66ae7a46f3e48daca3
- Codificador `kyutai/mimi`: https://huggingface.co/kyutai/mimi/tree/89091b3e466eb6a9d11e537bf26b144f194978f7
- `nvidia/nemotron-3.5-asr-streaming-0.6b`: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b/tree/ea30d66debe3740a08b573244286791d423d6b3e
- Implementación de referencia MaAI: https://github.com/MaAI-Kyoto/MaAI/tree/4d7077e01471329ef508ce8398ce210817b23149
