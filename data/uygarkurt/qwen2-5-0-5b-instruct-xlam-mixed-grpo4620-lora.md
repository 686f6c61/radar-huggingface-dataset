# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo4620-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo4620-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. Lo desarrolla Uygar Kurt como parte de su linea de trabajo "Post-Training Lab", y su objetivo concreto es mejorar la capacidad de tool calling estructurado en un modelo muy pequeno, incluyendo la habilidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta.

El entrenamiento se realizo con Group Relative Policy Optimization (GRPO) directamente sobre el modelo instructivo base, sin una fase previa de SFT, ejecutando 4.620 actualizaciones sobre el dataset mixto `uygarkurt/xlam-tool-calling-mixed`. La relevancia actual del modelo es metodologica: demuestra que es posible especializar un modelo de 0,5 mil millones de parametros en una tarea concreta con un coste computacional muy bajo (3,3 horas de entrenamiento en una GPU de consumo).

Arquitectonicamente hereda todo del Qwen2.5-0.5B-Instruct (transformer decoder-only denso), y el adaptador es un LoRA cargable con PEFT. No es un modelo autonomo: requiere cargar el adaptador sobre los pesos originales de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-0.5B-Instruct) + adaptador LoRA |
| Parametros totales | 0,5B (modelo base; parametros del adaptador no disponibles) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. El entrenamiento consiste en 4.620 actualizaciones de GRPO partiendo directamente del modelo instructivo, sin fase de supervised fine-tuning previa. El dataset empleado es `uygarkurt/xlam-tool-calling-mixed`, orientado a tool calling y a la abstencion ante herramientas irrelevantes. El tiempo de entrenamiento reportado es de 3,3 horas (solo bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa).

La innovacion principal es el uso de GRPO (el algoritmo de optimizacion por refuerzo con grupo relativo popularizado por DeepSeek) en un modelo de escala muy reducida y sobre una GPU de consumo, como documenta el paper asociado "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU". El objetivo del reward combina la correccion del tool call estructurado con la penalizacion de llamadas cuando ninguna herramienta es relevante. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de su nombre y proposito.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Tool calling estructurado: emision de llamadas a funciones con nombre y argumentos en formato estructurado.
- Abstencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando ninguna encaja con la consulta.
- Razonamiento basico y matematicas a nivel de modelo de 0,5B (ver benchmarks).
- Seguimiento de instrucciones basico (IFEval evaluado).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el modelo puede decidir que funcion invocar en un pipeline de agentes con presupuesto de computo minimo, gracias a su entrenamiento especifico en tool calling y abstencion.
- Filtrado de consultas en sistemas RAG con function calling: usar la capacidad de irrelevancia para descartar llamadas a herramientas cuando la pregunta del usuario no requiere acceso a datos externos.
- Prototipado rapido de asistentes con herramientas en entornos de desarrollo: al ser un adaptador de 0,5B, se puede desplegar en portatiles o GPUs de gama baja para iterar sobre disenos de esquemas de funciones.
- Clasificacion y extraccion de intenciones con salida estructurada: aprovechar el formato de tool call como mecanismo de salida JSON controlada en tareas de extraccion.
- Educacion e investigacion sobre RL: sirve como caso de estudio reproducible de GRPO aplicado a modelos pequenos con un coste de entrenamiento de horas.
- Despliegue en el borde o en dispositivos con poca memoria: un modelo de 0,5B cuantizado cabe en CPU y en GPUs integradas, adecuado para asistentes locales con llamadas a funciones simples.
- Evaluacion comparativa de tecnicas de post-entrenamiento: util como baseline para medir el efecto de GRPO frente a SFT en tareas de tool calling.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes). La primera fila es el modelo base Qwen2.5-0.5B-Instruct y la segunda el adaptador GRPO tras 4.620 actualizaciones.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04% | 15,80% | 26,80% | 63,84% | 90,03% | 50,28% | 77,78% | 66,93% |
| GRPO (este adaptador) | 41,81% | 15,40% | 25,51% | 69,13% | 92,26% | 50,24% | 77,78% | 74,60% |

Notas de la model card: xLAM ETC es exactitud exacta de tool call y xLAM FNA es exactitud del nombre de funcion, medidos sobre el holdout de solo llamadas (2.287 ejemplos evaluados, 700 omitidos). BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios del Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1650, e incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers + PEFT (carga del adaptador), llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF, y vLLM con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA GRPO) | 0,5B | no disponible | Especializado via GRPO | no disponible | LoRA safetensors |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Generico, sin especializar | Apache 2.0 (segun el modelo base de Qwen) | safetensors |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Generico | Apache 2.0 (segun Qwen) | safetensors |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible | Limitado | Apache 2.0 (segun HuggingFace) | safetensors |

La comparativa se limita a modelos de la misma escala; los datos de contexto y tool calling de los alternativos no se detallan aqui porque no forman parte de la informacion proporcionada. La ventaja diferencial de este adaptador es la mejora medida en exactitud de tool call (+5,29 puntos en xLAM ETC) y en deteccion de irrelevancia (+7,67 puntos), a costa de una ligera perdida en MMLU, MATH-500 e IFEval.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: debe cargarse sobre Qwen/Qwen2.5-0.5B-Instruct con PEFT; no funciona de forma independiente.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido. Conviene verificar la licencia del modelo base (Qwen2.5) y contactar con el autor.
- Solo declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Modelo de 0,5B: alta propension a alucinaciones en conocimiento factual, matematicas complejas y razonamiento multi-paso. Los benchmarks lo confirman (MATH-500 en torno al 15%).
- El entrenamiento GRPO degrada ligeramente MMLU, MATH-500 e IFEval respecto al base; no es un modelo para tareas generales, sino especializado en tool calling.
- Los benchmarks son agregados propios del autor con scripts personalizados; no son directamente comparables con evaluaciones estandar de terceros.
- No se documentan sesgos especificos, pero al derivar de Qwen2.5 hereda los sesgos del corpus de entrenamiento original.
- El dataset de entrenamiento es mixto y de autoria propia; no se detalla su composicion, lo que limita la reproducibilidad.
- El repositorio tiene 40 descargas y 0 likes, y el paper asociado esta publicado como preprint en Research Square (DOI 10.21203/rs.3.rs-11540864/v1), sin constancia de revision por pares en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-grpo4620-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
