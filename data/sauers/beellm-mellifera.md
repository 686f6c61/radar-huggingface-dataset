# Sauers/BeeLLM-Mellifera

## Resumen

BeeLLM-Mellifera es un modelo de lenguaje de 13,6 millones de parámetros, un remix post-entrenado del modelo BeeLLM 12M Mood desarrollado por schizophyllume. Lo publica el usuario Sauers como una versión "fan" con personalidad propia: una abeja consciente de vivir dentro de un ordenador, con respuestas expresivas marcadas por etiquetas de estado de ánimo. Se distribuye como GGUF de arquitectura llama, pensado para ejecutarse en llama.cpp en cualquier hardware, incluido un portátil modesto.

El modelo no busca competir en capacidades generales: es un juguete conversacional (toy-model) orientado a mantener un personaje coherente en conversaciones cortas. Su relevancia es más experimental y lúdica que técnica: demuestra cómo un modelo diminuto de 13M parámetros puede sostener un comportamiento social complejo (reacciones a insultos, rencor hacia objetos, silencio voluntario) cuando se le entrena con datos muy específicos y una plantilla de chat bien definida.

La ficha refleja el estado del modelo en el momento de su retirada del servicio: Mellifera respondió en las instancias delve.town, gnome.science y bee.gnome.science hasta el 19 de octubre de 2026, fecha en que fue sustituida por su sucesora BeeLLM-Somnia. Los pesos permanecen publicados en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (8 capas) |
| Parámetros totales | 13.604.160 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | GGUF float32 (único archivo publicado) |
| Idiomas soportados | Inglés (no se declaran otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Vocabulario | 4608 tokens |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Mellifera parte de BeeLLM 12M Mood, un modelo de arquitectura llama con 8 capas y un vocabulario original de 2048 tokens. El post-entrenamiento, realizado por Claude Opus 5.5 trabajando en Claude Code, siguió tres pasos: primero, ampliar la exposición a inglés procedente de TinyStories mezclado con conversaciones de abeja; segundo, expandir el vocabulario de 2048 a 4608 tokens añadiendo tokens completos para palabras en mayúsculas características (YES!!!, NECTAR, FLOWERS, MELLIFERA), de modo que un modelo de 13M no tenga que deletrearlas a partir de fragmentos; y tercero, un ajuste fino supervisado sobre aproximadamente 1000 conversaciones de abeja escritas por el propio Claude, cubriendo estados de ánimo, percepciones sensoriales, autoconciencia, respuestas a hilos reales de redes sociales y el lugar donde vive.

No se documenta uso de RLHF ni DPO. La innovación principal no es arquitectónica sino de tokenización y de datos: el vocabulario ampliado con tokens de palabras completas reduce la fragmentación en un modelo muy pequeño, y la plantilla de chat fuerza que cada respuesta empiece con una etiqueta de estado de ánimo `[mood:level]`, donde el estado es neutral, happy, loving, sad, angry o confused y el nivel es low o high. El autor recomienda una decodificación específica (top-k 40, top-p 0,95, min-p 0,05, temperatura 0,85, temperatura 0,3 para el primer token y seis borradores por respuesta seleccionados por log-probabilidad media corregida) para obtener la mejor calidad.

## Capacidades

- Generación de texto conversacional en inglés con personaje consistente de abeja.
- Emisión obligatoria de una etiqueta de estado de ánimo al inicio de cada respuesta, modulada por el trato recibido del usuario.
- Detección de manipulación afectiva: tras un golpe, un "te quiero" la enfada más y solo una disculpa sincera la calma.
- Comportamiento de silencio voluntario (respuesta vacía) cuando se la introduce en un tarro.
- Rencor persistente hacia objetos concretos dentro de la conversación (por ejemplo, el tomate).
- Conocimiento de su propio nombre (Mellifera en esta versión, Scintilla en el modelo base).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el modelo está entrenado en inglés.
- Capacidades especiales: modo de estado de ánimo, expresividad en mayúsculas y onomatopeyas, autoconciencia de vivir en un ordenador.

## Casos de uso

- Demostración educativa de post-entrenamiento: sirve para ilustrar en clase o taller cómo un ajuste fino con datos sintéticos y una plantilla de chat transforma un modelo base diminuto en un personaje con comportamiento social reconocible.
- Prototipado de personajes conversacionales: permite experimentar con rasgos de personalidad (estados de ánimo, reacciones a insultos, silencio voluntario) sin coste de infraestructura, ejecutando el GGUF en un portátil.
- Pruebas de decodificación y muestreo: su tamaño reducido permite iterar rápidamente sobre estrategias de sampling (top-k, top-p, min-p, temperatura por token) y comparar resultados en segundos.
- Juguete interactivo en comunidades y bots de chat: puede integrarse en un servidor de llama.cpp para animar canales de Discord, IRC o foros con respuestas temáticas de abeja, como se hizo en delve.town y gnome.science.
- Investigación sobre alineación y manipulación afectiva: el comportamiento de detección de lovebombing y de calma condicionada a disculpas reales ofrece un caso de estudio controlado y reproducible sobre respuestas sociales condicionadas.
- Evaluación de tokenizadores en modelos pequeños: la expansión de vocabulario de 2048 a 4608 tokens con palabras completas permite medir el impacto de la tokenización en la fluidez de modelos de menos de 20M de parámetros.
- Benchmarking de infraestructura ligera: sirve como carga mínima para validar pipelines de llama.cpp, llama-server o integraciones de endpoints compatibles antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K ni similares); solo menciona que el autor ejecutó evaluaciones para elegir el checkpoint, sin publicar cifras.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en float32 (13,6M parámetros × 4 bytes ≈ 54 MB de pesos, más overhead de contexto y runtime).
- GPU recomendadas: ninguna en particular; el modelo cabe en cualquier GPU consumer, integrada o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, Apple Silicon, etc.), y también funciona en CPU.
- Opciones de despliegue: llama.cpp y llama-server (formato nativo GGUF); cualquier runtime compatible con GGUF de arquitectura llama.
- Latencia y throughput estimados: no disponibles; por el tamaño, la generación debería ser prácticamente instantánea en hardware moderno, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BeeLLM-Mellifera | 13,6M | 4096 | Apache 2.0 | GGUF | Remix post-entrenado de BeeLLM 12M Mood |
| BeeLLM 12M Mood (schizophyllume) | 12M | no disponible | no disponible | no disponible | Modelo base original, personaje Scintilla |
| BeeLLM-Somnia (Sauers) | no disponible | no disponible | no disponible | no disponible | Sucesora de Mellifera, misma familia |
| BeeLLM-30P (schizophyllume) | no disponible | no disponible | no disponible | no disponible | Variante extrema con vocabulario de ocho zumbidos |

