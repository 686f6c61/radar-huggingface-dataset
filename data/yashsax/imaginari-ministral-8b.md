# YashSax/imaginari-ministral-8b

## Resumen

imaginari-ministral-8b es un ajuste fino de Ministral 3-8B Instruct, el modelo de lenguaje de 8.900 millones de parametros publicado por Mistral AI. Lo desarrolla el equipo liderado por YashSax para la competicion WhiteCircle Halo, y su proposito es muy concreto: generar codigo Python que produzca estructuras de Minecraft de hasta 128x128x128 bloques a partir de una unica instruccion en lenguaje natural. El modelo no genera bloques de forma nativa, sino que escribe programas que invocan una API minima de tres funciones (`safeSetBlock`, `safeFill`, `summon`) para construir la estructura.

La relevancia del modelo es doble. Por un lado, demuestra que el ajuste fino de un modelo denso de 8B con supervision de un modelo mayor (aqui, un modelo maestro de la familia Opus 5.5) basta para convertir una tarea de modelado 3D en un problema de generacion de codigo resuelto con alta fiabilidad: la tasa de programas que se ejecutan sin errores paso del 29% al 80% tras la fase de SFT. Por otro lado, documenta un pipeline completo de post-entrenamiento (SFT, rejection sampling y GRPO con un juez multimodal) sobre infraestructura modesta: un unico B200 en Modal.

