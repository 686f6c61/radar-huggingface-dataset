# typealias/GLiDE-0.4B-ane

## Resumen

GLiDE-0.4B-ane es una conversion no oficial a Core ML de fastino/GLiDE-0.4B, un modelo de decision de 0,4B parametros disenado para ejecutarse integramente en el Apple Neural Engine (ANE) con pesos int8. Lo publica el usuario typealias y esta pensado para iOS 18 / macOS 15 o superior, lo que permite inferencia local en dispositivos Apple sin depender de la nube.

A diferencia de un LLM generativo, GLiDE no produce texto: recibe un estado (contexto), una pregunta y una lista de opciones con descripcion, y devuelve una distribucion de probabilidad sobre esas opciones (hasta 255). Es, por tanto, un modelo de clasificacion/decision de opcion multiple, util para enrutado, etiquetado, moderacion o evaluacion de estados en aplicaciones on-device.

El modelo base es una version modificada de Ettin-encoder-400m (MIT, Johns Hopkins University CLSP) y se distribuye bajo la Fastino Community License, con uso comercial gratuito hasta 10 millones de USD de ingresos anuales y obligacion de mostrar la atribucion "Built with Fastino GLiDE".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Ettin-encoder-400m), con atencion rotatoria (RoPE) |
| Parametros totales | 0,4B (segun nombre del modelo y base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens (funciones s128, s192, s320, s512) |
| Tipos de cuantizacion | Pesos int8 (w8); embeddings int8 con escalas fp16; tablas rotatorias fp16 |
| Idiomas soportados | no disponible |
| Licencia | Fastino Community License (uso comercial gratuito hasta 10M USD de ingresos anuales; atribucion obligatoria) |
| Formato de pesos | Core ML (.mlpackage, ML program multifuncion, 330 MB) + embeddings.i8 (51 MB) + tokenizer.json + prompt.json |

## Arquitectura y entrenamiento

La arquitectura es un encoder tipo transformer basado en Ettin-encoder-400m, con dimension de modelo 1024 y 64 dimensiones de atencion rotatoria (RoPE con theta = 160000). El modelo se exporta como un unico ML program multifuncion con cuatro variantes de longitud de secuencia (s128, s192, s320, s512) que comparten pesos. Los embeddings de entrada (50368 x 1024, int8 con escalas por fila y por dimension en fp16) se consultan en el host y se pasan como tensor fp16; las tablas cos/sin y la mascara de padding tambien se inyectan como entradas.

La salida es un vector de logits de 255 posiciones; aplicando softmax sobre las primeras k entradas se obtienen las probabilidades de las k opciones en orden. El prompt se construye con una plantilla fija (`Context`, `Question`, `Options` con etiquetas A, B, ... y una instruccion de "pensar brevemente y responder solo con la letra"), y las preguntas si/no usan las opciones `true`/`false`, mientras que las graduadas usan niveles 0, 1, ...

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, proceso de ajuste (RLHF/DPO) ni detalles del entrenamiento del modelo base en la informacion proporcionada.

## Capacidades

- Clasificacion de opcion multiple: devuelve probabilidades por opcion (hasta 255) en una sola llamada.
- Decisiones si/no y graduadas (niveles 0, 1, ...).
- Evaluacion de estados de conversacion o contexto (por ejemplo, detectar emociones o intenciones en un mensaje).
- Enrutado y etiquetado en pipelines on-device.
- Ejecucion integra en Apple Neural Engine con pesos int8 (sin GPU ni nube).
- Inferencia de una llamada por pregunta; no soporta generacion de texto ni multi-turno nativo (cada pregunta es una llamada independiente).
- No se ha documentado soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Enrutado de intenciones en asistentes on-device: dado un mensaje del usuario y una lista de intenciones con descripcion, el modelo devuelve la probabilidad de cada una; al ejecutarse en ANE, funciona sin conexion y con baja latencia en iPhone o Mac.
- Moderacion y etiquetado de contenido local: clasificar mensajes o publicaciones en categorias (spam, ofensivo, neutro) usando opciones con descripcion, sin enviar datos a servidores externos.
- Analisis de sentimiento y emociones en conversaciones: con el ejemplo de la model card, detectar gratitud, alegria o neutralidad en un mensaje, util en apps de bienestar o soporte.
- Clasificacion de consultas en buscadores o bases de conocimiento locales: decidir si una consulta se refiere a una cancion, un lugar o "ninguna de estas", como en el ejemplo de la model card.
- Control de calidad en pipelines de datos: evaluar si un texto cumple criterios definidos como opciones (por ejemplo, niveles 0-3 de calidad) antes de almacenarlo o procesarlo.
- Toma de decisiones en agentes locales: seleccionar la siguiente accion entre varias candidatas descritas como opciones, con la probabilidad como senal de confianza para escalar a un modelo mayor si es baja.
- Filtrado previo en dispositivos con recursos limitados: usar el modelo como primera etapa de clasificacion (por ejemplo, detectar si una pregunta requiere busqueda web) antes de invocar un LLM mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecucion en Apple Neural Engine (ANE) de chips Apple; requiere iOS 18 / macOS 15 o superior.
- Huella en disco: 330 MB el ML program + 51 MB de embeddings (memory-mappable) + tokenizer y prompt; repositorio de 0,4 GB.
- Pesos int8: el modelo esta cuantizado a 8 bits, lo que reduce el consumo de memoria frente a fp16.
- No cabe ni esta pensado para GPU NVIDIA; es exclusivo de Core ML / ANE.
- Despliegue: Core ML (coremltools, tokenizers, numpy) con el runner de referencia `run_glide.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- La primera carga compila el modelo para el Neural Engine; las cargas posteriores son rapidas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.4B-ane (esta ficha) | 0,4B | 512 tokens | Clasificacion de opciones (sin generacion) | Fastino Community License | Core ML / ANE |
| fastino/GLiDE-0.4B (base) | 0,4B | no disponible | Clasificacion de opciones | Fastino Community License | Hugging Face |
| Ettin-encoder-400m | 0,4B | no disponible | Encoder de texto (embeddings/clasificacion) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No genera texto: solo devuelve probabilidades sobre opciones; no es apto para tareas generativas.
- Conversion no oficial: el autor indica explicitamente que es una conversion no oficial del modelo base, por lo que puede no estar validada por Fastino.
- Licencia con umbral de ingresos: uso comercial gratuito solo hasta 10M USD de ingresos anuales; por encima se requiere acuerdo con Fastino. La atribucion "Built with Fastino GLiDE" es obligatoria en uso comercial.
- Dependencia de plataforma: requiere Core ML y Apple Neural Engine (iOS 18 / macOS 15); no se ejecuta en Linux ni en GPU NVIDIA.
- Contexto limitado a 512 tokens; prompts mas largos deben truncarse o dividirse en varias preguntas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede asignar probabilidades erroneas a opciones mal definidas; la calidad depende de la formulacion de las opciones.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Caveat de produccion: cada pregunta es una llamada independiente; no hay estado conversacional ni multi-turno nativo.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/GLiDE-0.4B-ane
- Modelo base: https://huggingface.co/fastino/GLiDE-0.4B
- Licencia: LICENSE (incluido en el repositorio)
- Repositorio de referencia: run_glide.py (incluido en el repositorio)
