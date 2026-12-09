# vwdubb/Hemmingway-1-FP8

## Resumen

Hemmingway-1-FP8 es una cuantización en FP8 del modelo Hemmingway-1, un modelo de lenguaje de 27.320.697.856 parámetros (27B) desarrollado por The Commons Lab (Bülach, Suiza) y publicado originalmente bajo el identificador Altworld/Hemmingway-1. Esta versión concreta la ha generado el usuario vwdubb mediante la librería compressed-tensors y está pensada para su despliegue con transformers y motores de inferencia compatibles con cuantización FP8. El modelo está construido sobre Qwen3.8-27B y se especializa en escritura cotidiana: mensajes, correos, notas delicadas y comunicación interpersonal.

El problema que aborda es la verbosidad estructural de los asistentes generalistas: en lugar de ofrecer tres variantes, un preámbulo y una explicación de las opciones, Hemmingway-1 devuelve directamente el texto solicitado. El autor declara que gana en pruebas ciegas de comunicación cotidiana frente a modelos mucho mayores y que ocupa el tercer puesto en EQ-Bench 4, un benchmark público de inteligencia emocional.

La relevancia actual reside en dos factores: su ventana de contexto de 262.144 tokens, poco habitual en un modelo de 27B, y una licencia CC BY-NC 4.0 que lo hace libre para uso personal y de investigación, pero exige un acuerdo comercial aparte. Es un modelo English-first, sin capacidades multimodales declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en (English-first) |
| Licencia | CC BY-NC 4.0 (uso no comercial; comercial por acuerdo) |
| Formato de pesos | safetensors (repo de 65,0 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que está construida sobre Qwen3.8-27B, por lo que se asume una arquitectura transformer decoder-only con atención estándar y un total de 27B parámetros densos. No se especifica si emplea atención lineal, decodificación especulativa ni variantes híbridas. El contexto de 262.144 tokens es una de las pocas cifras técnicas confirmadas y coincide con la longitud máxima sugerida en el comando de despliegue con vLLM.

Tampoco se publican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La información disponible se limita a la existencia de benchmarks propios (CommunicationBench, Human-Likeness y StoryBench) y a la mención de que el modelo parte de Qwen3.8-27B y mejora en 504 puntos la puntuación de StoryBench respecto a ese punto de partida. Esta versión FP8 no altera la arquitectura: es una conversión de precisión de los pesos originales mediante compressed-tensors.

## Capacidades

- Generación de texto orientada a escritura cotidiana: mensajes, correos, notas a compañeros, reclamaciones y comunicaciones administrativas.
- Razonamiento conversacional y adaptación de tono (empatía, persuasión, reformulación de peticiones difíciles).
- Escritura creativa y narrativa: la model card reporta resultados en StoryBench, aunque el propio autor reconoce que pierde frente a modelos especializados en narrativa hostil y turnos largos de historia.
- Capacidad multilingüe limitada: declarado English-first, con solo inglés listado en los metadatos de idioma.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ventana de contexto larga (262.144 tokens) para conversaciones multi-turno y documentos extensos.
- Integración con endpoints compatibles (tag endpoints_compatible) y despliegue vía vLLM o transformers.

## Casos de uso

- Redacción de comunicaciones administrativas: el modelo genera directamente el texto de una reclamación a un casero, una queja a una compañía o una solicitud a la administración, sin preámbulos ni variantes, lo que encaja con su entrenamiento específico en tareas de dinero y gestión.
- Asistencia en correo profesional: redacción de mensajes a colegas, respuestas delicadas y seguimientos, aprovechando su capacidad declarada de "leer la sala" y su tercer puesto en EQ-Bench 4.
- Atención al cliente con tono humano: conversaciones multi-turno donde la naturalidad importa más que la exhaustividad, con contexto de hasta 262.144 tokens para conservar el historial completo de la interacción.
- Herramientas de escritura integradas en producto: dado que la model card menciona aplicaciones para Mac y Android, el modelo puede servir como backend de un asistente de redacción embebido en editores de texto o clientes de correo.
- Investigación sobre naturalidad y estilo: su rendimiento declarado en Human-Likeness lo hace útil para estudiar detección de texto generado, calibración de estilo y evaluación de fluidez humana.
- Generación de narrativa breve y storytelling: aunque no es su punto fuerte en tramas hostiles o turnos largos, su puntuación en StoryBench lo sitúa al nivel de modelos mayores para relatos cortos y escenas cotidianas.
- Fine-tuning no comercial: la licencia permite adaptar y compartir derivados con atribución, por lo que sirve como base para investigación académica en escritura asistida.
- Procesamiento de documentos largos en inglés: la ventana de 262.144 tokens permite resumir o reescribir contratos, hilos de correo o informes extensos en una sola pasada.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card y son en su mayoría benchmarks propios del autor, sin cifras numéricas absolutas publicadas (solo comparaciones relativas y gráficos no incluidos en el texto). Se presentan tal cual, indicando su naturaleza:

| Benchmark | Tipo | Resultado declarado |
|---|---|---|
| CommunicationBench | Propio del autor | Primero; supera a Fable 5.1 y a GPT-6 Astra por 50 puntos |
| Human-Likeness | Propio del autor | 26 puntos por delante del siguiente modelo |
| StoryBench | Propio del autor | Nivel de Kimi K3; 504 puntos por encima del modelo base |
| EQ-Bench 4 | Público, externo | Tercer puesto; por delante de GPT-5.5, Opus 4.7 y Opus 4.8; a 12 puntos del primero |
| Hard asks (categoría) | Propio del autor | 72% frente al 9% de GPT-6 Astra |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Las cifras de benchmarks propios deben interpretarse con cautela: el propio autor reconoce que los diseñó y ejecutó él mismo, aunque con evaluaciones ciegas y en ambos órdenes.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 27,3 GB solo para pesos, más overhead de KV cache y activaciones; con contexto largo la KV cache crece de forma significativa, por lo que se recomienda al menos 40-48 GB para uso práctico y bastante más para aprovechar los 262.144 tokens.
- GPU recomendadas: H100 80 GB o A100 80 GB para contexto completo; A100 40 GB o L40S 48 GB para contextos moderados en FP8.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en FP8 sin offloading; requeriría cuantizaciones adicionales (por ejemplo, 4 bits) no incluidas en este repo.
- Opciones de despliegue: vLLM (comando indicado en la model card con `--max-model-len 262144`), transformers con `device_map="auto"` y `dtype="auto"`, y motores compatibles con compressed-tensors FP8. No se confirma soporte de llama.cpp u Ollama para esta versión FP8.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hemmingway-1-FP8 | 27B | 262.144 | CC BY-NC 4.0 | Especializado en escritura cotidiana; FP8 |
| Qwen3.8-27B (base) | 27B | no disponible | según Qwen | Punto de partida del modelo; peor en StoryBench según el autor |
| Modelos citados en la model card (GPT-6 Astra, Fable 5.1, Kimi K3, GLM-5.3, DeepSeek V4 Pro) | no disponible | no disponible | propietarias o no especificadas | Solo comparaciones relativas en benchmarks del autor; sin cifras verificables |

No se dispone de datos técnicos suficientes sobre los modelos comparados para establecer una comparativa rigurosa de parámetros, contexto y rendimiento. Las alternativas de código abierto de tamaño similar (por ejemplo, otros derivados de Qwen de 27B) no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin acuerdo separado con The Commons Lab (contacto indicado en la model card). Afecta a despliegues en producto, SaaS y servicios de pago.
- Solo inglés: el modelo es English-first y no declara soporte de otros idiomas; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: el propio autor advierte de que "puede equivocarse y aun así sonar seguro"; no debe usarse para decisiones médicas, legales o financieras.
- Sesgos: no se documentan sesgos específicos, pero al estar entrenado para naturalidad conversacional puede reproducir registros coloquiales y estereotipos presentes en sus datos.
- Benchmarks no verificables de forma independiente: CommunicationBench, Human-Likeness y StoryBench son propiedad del autor y no se publican cifras absolutas ni metodología detallada más allá de la descripción general.
- Debilidad declarada en narrativa hostil y turnos largos de historia, donde otros modelos especializados rinden mejor.
- Esta versión FP8 puede degradar ligeramente la calidad respecto a los pesos originales en BF16; no se han publicado evaluaciones comparativas entre ambas.
- Repo con muy poca tracción (26 descargas, 0 likes en el momento de la consulta) y autor de la cuantización distinto del autor original: conviene validar la fidelidad de la conversión antes de usarla en producción.
- Sin información sobre tool calling, agentes o modo de razonamiento: no asumir estas capacidades.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/vwdubb/Hemmingway-1-FP8
- Pesos originales: https://huggingface.co/Altworld/Hemmingway-1
- Demo y producto: https://hemmingway.io
- Descargas de apps (Mac y Android): https://hemmingway.io/download
- Repositorio de código: https://github.com/lukeckprobierts/Hemmingway-1
- Product Hunt: https://www.producthunt.com/products/hemmingway-ai
- Página del equipo: https://hemmingway.io/about/
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
