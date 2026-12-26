# user12814324/LFM3-1.7B-Hermes-Subagent-Finetune

## Resumen
LFM3-1.7B-Hermes-Subagent-Finetune es un ajuste fino experimental de LiquidAI/LFM3-1.7B, el modelo de lenguaje de 1,7B parametros de Liquid AI, especializado en llamadas a funciones, salidas estructuradas e interacciones de herramientas orientadas a agentes. Lo publica el usuario user12814324 en Hugging Face y sigue la estela de la serie Hermes de NousResearch, cuyo dataset de llamadas a funciones se utiliza como material de entrenamiento principal. La ficha se centra en un uso muy concreto: agentes pequenos que delegan tareas en subagentes, un patron frecuente en frameworks de automatizacion. A pesar de que solo tiene un ajuste LoRA supervisado y ningun benchmark estandar publicado, el modelo ha recibido 1877 descargas en pocos dias, una cifra por encima de lo habitual en fine-tunes tan recientes. Los pesos estan disponibles en safetensors y GGUF, lo que facilita la inferencia local con llama.cpp o consumers similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer, no MoE, segun LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.7B (indicado en model card y base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en tag y repo); safetensors sin cuantizar |
| Idiomas soportados | no disponible (no especificados en la model card) |
| Licencia | Other – LFM Open License v1.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | LiquidAI/LFM3-1.7B |
| Dataset de entrenamiento | NousResearch/hermes-function-calling-v1 |
| Hardware de entrenamiento | Intel Arc B580 (12 GB VRAM) |
| Tamano del repo | 12.6 GB |

## Arquitectura y entrenamiento
El modelo parte de LFM3-1.7B de Liquid AI, un transformer causal compacto de 1.7B parametros pensado para despliegue en dispositivos con recursos modestos. El ajuste se realizo con LoRA supervisado (SFT) sobre el dataset NousResearch/hermes-function-calling-v1, conectado a traves del campo `datasets` de la model card y del tag correspondiente en Hugging Face. A esa base se suman "mas de 1000 ejemplos generados sinteticamente" centrados en interacciones de subagentes y en una pequeña mejora logica descrita por el autor, sin que se detallen los hiperparametros de LoRA, la duracion total del entrenamiento ni la composicion exacta del dataset sintetico. No se menciona RLHF ni DPO. La model card avisa explicitamente de que el modelo "no ha sido evaluado exhaustivamente" y lo clasifica como experimental.

## Capacidades
- Generacion de texto general y secuencias conversacionales multi-turno.
- Seleccion de herramientas y llamadas a funciones a partir de esquemas JSON.
- Salida estructurada para integraciones con APIs OpenAI-compatibles.
- Interacciones de herramientas en varios pasos y delegacion a subagentes.
- Posible "thinking mode" de alto razonamiento, mencionado en las observaciones del autor (el termino aparece en la model card).
- Compatible con frameworks y despliegues como Hermes Agent y llama.cpp.
- Idiomas adicionales no especificados, incluido el espanol, no verificados por el autor.

## Casos de uso
- Orquestacion de subagentes en frameworks de agentes: el modelo actua como "subagente" que recibe una tarea y decide si invoca herramientas o devuelve un control a un agente principal, aprovechando el entrenamiento con ejemplos sinteticos de este patron.
- Automatizacion de llamadas a funciones en backends locales: al estar en formato GGUF y exponer una API OpenAI-compatible via llama.cpp, encaja en servicios internos o demos donde hay que minimizar el coste por inferencia.
- Prototipado rapido de asistentes conversacionales con herramientas: carga en una sola GPU consumer (por ejemplo, Intel Arc B580 o RTX 3060/4060) y permite iterar sobre esquemas de funciones sin depender de APIs remotas.
- Pruebas de sistemas de agentes en informatica de borde: el tamano de 1.7B y la cuantizacion GGUF soportan despliegues en equipos con 4-8 GB de VRAM y sin conexion a internet.
- Evaluacion comparativa de subagentes frente al base: util como punto de partida para investigar si un ajuste especifico reduce latencia o mejora la fiabilidad en tareas de tool calling (ver observacion del autor sobre latencia preliminar).
- Generacion de salidas estructuradas en pipelines internos de datos: el modelo puede rellenar JSON con esquemas fijos o transformar texto en llamadas de funcion, aunque con la cautela de que la precision general no esta verificada con BFCL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, BFCL ni otros similares) en la informacion disponible. La unica referencia empirica recogida en la model card es una comparacion informal del autor, con "High Thinking" activado, sobre una tarea sencilla basada en herramientas:

