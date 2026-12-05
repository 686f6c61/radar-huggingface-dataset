# trueskillacademy/rumble-2-flash-web

## Resumen

Rumble-2-Flash-web es una version convertida y cuantizada para navegador del modelo de reconocimiento automatico del habla Reson8/Rumble-2-Flash, que a su vez es un fine-tune de Qwen/Qwen3-ASR-0.6B. Lo publica True Skill Academy (trueskillacademy) para dar voz al asistente Kriya One y su proposito es ejecutar transcripcion de audio integramente en una pagina web, sobre la GPU del propio visitante mediante ONNX Runtime Web y WebGPU, sin enviar audio a ningun servidor. El resultado es un paquete de 608 MB (frente a los 1,02 GB de pesos bf16 del original) que mantiene una precision practicamente identica en ingles indio.

Tecnicamente es un modelo encoder-decoder: un encoder convolucional mas proyector de 18 capas con dimension 896 a 1024, cuantizado en int4, y un decodificador de texto Qwen3 de 14 capas, 16 cabezas de atencion y 8 cabezas KV, dimension 1024, cuantizado en int8, con atencion de grupo (GroupQueryAttention) y un vocabulario de 99.630 tokens. El modelo emite 13 tokens de audio por segundo y funciona con decodificacion voraz, manteniendo la cache K/V en la GPU.

Su relevancia actual radica en que demuestra que un ASR de calidad puede desplegarse en el cliente sin infraestructura, con privacidad por diseno y latencia de red nula, a costa de un modelo compacto de aproximadamente 0,6 mil millones de parametros. Soporta ingles e hindi, con enfasis en ingles indio, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (encoder convolucional + proyector, decodificador Qwen3 con GroupQueryAttention) |
| Parametros totales | no disponible (modelo base Qwen3-ASR-0.6B, aproximadamente 0,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 8 s en el encoder; uso recomendado de audio de hasta 30 s por llamada) |
| Tipos de cuantizacion | int4 (encoder, MatMulNBits, bloque 32, simetrica), int8 (decoder y embeddings, MatMulNBits, bloque 32, simetrica), fp32 (conv stem y escalas de embedding) |
| Idiomas soportados | en, hi (con enfasis en ingles indio) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx) mas binarios int8 de embeddings, tokenizer.json, mel_filters.json y prompt_config.json |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-0.6B mediante el fine-tune Reson8/Rumble-2-Flash. El encoder procesa log-mel de 128 bandas (FFT de 400 puntos, hop 160, log10, recorte a maximo menos 8, normalizacion (x+4)/4) en ventanas de 8 segundos con forma [W, 128, 800], y produce 13 tokens de audio por segundo. El decodificador es un transformer Qwen3 de 14 capas con 16 cabezas de atencion y 8 cabezas KV (dimension 1024) que emplea GroupQueryAttention y genera texto de forma voraz manteniendo la cache K/V en la GPU.

La conversion a ONNX y la cuantizacion las realiza True Skill Academy, no los autores originales. El encoder se cuantiza a int4 con MatMulNBits (bloque 32, simetrica) manteniendo el conv stem en fp32; el decodificador y la capa de salida de 99.630 vias se cuantizan a int8, y los embeddings de tokens se almacenan en int8 con una escala fp32 por fila. Una innovacion practica destacable es que el grafo del decodificador incluye una salida `next_token` que aplica argmax internamente, de modo que cada paso de decodificacion solo transfiere 8 bytes desde la GPU en lugar de los 99.630 logits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles e hindi, con especial rendimiento en ingles indio.
- Ejecucion integra en el navegador sobre WebGPU mediante ONNX Runtime Web 1.31.1 (build JSPI), sin servidor ni subida de audio.
- Deteccion automatica de idioma: si se omite el sufijo de idioma, el modelo escribe `language <Nombre>` antes del texto transcrito.
- Forzado de idioma mediante el token de nombre de idioma en el prompt (por ejemplo, `ĠHindi` con id 34139).
- Control de formato de salida mediante las flags del prompt `<digits><nofiller><verbatim>`.
- Procesamiento de audio largo mediante troceado en ventanas de 8 segundos con cola corta.
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Dictado por voz en aplicaciones web: el modelo transcribe directamente en el navegador del usuario, de modo que el audio nunca sale del dispositivo y se elimina la necesidad de un endpoint de ASR en el backend.
- Asistentes conversacionales embebidos: Kriya One lo usa como capa de voz en el cliente; cualquier producto puede integrar un asistente de voz con privacidad por diseno y sin coste de inferencia en servidor.
- Subtitulado en tiempo real de reuniones o clases: el troceado en ventanas de 8 segundos permite transcribir flujos continuos en la propia pagina, con la cache K/V en GPU para reducir la latencia por token.
- Aplicaciones educativas y de accesibilidad: transcripcion de audio para personas con dificultades auditivas o para generar apuntes, sin depender de servicios externos ni de conectividad mas alla de la descarga inicial de 608 MB.
- Procesamiento por lotes de audios cortos en el cliente: notas de voz de hasta 30 segundos por llamada, adecuadas para mensajeria o formularios web con entrada por voz.
- Despliegue en mercados con ingles indio e hindi: el modelo mantiene la precision del original en ingles indio (10,85 % frente a 10,71 % de WER), lo que lo hace apto para productos dirigidos a India sin infraestructura de GPU en servidor.
- Prototipado rapido de demos de ASR: el Space de demostracion y el codigo de referencia `rumble-core.js` y `worker.js` permiten montar una prueba funcional en pocas lineas de JavaScript.

