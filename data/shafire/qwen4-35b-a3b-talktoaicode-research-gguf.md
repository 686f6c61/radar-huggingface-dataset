# shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF

## Resumen

Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF es un fine-tune experimental publicado por el usuario shafire sobre la base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, que a su vez deriva de la familia Qwen4 de Alibaba. El modelo está orientado a flujos de trabajo de agentes locales, concretamente a las integraciones TalkToAI Code y Agent Zero, y se distribuye como un único archivo GGUF con los pesos ya fusionados, por lo que no requiere adaptadores externos.

El ajuste se realizó con LoRA de rango 4 (alpha 8, learning rate 0.0001) durante una época sobre 361 ejemplos del currículo de investigación OpenZero, con una longitud máxima de secuencia de 512 tokens, y afectó únicamente a 860.160 parámetros que después se fusionaron en el GGUF. Es, por tanto, un ajuste muy ligero y de propósito acotado: mejorar la selección y el uso de herramientas en entornos de agente, no un reentrenamiento profundo del modelo base.

La relevancia del modelo es doble. Por un lado, explora una pregunta práctica para despliegues locales de agentes: cuándo debe un modelo dejar de invocar herramientas y responder directamente. Por otro, su model card es inusualmente transparente sobre el alcance de sus resultados, con una validación de 12 ejemplos y una suite de evaluación de 36 casos, lo que permite calibrar expectativas antes de usarlo en producción. La arquitectura subyacente es la de Qwen4-35B-A3B, un modelo Mixture-of-Experts con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (base Qwen4-35B-A3B) |
| Parametros totales | 56.376.690.560 según safetensors del repo; la denominación comercial del base es 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó secuencias de 512 tokens |
| Tipos de cuantizacion | GGUF en cuantización AD-IQ3_S heredada del modelo base; no se detallan otras variantes en este repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de aproximadamente 31,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer con capas Mixture-of-Experts en el que solo se activa una fracción reducida de los parámetros por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. Sobre esa base, el autor aplicó un fine-tune LoRA de rango 4 con alpha 8 y learning rate 0.0001, una sola época y 361 ejemplos del currículo OpenZero original, precedido de un piloto de dos pasos. El entrenamiento usó una longitud máxima de secuencia de 512 tokens y modificó 860.160 parámetros, que se fusionaron posteriormente en el archivo GGUF.

Un detalle técnico importante es el orden de las operaciones: los pesos se cuantizaron a AD-IQ3_S antes del fine-tune, de modo que el ajuste se aplicó sobre pesos ya cuantizados. La plantilla de chat conserva las instrucciones específicas de TalkToAI y Agent Zero. No se documenta en la información disponible el volumen total de tokens de preentrenamiento del modelo base, la composición de su dataset ni si hubo fases de RLHF o DPO. El autor advierte que el currículo contiene material sintético que puede incluir errores y que la partición de evaluación congelada aún no se ha evaluado.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla compatible con Qwen4 y con las convenciones de TalkToAI y Agent Zero.
- Selección y uso de herramientas (tool calling) en el contexto de una aplicación anfitriona; el modelo no ejecuta herramientas por sí mismo.
- Razonamiento multi-paso orientado a agentes, con énfasis en decidir cuándo dejar de invocar herramientas y responder de forma directa.
- Uso de datos devueltos por herramientas dentro de la conversación, según la separación que hace el paper entre elección de herramienta, uso de datos devueltos y respuesta directa.
- Generación de código, como parte del flujo TalkToAI Code; el autor recomienda revisar el código generado antes de usarlo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni un modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Agentes locales con control de invocación de herramientas: el ajuste está entrenado específicamente para decidir cuándo una llamada a herramienta aporta valor y cuándo conviene responder directamente, lo que encaja en bucles de agente donde las llamadas innecesarias degradan latencia y coste.
- Integración en TalkToAI Code: el modelo conserva la plantilla de chat y las convenciones de esta integración, por lo que puede desplegarse como proveedor local de generación de código y asistencia en edición dentro de ese entorno.
- Flujos Agent Zero: sirve como motor de decisión en pipelines de agente que necesitan interpretar resultados de herramientas y continuar la tarea con contexto conversacional.
- Laboratorio de evaluación de agentes: su suite pública de 36 casos y el paper asociado permiten reproducir puntuaciones y comparar el comportamiento del modelo frente a su versión v2 y frente al base en tareas de elección de herramienta.
- Prototipado de asistentes de investigación: el currículo OpenZero está orientado a tareas de investigación, de modo que el modelo puede usarse para generar borradores, resumir y estructurar información en entornos controlados donde se revisen las salidas.
- Despliegue local con llama.cpp: al ser un GGUF único de aproximadamente 31,3 GB, puede cargarse en servidores locales compatibles con Qwen4 sin necesidad de gestionar adaptadores, lo que simplifica la puesta en marcha en máquinas con suficiente memoria.
- Evaluación comparativa de fine-tunes ligeros: con solo 860.160 parámetros modificados, es un caso útil para estudiar cuánto puede cambiar el comportamiento de un MoE con un ajuste mínimo y datos sintéticos.

