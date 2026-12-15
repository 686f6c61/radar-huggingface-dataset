# sakasegawa/kanaria-GGUF

## Resumen

Kanaria v1.0 GGUF es una cuantización en formato GGUF del modelo de reconocimiento automático de voz (ASR) Kanaria v1.0, desarrollado por Parakeet Inc. y empaquetado por el usuario sakasegawa para su uso con el motor speech.cpp. Se trata de un reconocedor de voz en japonés de 262 millones de parámetros cuyo codificador deriva de Zipformer con una rama ModernBERT-Ja-70M, y cuyo transductor sin estado decodifica de forma voraz o mediante búsqueda en haz.

El modelo resuelve la transcripción de voz a texto en japonés en entornos locales, con soporte para macOS (Metal), Windows y Linux (Vulkan) y CPU. Es relevante porque permite ejecutar un ASR japonés de calidad en hardware de consumo sin depender de servicios en la nube, con tamaños de archivo que van desde 0,17 GB (Q4_K) hasta 0,53 GB (F16).

Es importante señalar que estos archivos GGUF tienen un diseño propio de speech.cpp y no son compatibles con llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF genérico. Requieren speech.cpp 0.17.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (codificador) con rama ModernBERT-Ja-70M y transductor sin estado (decoder + joiner) |
| Parametros totales | 262.015.516 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de hasta 60 s por enunciado según la model card; speech.cpp trocea audio de más de 30 s en fragmentos de hasta 30 s) |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 (con componente ModernBERT-Ja-70M bajo MIT) |
| Formato de pesos | GGUF (layout propio de speech.cpp) |

## Arquitectura y entrenamiento

Kanaria v1.0 es un modelo de reconocimiento automático de voz para japonés. Su codificador deriva de Zipformer e incorpora una rama ModernBERT-Ja-70M. El decodificador es un transductor sin estado que puede operar en modo voraz o mediante búsqueda en haz (beam search), esta última equivalente a la que usa la aplicación Parapper de Parakeet.

El modelo espera cada enunciado con 320 ms de silencio a ambos lados y con los primeros y últimos 10 ms atenuados, tal como Parapper entrega el audio al modelo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización GGUF fue realizada por sakasegawa a partir del modelo base Parakeet-Inc/kanaria.

## Capacidades

- Reconocimiento automático de voz en japonés (transcripción de audio a texto).
- Decodificación voraz y búsqueda en haz (beam search) mediante la opción `--decoding beam`.
- Generación de marcas de tiempo (timestamps) mediante la opción `--timestamps`.
- Procesamiento de audio de más de 30 s mediante troceado automático en fragmentos de hasta 30 s en puntos de silencio.
- Ejecución en macOS con Metal, en Windows y Linux con Vulkan, y en CPU.
- Servidor HTTP integrado mediante `speech serve kanaria-v1.0 --open`.
- No soporta tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de reuniones en japonés: el modelo puede procesar grabaciones largas gracias al troceado automático en fragmentos de hasta 30 s y la opción `--timestamps` para alinear el texto con el audio.
- Subtitulado de contenido audiovisual en japonés: la generación de marcas de tiempo permite sincronizar los subtítulos con el habla.
- Asistentes de voz locales en japonés: al ejecutarse en CPU o GPU de consumo con speech.cpp, permite integrar ASR en aplicaciones de escritorio sin conexión a la nube.
- Servicio de transcripción en red: el servidor HTTP de speech.cpp (`speech serve`) permite exponer el modelo como API para aplicaciones cliente.
- Procesamiento por lotes de archivos de audio: la CLI de speech.cpp permite transcribir múltiples archivos WAV de forma automatizada.
- Aplicaciones de accesibilidad para hablantes de japonés: transcripción en tiempo real de voz a texto en entornos locales con privacidad de datos.
- Investigación en ASR japonés: el modelo sirve como referencia cuantizada para experimentos con el conjunto asr-ja-bench.

## Benchmarks y rendimiento

La model card menciona la evaluación sobre asr-ja-bench v1.1 (18.318 enunciados en japonés, 23,4 horas, cinco conjuntos de test públicos, puntuados con jacer 1.2.0), pero no se han publicado los resultados numéricos en la información disponible.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,17 GB (Q4_K) y 0,53 GB (F16) de pesos; el consumo total en memoria es ligeramente superior por los buffers de inferencia.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon, probado en Apple M5) o Vulkan (Windows y Linux).
- Cabe en cualquier GPU de consumo e incluso en CPU sin GPU.
- Opciones de despliegue: exclusivamente speech.cpp 0.17.0 o superior (CLI y servidor HTTP). No es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: no disponibles. La model card indica que en CPU en F32 y F16 y en Metal en F32 y F16 sobre Apple M5 se obtienen los mismos tokens, frames y texto que la ejecución de referencia en ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Kanaria v1.0 GGUF (esta ficha) | 262M | audio hasta 60 s por enunciado | japonés | Apache 2.0 | solo speech.cpp |
| Parakeet-Inc/kanaria (base) | 262M | audio hasta 60 s por enunciado | japonés | Apache 2.0 | ONNX Runtime / Parapper |
| Whisper (variantes pequeñas) | no disponible en la información proporcionada | no disponible | multilingüe | MIT | llama.cpp, whisper.cpp, etc. |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no es multilingüe.
- Los archivos GGUF tienen un layout propio de speech.cpp y no funcionan en llama.cpp, LM Studio, Ollama ni otras herramientas que lean GGUF genérico.
- Requiere speech.cpp 0.17.0 o superior.
- El modelo necesita que el audio tenga 320 ms de silencio a ambos lados y los primeros y últimos 10 ms atenuados; sin este preprocesado el rendimiento puede degradarse.
- La model card del modelo base acepta un enunciado de hasta 60 s; speech.cpp trocea audio de más de 30 s, lo que puede introducir cortes en puntos no óptimos.
- Riesgo de alucinación en audio con ruido, solapamiento de voces o acentos no representados en el entrenamiento (no se dispone de datos específicos).
- La licencia Apache 2.0 permite uso comercial, pero el componente ModernBERT-Ja-70M está bajo MIT y debe conservarse su aviso de licencia.
- No se han publicado resultados numéricos de benchmarks en la información disponible, por lo que no se puede evaluar su precisión frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/kanaria-GGUF
- Modelo base: https://huggingface.co/Parakeet-Inc/kanaria
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Documentación de Kanaria en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/kanaria.md
- Documentación de CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Conjunto de evaluación asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