## Benchmarks y rendimiento

| Metrica | Rumble-2-Flash-web | Rumble-2-Flash (original bf16) |
|---|---|---|
| WER en ingles indio | 10,85 % | 10,71 % |
| Tamano de pesos | 608 MB | 1,02 GB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el paquete completo son 608 MB de pesos; con estados intermedios y cache K/V en GPU se recomienda un minimo de 1 a 2 GB de memoria de GPU disponible en el navegador.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU funcional en el navegador (por ejemplo, GPUs integradas modernas de Intel, AMD o Apple Silicon, y dedicadas como RTX 3060 o superiores). No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, siempre que el navegador exponga WebGPU; el limite practico es la memoria de GPU accesible desde el navegador, no el modelo en si.
- Opciones de despliegue: ONNX Runtime Web 1.31.1 con el build JSPI (`ort.jspi.min.mjs` y `ort-wasm-simd-threaded.jspi.{mjs,wasm}`) y execution provider `webgpu`; los ficheros ONNX tambien pueden ejecutarse con otros runtimes ONNX en servidor, aunque no es el objetivo declarado.
- Latencia y throughput: no disponibles; el diseno optimiza la transferencia GPU-CPU (8 bytes por paso de decodificacion en lugar de 99.630 logits) y mantiene la cache K/V en la GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue en navegador |
|---|---|---|---|---|---|
| Rumble-2-Flash-web | ~0,6 mil millones | no disponible | en, hi | Apache 2.0 | Si (ONNX Runtime Web + WebGPU) |
| Reson8/Rumble-2-Flash | ~0,6 mil millones | no disponible | en, hi | no disponible en la informacion | No (bf16, 1,02 GB) |
| Qwen/Qwen3-ASR-0.6B | ~0,6 mil millones | no disponible | no disponible en la informacion | no disponible en la informacion | No |

La comparativa se limita a la familia de origen porque la informacion proporcionada no incluye datos de otros modelos ASR comparables. Rumble-2-Flash-web es la unica variante de las tres disenada explicitamente para inferencia en navegador con cuantizacion int4/int8.

## Limitaciones y advertencias

- No es una release oficial de Reson8 ni de Qwen; es una conversion y cuantizacion de terceros (True Skill Academy), por lo que la responsabilidad sobre posibles degradaciones recae en el publicador.
- La cuantizacion int4/int8 puede introducir degradaciones en acentos, audio con ruido o dominios alejados del entrenamiento; solo se documenta el WER en ingles indio.
- Solo cubre ingles e hindi; no hay soporte declarado para castellano ni otros idiomas.
- El uso recomendado es de audio de hasta 30 segundos por llamada; audios mas largos requieren troceado manual y pueden perder contexto entre fragmentos.
- Requiere un navegador con WebGPU y ONNX Runtime Web 1.31.1 (build JSPI); la compatibilidad es limitada en navegadores o dispositivos antiguos.
- La descarga inicial de 608 MB puede ser prohibitiva en conexiones lentas o en movil.
- Riesgo de alucinacion inherente a los modelos ASR: posibles transcripciones erroneas en audio de baja calidad, silencios o solapamiento de hablantes.
- No se han publicado datos sobre sesgos demograficos o de acento del modelo original en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribucion (NOTICE) y la licencia original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trueskillacademy/rumble-2-flash-web
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Demo en vivo: https://huggingface.co/spaces/trueskillacademy/rumble-2-flash-web-demo
- Documentacion de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Paquete npm onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Producto Kriya One: https://getkriya.in
