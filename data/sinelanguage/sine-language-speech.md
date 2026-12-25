# sinelanguage/sine-language-speech

## Resumen

Sine-language-speech es un repositorio de pesos de reconocimiento automático del habla (ASR) publicado por sinelanguage. No contiene un modelo ejecutable de forma autonoma: recoge los pesos del encoder de NVIDIA Nemotron Speech Streaming 0.6B, adaptados a 4 bits para ONNX Runtime, que consume la extension de Chrome "Sine Language", destinada a mostrar subtitulos en directo de lenguaje matematico hablado en equipos con WebGPU.

El modelo deriva de nvidia/nemotron-speech-streaming-en-0.6b, un modelo de ASR en streaming para ingles con aproximadamente 0,6 mil millones de parametros y licencia NVIDIA Open Model License. La modificacion de sinelanguage rebaja los pesos del encoder a 4 bits y los trocea en bloques de 560 ms, de modo que el repositorio ocupa solo 0,4 GB.

Su relevancia es practica y muy acotada: documenta exactamente que pesos, en que formato y bajo que licencia usa una aplicacion cliente concreta. La estructura del modelo, el decoder, el joiner y el vocabulario del modelo original no se distribuyen aqui, por lo que este repositorio no sirve por si solo para desplegar un sistema de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder del modelo original, ejecutado con ONNX Runtime (estructura del modelo original no detallada en la informacion disponible) |
| Parametros totales | Aproximadamente 0,6 B en el modelo base (Nemotron Speech Streaming 0.6B); parametros del encoder no indicados por separado |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible en tokens; los pesos se trocean en piezas de 560 ms |
| Tipos de cuantizacion | Pesos del encoder convertidos a 4 bits para ONNX Runtime |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | Archivo `encoder.data` para ONNX Runtime (el resto de pesos no se distribuye) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron Speech Streaming 0.6B, un sistema de reconocimiento del habla en streaming para ingles. Esta ficha no incluye la descripcion tecnica detallada del modelo original, de modo que no se dispone de datos sobre el tipo exacto de encoder o decoder, el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

La innovacion de este repositorio es de empaquetado y despliegue: los pesos del encoder se han transformado a 4 bits para su ejecucion en ONNX Runtime con troceado temporal de 560 ms. No se distribuyen ni la estructura del modelo ni el decoder, el joiner o la lista de palabras, que viajan dentro de la extension cliente. Esto implica que no es posible reproducir la inferencia solo con los archivos del repositorio y que la cuantizacion de 4 bits es la unica variante disponible.

## Capacidades

- Transcripcion de voz en streaming en ingles con piezas de 560 ms.
- Reconocimiento orientado a lenguaje matematico hablado, segun el caso de uso declarado de la aplicacion Sine Language.
- Ejecucion en navegador via WebGPU a traves de ONNX Runtime, con subtitulos en directo como salida.
- Uso como encoder preentrenado de base para ajustes finos (el modelo base es de 0,6 B parametros), aunque este repositorio solo aporta los pesos del encoder cuantizados.

## Casos de uso

