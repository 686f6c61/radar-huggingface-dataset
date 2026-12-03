# sakasegawa/Haas-ja-v1.0-dialogue-GGUF

## Resumen

Haas-ja-v1.0-dialogue es un modelo de reconocimiento automático del habla (ASR) especializado en japones, desarrollado originalmente por DeNA sobre el modelo base Haas-ja-v1.0 de Third Intelligence. Se trata de un reconocedor FastConformer cuya red de predicción del decodificador TDT incorpora capas Kimi Delta Attention, afinado especificamente para dialogos de voz: entrenado con retrocanales (backchannels), respuestas cortas, frases conversacionales y audio solo con ruido, en cuyo caso no transcribe nada. El repositorio aqui descrito es una cuantizacion GGUF publicada por el usuario sakasegawa para el runtime speech.cpp.

La relevancia de esta ficha radica en que no es un modelo de lenguaje generativo sino un ASR de 615,8 millones de parametros empaquetado en formato GGUF propio de speech.cpp. Esto implica que no puede ejecutarse en llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF convencional: el layout es especifico de speech.cpp 0.9.4 o superior. El modelo corre en un unico archivo, decodifica de forma voraz como hace NeMo por defecto y funciona en macOS con Metal, en Windows y Linux con Vulkan, y solo con CPU.

Con un tamano de repo de 3,2 GB y variantes desde F16 (1,23 GB) hasta Q4_K (0,35 GB), el modelo esta pensado para transcripcion de conversaciones en japones en entornos de escritorio y servidores ligeros, con soporte de marcas de tiempo y deteccion de actividad de voz mediante Silero VAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT y red de prediccion con capas Kimi Delta Attention |
| Parametros totales | 615.797.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout propio de speech.cpp; no compatible con llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo es un reconocedor FastConformer, una variante de Conformer con atencion eficiente en el encoder, acoplado a un decodificador TDT (Token-and-Duration Transducer). La innovacion principal reside en que la red de prediccion del decodificador TDT esta construida con capas Kimi Delta Attention, un mecanismo de atencion lineal recurrente. El modelo base Haas-ja-v1.0 de Third Intelligence fue afinado por DeNA para el dominio del dialogo, incorporando retrocanales, respuestas cortas, frases conversacionales y audio compuesto unicamente por ruido, en cuyo caso el modelo no emite transcripcion alguna.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma tipica a un ASR). La cuantizacion publicada por sakasegawa preserva el frontend, el encoder, la red de prediccion, el joint y el vocabulario; en los archivos Q6_K, Q5_K y Q4_K las matrices de la red de prediccion y del joint, cuyas filas de 64 y 640 valores no son bloques completos de 256, se almacenan en Q8_0. La decodificacion es voraz, replicando el comportamiento por defecto de NeMo.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio de dialogo conversacional.
- Manejo especifico de retrocanales y respuestas cortas tipicas de una conversacion.
- Supresion de transcripcion en segmentos que contienen solo ruido (no escribe nada en esos casos).
- Generacion de marcas de tiempo por token mediante la opcion `--timestamps`.
- Integracion con deteccion de actividad de voz Silero VAD mediante `--vad silero-vad` y `server_vad`.
- Ejecucion en un unico archivo con backend Metal (macOS), Vulkan (Windows y Linux) y CPU sola.
- Servicio HTTP mediante `speech serve` con API documentada.
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y conversaciones en japones: el modelo esta afinado para dialogo, por lo que gestiona turnos cortos, retrocanales e interrupciones mejor que un ASR generico; se usaria con `--vad silero-vad` para segmentar la reunion y `--timestamps` para alinear las intervenciones.
- Subtitulado y actas de llamadas de atencion al cliente: al no transcribir segmentos de ruido puro, evita alucinaciones en silencios y pausas, lo que reduce el ruido en las actas generadas a partir de la transcripcion.
- Despliegue en servidor HTTP ligero: mediante `speech serve haas-ja-v1.0-dialogue --open` se expone una API que puede consumir un frontend de transcripcion en tiempo real sin dependencias de GPU de datacenter.
- Procesamiento por lotes en estaciones de trabajo sin GPU: la variante Q4_K (0,35 GB) permite transcribir en CPU sola, adecuada para pipelines offline de archivos de audio japoneses.
- Analisis de calidad de conversaciones (QA): la transcripcion con marcas de tiempo permite medir latencia de respuesta, solapamientos y retrocanales en grabaciones de centros de contacto.
- Investigacion en ASR japones: el modelo sirve como referencia reproducible en el benchmark asr-ja-bench v1.1, con CER medido por speech-bench y comparacion entre tipos de cuantizacion.
- Asistentes de voz locales en macOS: con Metal y un unico archivo Q8_0 de 0,66 GB, se integra en aplicaciones de escritorio que requieren transcripcion en local sin enviar audio a la nube.

