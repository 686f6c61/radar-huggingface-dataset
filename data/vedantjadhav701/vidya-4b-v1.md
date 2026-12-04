# vedantjadhav701/Vidya-4B-v1

## Resumen

Vidya-4B v1 es un ajuste fino supervisado (SFT) del modelo multimodal `google/gemma-4-E4B-it`, desarrollado por el usuario vedantjadhav701. Su objetivo es actuar como tutor educativo multilingue para estudiantes de la India, ofreciendo explicaciones paso a paso alineadas con el curriculo NCERT en matematicas y ciencias, respondiendo en el idioma en que el alumno formula la pregunta. El modelo se presenta como una alternativa especializada frente a modelos generalistas de tamano similar para tareas educativas en lenguas indicas.

El modelo parte de la arquitectura Gemma 4 E4B, con aproximadamente 4.000 millones de parametros efectivos por token y 7.941.100.874 parametros almacenados en total (el resto corresponde a tablas de embedding por capa y a los codificadores de vision y audio, que quedan congelados durante el ajuste). El repositorio ocupa 15,9 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

El ajuste se realizo sobre 85.947 conversaciones de tutoria depuradas y verificadas de forma independiente en once idiomas: ingles, hindi, marathi, bengali, tamil, telugu, nepali, urdu, maithili, dogri y cachemir. Es relevante por su enfoque verticalizado (educacion NCERT) y por los resultados que reporta en benchmarks indicos frente a alternativas como Qwen3.5-4B, Sarvam-1 y Param-1-2.9B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E4B, con codificadores de vision y audio congelados) |
| Parametros totales | 7.941.100.874 (almacenados); ~4B efectivos por token |
| Parametros activos | ~4B efectivos por token (no es MoE clasico; el resto son tablas de embedding por capa y torres vision/audio no usadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | en, hi, mr, bn, ta, te, ne, ur, mai, doi, ks |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-4-E4B-it`, un transformer con aproximadamente 4.000 millones de parametros efectivos por token y 7,9 mil millones almacenados en total. Segun la model card, los pesos adicionales corresponden a tablas de embedding por capa y a codificadores de vision y audio que no se utilizan en la inferencia de texto. Durante el ajuste fino se congelaron tanto las tablas de embedding como las torres de vision y audio, por lo que la especializacion se concentra en las capas del decodificador de lenguaje.

El entrenamiento consistio en un SFT sobre 85.947 conversaciones de tutoria limpias y verificadas de forma independiente en once idiomas. Se uso perdida solo sobre la respuesta (answer-only loss), tasa de aprendizaje de 1e-5 con decaimiento coseno, una sola pasada sobre los datos (2.529 pasos, batch efectivo de 32, hasta 3.072 tokens por muestra), precision bf16 y una unica GPU AMD Instinct MI300X. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional con estilo tutorial y explicaciones paso a paso.
- Razonamiento matematico alineado con el curriculo NCERT, con respuestas en el alfabeto esperado el 99,4% de las veces en GSM8K-Indic.
- Explicaciones de ciencias (segun la model card, matematicas y ciencias) adaptadas al nivel del estudiante.
- Multilingue en once idiomas: ingles, hindi, marathi, bengali, tamil, telugu, nepali, urdu, maithili, dogri y cachemir.
- Responde en el idioma en que se formula la pregunta.
- Soporte de plantilla de chat mediante `apply_chat_template` de Transformers.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes en la informacion disponible.
- Los codificadores de vision y audio del modelo base estan congelados; no se documenta uso multimodal en esta variante.

## Casos de uso

- Tutoria de matematicas escolares: el modelo puede resolver y explicar problemas de aritmetica y algebra paso a paso en hindi, tamil o bengali, aprovechando su ajuste sobre GSM8K-Indic y el curriculo NCERT para acompanar al estudiante en su idioma materno.
- Apoyo en ciencias para secundaria: puede generar explicaciones de conceptos como la fotosintesis a partir de una pregunta en lenguaje natural, tal como muestra el ejemplo de la model card, lo que lo hace util en plataformas de refuerzo escolar.
- Asistente de deberes multilingue: integrado en una aplicacion de chat, puede atender consultas de alumnos que alternan entre ingles e idiomas indicos, dado su soporte para once lenguas.
- Generacion de material didactico: un docente puede pedirle resúmenes o explicaciones alternativas de un tema NCERT en distintos idiomas para preparar fichas de clase.
- Evaluacion formativa automatizada: puede generar preguntas y respuestas modelo en el idioma del estudiante para bancos de ejercicios, siempre con revision humana dada la advertencia de posibles errores.
- Soporte a estudiantes en zonas con lenguas minorizadas: al cubrir maithili, dogri y cachemir, puede ofrecer tutoria en idiomas con poca cobertura en modelos generalistas.
- Prototipado rapido de asistentes educativos: al estar bajo Apache 2.0 y en safetensors, se puede desplegar con Transformers en entornos de investigacion sin restricciones de licencia comercial.

## Benchmarks y rendimiento

Resultados zero-shot con lm-evaluation-harness 0.4.13, precision (%) promediada entre idiomas, segun la model card:

| Benchmark | Vidya-4B v1 | Qwen3.5-4B | Sarvam-1 (2B) | Param-1-2.9B-Instruct |
|---|---|---|---|---|
| GSM8K-Indic (matematicas, 10 idiomas) | 82,0 | 77,4 | — | 7,9 |
| MILU | 52,6 | 49,4 | 42,5 | 29,0 |
| MMLU-Indic | 50,2 | 47,2 | 42,9 | 28,8 |
| Belebele (12 idiomas) | 74,6 | 67,6 | 54,1 | 29,5 |
| ARC-Challenge-Indic | 39,1 | 37,0 | 38,7 | 28,4 |
| ParamBench | 33,7 | 29,2 | 28,8 | 25,1 |

Sarvam-1 es un modelo base y no se evalua en matematicas; Param-1 solo cubre ingles e hindi.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 16 GB solo para pesos (7,94B parametros), mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto comodo.
- GPU profesionales recomendadas: A100 (40/80 GB), H100, MI300X (la usada en el entrenamiento) o L40S.
- GPU de consumo: posible en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB o menos seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: Transformers con `device_map="auto"` (documentado en la model card); vLLM, TGI o llama.cpp no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K-Indic | MMLU-Indic | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vidya-4B v1 | ~4B efectivos / 7,9B almacenados | no disponible | 82,0 | 50,2 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | 77,4 | 47,2 | no disponible | no disponible |
| Sarvam-1 | 2B | no disponible | — | 42,9 | no disponible | no disponible |
| Param-1-2.9B-Instruct | 2,9B | no disponible | 7,9 | 28,8 | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos generados por un unico modelo generador; las respuestas pueden ser incorrectas y deben verificarse, segun advierte el propio autor.
- Kannada, malayalam, gujarati y punyabi no estan en los datos de entrenamiento; la capacidad en esos idiomas proviene solo del modelo base y no esta garantizada.
- No se documentan evaluaciones de sesgo; al ser un modelo educativo entrenado con datos sinteticos, puede reproducir sesgos del generador.
- Riesgo de alucinacion en contenidos cientificos y matematicos, especialmente fuera del curriculo NCERT.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones multi-turno largas.
- Aunque la licencia es Apache 2.0, el modelo deriva de Gemma 4 E4B; conviene revisar los terminos de uso del modelo base para produccion comercial.
- No se documentan cuantizaciones oficiales ni soporte de tool calling, lo que limita su integracion en pipelines agenticos.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vedantjadhav701/Vidya-4B-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
