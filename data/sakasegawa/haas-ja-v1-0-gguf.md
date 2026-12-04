# sakasegawa/Haas-ja-v1.0-GGUF

## Resumen

Haas-ja-v1.0-GGUF es la conversión al formato GGUF del reconocedor de voz japonés Haas-ja-v1.0, desarrollado por Third Intelligence y empaquetado por el usuario sakasegawa para su uso con speech.cpp. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura FastConformer, con un decodificador TDT (Token-and-Duration Transducer) cuya red de predicción incorpora capas Kimi Delta Attention. Con 615,8 millones de parámetros, está especializado exclusivamente en japonés y se distribuye bajo licencia Apache 2.0.

La relevancia de esta conversión radica en que permite ejecutar el modelo en hardware sin GPU NVIDIA: el código oficial de NeMo requiere una GPU de esa marca, mientras que estos ficheros GGUF funcionan en macOS con Metal, en Windows y Linux con Vulkan, y únicamente con CPU. El repositorio acumula más de 6600 descargas y ofrece cinco niveles de cuantización que van desde 1,23 GB (F16) hasta 0,35 GB (Q4_K), lo que facilita su despliegue en equipos de consumo.

Es importante señalar que estos ficheros solo funcionan en speech.cpp 0.9.4 o posterior, ya que su diseño interno es propio de esa herramienta y no es compatible con llama.cpp, LM Studio, Ollama ni otros programas que leen GGUF. El modelo decodifica de forma voraz, como hace NeMo por defecto, e incluye soporte para vocabulario personalizado mediante palabras clave.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT y red de prediccion con capas Kimi Delta Attention |
| Parametros totales | 615.797.792 (aproximadamente 616M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio; se recomienda VAD para grabaciones de mas de 30 segundos) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exclusivo de speech.cpp; no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, un encoder convolucional-aumentado de tipo transformer optimizado para reconocimiento de voz, combinado con un decodificador TDT (Token-and-Duration Transducer). La innovación arquitectónica destacable es que la red de predicción del decodificador TDT está compuesta por capas Kimi Delta Attention, un mecanismo de atención lineal que reduce el coste computacional frente a la atención completa. El modelo decodifica de forma voraz, siguiendo el comportamiento por defecto de NeMo.

La conversión a GGUF incluye el frontend, el encoder, la red de predicción, el joint y el vocabulario en un único fichero. En los ficheros Q6_K, Q5_K y Q4_K, las matrices de la red de predicción y del joint se mantienen en Q8_0 porque sus filas de 64 y 640 valores no forman bloques completos de 256. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en japonés con salida de texto.
- Generación de marcas de tiempo por segmento mediante la opción `--timestamps`.
- Detección de actividad de voz (VAD) integrada mediante Silero VAD (`--vad silero-vad`), recomendada para grabaciones de más de 30 segundos.
- Vocabulario personalizado mediante palabras clave (`--keywords`): permite indicar términos escritos y sus lecturas para aumentar su probabilidad de reconocimiento, con control de intensidad (`--keywords-alpha`, por defecto 2) y verificación de coincidencia completa (`--keywords-guard`).
- Servidor HTTP compatible con la API de transcripción de OpenAI y con sesiones Realtime (`speech serve`).
- Ejecución en macOS con Metal, Windows y Linux con Vulkan, y solo con CPU.
- Soporte de decodificación con y sin marcas de tiempo (la decodificación con palabras clave no admite `--timestamps`).

## Casos de uso

- Transcripción de reuniones y entrevistas: con la opción `--vad silero-vad`, el modelo segmenta las regiones donde alguien habla y reconoce grabaciones largas de forma fiable, algo útil para actas automáticas en japonés.
- Subtitulado y generación de transcripciones con marcas de tiempo: la opción `--timestamps` permite alinear el texto con el audio para generar subtítulos sincronizados.
- Reconocimiento con vocabulario específico de dominio: en entornos médicos, jurídicos o técnicos, `--keywords` permite reforzar términos propios (nombres de productos, jerga) indicando su lectura en japonés, mejorando la precisión en esos dominios.
- Despliegue en equipos sin GPU NVIDIA: al funcionar en CPU, Metal y Vulkan, es adecuado para estaciones de trabajo macOS, portátiles Windows o servidores Linux sin aceleradores NVIDIA, donde el código oficial de NeMo no podría ejecutarse.
- Servicio de transcripción como API: mediante `speech serve`, se puede exponer un endpoint compatible con la API de OpenAI para integrar la transcripción en aplicaciones existentes sin cambiar el cliente.
- Procesamiento por lotes en local: con cuantizaciones Q4_K (0,35 GB) o Q5_K (0,43 GB), el modelo cabe holgadamente en memoria y permite transcribir archivos por lotes en hardware modesto, incluidos dispositivos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 616M parámetros, los requisitos son muy bajos. El fichero F16 ocupa 1,23 GB, Q8_0 0,66 GB, Q6_K 0,51 GB, Q5_K 0,43 GB y Q4_K 0,35 GB; la memoria necesaria es del orden del tamaño del fichero más el overhead de ejecución.
- GPU recomendadas: no se especifican modelos concretos; el modelo funciona con Metal en macOS y con Vulkan en Windows y Linux, además de en CPU. No requiere GPU NVIDIA, a diferencia del código oficial de NeMo.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo moderna e incluso en equipos sin GPU dedicada, dado el reducido tamaño del modelo.
- Opciones de despliegue: exclusivamente speech.cpp 0.9.4 o posterior (CLI `speech asr`, servidor `speech serve`). No es compatible con llama.cpp, LM Studio, Ollama ni otros lectores de GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información sobre modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo reconoce japonés; no soporta otros idiomas.
- Los ficheros GGUF son exclusivos de speech.cpp 0.9.4 o posterior y no funcionan en llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF.
- La decodificación con palabras clave realiza dos pasadas y devuelve solo el texto, sin marcas de tiempo, por lo que no puede combinarse con `--timestamps`.
- Para grabaciones de más de 30 segundos se recomienda usar VAD; sin él, la calidad del reconocimiento puede degradarse.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de robustez en la documentación proporcionada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original (third-intelligence/Haas-ja-v1.0) antes de un uso comercial en producción.
- La versión 0.9.3 de speech.cpp descarga los ficheros de la revisión `3168c92`, que contienen los mismos pesos sin la configuración del vocabulario personalizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakasegawa/Haas-ja-v1.0-GGUF
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- speech.cpp (repositorio): https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación de FastConformer en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/fastconformer.md
- Documentación de la línea de comandos: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
