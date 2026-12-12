# onashia/nemotron-labs-unified-asr-0.6b-webgpu

## Resumen

Nemotron-Labs Unified ASR 0.6B WebGPU es una conversión a ONNX del modelo de reconocimiento automático de voz `nvidia/nemotron-labs-unified-asr-0.6b`, empaquetada por el usuario onashia para su ejecución en navegador mediante ONNX Runtime Web con el backend WebGPU. El modelo original lo desarrolla NVIDIA y emplea una arquitectura RNN-T con encoder FastConformer, lo que permite transcripción de audio en streaming o en modo offline con identificación de idioma integrada.

La relevancia de esta ficha concreta está en el empaquetado: no es un modelo nuevo, sino una copia cuantizada y troceada en varios grafos ONNX (preprocesador, encoder completo o dividido en frontend y body, y decoder/joint) pensada para que un cliente web pueda transcribir audio localmente sin enviar datos a un servidor. Se usa en la extensión de navegador Baa para speech-to-text local.

El modelo cubre 25 idiomas europeos, tiene 0,6 mil millones de parámetros y una licencia OpenMDW 1.1. El paquete ocupa 1,7 GB en el repositorio y el encoder cuantizado a 4 bits ronda los 374 MB, lo que lo hace viable para ejecución en el navegador de un usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder FastConformer y fusión de identificación de idioma |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de atención completa (modo offline) sobre features log-mel de 128 bins, frames de 80 ms a la salida del encoder |
| Tipos de cuantizacion | Encoder MatMulNBits 4-bit (bloque 128, asimétrico); decoder/joint int8 dinámico; export fp32 de referencia |
| Idiomas soportados | en, bg, hr, cs, da, nl, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk (25 idiomas) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | ONNX (grafos separados: preprocessor, encoder q4, encoder-frontend q4, encoder-body q4, decoder_joint int8) y vocab.txt SentencePiece |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR end-to-end de tipo RNN-T: un encoder FastConformer procesa features log-mel de 128 bins (ventana de 25 ms, hop de 10 ms, normalización por feature) y una red de predicción junto con una red conjunta (joint) generan los tokens de la transcripción. La variante empaquetada usa atención de contexto completo, es decir, el modo offline del modelo original, no el modo streaming. La salida del encoder tiene dimensión 1024 y una resolución temporal de T/8 respecto a la entrada de features.

