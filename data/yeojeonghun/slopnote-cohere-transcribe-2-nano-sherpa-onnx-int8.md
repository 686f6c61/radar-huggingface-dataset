# yeojeonghun/slopnote-cohere-transcribe-2-nano-sherpa-onnx-int8

## Resumen

Cohere Transcribe 2 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs. Esta ficha concreta documenta una conversion no oficial a ONNX int8 realizada por el usuario yeojeonghun para la aplicacion Slop Note, pensada para transcripcion en dispositivo mediante el runtime sherpa-onnx 2.0.3. El modelo original se distribuye bajo licencia Apache 2.0 y cubre 14 idiomas, entre ellos el espanol, el ingles, el aleman, el frances, el japones, el coreano y el chino.

La relevancia de esta version radica en su empaquetado: pesos cuantizados a int8, exportados con el contrato de entrada/salida especifico de sherpa-onnx, lo que permite ejecutar transcripcion local en CPU sin dependencias de Python pesadas ni GPU. El repositorio ocupa 0,6 GB, con un encoder de aproximadamente 496 MB y un decoder de unos 126 MB.

No se dispone de informacion publica sobre la arquitectura interna del modelo base (numero de parametros, capas o composicion del dataset de entrenamiento) en la informacion proporcionada; la model card de esta conversion se centra en los cambios aplicados durante la exportacion y cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ASR de Cohere Labs; exportado como encoder-decoder ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 20-30 s recomendados; maximo 512 tokens por segmento |
| Tipos de cuantizacion | int8 dinamica (QInt8, `onnxruntime.quantization.quantize_dynamic`) |
| Idiomas soportados | ko, ar, de, el, en, es, fr, it, ja, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX int8 (`encoder.int8.onnx`, `encoder.int8.onnx.data`, `decoder.int8.onnx`, `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2 Nano, un sistema ASR de Cohere Labs del que no se detallan en esta informacion ni el numero de parametros ni los datos de entrenamiento. La conversion reexporta el encoder y el decoder de PyTorch a ONNX siguiendo el contrato de E/S del runtime `cohere-transcribe` de sherpa-onnx 2.0.3: el encoder recibe un mel de forma `(1,128,T)` y produce las claves y valores de atencion cruzada por capa (`n_layer_cross_k`, `n_layer_cross_v`); el decoder consume tokens, cache K/V de autoatencion, K/V cruzadas y un offset.

Los cambios tecnicos mas relevantes de esta conversion son tres. Primero, la cache de autoatencion del decoder se reordena con 8 cabezas, repitiendo las 4 cabezas K/V agrupadas, porque el runtime calcula `head_dim = hidden / heads`. Segundo, el prompt fijo de 9 tokens del runtime se remapea dentro del grafo del decoder al prompt de 6 tokens del modelo (`startofcontext`, `startoftranscript`, `pnc`, `verbatim`, idioma), enmascarando las posiciones no usadas y desplazando las posiciones rotatorias posteriores al prompt en -3. Tercero, los pesos de MatMul/Gemm se cuantizan a int8 y se eliminan los metadatos de exportacion a nivel de nodo, verificando que las salidas son identicas antes y despues de ese ultimo paso.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas: coreano, arabe, aleman, griego, ingles, espanol, frances, italiano, japones, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion en dispositivo (on-device) sobre CPU mediante sherpa-onnx, sin GPU.
- Salida con puntuacion y estilo verbatim (el runtime fija el modo verbatim).
- Entrada de audio mono float32 a 16 kHz.
- Procesamiento de segmentos de audio de hasta 20-30 segundos, tipicamente tras un VAD.
- Integracion en aplicaciones moviles y de escritorio via bindings de Python y Dart/Flutter de sherpa-onnx 2.0.3.
- No soporta marcas de tiempo por palabra ni conmutadores de puntuacion/ITN (sin efecto en este runtime).

## Casos de uso

- Transcripcion local en aplicaciones de notas de voz: el modelo procesa segmentos de 20-30 segundos en CPU con un factor de tiempo real cercano a 0,022 en Apple Silicon, lo que permite transcribir en segundo plano sin enviar audio a la nube.
- Subtitulado y actas de reuniones en espanol o ingles: se puede encadenar un VAD con el reconocedor para trocear el audio y transcribir conversaciones multi-turno de forma local.
- Asistentes de voz embebidos en Flutter: los bindings Dart de sherpa-onnx 2.0.3 permiten integrar el modelo en apps moviles para dictado y comandos por voz sin backend.
- Sistemas de atencion al cliente con transcripcion previa: el modelo convierte grabaciones de llamadas en texto para su analisis posterior, con soporte de 14 idiomas que cubre mercados europeos y asiaticos.
- Investigacion en ASR multilingue de bajo coste: al ser Apache 2.0 y ejecutable en CPU, sirve como linea base reproducible para experimentos de reconocimiento en coreano, japones o arabe sin infraestructura GPU.
- Herramientas de accesibilidad: transcripcion en tiempo real de audio del sistema para generar subtitulos en aplicaciones de videollamada, aprovechando el bajo coste computacional del int8.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: el encoder de 496 MB y el decoder de 126 MB permiten desplegar el reconocedor en contenedores ligeros con sherpa-onnx.

## Benchmarks y rendimiento

| Conjunto de datos | Metrica | Valor |
|---|---|---|
| FLEURS coreano, 50 frases | CER | 2,37 % |
| FLEURS coreano, 50 frases | Factor de tiempo real (Apple Silicon Mac, CPU) | ≈ 0,022 |

Solo se evaluo coreano. El resto de idiomas del modelo original no se evaluaron con esta conversion. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de uso previsto (ejecucion en CPU); en GPU el modelo ocupa menos de 1 GB en int8.
- GPU recomendadas: no especificadas; cualquier GPU con soporte de ONNX Runtime serviria, aunque el diseno apunta a CPU.
- Cabe en GPU de consumo: si, con margen amplio (menos de 1 GB de pesos).
- Opciones de despliegue: sherpa-onnx 2.0.3 (Python y Dart/Flutter) con el runtime `cohere-transcribe`; ONNX Runtime para integraciones propias.
- Latencia y throughput: factor de tiempo real ≈ 0,022 en Apple Silicon Mac con CPU, es decir, aproximadamente 45 veces mas rapido que tiempo real en ese hardware; el rendimiento en otros equipos no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano (sherpa-onnx int8, esta ficha) | no disponible | segmentos de 20-30 s, max. 512 tokens | 14 | Apache 2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | 14 | Apache 2.0 | PyTorch |
| Whisper (variantes de OpenAI) | no disponible en esta informacion | no disponible | multilingue | MIT | PyTorch, GGUF, ONNX |
| Alternativas ASR de sherpa-onnx (p. ej. Zipformer, Paraformer) | no disponible | no disponible | variable | variable | ONNX |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha, respaldada ni soportada por Cohere ni por Cohere Labs.
- El decoder de sherpa-onnx 2.0.3 detiene la generacion tras `floor(segundos × 6)` tokens, por lo que el habla muy rapida puede truncarse; la app Slop Note vuelve a decodificar esos segmentos anadiendo silencio.
- Sin marcas de tiempo por palabra y sin control de puntuacion o ITN: el estilo es verbatim y los conmutadores del runtime no tienen efecto.
- Limite de 512 tokens por segmento; se recomienda alimentar segmentos de 20-30 segundos.
- Solo se evaluo el coreano; el rendimiento en espanol y el resto de idiomas no esta verificado con esta conversion.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o solapamiento de hablantes no cuantificado en la informacion disponible.
- Sesgos del modelo base no documentados en esta informacion.
- La licencia Apache 2.0 permite uso comercial, pero al ser una forma modificada del modelo original conviene conservar los archivos `LICENSE` y `NOTICE` con la lista de cambios.
- `encoder.int8.onnx.data` debe residir en la misma carpeta que `encoder.int8.onnx`; de lo contrario la carga falla.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/yeojeonghun/slopnote-cohere-transcribe-2-nano-sherpa-onnx-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
