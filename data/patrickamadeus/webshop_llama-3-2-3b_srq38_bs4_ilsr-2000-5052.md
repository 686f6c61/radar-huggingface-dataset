# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.2000.5052

## Resumen

`webshop_Llama-3.2-3B_SRq38_bs4_ILSR.2000.5052` es un ajuste fino completo del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, especializado en la tarea de agente sobre el entorno WebShop (navegacion de un catalogo de productos y compra guiada por objetivos en lenguaje natural). Lo publica el usuario patrickamadeus en Hugging Face y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), combinando demostraciones expertas con reflexiones sinteticas generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas del modelo base.

Se trata de un checkpoint intermedio: corresponde a la actualizacion 2.000 de un calendario de 5.052 actualizaciones (0,40 epocas sobre 20.207 filas de entrenamiento), por lo que no es un modelo final sino una instantanea de un proceso de entrenamiento supervisado con LlamaFactory en 4 x A100 40GB. El interes es fundamentalmente de investigacion: es un artefacto reproducible de un pipeline de destilacion de experiencia para agentes, no un modelo de proposito general.

Con 3.606.752.256 parametros y una ventana de 4.096 tokens usada durante el entrenamiento, hereda la arquitectura transformer densa de Llama 3.2 y la licencia Llama 3.2. Su utilidad practica esta acotada al benchmark WebShop y a la experimentacion con tecnicas de aprendizaje por experiencia temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2), ajuste fino completo del modelo instructivo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Llama 3.2-3B no indicado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer denso autorregresivo con atencion causal estandar, y se somete a un ajuste fino completo (todos los parametros) en bf16 con gradient checkpointing mediante LlamaFactory. El entrenamiento se ejecuto en 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-05 con calendario coseno y 3% de warmup, semilla 0, batch de 4 filas por actualizacion (una por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente, de modo que en filas multiturno cada respuesta es un objetivo.

Los datos combinan 15.678 filas expertas liberadas de `osunlp/early-experience` (demostraciones humanas en WebShop) con 4.529 filas de reflexion generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas propuestas por el modelo base. Cada reflexion se filtro por completitud, ausencia de palabras prohibidas del release y utilidad para conducir al modelo base hacia la accion experta; se conservo la primera valida y se descarto el estado si ninguna lo era. El checkpoint publicado corresponde a la actualizacion 2.000 de 5.052 (0,40 epocas sobre 20.207 filas) y no incluye el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento en el contexto de la familia Llama 3.2-3B-Instruct, heredadas del modelo base.
- Ejecucion de tareas de agente en el entorno WebShop: busqueda de productos, navegacion por el catalogo, seleccion de opciones y finalizacion de la compra.
- Aprendizaje por experiencia temprana: el modelo ha visto reflexiones derivadas de la ejecucion real de acciones alternativas, lo que refuerza la seleccion de acciones en estados del entorno.
- Soporte de conversaciones multiturno con perdida supervisada en cada turno del asistente.
- Soporte de tool calling / function calling: no documentado especificamente en la model card; se asume el del modelo base, sin evaluacion.
- Capacidades multilingues: no evaluadas; dependen del modelo base.
- No se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el pipeline de "early experience" combinando demostraciones expertas y reflexiones sinteticas, y comparar checkpoints intermedios frente al modelo base en WebShop.
- Evaluacion de destilacion de experiencia: analizar como influyen las filas de reflexion generadas por un modelo mayor (Qwen3.8-27B) en la tasa de exito de un modelo de 3B sobre un entorno de 1.000 productos.
- Benchmark de agentes web: usar el checkpoint como linea base en experimentos con el entorno WebShop de verl-agent, con semillas 1000+, maximo 15 pasos, temperatura 0,4 y top-p 1,0.
- Estudio de checkpoints intermedios: comparar la actualizacion 2.000 con las de 500, 1.000, 1.500 y la final para trazar curvas de aprendizaje y sobreajuste.
- Generacion de datos sinteticos de agente: emplear las trayectorias del modelo como material para filtrar reflexiones o para aumentar el conjunto de entrenamiento en entornos de compra.
- Prototipado de asistentes de compra en laboratorio: experimentar con flujos de busqueda y seleccion de productos en un catalogo controlado antes de trasladar el enfoque a un entorno real.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, semillas 1000+, 1.000 productos, max. 15 pasos, temp. 0,4, top-p 1,0) | Tasa de exito | 14,8% en el checkpoint de la actualizacion 2.000 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de comparativas con otros modelos. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7-8 GB solo para pesos (3,6B parametros), mas cache KV y overhead; en la practica, 10-12 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, alrededor de 2-3 GB (no se publican variantes cuantizadas, habria que generarlas).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o serving a gran escala; para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB), L40S o A10G son suficientes en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; tambien transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.2000.5052 | 3,6B | 4.096 (entrenamiento) | Agente WebShop (early experience) | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop del release osunlp/early-experience | no disponible | no disponible | Agente WebShop | no disponible | Hugging Face (osunlp) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 2.000 de 5.052; no es el modelo final del entrenamiento y su rendimiento puede no representar el del checkpoint completo.
- Tasa de exito baja: 14,8% en WebShop, lejos de un agente de produccion; util solo como linea base de investigacion.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test, por lo que la cifra reportada esta sesgada al alza.
- Desajuste entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que el test emplea objetivos sinteticos sobre un catalogo de 1.000 productos.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2-3B-Instruct, sin evaluacion especifica.
- Riesgo de alucinacion: presente en cualquier modelo de 3B; en WebShop puede traducirse en acciones invalidas o compras incorrectas.
- Limitaciones de contexto e idioma: el entrenamiento usa 4.096 tokens y no se evalua el comportamiento multilingue.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue.
- No incluye estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin reconstruirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.2000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset original: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