La innovación del empaquetado es la división del encoder en dos grafos: `encoder-frontend` aplica las convoluciones de downsampling 8x y la proyección, y `encoder-body` ejecuta las capas conformer y la fusión de idioma. El frontend solo mira unas pocas frames alrededor de cada posición, de modo que se puede ejecutar sobre fragmentos solapados de las features (Baa usa 192 frames más 32 frames de contexto a cada lado y conserva el centro), reduciendo la memoria de trabajo de la GPU en audios largos sin alterar el resultado. El decoder/joint hace decodificación greedy con un máximo de 10 símbolos por frame.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la model card proporcionada.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos con un único modelo.
- Identificación automática de idioma: el prompt de idioma 127 activa la detección; también se puede forzar un idioma concreto mediante su id (por ejemplo, en=0, es=3, fr=8, de=9).
- Ejecución local en navegador mediante ONNX Runtime Web y WebGPU, sin envío de audio a servidores externos.
- Preprocesado de audio integrado (log-mel de 128 bins a 16 kHz) como grafo ONNX independiente.
- Decodificación greedy RNN-T con estados recurrentes explícitos (`input_states_1`, `input_states_2`), apta para procesamiento por bloques.
- Encoder dividido en frontend y body para limitar el uso de memoria en audios largos.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Speech-to-text local en extensiones de navegador: el paquete está diseñado para ONNX Runtime Web, de modo que una extensión como Baa puede transcribir el micrófono del usuario en el propio navegador con WebGPU, sin subir audio a la nube.
- Subtitulado de reuniones y videollamadas: el encoder dividido permite procesar audio largo por fragmentos solapados manteniendo la memoria de GPU acotada, y el modelo cubre los idiomas habituales en entornos corporativos europeos.
- Notas de voz multilingües: con detección automática de idioma (prompt 127) se puede transcribir audio en el que el hablante cambia de lengua sin configurar el idioma manualmente.
- Transcripción de contenido audiovisual europeo: los 25 idiomas cubiertos (incluidos checo, eslovaco, esloveno, letón, lituano, estonio, maltés, búlgaro, croata, rumano, griego, húngaro, polaco y ucraniano) permiten indexar y buscar en archivos de audio de mercados poco cubiertos por otros sistemas.
- Aplicaciones de accesibilidad offline: al ejecutarse en el navegador, puede ofrecer subtítulos en tiempo real en equipos sin conexión o en entornos donde no se permite enviar datos fuera del dispositivo.
- Prototipado rápido de pipelines ASR: los grafos ONNX separados y el vocabulario SentencePiece permiten integrar el modelo en aplicaciones web o de escritorio con ONNX Runtime sin depender del stack NeMo completo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| FLEURS test, 200 clips (50 en inglés, alemán, francés y español, idioma detectado automáticamente), bundle 4-bit | 5,4 % WER |
| FLEURS, comparación bloque 32 vs bloque 128 en el encoder | 5,36 % vs 5,42 % WER (sin cambio medible) |
| FLEURS, 9 clips (alemán, francés, español), 4-bit vs export fp32 | 5,2 % WER en ambos |
| Clip de JFK | transcripción exacta |
| Tamaño del encoder | 439 MB (bloque 32) frente a 374 MB (bloque 128) |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: el encoder 4-bit ocupa unos 374 MB en disco; el decoder/joint int8 es comparativamente pequeño. El uso de memoria en ejecución depende del backend y del tamaño de los fragmentos procesados; el diseño de frontend por bloques de 192 frames más contexto reduce el scratch de GPU en audios largos.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador; el modelo está pensado para ejecución cliente, no para servidores con A100 o H100.
- GPU de consumo: sí, cabe en GPUs integradas y dedicadas de gama media con WebGPU habilitado, dado el tamaño reducido del encoder cuantizado.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (diseño principal); también es posible usar ONNX Runtime nativo en escritorio o servidor.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación es greedy con un máximo de 10 símbolos por frame de encoder (80 ms por frame).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| onashia/nemotron-labs-unified-asr-0.6b-webgpu | 0,6 B | 25 europeos | ONNX (WebGPU) | OpenMDW 1.1 | Navegador, local |
| nvidia/nemotron-labs-unified-asr-0.6b | 0,6 B | 25 europeos | pesos NeMo | OpenMDW 1.1 | Servidor/escritorio |
| Whisper (variantes pequeñas) | 0,04-1,5 B | ~99 | múltiples | MIT | Multilingüe general |
| Otros ASR europeos especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con Whisper es orientativa: este paquete no incluye datos de benchmarks frente a Whisper en la información disponible, por lo que no se puede afirmar superioridad o inferioridad en WER.

## Limitaciones y advertencias

- Es una conversión de un tercero (onashia), no un modelo oficial de NVIDIA; los créditos del modelo original corresponden a NVIDIA.
- Solo se ha validado con 200 clips de FLEURS en cuatro idiomas (inglés, alemán, francés y español); el rendimiento en el resto de los 25 idiomas no está documentado.
- El encoder usa atención de contexto completo (modo offline), por lo que no es adecuado para streaming de baja latencia sin adaptaciones.
- La decodificación es greedy, lo que puede penalizar la precisión frente a búsqueda por haz en condiciones de ruido.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio con ruido, acentos o solapamiento de hablantes.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; no es una licencia permisiva tipo MIT o Apache.
- El uso en navegador depende de la disponibilidad de WebGPU, que no está presente en todos los navegadores ni en todos los sistemas operativos.
- El modelo está orientado a ASR; no soporta otras tareas multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onashia/nemotron-labs-unified-asr-0.6b-webgpu
- Modelo base: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Extensión Baa (mencionada en la model card): no disponible enlace directo
