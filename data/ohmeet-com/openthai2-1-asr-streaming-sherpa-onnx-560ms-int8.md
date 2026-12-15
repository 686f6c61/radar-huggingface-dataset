# ohmeet-com/openthai2.1-asr-streaming-sherpa-onnx-560ms-int8

## Resumen

OpenThai 2.1 Streaming int8 es una conversion a sherpa-onnx del modelo de reconocimiento automatico del habla (ASR) en streaming OpenThai2.1-ASR-Streaming-20261202, desarrollado originalmente por iApp Technology Co., Ltd. (usuario `iapp` en Hugging Face) y empaquetado por `ohmeet-com` para su uso en OhMeet, una aplicacion macOS de notas de reunion. El modelo realiza transcripcion de voz en tailandes en modo streaming con un tamano de bloque de 560 ms, empleando una arquitectura de transductor (transducer) exportada a ONNX Runtime.

La relevancia de esta publicacion radica en que ofrece una version cuantizada a int8 y lista para inferencia en produccion con sherpa-onnx 1.13.8 (ONNX Runtime 1.28.2), lo que reduce el peso del repositorio a 0,7 GB y facilita el despliegue local en portatiles y equipos de sobremesa sin GPU dedicada. No se ha reentrenado ningun peso: solo se ha convertido el checkpoint `.nemo` original al formato de transductor streaming de sherpa-onnx y se han cuantizado encoder, decoder y joiner de forma dinamica.

El modelo esta orientado exclusivamente al tailandes (`th`) y su licencia, OpenThai Community License 1.1, permite uso comercial gratuito a individuos y organizaciones con ingresos anuales iguales o inferiores a 10 millones de USD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor (encoder-decoder-joiner) en streaming, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (bloques de streaming de 560 ms) |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre encoder, decoder y joiner) |
| Idiomas soportados | tailandes (`th`) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transductor de reconocimiento del habla en streaming, es decir, un encoder, un decoder y un joiner que producen transcripciones incrementales a medida que llega el audio. La exportacion se ha realizado con el script propio de sherpa-onnx, conservando unicamente la rama del transductor y fijando un tamano de bloque de 560 ms. Los tres componentes se han cuantizado a int8 mediante cuantizacion dinamica de ONNX Runtime.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del modelo original. La model card indica explicitamente que no se ha reentrenado ningun peso y remite a la model card de `iapp/OpenThai2.1-ASR-Streaming-20261202` (revision `b9952b8d557d3006dd7d7500f710845015508dd3`) para los detalles de entrenamiento y evaluacion. Los ficheros `nvidia/NVIDIA_NEMOTRON_ASR_STREAMING_README.md`, `nvidia/bias.md`, `nvidia/explainability.md`, `nvidia/privacy.md` y `nvidia/safety.md` se copian sin cambios desde el repositorio original.

## Capacidades

- Reconocimiento automatico del habla en tailandes en modo streaming, con bloques de 560 ms.
- Transcripcion incremental de audio continuo, adecuada para captura en tiempo real.
- Ejecucion local con sherpa-onnx 1.13.8 sobre ONNX Runtime 1.28.2, sin dependencia de servicios en la nube.
- Inferencia en CPU gracias a la cuantizacion int8 de encoder, decoder y joiner.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, marcas de tiempo ni tool calling.

## Casos de uso

- Notas de reunion en macOS: integracion directa en OhMeet para transcribir reuniones en tailandes en tiempo real, aprovechando los bloques de 560 ms y la ejecucion local en CPU.
- Subtitulado en directo de eventos y clases en tailandes: el modo streaming permite emitir texto parcial mientras el ponente habla, con latencia acotada por el tamano de bloque.
- Transcripcion de llamadas de atencion al cliente: despliegue en servidores sin GPU para procesar audio telefonico en tailandes y alimentar sistemas de analitica o CRM.
- Asistentes de voz para aplicaciones moviles o de escritorio: el peso reducido (0,7 GB) y la cuantizacion int8 permiten empaquetar el modelo en clientes nativos.
- Indexacion y busqueda de audio archivado: transcripcion por lotes de grabaciones en tailandes para generar texto buscable en repositorios documentales.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en tiempo real en entornos educativos o institucionales en Tailandia, con licencia gratuita para organizaciones por debajo del umbral de ingresos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para inferencia en CPU con ONNX Runtime.
- Tamano en disco del repositorio: 0,7 GB (encoder int8 de 657.573.620 bytes, decoder int8 de 16.194.714 bytes, joiner int8 de 10.728.684 bytes).
- GPU recomendadas: no disponible; no se documenta soporte GPU especifico.
- Cabe en cualquier equipo de sobremesa o portatil moderno por el peso del modelo, aunque no se publican requisitos minimos de CPU ni de memoria RAM.
- Opciones de despliegue: sherpa-onnx 1.13.8 con ONNX Runtime 1.28.2 (version de referencia usada por OhMeet).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de ASR en tailandes en la informacion proporcionada. Como referencia estructural, el modelo base `iapp/OpenThai2.1-ASR-Streaming-20261202` es la alternativa directa en formato `.nemo`, mientras que esta version ofrece el mismo modelo en ONNX int8 para sherpa-onnx; no se dispone de cifras de rendimiento para comparar ambos.

## Limitaciones y advertencias

- Solo soporta tailandes (`th`); no se documenta multilingue.
- No se han publicado benchmarks ni evaluaciones de precision en la informacion disponible.
- La cuantizacion dinamica int8 puede degradar ligeramente la precision respecto al modelo original en `.nemo`; no se cuantifica esa perdida.
- La licencia OpenThai Community License 1.1 restringe el uso comercial gratuito a organizaciones con ingresos anuales de hasta 10 millones de USD; por encima se requiere una licencia empresarial de iApp.
- El modelo se distribuye sin garantias y depende de las condiciones de la licencia upstream; los ficheros de seguridad, sesgo, privacidad y explicabilidad se copian sin modificar.
- No se documenta soporte para diarizacion, puntuacion, marcas de tiempo ni otros metadatos de transcripcion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion publica.

## Enlaces

- Hugging Face: https://huggingface.co/ohmeet-com/openthai2.1-asr-streaming-sherpa-onnx-560ms-int8
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202
- Perfil del autor original: https://huggingface.co/iapp