El modelo hereda la arquitectura y el contexto del modelo base de Mistral, con licencia Apache 2.0 y soporte exclusivo de ingles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas que reporta el autor son especificas de la tarea de construccion en Minecraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Ministral 3-8B Instruct, familia mistral3) |
| Parametros totales | 8.918.026.240 (8,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso secuencias de hasta 6.400 tokens |
| Tipos de cuantizacion | No disponible; pesos publicados en safetensors (BF16 en el modelo base) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 |
| Metodo de ajuste | Full fine-tune (sin LoRA) + rejection sampling + GRPO |
| Fecha de publicacion | 13 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo parte de Ministral 3-8B Instruct, un transformer denso de 8,9B parametros de Mistral AI, y se ajusta integramente (full fine-tune, sin adaptadores LoRA) con la herramienta Halo (whitehalo 1.3.0) sobre un unico B200 en Modal. La fase de SFT uso aproximadamente 8.000 programas generados por un modelo maestro de la familia Opus 5.5, aumentados reescribiendo tres instrucciones validas por programa hasta alcanzar 24.000 muestras. El entrenamiento duro una epoca (1.548 pasos), con learning rate pico de 1e-5, decaimiento coseno, batch efectivo de 16 secuencias, longitud maxima de 6.400 tokens, sin packing y calculo de perdida solo sobre tokens del asistente. La perdida de entrenamiento bajo de 0,85 a 0,22 y la precision por token subio del 77% al 93%; en el conjunto de validacion (3% retenido) la perdida final fue 0,40 con 87% de precision. En total se procesaron unos 64 millones de tokens, 56 de ellos en respuestas.

Sobre esa base se aplico rejection sampling: 320 peticiones con 4 completaciones cada una a temperatura 1.0, puntuadas por un juez multimodal que evalua cinco vistas isometricas del edificio renderizado y devuelve cuatro puntuaciones (ajuste a la peticion, estructura, detalle e interior) que se promedian. Ese juez se construyo con mas de 200 edificios etiquetados a mano y un renderer propio que evita tener que materializar cada rollout en un mundo de Minecraft. El rejection sampling elevo la puntuacion media del conjunto de evaluacion un 4,4% y la tasa de exito de ejecucion un 5%. La fase final de GRPO utiliza ese mismo juez como funcion de recompensa. La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de la tarea: reducir la generacion 3D a generacion de codigo con una API de tres comandos, lo que aprovecha los priors de codigo del modelo base.

## Capacidades

- Generacion de codigo Python especializado en la API de construccion de Minecraft (`safeSetBlock`, `safeFill`, `summon`), incluyendo el bloque `air` como tipo valido.
- Generacion de estructuras y escenas completas de hasta 128x128x128 bloques a partir de una sola instruccion en lenguaje natural.
- Construccion de elementos arquitectonicos y decorativos: edificios, escenas, circuitos de redstone, interiores y detalles de paleta de bloques.
- Colocacion de entidades (mobs, soportes de armadura) mediante la funcion `summon` con opciones.
- Razonamiento multi-paso dentro de un mismo programa: el modelo planifica y escribe secuencias largas de llamadas a la API para materializar una estructura coherente.
- Capacidades generales de lenguaje y codigo heredadas de Ministral 3-8B Instruct (generacion de texto, conversacion, codigo generico), aunque el ajuste esta orientado a la tarea de construccion.
- Soporte de tool calling y agentes: no documentado de forma explicita en la informacion disponible.
- Capacidades multimodales, de audio o modo de razonamiento explicito: no disponibles en este ajuste.

## Casos de uso

- Generacion automatica de megaconstrucciones en Minecraft: un mod o plugin del servidor envia la instruccion del jugador al modelo, que devuelve un programa Python; el servidor lo ejecuta contra la API de bloques para materializar el edificio de hasta 128x128x128. Es el caso de uso central para el que fue entrenado.
- Herramientas de autoria para creadores de contenido: un editor visual que permita describir "una catedral gotica con interior amueblado" y obtenga el codigo de construccion listo para previsualizar con el renderer isometrico del proyecto.
- Generacion de circuitos de redstone: el modelo fue entrenado con datos de redstone, por lo que puede producir programas que coloquen componentes y cableado para mecanismos descritos en lenguaje natural.
- Poblar escenas con entidades: uso de `summon` para colocar mobs y soportes de armadura en posiciones concretas, util en mapas de aventura, escenarios de rol o decoracion de servidores.
- Evaluacion y data augmentation para otros modelos de construccion: el pipeline publico en el repositorio `imaginari/` (SFT, juez multimodal, rejection sampling, GRPO) sirve como receta reproducible para entrenar modelos de tareas 3D basadas en codigo.
- Prototipado rapido de ideas arquitectonicas en 3D: dado que el modelo escribe codigo en lugar de geometria opaca, el resultado es inspeccionable, editable y versionable, lo que facilita iterar sobre el diseno antes de construirlo en el mundo.
- Investigacion en RL con jueces multimodales: el juez de cinco vistas y las puntuaciones desglosadas (peticion, estructura, detalle, interior) son un ejemplo concreto de recompensa visual para GRPO que se puede reutilizar en otros dominios de generacion 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente metricas internas de la tarea:

| Metrica | Antes del ajuste | Tras SFT | Tras rejection sampling |
|---|---|---|---|
| Programas que se ejecutan sin errores | 29% | 80% | 85% (aprox., +5 puntos) |
| Perdida de entrenamiento | 0,85 | 0,22 | No disponible |
| Precision por token (entrenamiento) | 77% | 93% | No disponible |
| Perdida en validacion | No disponible | 0,40 | No disponible |
| Precision por token (validacion) | No disponible | 87% | No disponible |
| Puntuacion media del juez en el conjunto de evaluacion | No disponible | Referencia | +4,4% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18 GB solo para pesos, mas cache KV; con contexto de 6.400 tokens y batch pequeno, un unico GPU de 24 GB es suficiente.
- Cuantizacion a 8 bits: aproximadamente 9-10 GB de VRAM, cabe en GPUs consumer de 12-16 GB.
- Cuantizacion a 4 bits: aproximadamente 5-6 GB de VRAM, cabe en GPUs consumer de 8 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 o B200 para entrenamiento y despliegue de alta concurrencia; RTX 4090 (24 GB) para inferencia en BF16; RTX 3090, RTX 4080 o superiores para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: si, en RTX 4090 en BF16 y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: vLLM y TGI para servidores con pesos safetensors; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se ejecuto en un unico B200, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| imaginari-ministral-8b | 8,9B | No disponible (entrenado a 6.400 tokens) | Construccion Minecraft via codigo | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9B | No disponible en la informacion | Proposito general, instruct | Apache 2.0 (segun modelo base) | Hugging Face, modelo base |
| Modelos generalistas de 7-9B (p. ej. Llama 3.1 8B, Qwen 2.5 7B) | 7-9B | 128K en varias variantes | Proposito general, codigo | Licencias propias (Llama, Apache 2.0 en Qwen) | Amplia disponibilidad |

La comparacion directa con alternativas especializadas en generacion de estructuras de Minecraft no esta disponible: no se conocen en la informacion proporcionada otros ajustes finos publicos para esta tarea con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; las instrucciones en castellano pueden degradar la calidad del codigo generado.
- Dominio muy restringido: el ajuste esta orientado a la API de tres comandos de Minecraft; fuera de esa tarea el modelo puede comportarse peor que su base Ministral 3-8B Instruct.
- Riesgo de alucinacion de API: puede inventar funciones, argumentos o tipos de bloque no existentes, lo que provoca errores en tiempo de ejecucion; el propio autor reporta que un 15-20% de los programas aun fallan tras el ajuste.
- Dependencia de un juez imperfecto: el rejection sampling y el GRPO se guian por un juez multimodal que el autor reconoce que no esta perfectamente alineado con preferencias humanas, lo que puede introducir sesgos en el estilo de las construcciones.
- Datos de entrenamiento generados por un modelo maestro propietario (familia Opus 5.5): el autor justifica su uso bajo los terminos de servicio de Anthropic, pero es un caveat a considerar en la trazabilidad del dataset.
- Sin benchmarks estandar publicados: no hay evidencia de rendimiento en tareas generales de lenguaje o codigo mas alla de las metricas internas de la competicion.
- Traccion practica nula: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni issues que permitan validar el modelo de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos generados por el modelo maestro antes de desplegarlo en produccion.
- Fecha de publicacion futura (diciembre de 2026): la informacion disponible es la de la model card; no hay validacion externa de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YashSax/imaginari-ministral-8b
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de codigo, generacion de datos y evaluaciones: https://github.com/YashSax/halo (carpeta `imaginari/`)
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
