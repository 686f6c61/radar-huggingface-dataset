# sakasegawa/Haas-ja-v1.5-GGUF

## Resumen

Haas-ja-v1.5-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Haas-ja-v1.5, desarrollado originalmente por Third Intelligence y empaquetado por el usuario sakasegawa para su uso con speech.cpp. Se trata de un reconocedor de japones basado en arquitectura FastConformer cuyo decodificador TDT (Token-and-Duration Transducer) incorpora una red de prediccion construida con capas Kimi Delta Attention, una variante de atencion lineal. El modelo completo tiene 628.644.816 parametros (aproximadamente 629 millones) y se distribuye en cinco niveles de cuantizacion (F16, Q8_0, Q6_K, Q5_K y Q4_K).

La relevancia de esta ficha radica en que el paquete GGUF no es compatible con llama.cpp, LM Studio ni Ollama: utiliza el formato propio de speech.cpp 0.20.0 o superior, una herramienta de inferencia orientada a modelos de voz. Ademas del reconocimiento literal, el modelo soporta un modo de transcripcion "intended" que elimina muletillas y reinicios, un modo de foco que sigue a un hablante concreto mediante una huella de voz, y decodificacion en streaming por fragmentos de 80 o 160 ms. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT y red de prediccion con capas Kimi Delta Attention |
| Parametros totales | 628.644.816 (aproximadamente 629 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de aproximadamente 30 s; streaming por fragmentos de 80 o 160 ms con contexto derecho de 640 ms por defecto) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propio de speech.cpp; no compatible con llama.cpp, LM Studio ni Ollama) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de voz FastConformer, una variante de Conformer optimizada para secuencias de audio largas mediante downsampling del encoder. Sobre el encoder se situa un decodificador TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y su duracion, lo que permite decodificacion greedy sin necesidad de busqueda en haz. La innovacion principal es que la red de prediccion del decodificador TDT esta compuesta por capas Kimi Delta Attention, un mecanismo de atencion lineal que reduce el coste computacional frente a la atencion cuadratica estandar.

El paquete GGUF incluye en un unico archivo el frontend de audio, el encoder, la red de hablante (speaker network), la red de prediccion, el joint y el vocabulario. En los archivos Q6_K, Q5_K y Q4_K, las matrices de la red de prediccion y dos del joint, cuyas filas no son bloques completos de 256 valores, se mantienen en Q8_0; la red de hablante se conserva siempre en F16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en japones con decodificacion greedy.
- Modo de transcripcion `verbatim` (por defecto), que incluye muletillas y reinicios, y modo `intended`, que produce lo que el hablante quiso decir sin muletillas.
- Modo de foco: sigue a un hablante concreto mediante una huella de voz generada a partir de una grabacion de 0,5 a 60 s (`speech voice`), aplicable con `--add-voice` y `--voice`.
- Streaming de audio por fragmentos de 80 o 160 ms, con contexto derecho configurable (640 ms por defecto) y lectura incremental del texto a traves de la API C de speech.cpp.
- Deteccion de actividad de voz (VAD) opcional con Silero VAD (`--vad silero-vad`) para grabaciones de mas de aproximadamente 30 s.
- Servidor HTTP integrado (`speech serve`) con API.
- Ejecucion en macOS con Metal, en Windows y Linux con Vulkan, y en CPU sola.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones en japones: con `--vad silero-vad` se segmentan las regiones con voz y se transcriben grabaciones de mas de 30 s; el modo `intended` elimina muletillas para actas mas limpias.
- Subtitulado y transcripcion en streaming: el modo de fragmentos de 80 o 160 ms permite emitir texto incremental a medida que llega el audio, adecuado para subtitulos en directo o interfaces de voz.
- Diarizacion selectiva por hablante: generando una huella de voz con `speech voice` a partir de una muestra de 0,5 a 60 s, se puede seguir a un participante concreto en una grabacion multiparticipante.
- Integracion en aplicaciones de escritorio: al ejecutarse en macOS con Metal, Windows y Linux con Vulkan, o solo en CPU, el modelo cabe en equipos de consumo sin GPU dedicada.
- Servicio de ASR autoalojado: `speech serve haas-ja-v1.5 --open` expone un servidor HTTP que puede consumirse desde microservicios o pipelines internos.
- Procesado por lotes de archivos de audio: la CLI `speech asr haas-ja-v1.5 utterance.wav` permite automatizar transcripciones en scripts, con seleccion de cuantizacion (Q8_0 por defecto, Q4_K para menor huella).
- Asistentes de voz en japones: la API C de speech.cpp permite alimentar audio por fragmentos y leer el texto a medida que crece, util para interfaces conversacionales de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano de los archivos GGUF orienta el consumo de memoria: F16 1,26 GB, Q8_0 0,68 GB, Q6_K 0,54 GB, Q5_K 0,46 GB y Q4_K 0,38 GB.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecutarse con Metal en macOS, Vulkan en Windows y Linux, o solo en CPU.
- Cabe en GPU de consumo: si, dado que el archivo mas grande (F16) ocupa 1,26 GB y el Q4_K 0,38 GB; no se especifican modelos concretos de GPU.
- Opciones de despliegue: speech.cpp 0.20.0 o superior (CLI `speech asr`, `speech serve`, `speech voice`), con backend Metal, Vulkan o CPU. No es compatible con llama.cpp, LM Studio ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es third-intelligence/Haas-ja-v1.5, del que esta ficha es la version cuantizada en GGUF para speech.cpp.

| Modelo | Parametros | Contexto | Licencia | Formato | Compatibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.5-GGUF (esta ficha) | 628.644.816 | no disponible | Apache 2.0 | GGUF (speech.cpp) | speech.cpp >= 0.20.0 |
| third-intelligence/Haas-ja-v1.5 | no disponible | no disponible | Apache 2.0 | no disponible | no disponible |
| Otros modelos ASR japoneses | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo reconoce japones (`ja`); el campo `language` de la peticion se valida contra el idioma soportado.
- El formato GGUF es propio de speech.cpp: no funciona en llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF.
- Requiere speech.cpp 0.20.0 o superior; versiones anteriores no cargan estos archivos.
- Las grabaciones de mas de aproximadamente 30 s deberian procesarse por regiones con voz (`--vad silero-vad`) para obtener mejores resultados.
- En los archivos Q6_K, Q5_K y Q4_K, algunas matrices del decodificador se mantienen en Q8_0 y la red de hablante en F16, por lo que la cuantizacion no es uniforme.
- No se han publicado benchmarks que permitan estimar la tasa de error (WER) ni comparar con alternativas.
- No hay informacion sobre sesgos, riesgo de alucinacion en transcripcion ni composicion del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base third-intelligence/Haas-ja-v1.5.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/Haas-ja-v1.5-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- speech.cpp (repositorio): https://github.com/nyosegawa/speech.cpp
- speech.cpp (instalacion): https://github.com/nyosegawa/speech.cpp#install
- Documentacion del modelo Haas: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/haas.md
- Documentacion de la CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentacion del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
