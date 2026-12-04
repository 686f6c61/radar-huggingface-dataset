# Reza2kn/Shenava-Rizeh-v1.5-tract-streaming

## Resumen

Shenava-Rizeh-v1.5-tract-streaming es una exportación en streaming del modelo de reconocimiento automático del habla Shenava Rizeh v1.5, desarrollado por Reza2kn. Se trata de un transductor Zipformer2 RNN-T (encoder, decoder y joiner) adaptado para ejecutarse en tract, el motor de inferencia escrito íntegramente en Rust de Sonos. El modelo está pensado para reconocimiento de voz en dispositivos (on-device) con requisitos de memoria muy ajustados, y cubre persa (farsi) como idioma principal e inglés como idioma secundario parcial.

La relevancia de esta versión radica en su contrato de streaming explícito: cada paso consume 320 ms de audio y retrocede hasta 2,56 s de contexto mediante un sistema de cachés. El repositorio incluye tres variantes del encoder (fp32, int4 e int8) junto con decoder y joiner compartidos en fp32, lo que permite elegir el equilibrio entre tamaño y velocidad sin reentrenar. El modelo base es Shenava-Rizeh-v1.5, del que esta ficha es una cuantización y reexportación.

El modelo no es intercambiable con la versión v1.0 del mismo autor: aquella era un único grafo CTC, mientras que v1.5 es un transductor con un bucle decoder/joiner que debe orquestarse externamente. La licencia es GPL-3.0, heredada del proyecto tinyasr, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 RNN-T (transducer: encoder + decoder + joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | streaming: 320 ms por paso con hasta 2,56 s de retroceso (cachés) |
| Tipos de cuantizacion | fp32, int4 (MatMulNBits, bloque 32), int8 (MatMulInteger) |
| Idiomas soportados | persa (fa), ingles (en, bloque de tokens enmascarado en la salida) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (encoder.onnx, encoder.int4.onnx, encoder.int8.onnx, decoder, joiner) |

## Arquitectura y entrenamiento

La arquitectura es un transductor Zipformer2 RNN-T. El encoder procesa características fbank de 80 dimensiones (ventana povey, `snip_edges=false`, rango 20-7600 Hz, muestras en [-1, 1]) y produce `encoder_out` con forma (1, 8, 512) junto con 92 cachés de estado que deben realimentarse en cada paso. El decoder consume los dos últimos tokens (forma (1, 2), iniciando en `[0, 0]`) y el joiner combina la salida del encoder con la del decoder para producir logits sobre un vocabulario de 2080 tokens, con blank en el índice 0.

El entrenamiento se hereda del modelo base Shenava-Rizeh-v1.5; esta ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica relevante está en la exportación: `export_onnx_streaming.py` y `make_tract_model.py` regeneran todos los ficheros a partir de `shenava-rizeh-v1.5.tzf`, y este último aplica el optimizador BASIC puro de ONNX Runtime para plegar la aritmética de formas que la inferencia de tipos de tract rechaza. El modelo requiere una versión de tract con los arreglos de streaming de NeMo (probado sobre `Reza2kn/tract` en el commit 4259abe).

## Capacidades

- Reconocimiento automático del habla en streaming con pasos de 320 ms y latencia de chunk acotada.
- Transcripción en persa (farsi) con dígitos y puntuación persas ya incluidos en la salida, sin necesidad de ITN.
- Soporte parcial de inglés: el bloque de tokens 32-1055 corresponde al inglés y se enmascara en la decodificación, por lo que la salida efectiva se limita a persa.
- Ejecución on-device en el motor tract (Rust puro), sin dependencia de Python en tiempo de inferencia.
- Tres perfiles de cuantización del encoder para ajustar memoria y velocidad.
- Bucle RNN-T con decodificación por argmax sobre logits (beam 4 en la referencia de ONNX Runtime).
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del propio ASR.

## Casos de uso

- Subtitulado en directo de contenido en persa: el contrato de streaming de 320 ms por paso permite alimentar audio en tiempo real y emitir transcripciones parciales con latencia controlada, adecuado para retransmisiones o videollamadas.
- Asistentes de voz embebidos en aplicaciones de escritorio o móviles: al ejecutarse en tract (Rust) con encoder int4 de 69 MB, puede integrarse en binarios nativos sin runtime de Python.
- Dictado por voz en persa en herramientas de productividad: la salida incluye puntuación y dígitos persas, lo que elimina pasos de postprocesado para insertar texto directamente en editores.
- Transcripción de reuniones con requisitos de privacidad: el procesamiento local evita enviar audio a servicios en la nube, relevante en entornos con datos sensibles.
- Indexación y búsqueda de archivos de audio en persa: la transcripción por lotes con chunks de 640 ms (re-exportando con chunk 32) ofrece mejor precisión (5,19 de TT frente a 5,31 en streaming de 320 ms) para pipelines offline.
- Prototipado de ASR en proyectos Rust: el harness `harness/main.rs` sirve como ejemplo funcional completo del bucle encoder-decoder-joiner para integrar el modelo en aplicaciones propias.
- Evaluación de cuantizaciones en producción: las variantes int4 e int8 permiten medir el impacto en precisión (int4 difiere en 1 token en el clip de prueba; int8 es idéntico a fp32) antes de fijar una configuración.

## Benchmarks y rendimiento

Resultados sobre la mitad EVEN de golden-6669 + FLEURS (2.758 clips), sin LM, con la puntuación TT oficial. Los tiempos son de tract en un solo hilo sobre un escritorio x86 cargado (Stallion), por chunk de 320 ms incluyendo el bucle RNN-T.

| Fichero | Tamano | TT streaming (onnxruntime, beam 4) | tract ms / chunk 320 ms | tract tokens = onnxruntime |
|---|---|---|---|---|
| encoder.onnx (fp32) | 228 MB | 5,31 | 24 (RTF 0,08) | identico |
| encoder.int4.onnx (MatMulNBits, bloque 32) | 69 MB | 5,22 | 43 | 1 token difiere en el clip de prueba |
| encoder.int8.onnx (MatMulInteger) | 60 MB | 5,32 | 190 (cuantizacion dinamica de activaciones lenta en tract) | identico |

Como referencia, el mismo modelo en modo offline (frase completa) obtiene 4,35, y con chunks de 640 ms obtiene 5,19 (re-exportando con chunk 32). El decoder ocupa 5 MB y el joiner 4 MB, ambos en fp32 y compartidos entre las tres variantes del encoder.

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 0,4 GB; el encoder int4 son 69 MB, el int8 60 MB y el fp32 228 MB, más 9 MB de decoder y joiner. Cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; el rendimiento medido es en CPU x86 de un solo hilo. Cualquier GPU moderna (RTX 4090, A100, H100) sobra para este modelo, pero no aporta ventaja clara frente a CPU dado el tamano.
- Cabe en GPU consumer: sí, en todas; también en dispositivos embebidos y móviles por el perfil int4.
- Opciones de despliegue: tract (Rust, recomendado por el autor), ONNX Runtime (referencia de precisión con beam 4). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: 24 ms por chunk de 320 ms con encoder fp32 (RTF 0,08), 43 ms con int4 y 190 ms con int8 en tract a un hilo. El autor recomienda fp32 si los 228 MB son aceptables; en caso contrario, int4 ofrece 3,3 veces menos tamano con la misma precisión a aproximadamente la mitad de velocidad.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shenava-Rizeh-v1.5-tract-streaming | Zipformer2 RNN-T, ONNX | 320 ms por paso, hasta 2,56 s de retroceso | fa, en (parcial) | GPL-3.0 | Hugging Face, 0 descargas |
| Shenava-Rizeh-v1.5 (base) | Zipformer2 RNN-T | no disponible | fa, en | no disponible en la informacion | Hugging Face |
| Shenava-Rizeh v1.0 | CTC, grafo unico | no disponible | fa | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia GPL-3.0 heredada de tinyasr: el uso en productos propietarios exige cumplir las obligaciones de copyleft, lo que puede impedir su integración en software cerrado.
- No es intercambiable con la v1.0: la v1.0 era un grafo CTC unico y la v1.5 requiere orquestar un bucle decoder/joiner externo.
- El bloque de tokens 32-1055 (ingles) se enmascara en la decodificacion, por lo que el ingles no se transcribe de forma efectiva pese a figurar como idioma soportado.
- La variante int8 es notablemente lenta en tract (190 ms por chunk) por la cuantizacion dinamica de activaciones; el autor no la recomienda para produccion.
- La variante int4 puede diferir en algún token respecto a fp32 (1 token en el clip de prueba), lo que introduce un riesgo menor de inexactitud.
- Es necesario convertir `new_processed_lens` a i64 manualmente, ya que tract lo devuelve como TDim simbolico; omitirlo rompe el bucle.
- Se deben anadir aproximadamente 0,8 s de silencio al final del habla para un cierre correcto de la transcripcion.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones con modelo de lenguaje (LM); los resultados son sin LM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5-tract-streaming
- Modelo base: https://huggingface.co/Reza2kn/Shenava-Rizeh-v1.5
- Motor tract (Sonos): https://github.com/sonos/tract
