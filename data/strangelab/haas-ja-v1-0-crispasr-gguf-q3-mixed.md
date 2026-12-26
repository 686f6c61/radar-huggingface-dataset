# strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed

## Resumen

Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed es una cuantizacion mixta en formato GGUF del modelo de reconocimiento automatico del habla (ASR) japones Haas-ja v1.0, publicado por el usuario strangelab a partir del modelo base cstr/Haas-ja-v1.0-GGUF. El modelo esta orientado a la transcripcion de audio en japones y a la generacion de subtitulos en formato SRT mediante el motor CrispASR, con especial atencion a la reduccion del tamano de descarga frente a la cuantizacion Q4_K de referencia.

La cuantizacion Q3 mixta ocupa 295,1 MB de pesos descargables frente a los 386,4 MB de la variante Q4_K, lo que supone una reduccion del 23,6 % en el tamano de descarga con una variacion muy pequena en la calidad de transcripcion segun las mediciones declaradas por el autor. El modelo cuenta con 615.896.096 parametros y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificaciones.

Su relevancia actual radica en que permite ejecutar transcripcion japonesa de calidad razonable en equipos con recursos muy limitados, incluidos portatiles sin GPU dedicada, gracias a la combinacion de un modelo de algo mas de 600 millones de parametros y una cuantizacion agresiva pero selectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR en formato GGML/GGUF; el autor no detalla la arquitectura interna) |
| Parametros totales | 615.896.096 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3 mixta (variante principal); el modelo base dispone de Q2, Q3 y Q4_K; se compara frente a Q4_K y Q8_0 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ggml) |

## Arquitectura y entrenamiento

El autor no publica detalles sobre la arquitectura interna del modelo base Haas-ja v1.0, mas alla de que se trata de un modelo de reconocimiento automatico del habla para japones con 615.896.096 parametros y que se distribuye en formato GGML/GGUF. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

La innovacion destacable de esta variante concreta es la cuantizacion mixta en Q3: en lugar de aplicar un unico esquema de cuantizacion a todas las capas, el autor combina precisiones distintas para reducir el tamano de descarga un 23,6 % respecto a Q4_K (de 386,4 MB a 295,1 MB) manteniendo una calidad de transcripcion muy cercana a la de la variante Q4_K segun sus propias mediciones. El modelo esta empaquetado para el motor CrispASR, que gestiona la inferencia y la generacion de subtitulos SRT.

## Capacidades

- Transcripcion de voz a texto en japones (automatic-speech-recognition).
- Generacion de subtitulos en formato SRT a partir de audio.
- Segmentacion de subtitulos con opciones de division por numero de caracteres (el autor mide resultados con division a 50 caracteres y con el editor estandar).
- Manejo de conversaciones continuas de cierta duracion: el autor evalua clips de hasta 581,26 segundos de audio acumulado en cinco conversaciones.
- Cobertura de turnos cortos de habla: el autor mide explicitamente los turnos de un segundo o menos (99 turnos de referencia en su conjunto de prueba).
- Ejecucion local mediante el motor CrispASR en macOS (las mediciones se realizaron con CrispASR 0.8.59 en macOS).
- No se documentan capacidades de vision, audio a texto con traduccion, tool calling ni agentes.

## Casos de uso

- Generacion automatica de subtitulos SRT para videos en japones: el modelo produce directamente pistas SRT con marcas de tiempo, por lo que puede integrarse en un flujo de postproduccion para subtitular contenido audiovisual japones sin intervencion manual inicial.
- Transcripcion de podcasts y programas de radio japoneses: el autor evalua el modelo con audio de FM Amagasaki y J-WAVE, emisoras reales, lo que indica que el modelo esta pensado para audio de radiodifusion con locucion continua.
- Archivo y busqueda de audio historico: al transcribir grabaciones japonesas a texto plano, permite indexar y buscar contenido hablado en archivos de audio que de otro modo no serian consultables.
- Subtitulado de clases y conferencias en japones: la capacidad de dividir subtitulos por numero de caracteres facilita la lectura en pantalla de transcripciones de charlas tecnicas o academicas.
- Procesamiento en equipos con recursos limitados: con 295,1 MB de pesos, el modelo puede desplegarse en portatiles o servidores modestos para transcripcion por lotes sin necesidad de GPU dedicada.
- Prototipado de aplicaciones de voz en japones: desarrolladores que necesiten un motor ASR japones de codigo abierto bajo licencia Apache 2.0 pueden integrarlo en demos y pruebas de concepto sin restricciones de licencia comercial.
- Analisis de conversaciones para investigacion linguistica: el autor lo evalua con conversaciones de IngCrowd, por lo que es adecuado para transcribir dialogos y estudiar fenomenos conversacionales en japones.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card (no verificados de forma independiente). La metrica principal es el numero de ediciones de caracteres frente a transcripciones de referencia: cuanto menor, mejor.

| Conjunto de prueba | Caracteres de referencia | Ediciones Q3 mixta | Ediciones Q4_K | Diferencia |
|---|---|---|---|---|
| FM Amagasaki | 2540 | 201 | 217 | -16 |
| J-WAVE | 2266 | 163 | 154 | +9 |
| IngCrowd (dos conversaciones) | 1969 | 558 | 565 | -7 |
| Primeros 48 clips leidos y actuados | 1809 | 78 | 76 | +2 |
| 48 clips adicionales leidos y actuados | 1844 | 73 | 70 | +3 |
| Dos lecturas continuas de LibriVox | 1109 | 194 | 186 | +8 |

