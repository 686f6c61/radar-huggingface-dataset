# reclusive908/pathumma-asr-0.6b-web

## Resumen

Pathumma-asr-0.6b-web es una exportación a ONNX del modelo de reconocimiento automático del habla (ASR) en tailandés `nectec/Pathumma-asr-streaming-th-0.6b`, publicada por el usuario reclusive908. El modelo original, desarrollado por NECTEC (Tailandia), emplea una arquitectura FastConformer con decodificador RNN-T y está diseñado para transcripción en streaming de audio en tailandés. Esta versión concreta cuantiza los pesos MatMul del encoder a 4 y 8 bits (MatMulNBits, bloque 32) y separa el grafo en tres ficheros ONNX (encoder, decoder y joiner) para ejecutarse íntegramente en el navegador mediante `onnxruntime-web`.

El objetivo de la exportación es habilitar el reconocimiento de voz offline en cliente, sin enviar audio a servidores, dentro del proyecto ProfWhisper. El repositorio ocupa 2,4 GB e incluye el front end mel, el encoder cuantizado, el paso de red de predicción LSTM, el joiner y el vocabulario SentencePiece. La decodificación greedy se ejecuta en JavaScript, lo que permite integrar el modelo en aplicaciones web estáticas.

Su relevancia radica en que demuestra un flujo completo de despliegue de ASR en el navegador con un modelo de 0,6 mil millones de parámetros y cuantización de 4/8 bits, aunque la licencia NVIDIA Open Model License y el soporte exclusivo de tailandés limitan su uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + RNN-T (encoder Conformer, decodificador LSTM y joiner) |
| Parametros totales | 0,6 mil millones (aproximado, según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming; ventana de audio no especificada) |
| Tipos de cuantizacion | 4 bits y 8 bits (MatMulNBits, bloque 32) en el encoder |
| Idiomas soportados | tailandés (th) |
| Licencia | NVIDIA Open Model License (otorgada por NVIDIA Corporation; modelo original de NECTEC) |
| Formato de pesos | ONNX (`encoder_q4.onnx`, `encoder_q8.onnx`, `decoder.onnx`, `joiner.onnx`) + `vocab.json` |

## Arquitectura y entrenamiento

El modelo base es un FastConformer con decodificador RNN-T, una arquitectura habitual en ASR de streaming que combina capas Conformer con atención de ventana limitada y un decodificador LSTM que predice el siguiente token a partir del estado anterior. La exportación ONNX reorganiza el grafo en tres componentes: el encoder (que incluye el front end mel, las capas Conformer y la proyección del encoder conjunto), el decoder (paso de red de predicción LSTM con entradas `token`, `h` y `c`) y el joiner (que combina `enc` y `dec` para producir logits, donde el último id es el token blank).

La cuantización aplicada es MatMulNBits con bloques de 32 elementos, en variantes de 4 y 8 bits, lo que reduce el tamaño y facilita la ejecución en navegador con `onnxruntime-web`. La decodificación greedy se implementa en JavaScript. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales del modelo original en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en tailandés (transcripción de audio a texto).
- Procesamiento de audio a 16 kHz con entrada `audio` [1, samples] y `audio_lens`.
- Decodificación greedy en JavaScript a partir de los logits del joiner.
- Ejecución offline en el navegador mediante `onnxruntime-web`, sin dependencia de servidor.
- Soporte de streaming (según el nombre del modelo base `Pathumma-asr-streaming-th-0.6b`).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripción en el navegador sin conexión: integrar el modelo en una aplicación web para dictar texto en tailandés directamente en el cliente, aprovechando la ejecución con `onnxruntime-web` y evitando el envío de audio a servidores.
- Subtitulado en directo de audio en tailandés: usar la variante de streaming del modelo base para generar subtítulos incrementales en aplicaciones de vídeo o reuniones.
- Asistentes de voz para personas con discapacidad: ofrecer entrada por voz en tailandés en herramientas de accesibilidad que funcionan localmente.
- Procesamiento de notas de voz en aplicaciones móviles o web: transcribir grabaciones cortas en tailandés en el dispositivo, con la cuantización de 4 bits para reducir el uso de memoria.
- Sistemas de atención al cliente en tailandés: transcribir llamadas o mensajes de voz para su posterior análisis o indexación, ejecutando el modelo en el borde.
- Herramientas de búsqueda sobre audio: indexar contenido hablado en tailandés convirtiendo el audio a texto con el modelo y almacenando las transcripciones.
- Prototipado de ASR en navegador: servir como referencia para desarrolladores que quieran desplegar modelos FastConformer RNN-T en ONNX con cuantización de 4/8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 2,4 GB y el modelo base tiene 0,6 mil millones de parámetros. La variante de 8 bits requerirá aproximadamente el doble de memoria de pesos que la de 4 bits, pero no se especifican cifras exactas.
- GPU recomendadas: no disponible. Al estar orientado a navegador con `onnxruntime-web`, puede ejecutarse en CPU o con aceleración WebGPU/WASM según el navegador.
- Compatibilidad con GPU de consumo: no se documenta; el diseño apunta a ejecución en cliente (navegador) más que a GPU dedicada.
- Opciones de despliegue: `onnxruntime-web` en navegador; los ficheros ONNX también pueden ejecutarse con `onnxruntime` en servidor o en Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Pathumma-asr-0.6b-web | ~0,6 mil millones | no disponible (streaming) | tailandés | NVIDIA Open Model License | ONNX (4/8 bits) |
| nectec/Pathumma-asr-streaming-th-0.6b | ~0,6 mil millones | no disponible (streaming) | tailandés | no disponible en la información | no disponible |
| Whisper (variantes pequeñas) | no disponible en la información | no disponible | multilingüe | MIT (según versión) | safetensors/GGUF/ONNX |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Soporte exclusivo de tailandés; no está entrenado para otros idiomas.
- La licencia NVIDIA Open Model License impone condiciones específicas para uso comercial; es necesario revisar el acuerdo antes de desplegar en producción.
- El modelo está cuantizado a 4/8 bits, lo que puede degradar la precisión respecto al modelo original en fp32/fp16.
- La decodificación greedy en JavaScript puede ser menos eficiente que una decodificación nativa y no se han publicado métricas de latencia.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos o vocabulario técnico no visto durante el entrenamiento.
- No se documentan sesgos conocidos ni limitaciones específicas de contexto en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación en producción.
- La fecha de creación indicada (2026-12-12) debe tratarse con cautela, ya que puede ser un dato anómalo de la fuente.

## Enlaces

- Hugging Face: https://huggingface.co/reclusive908/pathumma-asr-0.6b-web
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
