# transcrisper/Nemotron-3.5-ASR-Streaming-0.6B-NNEF-Q4

## Resumen

Nemotron 3.5 ASR Streaming 0.6B NNEF Q4 es una conversion del modelo de reconocimiento automatico del habla (ASR) Nemotron 3.5 ASR Streaming Multilingual 0.6B de NVIDIA, empaquetada por el usuario transcrisper en formato NNEF (Neural Network Exchange Format) con pesos cuantizados a 4 bits (Q4_0) para su ejecucion en navegador mediante WebGPU a traves de la libreria `tract` de Sonos. No es un modelo nuevo entrenado desde cero, sino una distribucion lista para inferencia que preserva la arquitectura original de NVIDIA mientras adapta los pesos a un runtime ligero y portable.

El modelo resuelve el problema de desplegar ASR en streaming de baja latencia en entornos sin GPU dedicada ni servidores backend, aprovechando WebGPU directamente en el navegador. El contrato de streaming es de 320 ms con atencion cache-aware, lo que permite transcripcion incremental con una latencia acotada y predecible. El encoder es un FastConformer de 24 capas y el decodificador es un predictor RNN-T basado en LSTM de 2 capas, con un vocabulario SentencePiece multilingue de 13.088 tokens.

La relevancia de esta ficha radica en que demuestra un patron de despliegue edge-first para ASR: cuantizacion agresiva a 4 bits, separacion de subgrafos por dispositivo (encoder en GPU, decoder y joiner en CPU) y un formato de pesos abierto y verificable. El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere una publicacion reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + LSTM RNN-T (decoder y joiner) |
| Parametros totales | 0,6B (aproximado, segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming con cache de 320 ms) |
| Tipos de cuantizacion | Q4_0 (4 bits, bloques de 32) en encoder; decoder y joiner sin especificar |
| Idiomas soportados | multilingue (no se detalla la lista) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NNEF (tract-OPL), empaquetado en `.tar` por subgrafo |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno RNN-T de NVIDIA: un encoder FastConformer de 24 capas que procesa features de audio con forma de entrada `[1,128,32]` en F32, un predictor LSTM de 2 capas con estados ocultos `h/c` de forma `[2,1,640]` y una red joiner que combina la salida del encoder `[1,1,1024]` con la del predictor `[1,1,640]` para producir 13.088 logits sobre el vocabulario SentencePiece. El modo de streaming es cache-aware con un contrato de 320 ms, lo que implica que el encoder mantiene estado entre fragmentos para evitar recomputo.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens de audio, ni si hubo etapas de ajuste fino supervisado o preferencias. La model card solo documenta la procedencia: el bundle deriva de `soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16`, a su vez derivado del modelo original de NVIDIA, y fue convertido con `tract-cli` 0.23.11+ sin la opcion `-O`. La innovacion tecnica destacable es la separacion de subgrafos por dispositivo: el encoder se ejecuta en `wgpu` (WebGPU) y el decoder y el joiner en CPU, lo que reduce el coste de transferencia entre GPU y CPU en cada paso de decodificacion.

## Capacidades

- Reconocimiento automatico del habla en streaming con latencia acotada por el contrato de 320 ms.
- Transcripcion multilingue gracias al vocabulario SentencePiece de 13.088 tokens (la lista concreta de idiomas no esta disponible).
- Decodificacion incremental: el encoder cache-aware permite procesar audio por fragmentos sin reiniciar el estado.
- Ejecucion en navegador mediante WebGPU (`tract-wgpu`), sin necesidad de backend servidor.
- Separacion encoder/decoder/joiner que permite ejecutar el encoder en GPU y el resto en CPU.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion en vivo en aplicaciones web: el modelo se ejecuta en el navegador con WebGPU y puede transcribir el microfono del usuario sin enviar audio a un servidor, lo que reduce latencia y mejora la privacidad.
- Subtitulado de reuniones y videollamadas: el contrato de streaming de 320 ms permite generar subtitulos incrementales con un retardo perceptualmente bajo para los participantes.
- Dictado por voz en editores y herramientas ofimaticas: al correr en el cliente, el dictado funciona sin conexion una vez cargado el bundle, con el encoder en GPU y el decoder en CPU.
- Asistentes de voz embebidos en paginas web: la transcripcion local evita costes de API y permite activar comandos por voz en tiempo real.
- Accesibilidad para personas con discapacidad auditiva: la transcripcion en el navegador puede alimentar interfaces de lectura en vivo sin depender de servicios externos.
- Prototipado rapido de pipelines ASR: el formato NNEF y la separacion por subgrafos facilitan experimentar con distintos runtimes (`tract`, `wgpu`) y comparar latencias sin reentrenar.
- Investigacion en ASR edge: sirve como referencia reproducible de cuantizacion Q4_0 aplicada a un RNN-T multilingue de 0,6B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,5 GB, por lo que el encoder Q4_0 cabe holgadamente en GPUs integradas y dedicadas de gama media; el decoder y el joiner se ejecutan en CPU y su huella es reducida.
- GPU recomendadas: cualquier GPU con soporte WebGPU estable (integradas recientes, Apple Silicon, GPUs de escritorio con drivers actualizados); no se especifican modelos concretos como A100 o H100 porque el objetivo es el navegador.
- Cabe en GPU consumer: si, el diseno esta pensado para WebGPU en el cliente, no para aceleradores de datacenter.
- Opciones de despliegue: `tract` con backend `wgpu` (WebGPU) para el encoder y CPU para decoder y joiner; el formato NNEF es especifico de `tract`, no de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el contrato de streaming de 320 ms acota el retardo del encoder, pero no se publican cifras de RTF ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR Streaming 0.6B NNEF Q4 (este) | 0,6B | 320 ms cache-aware | CC-BY-4.0 | NNEF (tract) | Hugging Face |
| Nemotron 3.5 ASR Streaming Multilingual 0.6B (original NVIDIA) | 0,6B | 320 ms cache-aware | no disponible en esta ficha | pesos originales / ONNX | Hugging Face |
| soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16 | 0,6B | 320 ms cache-aware | no disponible en esta ficha | ONNX FP16 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad en la informacion disponible; el rendimiento real en WER no esta verificado.
- La cuantizacion Q4_0 en el encoder puede degradar la precision respecto al modelo original en FP16 o FP32, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- La lista concreta de idiomas soportados no esta disponible; el vocabulario es multilingue pero no se detalla su cobertura.
- El bundle depende de `tract` 0.23.11+ y de WebGPU; no es portable a otros runtimes sin reconversion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene verificar la licencia del modelo original de NVIDIA antes de redistribuir.
- Riesgo de alucinacion en ASR: el decodificador RNN-T puede generar texto plausible en segmentos de silencio o ruido.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Sesgos conocidos: no documentados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/transcrisper/Nemotron-3.5-ASR-Streaming-0.6B-NNEF-Q4
- Modelo de origen citado: https://huggingface.co/soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-FP16
- Runtime tract (Sonos): https://github.com/sonos/tract
