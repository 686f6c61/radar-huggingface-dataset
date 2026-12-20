# RWKV-Agent-Lab/RWKV-Duplex-OpenSource

## Resumen

RWKV-Duplex-OpenSource es un conjunto de pesos de inferencia publicado por RWKV-Agent-Lab para un asistente de voz chino en modo full-duplex basado en una arquitectura RWKV-7. El sistema combina un backbone congelado RWKV-7 de 2,9B de parámetros con un codificador acústico continuo SenseVoice-Small de 70 capas y varios adaptadores ligeros que gestionan el estado de control de la conversación (detección de turno, barge-in, backchannel y pausas). La propuesta técnica destacable es el enfoque "Zero-ASR": no se emplea ningún cabezal CTC de reconocimiento automático de voz, sino que el modelo procesa directamente representaciones acústicas continuas.

El repositorio incluye además los pesos de Qwen3-TTS-12Hz-1.7B-Base para la síntesis de voz a 24 kHz, de modo que el pipeline completo cubre de extremo a extremo la conversación hablada (speech-to-speech) sin transcripción intermedia. El sistema está pensado para ejecutarse en C++/HIP/CUDA sin dependencia de PyTorch, lo que reduce la huella de despliegue y la latencia en entornos de producción.

Su relevancia radica en que demuestra que un asistente de voz full-duplex de baja latencia (en torno a 16 ms de streaming en el controlador) puede construirse sobre un modelo de estado recurrente (RWKV-7) en lugar de un transformer con ventana de atención, manteniendo el backbone principal completamente congelado y entrenando solo adaptadores de pequeño tamaño. La licencia Apache 2.0 facilita su evaluación y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (backbone recurrente) + codificador acústico SenseVoice-Small (SAN-M, 70 capas) + adaptadores de control full-duplex; TTS Qwen3-TTS-12Hz-1.7B-Base |
| Parametros totales | Backbone RWKV-7: 2,9B; codificador SenseVoice-Small: 449 MiB en pesos; adaptadores: 34,2 MiB (ctrl), 5,05 MiB (MiSS-r8), 56,1 MiB (ContentAudioProjector, 14,69M params); TTS: 1,7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en .pth y .safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch) y .safetensors |

## Arquitectura y entrenamiento

El núcleo del sistema es un backbone RWKV-7 de 2,9B de parámetros congelado durante el entrenamiento de los adaptadores. Sobre él se montan tres estados diferenciados: `S_ctrl` (estado de control de la conversación), `S_content` (estado de contenido) y `S_confirmed` (estado confirmado). El codificador acústico es SenseVoice-Small, un SAN-M de 70 capas que produce representaciones continuas a 12,5 Hz; no se utiliza su cabezal CTC de ASR, de ahí la denominación "Zero-ASR".