- Subtitulado en directo de lenguaje matematico hablado: la extension Sine Language consume el encoder de 4 bits en WebGPU para mostrar captions en tiempo real de formulas y expresiones dictadas, con piezas de 560 ms que mantienen baja la latencia.
- Extensiones de Chrome para accesibilidad auditiva: mostrar texto en pantalla de audio captado por el microfono en equipos con GPU compatible con WebGPU, sin enviar el audio a servicios en la nube.
- Clientes de inferencia locales en navegador: ONNX Runtime con WebGPU permite desplegar ASR sin backend, usando este repositorio como carpeta de pesos del encoder junto a los archivos de estructura, decoder, joiner y vocabulario que no se incluyen aqui.
- Prototipado de aplicaciones de transcripcion educativa: el modelo puede usarse como ejemplo de pipeline de ASR en streaming de 0,6 B con cuantizacion agresiva, para evaluar la relacion entre precision y coste en modelos pequenos.
- Generacion de pesos personalizados: sirve como referencia para inspeccionar el formato `encoder.data` y aplicar el mismo proceso de cuantizacion a 4 bits y troceado de 560 ms a encoders similares de NVIDIA.
- Pruebas de latencia y memoria en gama consumer: al caber un encoder de 0,6 B en 4 bits en menos de 1 GB, es util para validar el rendimiento de WebGPU en portatiles y equipos de escritorio con grafica dedicada o integrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no recoge metricas de WER ni comparativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no cuantizada, un modelo de 0,6 B en fp16 ronda 1,2 GB; con los pesos del encoder a 4 bits, la huella del encoder es inferior a 1 GB (el repo pesa 0,4 GB). El consumo final depende tambien de los archivos que no se distribuyen aqui (estructura, decoder, joiner y vocabulario).
- GPU recomendadas: no se especifican. Requiere una GPU o modulo grafico accesible por WebGPU de Chrome; arquitecturas con soporte WebGPU estandar (GPUs de escritorio y portatiles recientes) son candidatas, pero no hay datos de rendimiento.
- Gama consumer: si, un modelo de este tamano y cuantizacion cabe en GPUs consumer e incluso en graficas integradas, segun el requisito de disponibilidad de WebGPU.
- Opciones de despliegue: ONNX Runtime (WebGPU) dentro de la extension de Chrome; otros motores no se mencionan y no seria posible usarlos solo con estos pesos.
- Latencia y throughput: no disponibles. El troceado en piezas de 560 ms fija la granularidad temporal minima, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| sinelanguage/sine-language-speech | 0,6 B (encoder, no exacto) | Piezas de 560 ms | NVIDIA Open Model License | ONNX `encoder.data` a 4 bits; solo encoder |
| nvidia/nemotron-speech-streaming-en-0.6b | 0,6 B | Modelo en streaming | NVIDIA Open Model License | Pesos completos del modelo (no se detalla formato en esta ficha) |
| Whispers similares (no disponibles) | No disponible | No disponible | No disponible | No disponible |

La comparativa se reduce al modelo base del que deriva, ya que no se dispone de datos de otros modelos en la informacion proporcionada. Frente a nvidia/nemotron-speech-streaming-en-0.6b, este repositorio entrega solo el encoder cuantizado a 4 bits y troceado, no el modelo ejecutable completo.

## Limitaciones y advertencias

- No es un modelo autonomo: structure, decoder, joiner y vocabulario no estan en el repositorio, por lo que sin los archivos de la extension no se puede inferir.
- Idioma unico: solo ingles.
- Cuantizacion de 4 bits en el encoder: puede degradar la precision frente al modelo original en fp16 o bf16; no se documentan medidas de la perdida.
- Latencia estructural: las piezas de 560 ms ponen un suelo a la granularidad de la transcripcion en streaming.
- Licencia NVIDIA Open Model License: es una licencia "other" con condiciones especificas (ver `LICENSE` y `NOTICE.txt` del repositorio); antes de un uso comercial hay que revisar sus terminos.
- El repositorio es una modificacion no oficial: no esta hecho ni respaldado por NVIDIA.
- Riesgo de alucinacion y errores de transcripcion en audio ruidoso o lenguaje tecnico no representado en datos de entrenamiento no cuantificado en la informacion disponible.
- Estado del repositorio: 0 descargas y 0 "likes" en el momento de la consulta, creado el 25 de diciembre de 2026 y actualizado dos minutos despues; no hay historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sinelanguage/sine-language-speech
- Modelo base: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Aplicacion Sine Language (extension de Chrome): https://sinelanguageapp.com
- Licencia NVIDIA Open Model License: ver archivo `LICENSE` y `NOTICE.txt` en el repositorio.