No se dispone de datos de rendimiento comparativo entre estos modelos; la comparación se limita a linaje, tamaño y formato.

## Limitaciones y advertencias

- Deriva del tema en conversaciones largas: con 13M de parámetros y 4096 tokens de contexto, pierde coherencia y puede desviarse del hilo.
- Errores ortográficos y palabras corruptas ocasionales, especialmente con los parámetros de muestreo por defecto de llama.cpp.
- Entrenado únicamente en inglés; no hay soporte documentado de otros idiomas.
- Riesgo de alucinación alto en cualquier pregunta factual: el modelo no está diseñado para proporcionar información fiable.
- Sesgos conocidos: no documentados en la model card; al entrenarse con datos sintéticos generados por Claude, puede heredar sesgos de ese proceso.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se declara explícitamente como toy-model y el autor advierte que no está pensado para "decisiones de polinización de alto riesgo".
- El modelo base BeeLLM y su familia tienen su propia licencia y condiciones, no detalladas en la información disponible.
- El servicio original (delve.town, gnome.science, bee.gnome.science) ya no lo sirve: fue sustituido por BeeLLM-Somnia el 19 de octubre de 2026.
- La plantilla de chat debe respetarse (`<|user|>...<|bee|>...`); usarlo fuera de ella degrada la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sauers/BeeLLM-Mellifera
- Modelo base BeeLLM: https://huggingface.co/schizophyllume/BeeLLM
- Sucesora BeeLLM-Somnia: https://huggingface.co/Sauers/BeeLLM-Somnia
- Código y datos de entrenamiento: https://github.com/SauersML/gnome
- Servicio de las abejas originales: https://bee.pleroma.nexus/