## Benchmarks y rendimiento

La model card reporta la verificacion de cada etapa contra el codigo oficial en 11 enunciados de la particion de test ja_jp de FLEURS (6 a 26 s): la CPU en F32 y Metal sobre un Apple M5 producen el mismo texto y los mismos frames de tokens en todos ellos. El CER de cada tipo se mide con speech-bench el 2026-12-02 sobre una L40S con Vulkan, en el dataset asr-ja-bench v1.1: 18.318 enunciados (23,4 horas) de cinco conjuntos de test publicos japoneses (JSUT, JVNV, TEDxJP-10K, FLEURS y SpeechBSD), evaluados integros con jacer 1.2.0 y CER ponderado por horas de cada conjunto. El archivo Q8_0 ofrece el mismo resultado en un Apple M5 con Metal con una diferencia inferior a 0,01 puntos. Los valores numericos concretos de CER por tipo de cuantizacion no estan disponibles en la informacion proporcionada (la tabla de la model card aparece truncada).

| Benchmark | Resultado | Notas |
|---|---|---|
| FLEURS ja_jp (11 enunciados) | coincidencia exacta con el codigo oficial | CPU F32 y Metal en Apple M5 |
| asr-ja-bench v1.1 (18.318 enunciados, 23,4 h) | CER por tipo medido; valores no disponibles | L40S con Vulkan; Q8_0 iguala en M5 Metal con menos de 0,01 puntos de diferencia |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card menciona el pico de memoria de `speech` por peticion en un Apple M5 con memoria compartida, pero el valor no aparece en la informacion proporcionada.
- Tamano en disco por variante: F16 1,23 GB; Q8_0 0,66 GB; Q6_K 0,51 GB; Q5_K 0,43 GB; Q4_K 0,35 GB.
- GPU recomendadas: Apple M5 con Metal (verificado); L40S con Vulkan (usada para medir CER); cualquier GPU compatible con Vulkan en Windows y Linux.
- GPU consumer: el modelo cabe holgadamente en cualquier GPU consumer moderna dada su horquilla de 0,35 a 1,23 GB; la model card confirma ejecucion en CPU sola.
- Opciones de despliegue: exclusivamente speech.cpp 0.9.4 o superior (nombre de catalogo en 0.11.4 o superior). No es compatible con llama.cpp, LM Studio, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Runtime |
|---|---|---|---|---|---|
| Haas-ja-v1.0-dialogue (este) | 615,8 M | no disponible | ja | Apache 2.0 | speech.cpp |
| Haas-ja-v1.0 (Third Intelligence, base) | no disponible | no disponible | ja | no disponible | NeMo / speech.cpp |
| Whisper large-v3 | 1.550 M | 30 s de audio | multilingue | MIT | whisper.cpp, faster-whisper, etc. |
| Whisper small | 244 M | 30 s de audio | multilingue | MIT | whisper.cpp, faster-whisper, etc. |

La comparativa se limita a estos modelos por ser los ASR mas extendidos; no se dispone de datos de CER comparativos entre ellos y Haas-ja-v1.0-dialogue en la informacion proporcionada. La ventaja diferencial de este modelo es su especializacion en dialogo japones y su empaquetado en un unico archivo para speech.cpp; su limitacion es la falta de portabilidad a otros runtimes.

## Limitaciones y advertencias

- Solo reconoce japones; el campo `language` de la peticion se valida contra `ja` y no admite otros idiomas.
- El formato GGUF es propio de speech.cpp: no funciona en llama.cpp, LM Studio, Ollama ni otras herramientas que leen GGUF convencional.
- Requiere speech.cpp 0.9.4 o superior; el nombre de catalogo `haas-ja-v1.0-dialogue` solo esta disponible desde 0.11.4.
- Es un modelo ASR, no generativo: no soporta tool calling, agentes, razonamiento multi-paso ni vision.
- Riesgo de alucinacion: aunque esta entrenado para no transcribir audio de ruido puro, no se documentan garantias formales en dominios acusticos distintos a los de entrenamiento.
- No se dispone de informacion sobre sesgos acusticos (acentos, edades, genero) ni sobre el impacto de la cuantizacion Q4_K en la precision en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base dena-ai/Haas-ja-v1.0-dialogue.
- El CER medido se limita a cinco conjuntos de test publicos japoneses; el rendimiento en audio real de call center puede diferir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/Haas-ja-v1.0-dialogue-GGUF
- Modelo base: https://huggingface.co/dena-ai/Haas-ja-v1.0-dialogue
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalacion de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentacion FastConformer en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md
- Documentacion de linea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentacion del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Dataset asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
