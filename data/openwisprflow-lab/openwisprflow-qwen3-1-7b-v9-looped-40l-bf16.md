# OpenWisprFlow-Lab/OpenWisprFlow-Qwen3-1.7B-v9-Looped-40L-BF16

## Resumen

OpenWisprFlow-Qwen3-1.7B-v9-Looped-40L-BF16 es un modelo de lenguaje especializado en la limpieza y normalizacion de transcripciones de voz a texto (ASR post-processing). Lo desarrolla el laboratorio independiente OpenWisprFlow-Lab y parte de Qwen3-1.7B de Alibaba, sobre el que se aplica una tecnica de transformer con recurrencia en profundidad (looped transformer): almacena 28 capas pero ejecuta 40 capas efectivas mediante un nucleo recurrente que se evalua dos veces.

El modelo resuelve un problema muy concreto: convertir transcripciones crudas de dictado (con muletillas, tartamudeos, autocorrecciones y errores foneticos del ASR) en texto limpio en la voz del hablante, sin resumir ni reformular. No es un modelo conversacional general, sino una herramienta quirurgica de post-procesado con un system prompt muy prescrito.

Es relevante ahora porque demuestra dos ideas tecnicas poco habituales en modelos pequenos: la recurrencia en profundidad como forma de ganar capacidad sin aumentar el numero de pesos, y el uso de LoRA especificos de una pasada para especializar el refinamiento sin degradar la primera pasada. Con 1.740.502.016 parametros en BF16 y licencia Apache-2.0, es desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer sobre Qwen3 (transformer decoder-only con nucleo recurrente); clase custom `LoopedQwen3ForCausalLM` |
| Parametros totales | 1.740.502.016 (~1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B; no se especifica) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16; no se listan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), con codigo custom incluido via `auto_map` y `trust_remote_code` |

## Arquitectura y entrenamiento

La arquitectura se divide en tres bloques: un prelude de 8 capas (0-7) que se ejecuta una vez para codificar los tokens ruidosos del ASR; un nucleo recurrente de 12 capas (8-19) con pesos compartidos que se ejecuta dos veces (pasada 1 de borrador de contexto y pasada 2 de refinamiento); y una coda de 8 capas (20-27) que decodifica el estado estabilizado. En total, 28 capas almacenadas y 40 capas efectivas en modo 2-pass, conmutable a 1-pass (28 capas efectivas) en tiempo de inferencia mediante `model.loop_block.active_loops`.

Tres mecanismos tecnicos destacan. Primero, la reinyeccion de ancla ortogonal con RMSNorm: antes de mezclar, se proyecta fuera la componente paralela de la salida del prelude respecto al estado oculto de la pasada 1, lo que mantiene acotadas las normas ocultas en transcripciones largas o repetitivas. Segundo, adaptadores LoRA especificos de la pasada 2 (rank=32) que solo se activan cuando `step > 0`, de modo que el refinamiento se especializa en eliminar arranques falsos, muletillas y errores foneticos sin perturbar la pasada 1. Tercero, una cache KV sincronizada por pasada (`SidePassCacheView`) que aisla la cache de la pasada 1 de la de la pasada 2 para que la generacion autorregresiva coincida con el forward sin cache (diferencia maxima de logits de ~0,25 en BF16).

Sobre el entrenamiento, la model card solo indica el dataset `OpenWisprFlow-Lab/owf-synth-v11` y el modelo base `Abhaykoul/OpenWisprFlow-Qwen3-1.7B-v8d-Looped-40L-BF16` (a su vez derivado de Qwen/Qwen3-1.7B). No se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Limpieza de transcripciones ASR: elimina muletillas, tartamudeos, arranques de frase tipo "So/And/Like" y palabras colgantes.
- Resolucion de autocorrecciones: ante marcas como "sorry", "I mean", "actually" o "no wait", conserva unicamente la correccion.
- Normalizacion de entidades y ubicaciones: en el ejemplo de la model card transforma "go to kormangla no wait indiranagar metro station" en la mencion correcta.
- Formateo de numeros, fechas, horas, dinero, unidades, correos, URLs y nombres de fichero tal como se teclearian.
- Puntuacion cuidadosa y estructuracion en listas (numeradas o con vinetas) y parrafos en dictados largos.
- Preservacion literal del contenido: mantiene palabras, jerga y tacos, y respeta el texto entre delimitadores especiales.
- Mecanismo de retractacion: si el hablante retira todo lo dicho, responde con la etiqueta `<withdrawn/>`.
- Modo thinking desactivable en la plantilla de chat (`enable_thinking=False`).
- Conmutacion de profundidad de computo en inferencia (1-pass rapido frente a 2-pass completo).
- No soporta vision, audio ni tool calling de forma nativa segun la informacion disponible; es un modelo de texto para post-procesado.

## Casos de uso