Los adaptadores entrenados incluyen un controlador full-duplex `ctrl_adapter_best.pth` (34,2 MiB) que opera con ventana de 360 ms y combina 24 características LFR, 8 dimensiones de prosodia/F0, eventos emocionales (EmoEvt) y un clasificador de 5 estados. El adaptador `ctrl_miss_best.pth` (5,05 MiB) implementa un mecanismo MiSS-r8 que mantiene `S_content` completamente congelado. El `ContentAudioProjector` (14,69M parámetros) proyecta las representaciones acústicas al espacio del backbone. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Asistente de voz full-duplex en chino: gestión simultánea de escucha y habla con detección de turno.
- Detección de barge-in (interrupción del usuario mientras el asistente habla), con recall del 85,7 % en los WAVs duplex de evaluación.
- Backchannel (señales de escucha activa como "ajá", "mmm") con precisión del 100 % (44/44) en las sesiones de evaluación.
- Gestión de pausas y vacilaciones con retención del turno entre el 83,1 % y el 97,4 %.
- Reconocimiento de voz sin ASR explícito (Zero-ASR) a partir de representaciones acústicas continuas: 5,38 % CER en AISHELL-1 test.
- Síntesis de voz expresiva a 24 kHz mediante Qwen3-TTS-12Hz-1.7B-Base.
- Memoria de audio multi-turno con rollback verificado (3 turnos, `max_abs_diff = 0.00000000`).
- Generalización a hablantes no vistos (20/20 en prompts OOD de audio con el hablante `ryan`).
- Conservación de capacidades de texto del backbone congelado: 20/20 en prompts OOD de texto puro, 0,00 % de olvido.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Asistente de voz para atención al cliente en chino: el controlador full-duplex con latencia de streaming de ~16 ms permite conversaciones naturales con detección de turno e interrupciones, sin necesidad de un pipeline ASR separado que añada latencia.
- Sistemas de voz para dispositivos embebidos o edge: el despliegue en C++/HIP/CUDA sin PyTorch y los adaptadores de pequeño tamaño (5-56 MiB) facilitan la integración en hardware con recursos limitados.
- Evaluación de arquitecturas recurrentes para diálogo hablado: el backbone RWKV-7 congelado y el rollback de memoria de audio verificado lo hacen adecuado como banco de pruebas para investigar estado recurrente en conversación.
- Aplicaciones de accesibilidad para usuarios con movilidad reducida: la combinación de speech-to-speech y gestión de pausas permite interacción manos libres con turnos naturales.
- Prototipado de asistentes con memoria de audio: el estado `S_content` congelado y el rollback exacto permiten experimentar con memoria conversacional de audio sin reentrenar el backbone.
- Investigación en detección de turno y barge-in: los adaptadores `S_ctrl` y el gate de ablación G1 documentado sirven para estudiar políticas de control de diálogo full-duplex.
- Generación de voz expresiva en pipelines de TTS: Qwen3-TTS-12Hz-1.7B-Base puede usarse de forma independiente para síntesis a 24 kHz en aplicaciones que no requieran el modo duplex.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AISHELL-1 test (7.176 utterances / 104.765 chars, 0 % CTC ASR) | 5,38 % CER | Match exacto 63,7 %; 148,5 ms/utt; baseline B1: 4,28 % CER |
| 20-Prompt Unseen-Speaker (`ryan`) Spoken Audio OOD | 20/20 (100 %) route, 20/20 (100 %) clean | 0 % CTC ASR |
| 20-Prompt Pure Text OOD | 20/20 (100 %) | 0,00 % forgetting sobre el backbone 2,9B congelado |
| 3-Turn Zero-ASR Audio-Memory Rollback (`golden-audio`) | PASS | `max_abs_diff = 0.00000000` |
| 16-Session Held-Out Real Duplex WAVs (`S_ctrl`) | Backchannel non-interrupt 100,0 % (44/44); hesitation hold 83,1 %–97,4 %; barge-in recall 85,7 % | Latencia de streaming 15,99–16,05 ms |
| Validación `S_content` (Zero-ASR) | `val_ce=0.4312`, `val_ppl=1.539` | Según `metrics.json` |

## Requisitos de hardware

- Tamaño del repositorio: 11,0 GB (pesos completos en .pth y .safetensors).
- Backbone RWKV-7 2,9B en precisión completa: ~5,49 GiB solo para el archivo `rwkv7-g1m-2.9b-dsh-zh-v3-merged.pth`; el TTS añade 4,33 GiB y el codificador acústico 449 MiB.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos, se requiere al menos ~11 GB en precisión completa, y previsiblemente menos con cuantización (no documentada).
- GPU recomendadas: los benchmarks se verificaron en AMD MI250; el despliegue soporta HIP y CUDA. No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: no confirmado en la información disponible; el tamaño total de pesos (~11 GB) sugiere que sería necesario cuantizar para GPUs consumer de 8-12 GB.
- Opciones de despliegue: implementación propia en C++/HIP/CUDA (0 % PyTorch); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de streaming del controlador de 15,99–16,05 ms; 148,5 ms por utterance en AISHELL-1 test.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Los únicos datos comparativos internos son el baseline B1 del propio proyecto (4,28 % CER frente al 5,38 % CER del sistema Zero-ASR en AISHELL-1 test). No se dispone de datos de alternativas comparables de asistentes de voz full-duplex open source en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta chino (zh); no se documenta multilingüismo.
- El CER de 5,38 % es peor que el baseline B1 del propio proyecto (4,28 %), lo que indica una contrapartida de precisión frente a un pipeline con ASR explícito.
- La retención de turno en vacilaciones baja hasta el 83,1 % en el peor caso de las sesiones duplex evaluadas.
- El recall de barge-in es del 85,7 %, por lo que aproximadamente 1 de cada 7 interrupciones podría no detectarse.
- No se documentan sesgos conocidos, pero al estar entrenado solo en chino y con los datos no especificados, el riesgo de sesgo lingüístico y cultural es relevante.
- Riesgo de alucinación no cuantificado en la información disponible; el backbone congelado conserva sus capacidades de texto, pero el pipeline de voz no tiene métricas de fidelidad semántica publicadas.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en hardware consumer sin conversión manual.
- La licencia Apache 2.0 permite uso comercial, pero el sistema depende de Qwen3-TTS-12Hz-1.7B-Base, cuyos términos de licencia no se detallan en la información disponible y deben verificarse por separado.
- El despliegue requiere compilación en C++/HIP/CUDA; no hay integración documentada con frameworks de inferencia estándar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV-Duplex-OpenSource
- Repositorio GitHub: https://github.com/w1c2j3/RWKV-Duplex
