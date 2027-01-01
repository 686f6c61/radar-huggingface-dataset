# Xylolabs/TinyASR-QC

## Resumen

TinyASR-QC es una distribucion cuantizada para Qualcomm QNN del modelo de reconocimiento automatico del habla TelegramMessenger/TinyASR, publicada por Xylolabs. No es un modelo entrenado desde cero: se trata de los contextos QNN del encoder, el predictor y el joiner del modelo base, exportados para ejecutarse en el Hexagon HTP v68 de la plataforma QCS6490 DragonWing. La tarea es transcripcion de audio WAV en coreano e ingles.

La relevancia practica reside en que permite ejecutar un sistema ASR completo enteramente en el acelerador NPU de un SoC Qualcomm de gama baja y con consumo reducido, con un factor de tiempo real de 0,067 a 0,135 segun el idioma y un consumo pico de memoria de proceso de entre 161 y 176 MiB. El repositorio ocupa 1,1 GB e incluye un script `transcribe.py` que orquesta la inferencia hibrida: el HTP ejecuta las redes neuronales y la CPU prepara las caracteristicas log-mel y avanza el decodificador.

El modelo esta pensado para despliegue en placa, no para servidores GPU. Su licencia Apache-2.0 permite uso comercial, aunque el propio autor advierte de que es un proyecto comunitario independiente no afiliado a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (estructura tipo transducer con encoder, predictor y joiner compilados como contextos QNN) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventana de audio no especificada en la model card) |
| Tipos de cuantizacion | Pesos en 8 bits y activaciones en 16 bits; el joiner coreano suma dos planos de pesos en 8 bits para sus capas lineales |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contextos QNN (`.so` / binarios QNN) ejecutados mediante ONNX Runtime 1.27 con el plugin QNN 2.9 |
| Modelo base | TelegramMessenger/TinyASR (commit `e536ec4abc61`) |
| Runtime y entorno | ONNX Runtime 1.27, plugin QNN 2.9, QAIRT 2.53, Linux sobre QCS6490 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo base TelegramMessenger/TinyASR sigue un esquema de reconocimiento del habla de tipo transducer (encoder, predictor y joiner), que en esta exportacion se compilan como tres contextos QNN independientes destinados al Hexagon HTP v68. El encoder procesa las caracteristicas log-mel, el predictor gestiona el estado del decodificador y el joiner puntua combinaciones de estado y token. La cuantizacion emplea operaciones de pesos en 8 bits y activaciones en 16 bits, con una variante especifica para el joiner coreano que suma dos planos de pesos de 8 bits en sus capas lineales, lo que sugiere precision efectiva superior en esa parte del grafo.

La orquestacion es hibrida: la CPU genera las caracteristicas log-mel y avanza el decodificador a partir de los indices de token y duracion que devuelve el HTP. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del conjunto de datos ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el proceso de cuantizacion en detalle (calibracion, perdida aplicada ni comparativa de precision frente al modelo sin cuantizar).

## Capacidades

- Transcripcion de audio en formato WAV para coreano e ingles.
- Inferencia completa de encoder, predictor y joiner sobre la NPU Hexagon HTP v68 del SoC QCS6490.
- Seleccion de idioma por parametro (`--lang ko` o `--lang en`).
- Decodificacion con indices de token y duracion devueltos por el HTP y gestionados en CPU.
- Ejecucion con factor de tiempo real inferior a 0,14 en la placa de referencia, incluso incluyendo la carga del modelo.
- Consumo de memoria de proceso inferior a 180 MiB, adecuado para dispositivos embebidos.
- No hay informacion sobre deteccion de actividad de voz, puntuacion, diarizacion, marcas de tiempo por palabra ni soporte de tool calling o agentes.

## Casos de uso