- Post-procesado de dictado en productos de voz a texto: el modelo recibe la transcripcion cruda del ASR y devuelve el texto que el hablante queria teclear, en su propia voz, sin resumir. Es su proposito principal y el system prompt de la model card esta disenado exactamente para ello.
- Limpieza de notas de reunion transcritas: con la ventana de contexto heredada de Qwen3, puede procesar actas largas eliminando muletillas y reparando cortes de frase, manteniendo todos los puntos tratados.
- Normalizacion de direcciones y toponimos en asistentes de navegacion: corrige errores foneticos del ASR en nombres de estaciones, calles o lugares, como muestra el ejemplo "kormangla / indiranagar".
- Generacion de correos y mensajes a partir de dictado: aplica formato de numeros, fechas, unidades y correos electronicos tal como se teclearian, con puntuacion y parrafos adecuados.
- Transcripcion de notas de voz para aplicaciones de mensajeria: elimina arranques falsos y tartamudeos manteniendo jerga y tono del hablante, lo que encaja en chats informales.
- Enriquecimiento de pipelines de subtitulado o documentacion tecnica dictada: formatea listas numeradas o con vinetas cuando el hablante anuncia un recuento u orden, y respeta identificadores entre delimitadores.
- Modo borrador rapido en produccion: con `active_loops = 1` (28 capas efectivas) se obtiene una primera version mas rapida para previsualizacion, y con `active_loops = 2` (40 capas) se refina antes de commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva documentada es la diferencia maxima de logits entre generacion con cache y sin cache en BF16 (~0,25), que valida la correccion de la cache sincronizada por pasada, no la calidad del modelo.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 3,5 GB solo para pesos (1,74B parametros x 2 bytes), mas cache KV y activaciones; en la practica conviene reservar 6-8 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,8-2 GB de pesos; en 4 bits, en torno a 1 GB. No se publican pesos cuantizados oficiales, por lo que habria que generarlos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, 4060, 4070, 4080, 4090) es suficiente en BF16; en entornos de servidor, A100, H100 o L40S ofrecen margen para lotes mayores.
- Cabe en GPU consumer: si, en BF16 con 8 GB o mas y en cuantizaciones menores con 4-6 GB.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la via nativa documentada. Al usar una clase custom (`LoopedQwen3ForCausalLM`) con `auto_map`, la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta garantizada ni documentada; requeriria portar la logica de bucle y la cache por pasada.
- Latencia y throughput: no disponibles. Cabe esperar que el modo 1-pass sea mas rapido que el 2-pass al ejecutar 28 capas efectivas frente a 40, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenWisprFlow-Qwen3-1.7B-v9-Looped-40L | ~1,7B (40 capas efectivas) | no disponible | Post-procesado ASR con recurrencia en profundidad | Apache-2.0 | Hugging Face, requiere `trust_remote_code` |
| Qwen/Qwen3-1.7B (base) | ~1,7B | no disponible en la informacion | LLM generalista | Apache-2.0 | Hugging Face, transformers estandar |
| Abhaykoul/OpenWisprFlow-Qwen3-1.7B-v8d-Looped-40L | ~1,7B | no disponible | Version anterior del mismo enfoque | Apache-2.0 (segun tag del base) | Hugging Face |

La comparacion con modelos de limpieza de ASR de otros autores no esta disponible en la informacion proporcionada. Frente a Qwen3-1.7B, la diferencia clave es la especializacion en una tarea concreta y la arquitectura looped, que anade capacidad efectiva sin aumentar los pesos almacenados.

## Limitaciones y advertencias

- Modelo de un solo idioma (ingles); no se garantiza comportamiento en castellano ni en otros idiomas.
- Disenado exclusivamente para limpieza de transcripciones; usarlo como asistente general o para responder preguntas puede producir resultados pobres o fuera de proposito. El propio system prompt prohibe responder al contenido.
- Riesgo de alucinacion y de "corregir de mas": al reparar errores foneticos puede alterar nombres propios o terminos tecnicos que no reconoce.
- Requiere `trust_remote_code=True` y ejecuta codigo custom del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- La cache KV por pasada y el bucle complican la integracion con motores de inferencia estandar (vLLM, llama.cpp, TGI); no hay soporte documentado.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni evaluacion de calidad, lo que limita la confianza para usos sensibles.
- El repositorio ocupa 13,9 GB, muy por encima de los ~3,5 GB de los pesos en BF16, probablemente por artefactos de entrenamiento; conviene revisar que ficheros se descargan.
- Sin descargas ni likes en el momento de la ficha (0/0) y creado en diciembre de 2026: ecosistema practicamente inexistente, sin validacion externa.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la falta de benchmarks y de auditoria del codigo custom traslada al integrador toda la responsabilidad de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenWisprFlow-Lab/OpenWisprFlow-Qwen3-1.7B-v9-Looped-40L-BF16
- Modelo base inmediato: https://huggingface.co/Abhaykoul/OpenWisprFlow-Qwen3-1.7B-v8d-Looped-40L-BF16
- Modelo base original: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenWisprFlow-Lab/owf-synth-v11
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