| Metrica de tamano | Q3 mixta | Q4_K |
|---|---|---|
| Descarga de pesos (MB) | 295,1 | 386,4 |
| Reduccion de descarga | 23,6 % | referencia |

Resultados adicionales del autor sobre cinco extractos de conversacion japonesa (IngCrowd/japanese-themed-dialogue, 581,26 s de audio, 3597 caracteres normalizados, 99 turnos de referencia de hasta un segundo, CrispASR 0.8.59 en macOS, tolerancia de cobertura de 250 ms):

| Metrica | Q3 mixta | Q4_K original | Q4_K dialogue | Q8_0 dialogue |
|---|---|---|---|---|
| Ediciones de caracteres | 1089 | 1105 | 1225 | 1189 |
| Turnos cortos sin subtitulo | 7 | 9 | 16 | 14 |
| Habla sin cubrir (s) | 36,16 | 40,67 | 61,43 | 57,29 |

El autor tambien mide la segmentacion de subtitulos: con la CLI compacta sin opciones de division se generan 89 subtitulos, de los cuales 46 superan los 24 caracteres y 39 superan los seis segundos, con 12 subtitulos de menos de un segundo; con el editor estandar se generan 125 subtitulos, 55 por encima de 24 caracteres, 35 por encima de seis segundos y 18 de menos de un segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 295,1 MB de pesos en Q3 mixta, el modelo cabe holgadamente en cualquier GPU con 1 GB o mas de memoria, y en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer (por ejemplo, GTX 1650, RTX 3060, RTX 4090) es sobrada. Tambien puede ejecutarse en Apple Silicon mediante CrispASR, como reflejan las pruebas del autor en macOS.
- Cabe en GPU consumer: si, con amplio margen, dado que los pesos ocupan unos 295 MB.
- Opciones de despliegue: CrispASR (motor de referencia del autor, con CLI y editor de subtitulos), y en general cualquier runtime compatible con GGML/GGUF. No se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Las mediciones del autor se centran en calidad de transcripcion, no en velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ediciones en pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed | 615.896.096 | no disponible | 201 / 163 / 558 en Amagasaki / J-WAVE / IngCrowd | Apache 2.0 | Hugging Face, GGUF |
| Haas-ja-v1.0 GGUF Q4_K (referencia) | 615.896.096 | no disponible | 217 / 154 / 565 | Apache 2.0 | Hugging Face, GGUF |
| Haas-ja-v1.0 GGUF Q8_0 (variante dialogue) | 615.896.096 | no disponible | 1189 en el conjunto de conversaciones | Apache 2.0 | Hugging Face, GGUF |
| Otros modelos ASR japoneses (p. ej. Whisper, ReazonSpeech) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor; no se han encontrado en la informacion disponible datos de benchmarks con modelos ASR japoneses de terceros.

## Limitaciones y advertencias

- El modelo solo soporta japones; no se documenta ningun otro idioma.
- La cuantizacion Q3 puede degradar la calidad en audio con ruido o acentos no representados en los conjuntos de prueba del autor; las diferencias frente a Q4_K son pequenas pero existen (por ejemplo, J-WAVE empeora de 154 a 163 ediciones).
- En conversaciones continuas y clips cortos el rendimiento es sensiblemente peor que en audio leido: 1089 ediciones sobre 3597 caracteres en el conjunto de conversaciones frente a 78 ediciones sobre 1809 caracteres en clips leidos y actuados.
- La segmentacion de subtitulos con la CLI compacta sin opciones de division produce un numero elevado de subtitulos demasiado largos (46 de 89 superan los 24 caracteres); conviene configurar la division.
- La cobertura de habla no es completa: quedan 36,16 segundos sin cubrir en el conjunto de conversaciones y 7 turnos cortos sin subtitulo.
- Todos los resultados de benchmark son declarados por el autor y figuran como no verificados; no se ha realizado validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta detalles de la procedencia de los datos de entrenamiento del modelo base, por lo que conviene revisar la model card del modelo base cstr/Haas-ja-v1.0-GGUF antes de un despliegue en produccion.
- El formato GGUF y la libreria ggml implican que el modelo no se ejecuta directamente con frameworks como PyTorch o Transformers sin un runtime compatible.
- El autor no documenta la arquitectura interna, el contexto maximo ni la ventana de audio procesable de una vez, lo que limita la planificacion de despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed
- Modelo base: https://huggingface.co/cstr/Haas-ja-v1.0-GGUF
- Mediciones y limitaciones del autor (README): https://huggingface.co/strangelab/Haas-ja-v1.0-CrispASR-GGUF-Q3-mixed/blob/5443dc277a8e93e4f7297cba46ffd20ea561b652/README.md
- Conjunto de datos de conversacion japonesa citado: https://huggingface.co/datasets/IngCrowd/japanese-themed-dialogue
- Repositorio o documentacion de CrispASR: no disponible en la informacion proporcionada.
