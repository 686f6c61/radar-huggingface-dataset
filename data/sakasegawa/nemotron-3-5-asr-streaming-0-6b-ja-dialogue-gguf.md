# sakasegawa/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-GGUF

## Resumen

Esta ficha describe la cuantización GGUF del modelo de reconocimiento automático del habla (ASR) `nemotron-3.5-asr-streaming-0.6b-ja-dialogue`, publicado por el usuario sakasegawa. El modelo original lo desarrolla DeNA a partir del reconocedor FastConformer cache-aware de NVIDIA, afinado para japonés y orientado a las respuestas de un diálogo de voz: backchannels, respuestas cortas, números y palabras que emite sin esperar al final del audio. La versión GGUF contiene el frontend, el encoder, el prompt de idioma, la red de predicción, el joint y el vocabulario en un único fichero.

La particularidad principal es que estos ficheros solo funcionan en speech.cpp 0.11.4 o posterior, ya que su disposición interna es propia de esa herramienta y no es compatible con llama.cpp, LM Studio, Ollama ni otros programas que leen GGUF. speech.cpp calcula el audio por fragmentos como hace el streaming cache-aware de NeMo: cada frame ve los 4,48 s anteriores a su fragmento y el resto de su fragmento, y decodifica de forma greedy igual que el script de streaming de NeMo.

El modelo tiene 638.025.264 parámetros y se distribuye en cinco cuantizaciones (F16, Q8_0, Q6_K, Q5_K y Q4_K) que ocupan entre 1,28 GB y 0,37 GB. Es relevante para desarrolladores que necesitan ASR en japonés de baja latencia en local, sobre macOS con Metal, Windows y Linux con Vulkan o solo con CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder) con red de predicción LSTM y joint (RNN-T), según la model card y el pipeline de NeMo |
| Parametros totales | 638.025.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en streaming cada frame ve los 4,48 s anteriores a su fragmento más el resto del fragmento |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | GGUF (formato propio de speech.cpp) y ficheros JSON de metadatos |

## Arquitectura y entrenamiento

El modelo es un reconocedor FastConformer cache-aware de NVIDIA, afinado por DeNA para japonés y para el habla de un diálogo de voz. La arquitectura combina un encoder FastConformer con cálculo por fragmentos (cache-aware streaming), un prompt de idioma (`ja-JP`), una red de predicción basada en LSTM, un joint y un vocabulario. La decodificación es greedy, igual que en el script de streaming de NeMo, y el texto generado coincide con el texto en streaming de NeMo para el mismo fragmento.

El tamaño del fragmento se controla con `chunk_size_ms`, con valores de 80, 320, 560 o 1120 ms; el valor por defecto es 560 ms, que es el que mide la model card de DeNA. Un fragmento mayor ve más hacia delante y es más preciso. En las cuantizaciones Q6_K, Q5_K y Q4_K, las matrices de la red de predicción y del joint, cuyas filas de 640 valores no son bloques completos de 256, se almacenan en Q8_0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en japonés en modo streaming.
- Emisión de backchannels, respuestas cortas, números y palabras sin esperar al final del audio.
- Escritura de números en kanji (según la model card).
- Prompt de idioma `ja-JP` aplicado incluso cuando la petición deja el idioma al modelo.
- Ejecución en macOS con Metal, en Windows y Linux con Vulkan, y solo con CPU.
- Integración con detección de voz (VAD) mediante `--vad silero-vad` para ficheros largos como reuniones.
- Servidor HTTP mediante `speech serve` con opción `--open`.
- No soporta tool calling ni function calling; no es un modelo generativo de texto.
- No dispone de visión, audio de entrada más allá del propio ASR ni modo de razonamiento.

## Casos de uso

- Subtitulado en directo de conversaciones en japonés: con fragmentos de 320 o 560 ms el modelo emite texto de forma continua, adecuado para mostrar subtítulos con latencia baja en una aplicación de videollamada.
- Asistentes de voz con respuesta temprana: al emitir backchannels y respuestas cortas sin esperar al final del audio, permite que un agente conversacional empiece a responder mientras el usuario sigue hablando.
- Transcripción de reuniones: combinado con `--vad silero-vad`, procesa ficheros largos detectando los tramos de voz y transcribiéndolos por fragmentos.
- Atención al cliente telefónica: despliegue con `speech serve` para transcribir llamadas en japonés en un servidor Linux con Vulkan o solo CPU, sin depender de servicios en la nube.
- Dictado local en macOS: ejecución con Metal sobre un portátil Apple, usando la cuantización Q8_0 (0,68 GB) para un equilibrio entre tamaño y precisión.
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K (0,37 GB) permite ejecutar el reconocedor solo con CPU en entornos sin GPU.
- Investigación en ASR en streaming: permite reproducir el comportamiento de NeMo con distintos tamaños de fragmento (80, 320, 560 y 1120 ms) para estudiar el compromiso entre latencia y precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,37 GB (Q4_K) y 1,28 GB (F16) solo para los pesos; el consumo adicional depende del runtime y del audio procesado.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte de Metal en macOS y Vulkan en Windows y Linux.
- Cabe en GPU de consumo: sí, dado el tamaño de los ficheros (0,37-1,28 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: exclusivamente speech.cpp 0.11.4 o posterior (comandos `speech asr` y `speech serve`); no es compatible con llama.cpp, LM Studio ni Ollama.
- Latencia y throughput: no disponibles; la latencia depende del tamaño de fragmento elegido (80-1120 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| nemotron-3.5-asr-streaming-0.6b-ja-dialogue (GGUF, esta ficha) | 638 M | no disponible (streaming cache-aware) | ja | OpenMDW 1.1 | GGUF para speech.cpp |
| dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue (original) | 638 M | no disponible (streaming cache-aware) | ja | no disponible en la informacion proporcionada | pesos NeMo |
| Otras alternativas de ASR en japonés | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ficheros solo funcionan en speech.cpp 0.11.4 o posterior; llama.cpp, LM Studio, Ollama y otros lectores de GGUF no pueden ejecutarlos.
- El modelo solo reconoce japonés; no se ha validado para otros idiomas.
- El texto se decodifica de forma greedy y coincide con el streaming de NeMo, por lo que puede contener errores propios de esa decodificación.
- La precisión depende del tamaño de fragmento: fragmentos pequeños (80 ms) ven menos audio futuro y son menos precisos que los grandes (1120 ms).
- No se dispone de información sobre sesgos del modelo ni sobre tasas de alucinación.
- La licencia OpenMDW 1.1 debe revisarse antes de un uso comercial; la model card enlaza a https://openmdw.ai/license/1-1/.
- En las cuantizaciones Q6_K, Q5_K y Q4_K, parte de las matrices se almacenan en Q8_0, lo que puede afectar ligeramente a la precisión frente a F16.
- No se han publicado benchmarks en la información disponible, por lo que no se puede comparar su rendimiento con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-GGUF
- Modelo base: https://huggingface.co/dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación FastConformer en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
