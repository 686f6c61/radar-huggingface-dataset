# reclusive908/pathumma-asr-0.6b-web

## Resumen

Pathumma-asr-0.6b-web es una exportacion a ONNX del modelo de reconocimiento automatico del habla (ASR) nectec/Pathumma-asr-streaming-th-0.6b, desarrollado originalmente por NECTEC (Tailandia) y adaptado por el usuario reclusive908 para su ejecucion offline en el navegador mediante onnxruntime-web. El modelo esta especializado en transcripcion de tailandes (th) y emplea una arquitectura FastConformer con decodificacion RNN-T, con aproximadamente 600 millones de parametros.

La relevancia de esta version concreta reside en su empaquetado: los pesos del encoder se han cuantizado a 4 y 8 bits (MatMulNBits, bloque de 32) y se han separado en tres grafos ONNX (encoder, decoder y joiner), de modo que la decodificacion greedy se ejecuta en JavaScript. Esto permite ASR en streaming de baja latencia sin conexion y sin GPU, pensado para integrarse en la aplicacion ProfWhisper.

El repositorio ocupa 1,2 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada es la NVIDIA Open Model License, heredada del modelo base, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + RNN-T (encoder, prediction network LSTM y joiner) |
| Parametros totales | 0,6 B (aproximadamente 600 millones, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio en streaming; entrada a 16 kHz) |
| Tipos de cuantizacion | ONNX con MatMulNBits de 4 bits y 8 bits, bloque de 32 |
| Idiomas soportados | tailandes (th) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | ONNX (encoder_q4.onnx, encoder_q8.onnx, decoder.onnx, joiner.onnx) y vocab.json |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de tipo FastConformer con transductor RNN-T. El encoder procesa la senal de audio (front end mel a 16 kHz) y produce representaciones por frames; la red de prediccion es una LSTM que consume los tokens previos, y el joiner combina ambas salidas para generar logits sobre el vocabulario SentencePiece. La exportacion separa estos componentes en grafos ONNX independientes: el encoder incluye el front end mel, el encoder y la proyeccion del joint encoder; el decoder implementa un paso de la LSTM (token y estados h/c); y el joiner calcula los logits a partir de enc y dec. La decodificacion greedy se implementa en JavaScript, lo que facilita el streaming incremental.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional en el modelo original. La unica innovacion tecnica documentada en esta version es la cuantizacion de los pesos MatMul a 4 y 8 bits y la particion en grafos ONNX orientada a ejecucion en navegador con onnxruntime-web.

## Capacidades

- Reconocimiento automatico del habla en tailandes a partir de audio a 16 kHz.
- Decodificacion en streaming: el diseno por pasos (encoder, decoder, joiner) permite procesar audio de forma incremental.
- Ejecucion offline en el navegador mediante onnxruntime-web, sin dependencia de servidor.
- Dos variantes de cuantizacion (4 y 8 bits) para equilibrar tamano y precision.
- Salida de transcripcion basada en vocabulario SentencePiece (vocab.json).
- No se documenta soporte de tool calling, agentes, vision, audio adicional ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de voz en aplicaciones web offline: el modelo se ejecuta en el navegador con onnxruntime-web, por lo que puede transcribir audio tailandes sin enviar datos a un servidor, util para entornos con requisitos de privacidad.
- Subtitulado en directo de reuniones o clases en tailandes: la estructura de streaming y la decodificacion incremental permiten generar texto a medida que llega el audio.
- Asistentes de voz integrados en la web: al correr localmente, se puede combinar con interfaces de dictado o busqueda por voz sin coste de infraestructura.
- Herramientas de accesibilidad: transcripcion en tiempo real para personas con dificultades auditivas en contenido hablado en tailandes.
- Procesamiento por lotes en el cliente: la variante de 8 bits puede usarse para transcribir grabaciones cortas en dispositivos de usuario final.
- Prototipado e investigacion en ASR tailandes: al ser una exportacion ONNX ligera, facilita experimentos de integracion en pipelines web y comparaciones entre cuantizaciones de 4 y 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,2 GB, y las variantes de 4 y 8 bits reducen el peso del encoder.
- GPU recomendadas: no disponible; el objetivo declarado es la ejecucion en navegador, sin GPU dedicada.
- Compatibilidad con GPU de consumo: no se documenta; el diseno apunta a CPU y aceleracion web (onnxruntime-web).
- Opciones de despliegue: onnxruntime-web en el navegador; los grafos ONNX podrian ejecutarse tambien con onnxruntime en otros entornos, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| reclusive908/pathumma-asr-0.6b-web | 0,6 B | no disponible | th | nvidia-open-model-license | ONNX (q4/q8) |
| nectec/Pathumma-asr-streaming-th-0.6b | 0,6 B | no disponible | th | no disponible en la informacion | no disponible |
| Alternativas ASR multilingues (p. ej. Whisper) | no disponible | no disponible | multilingue | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta tailandes; no se documenta cobertura de otros idiomas.
- No hay resultados de benchmarks publicados, por lo que la precision real de las variantes cuantizadas a 4 y 8 bits no esta cuantificada.
- La cuantizacion a 4 bits puede degradar la calidad de transcripcion frente a los pesos originales.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar el texto completo y los archivos LICENSE y NOTICE del repositorio.
- El modelo base pertenece a NECTEC; la exportacion es una adaptacion de un tercero (reclusive908) sin descargas ni validacion comunitaria registrada.
- Riesgo de alucinacion y errores en audio con ruido, acentos o vocabulario especializado no documentado.
- La decodificacion greedy en JavaScript puede limitar el rendimiento en comparacion con implementaciones nativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reclusive908/pathumma-asr-0.6b-web
- Modelo base: https://huggingface.co/nectec/Pathumma-asr-streaming-th-0.6b
- Repositorio ProfWhisper: https://github.com/iceman951/profwhisper
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