- Transcripcion local en dispositivos embebidos: integracion en equipos con QCS6490 (por ejemplo, unidades industriales o de punto de venta) donde se requiere reconocimiento de voz sin depender de la nube y con un consumo de memoria inferior a 180 MiB.
- Comandos de voz en coreano e ingles en kioscos y electrodomesticos conectados: el factor de tiempo real de 0,067 a 0,135 permite respuesta casi inmediata con audio corto, ejecutando todo el calculo en la NPU.
- Subtitulado en directo en dispositivos de bajo costo: transcripcion de flujos de audio WAV segmentados, con la CPU preparando caracteristicas y la NPU ejecutando el modelo, lo que libera recursos del procesador.
- Aplicaciones de accesibilidad en hardware de borde: dictado o lectura de voz en dispositivos personales sin conexion, gracias a que el modelo opera completamente offline con Apache-2.0.
- Grabacion y actas de reuniones bilingues coreano-ingles en grabadoras con SoC Qualcomm: el bajo consumo de memoria permite mantener el modelo residente durante toda la sesion.
- Evaluacion y prototipado de pipelines QNN: el repositorio sirve como referencia para desarrolladores que quieran ejecutar un sistema ASR completo en Hexagon y medir WER y latencia antes de portar otros modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor en QCS6490 DragonWing (ejecucion del 1 de enero, encoder, predictor y joiner en HTP, un WAV por proceso; el factor de tiempo real incluye la carga del modelo y el WER se calcula contra las etiquetas de test de FLEURS):

| Idioma | Clips | WER | Factor de tiempo real | RSS pico |
|---|---:|---:|---:|---:|
| Coreano | 6 | 17,44 % | 0,067 a 0,086 | 176 MiB |
| Ingles | 6 | 7,26 % | 0,073 a 0,135 | 161 MiB |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: QCS6490 DragonWing con Linux y Hexagon HTP v68.
- Memoria: RSS pico de 161 MiB en ingles y 176 MiB en coreano, medido con un proceso por archivo WAV.
- Software: ONNX Runtime 1.27, plugin QNN 2.9 y runtime QAIRT 2.53 compatible, mas NumPy.
- GPU dedicada: no aplica; la ejecucion documentada es en la NPU del SoC. No hay informacion sobre despliegue en GPU de consumo (RTX 4090 y similares).
- Opciones de despliegue: el repositorio incluye `transcribe.py` y se ejecuta con `hf download` mas el script; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a contextos QNN.
- Latencia y throughput: factor de tiempo real de 0,067 a 0,086 en coreano y de 0,073 a 0,135 en ingles, incluyendo la carga del modelo.
- Tamano en disco del repositorio: 1,1 GB, a tener en cuenta en sistemas con almacenamiento limitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| TinyASR-QC (Xylolabs) | No disponible | No disponible | `ko`, `en` | Apache-2.0 | QNN / ONNX Runtime en HTP v68 |
| TelegramMessenger/TinyASR | No disponible | No disponible | No disponible | No disponible | Modelo base sin cuantizar |
| Alternativas ASR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente en la fuente para establecer una comparativa numerica con otros modelos ASR de caracteristicas equivalentes.

## Limitaciones y advertencias

- El WER en coreano es de 17,44 %, frente al 7,26 % en ingles, y ambos valores se midieron sobre muestras muy pequenas (6 clips por idioma); la varianza estadistica es alta y estos numeros no deben extrapolarse a dominios distintos de FLEURS.
- Solo se han publicado resultados sobre una plataforma concreta (QCS6490 DragonWing) con versiones concretas de ONNX Runtime, plugin QNN y QAIRT; otras configuraciones pueden fallar o degradar el rendimiento.
- El repositorio tiene 1,1 GB, lo que puede resultar excesivo para dispositivos con almacenamiento muy restringido.
- La cuantizacion a 8 bits en pesos y 16 bits en activaciones introduce una perdida de precision no cuantificada en la documentacion: no se publica una comparativa de WER frente al modelo original sin cuantizar.
- No se documentan sesgos, cobertura de acentos, ruido de fondo, ni comportamiento con audio distinto de WAV; la entrada es exclusivamente WAV segun el flujo descrito.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated y su uso debe respetar la normativa de marcas.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribucion indicada en el archivo NOTICE del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/TinyASR-QC
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/e536ec4abc61625b162a37275b9bdb6b23c1cc5d
- Licencia: https://huggingface.co/Xylolabs/TinyASR-QC/blob/main/LICENSE
- Atribucion de terceros: https://huggingface.co/Xylolabs/TinyASR-QC/blob/main/NOTICE
- Script de transcripcion: https://huggingface.co/Xylolabs/TinyASR-QC/blob/main/transcribe.py
