# reclusive908/OpenThai2.1-ASR-Edge-web

## Resumen

OpenThai2.1-ASR-Edge-web es una exportacion a ONNX del modelo de reconocimiento automatico del habla (ASR) iapp/OpenThai2.1-ASR-Edge-20261205, un sistema de transcripcion para tailandes basado en una arquitectura NeMo FastConformer con decodificador transducer. La exportacion la publica el usuario reclusive908 y su objetivo es permitir la inferencia completamente offline dentro de un navegador web mediante onnxruntime-web, integrada en la aplicacion ProfWhisper del mismo autor.

El paquete incluye tres grafos ONNX separados: un encoder que incorpora el front-end mel y la proyeccion del encoder conjunto, un decoder que implementa el paso de la red de prediccion (LSTM) y un joiner que combina las salidas de encoder y decoder para producir logits. Los pesos de las operaciones MatMul del encoder estan cuantizados a 4 y 8 bits con MatMulNBits (bloque de 32), lo que reduce el tamano del repositorio a unos 0,1 GB y hace viable su descarga y ejecucion en el cliente.

Es relevante ahora porque demuestra un patron de despliegue de ASR en el borde (edge) sin servidor: el audio se procesa en el dispositivo del usuario, sin enviar muestras a la nube, algo critico para privacidad y para escenarios con conectividad limitada. El modelo solo cubre tailandes y su licencia es la OpenThai Community License 1.1, no una licencia de codigo abierto estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo FastConformer transducer (encoder Conformer + decoder LSTM de prediccion + joiner), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz, sin limite declarado) |
| Tipos de cuantizacion | MatMulNBits de 4 bits y 8 bits (bloque 32) sobre los pesos MatMul del encoder; decoder y joiner sin cuantizar declarada |
| Idiomas soportados | tailandes (th) |
| Licencia | openthai-community-license-1.1 (etiquetada como "other") |
| Formato de pesos | ONNX (encoder_q4.onnx, encoder_q8.onnx, decoder.onnx, joiner.onnx) + vocab.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transducer de NVIDIA NeMo con encoder FastConformer, un decoder basado en LSTM que actua como red de prediccion y un joiner que fusiona ambos estados. La exportacion divide el modelo en tres grafos: el encoder recibe la senal de audio a 16 kHz junto con las longitudes y devuelve la secuencia codificada con la proyeccion del encoder conjunto; el decoder procesa un token y el estado LSTM (h y c) para producir la salida de prediccion y el nuevo estado; el joiner combina encoder y decoder en logits, donde el indice V corresponde al token blank y, en variantes TDT, se anaden logits de duracion. La decodificacion es greedy y se ejecuta en JavaScript, fuera de los grafos ONNX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO ni otras innovaciones de entrenamiento en la informacion proporcionada. La model card original se conserva como SOURCE_README.md en el repositorio, pero su contenido no se incluye en los datos disponibles.

## Capacidades

- Reconocimiento automatico del habla en tailandes a partir de audio de entrada a 16 kHz.
- Transcripcion offline en el navegador mediante onnxruntime-web, sin dependencia de servidor.
- Ejecucion con pesos cuantizados a 4 u 8 bits para reducir requisitos de memoria y ancho de banda.
- Decodificacion greedy implementada en JavaScript sobre los logits del joiner.
- Soporte de variantes TDT con logits de duracion (segun la descripcion del joiner).
- No se declaran capacidades de traduccion, diarizacion, puntuacion, tool calling ni agentes.

## Casos de uso

- Transcripcion de audio en el navegador sin conexion: el modelo se ejecuta con onnxruntime-web sobre el dispositivo del usuario, de modo que las grabaciones no salen del cliente, lo que resulta adecuado para entornos con requisitos de privacidad.
- Aplicaciones web de subtitulado para tailandes: integrado en ProfWhisper, permite generar subtitulos de grabaciones o reuniones directamente en la pagina, sin backend de inferencia.
- Herramientas de accesibilidad para hablantes de tailandes: dictado por voz o transcripcion de contenido audiovisual en dispositivos de gama media gracias a la cuantizacion a 4 bits.
- Procesamiento por lotes en el cliente: transcripcion de archivos de audio locales en una PWA o extension, aprovechando que el paquete ONNX ocupa alrededor de 0,1 GB.
- Prototipado rapido de pipelines ASR: los tres grafos separados (encoder, decoder, joiner) permiten experimentar con decodificacion propia en JavaScript sin reentrenar el modelo.
- Despliegue en entornos con conectividad intermitente: al no requerir llamadas a API, el reconocimiento funciona en escuelas, clinicas o zonas rurales con red limitada.
- Evaluacion comparativa de cuantizacion: el par q4/q8 permite medir el equilibrio entre precision de transcripcion y latencia en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 0,1 GB, por lo que la huella en memoria es reducida en comparacion con modelos ASR de gran tamano.
- GPU recomendadas: no disponible; el destino principal es CPU via WebAssembly/WebGPU en el navegador con onnxruntime-web.
- Compatibilidad con GPU de consumo: no se documenta; el diseno apunta a ejecucion en cliente, no a aceleradores dedicados.
- Opciones de despliegue: onnxruntime-web (navegador), ONNX Runtime en otros entornos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR transducer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| OpenThai2.1-ASR-Edge-web (este) | FastConformer transducer, ONNX q4/q8 | th | no disponible | OpenThai Community 1.1 | ONNX |
| iapp/OpenThai2.1-ASR-Edge-20261205 | FastConformer transducer (original) | th | no disponible | OpenThai Community 1.1 | no disponible |
| Whisper (variantes multilingues) | Transformer encoder-decoder | multilingue, incluye th | 30 s por ventana | MIT | safetensors, GGUF, ONNX |

La comparacion con Whisper es orientativa: este modelo esta especializado en tailandes y optimizado para ejecucion en navegador, mientras que Whisper ofrece cobertura multilingue con un coste computacional mayor. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta tailandes; no se declaran otros idiomas.
- Es una exportacion de un modelo de terceros: la calidad final depende del modelo original iapp/OpenThai2.1-ASR-Edge-20261205.
- La cuantizacion a 4 bits puede degradar la precision de transcripcion frente a los pesos originales; no se documenta la perdida.
- La decodificacion greedy en JavaScript puede limitar el rendimiento frente a decodificadores con beam search.
- La licencia OpenThai Community License 1.1 no es una licencia de codigo abierto estandar; es necesario revisar sus terminos antes de un uso comercial.
- No se documentan sesgos, tasas de alucinacion ni limites de duracion de audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- No se ofrecen garantias de mantenimiento ni actualizaciones por parte del exportador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reclusive908/OpenThai2.1-ASR-Edge-web
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Licencia: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205/blob/main/LICENSE
- Repositorio ProfWhisper: https://github.com/iceman951/profwhisper