## Benchmarks y rendimiento

| Evaluación | Este modelo (Research) | Research v2 | Contexto |
|---|---|---|---|
| Suite de 36 casos, Windows | 19 superados | 28 superados | Misma suite para ambos |
| Suite de 36 casos, Kaggle | 18 superados | 27 superados | Misma suite para ambos |
| NLL media en 12 ejemplos de validación (assistant tokens) | 1,706 | No disponible | Base: 2,923 en los mismos prompts |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La NLL de validación es una medida sobre respuestas de referencia y, como advierte el propio autor, no demuestra mejoras generales de calidad, fiabilidad o velocidad.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa aproximadamente 31,3 GB en cuantización AD-IQ3_S; se necesita al menos esa cantidad de memoria unificada o VRAM, más margen para el contexto y el runtime.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de archivo, un despliegue cómodo requiere GPUs de 40-80 GB (A100 40/80 GB, H100) o configuraciones multi-GPU; en GPUs de consumo de 24 GB no cabe el archivo completo sin offloading.
- Cabe en GPU de consumo: no de forma completa en tarjetas de 24 GB; requeriría offloading a RAM del sistema, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp con un runtime compatible con Qwen4, según indica el autor; el modelo se cargó correctamente en el servidor local compatible con Qwen y devolvió una respuesta corta a través del código de proveedor de TalkToAI. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. El autor señala que el rendimiento depende del hardware y del runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TALKTOAICODE-Research (este) | 56.376.690.560 totales, ~3B activos | No disponible | Apache 2.0 | GGUF único (~31,3 GB) | Fine-tune LoRA rango 4 sobre 361 ejemplos; 19/36 y 18/36 en la suite propia |
| Qwen4-35B-A3B-TALKTOAICODE-Research-v2 | No disponible | No disponible | Apache 2.0 | GGUF | Continuación del mismo linaje; 28/36 y 27/36 en la misma suite |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | Misma base Qwen4-35B-A3B | No disponible | No disponible en la información proporcionada | GGUF (AD-IQ3_S) | Modelo de partida; NLL de validación 2,923 frente a 1,706 del fine-tune |

No se dispone de datos de benchmarks estándar ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de otros linajes; la comparación disponible se limita al linaje Qwen4 y a la suite propia del autor.

## Limitaciones y advertencias

- Modelo experimental: el autor recomienda verificar las salidas importantes y revisar tanto el código generado como las acciones de herramienta antes de usarlos.
- Validación muy limitada: la mejora de NLL se midió sobre 12 ejemplos y la suite de evaluación tiene 36 casos; la partición de evaluación congelada aún no se ha evaluado.
- Datos de entrenamiento sintéticos: el currículo OpenZero puede contener errores, lo que puede propagarse a las respuestas del modelo.
- Entrenamiento con secuencias de 512 tokens: aunque el contexto efectivo del base no se documenta aquí, el ajuste se hizo con ventanas cortas, lo que puede limitar el comportamiento en conversaciones largas.
- Cuantización previa al fine-tune: el ajuste se aplicó sobre pesos ya cuantizados a AD-IQ3_S, lo que puede introducir diferencias respecto a un fine-tune sobre pesos completos.
- Riesgo de alucinación: no se documentan evaluaciones específicas de veracidad; al tratarse de un modelo descensurado en su base, la moderación incorporada puede ser menor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingüe homogéneo.
- Dependencia de la aplicación anfitriona: las herramientas requieren un host que las ejecute; el modelo solo genera la decisión y los argumentos.
- La orientación "quantum-inspired" es experimental y no implica cómputo cuántico real, ventaja cuántica verificada ni ejecución de simulaciones cuánticas.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de un modelo descensurado conviene revisar las obligaciones de atribución y las políticas de uso aceptable del linaje Qwen4.
- Proyecto independiente: no está respaldado oficialmente por la University of Nottingham pese a las discusiones académicas mencionadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF
- Versión v2: https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-v2-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Paper (PDF): https://huggingface.co/shafire/Qwen4-35B-A3B-TALKTOAICODE-Research-GGUF/resolve/main/talktoai-qwen4-paired-evaluation-1.0.pdf
- Paper en GitHub: https://github.com/ResearchForumOnline/research/blob/main/papers/talktoai-qwen4-paired-evaluation-1.0.md
- Artefactos para reproducir puntuaciones: https://github.com/ResearchForumOnline/research/tree/main/artifacts/talktoai-qwen4-paired-evaluation-1.0
- Ficha del currículo OpenZero: https://github.com/ResearchForumOnline/research-datasets/blob/main/cards/openzero-original-research-v1.md
- TalkToAI: https://talktoai.org