| Experimentos informales | Valor |
|---|---|
| Latencia, fine-tuned model | ~5 s |
| Latencia, modelo original | ~15 s |
| Resultado de la tarea | exitoso en ambos casos |

El propio autor advierte de que esta medida no constituye un benchmark controlado y no demuestra una mejora general de rendimiento.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra oficial; por tamano de 1.7B, la inferencia en precision fp16 ronda los 3-4 GB, en 8-bit unos 2 GB y en cuantizaciones GGUF Q4 alrededor de 1-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: para entrenamiento, Intel Arc B580 (12 GB VRAM), segun la model card; para inferencia, cualquier GPU consumer con al menos 4 GB (RTX 3060, RTX 4060, GTX 1660 Super en cuantizacion Q4).
- Cabe en GPU consumer, incluso en integradas recientes; el formato GGUF reduce el consumo notablemente.
- Opciones de despliegue: llama.cpp (el propio autor lo verifica mediante su API OpenAI-compatible), Hermes Agent, servidores transformers con el codigo custom del modelo. vLLM y TGI no estan explicitamente soportados por el autor, aunque podrian funcionar si el codigo custom de LFM3 se porta correctamente.
- Latencia y throughput: el author reporta ~5 s para una tarea sencilla con fine-tuned frente a ~15 s del base, en una prueba informal y no controlada; no hay datos de throughput ni de latencia en otros escenarios.

## Comparativa con modelos similares
No se dispone de comparativas controladas publicadas. La siguiente tabla recoge unicamente atributos objetivos disponibles de la familia base y del modelo, y prefiere "no disponible" a estimaciones inventadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Capacidad especial |
|---|---|---|---|---|---|
| LFM3-1.7B-Hermes-Subagent-Finetune (este) | 1.7B | no disponible | Other – LFM v1.0 | safetensors, GGUF | Fine-tune en tool calling y subagentes |
| LiquidAI/LFM3-1.7B (base) | 1.7B | no disponible | Other – LFM v1.0 | safetensors | Tool calling general sin fine-tune |
| NousResearch/Hermes-* (otros Hermes) | no disponible | no disponible | no disponible | no disponible | familia Hermes de function calling |

La comparativa cualitativa que si se puede afirmar: frente al base, el fine-tune se orienta especificamente a subagentes, pero su calidad y robustez frente a otros Hermes pequenos no estan verificadas con BFCL ni con flujos reales extensos.

## Limitaciones y advertencias
- Modelo experimental: el propio autor indica que no ha sido evaluado de forma exhaustiva; accuracy general de tool calling, fiabilidad entre esquemas, flujos largos, delegacion a subagentes, resistencia a bucles y recuperacion de errores permanecen sin verificar.
- Alucinacion: al tratarse de un 1.7B ajustado con LoRA sobre ejemplos sinteticos, el riesgo de inventar argumentos de funciones o nombres de herramientas no esta medido y las salidas deben validarse con un esquema (p. ej. JSON Schema) antes de ejecutarse.
- La licencia LFM Open License v1.0 (modelo base) impone restricciones adicionales para uso comercial; conviene revisar el texto completo de la licencia antes de productos en produccion.
- La composicion del dataset sintetico no se publica; sesgos y cobertura de dominios y idiomas no estan documentados.
- "Thinking mode" alto: el autor menciona que la comparativa de latencia se hizo con High Thinking; el comportamiento con otros modos de razonamiento no esta descrito.
- No se han publicado resultados en benchmarks estandar (BFCL, MMLU, HumanEval, GSM8K); la unica metrica citada es una anecdota de ~5 s frente a ~15 s en una tarea sencilla.
- Antes de usar en produccion conviene validar el modelo con evaluaciones propias y un harness de llamadas a funciones con esquemas reales, y comparar frente al base LiquidAI/LFM3-1.7B.

## Enlaces
- Hugging Face: https://huggingface.co/user12814324/LFM3-1.7B-Hermes-Subagent-Finetune
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
