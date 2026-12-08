# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo3300-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo3300-lora es un adaptador LoRA desarrollado por uygarkurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador especializa un modelo de lenguaje pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas son irrelevantes. Se entrena en dos fases: primero un ajuste supervisado (SFT) de 5.600 actualizaciones y despues un refinamiento con Group Relative Policy Optimization (GRPO) de 3.300 actualizaciones, todo sobre el dataset uygarkurt/xlam-tool-calling-mixed.

El modelo resuelve un problema concreto: que un SLM de 0,5B pueda emitir llamadas a funciones con formato correcto y, ademas, decida no invocar ninguna herramienta cuando ninguna encaja con la peticion. Es relevante porque demuestra que es posible especializar un modelo diminuto en una tarea de agentes con un coste de entrenamiento de 2,7 horas en una GPU de consumo, segun el paper asociado "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU".

La arquitectura subyacente es la del transformer decoder-only de Qwen2.5-0.5B-Instruct, con 0,5B parametros y una ventana de contexto de 32.768 tokens (segun las especificaciones publicas de la familia Qwen2.5). El adaptador se distribuye como pesos PEFT/LoRA en safetensors y esta pensado para cargarse sobre el modelo base original, sin necesidad de un adaptador SFT intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct; no especificada en la model card del adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estandar de la familia Qwen2.5) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA/PEFT) |
| Libreria | peft, transformers |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |
| Tamano del repositorio | 0.0 GB (solo pesos del adaptador) |
| Descargas | 40 |
| Fecha de creacion | 2026-10-25 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo en dos etapas encadenadas. La primera consistio en 5.600 actualizaciones de SFT (0,9 horas) sobre el dataset mixto de tool calling. La segunda continuo el adaptador SFT con 3.300 actualizaciones de GRPO (1,8 horas), una variante de RL que optimiza recompensas relativas dentro de grupos de respuestas generadas. El tiempo total del bucle de entrenamiento fue de 2,7 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion principal no es arquitectonica sino metodologica: el uso de GRPO para reforzar dos comportamientos simultaneos, la precision del formato de llamada a herramienta (exact tool-call accuracy) y la abstencion ante herramientas irrelevantes. El adaptador SFT inicial se reutiliza como punto de partida, de modo que el repositorio final contiene un unico adaptador que integra ambas fases y no requiere cargar el SFT por separado. El dataset mezcla ejemplos de tool calling con casos de relevancia e irrelevancia, lo que explica que las metricas de relevancia se mantengan estables mientras las de irrelevancia mejoran con GRPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones con nombre y argumentos, medido con exact tool-call accuracy (xLAM ETC) y function-name accuracy (xLAM FNA).
- Abstencion selectiva: capacidad de no invocar ninguna herramienta cuando las ofrecidas no son relevantes para la peticion (subconjunto Irrelevance).
- Razonamiento basico y matematicas a nivel de modelo pequeno (MMLU 38,89%, MATH-500 16,40%).
- Seguimiento de instrucciones con formato estricto (IFEval prompt-level strict accuracy 31,42%).
- Function calling de un solo turno segun los subconjuntos de BFCL-v3 evaluados (57,12%).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo thinking explicito ni soporte de agentes multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador puede decidir que funcion invocar entre un conjunto ofrecido y abstenerse si ninguna encaja, lo que lo hace util como primera capa de un sistema de agentes en dispositivos con recursos limitados.
- Clasificacion y extraccion de parametros en pipelines de automatizacion: dado un esquema de funciones, el modelo genera la llamada con argumentos estructurados, aprovechando la exactitud de nombre de funcion del 97,38% en xLAM FNA.
- Filtro de relevancia previo a un LLM mayor: usar el modelo de 0,5B para descartar peticiones que no requieren herramientas y derivar solo las relevantes a un modelo superior, reduciendo coste por token.
- Prototipado rapido de agentes en GPU de consumo: con 2,7 horas de entrenamiento documentadas en una GPU consumer, sirve como base para experimentos de post-entrenamiento con GRPO sobre tareas de tool calling.
- Educacion e investigacion en post-entrenamiento: el par SFT + GRPO y las metricas publicadas permiten reproducir y comparar tecnicas de RL sobre SLMs.
- Asistentes de linea de comandos o IDE con invocacion de funciones locales: el modelo puede mapear una peticion en ingles a una llamada de herramienta concreta con latencia baja por su tamano reducido.
- Evaluacion de abstencion en produccion: util para medir y mejorar la tasa de falsos positivos en sistemas que no deben invocar herramientas ante consultas fuera de dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las puntuaciones son porcentajes. La primera fila es el adaptador SFT usado para inicializar GRPO; la segunda es el adaptador final SFT + GRPO.

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT starting adapter | SFT 5.600 | 39,42% | 18,00% | 31,24% | 77,61% | 97,46% | 53,04% | 83,33% | 49,46% | 0,9 |
| SFT + GRPO (este adaptador) | GRPO 3.300 | 38,89% | 16,40% | 31,42% | 79,23% | 97,38% | 57,12% | 83,33% | 53,83% | 2,7 |

Notas de la model card: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, calculados sobre el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos seleccionados de relevancia. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base de 0,5B en precision completa (fp16) ocupa aproximadamente 1 GB de pesos; en cuantizacion de 4 bits se situa por debajo de 0,5 GB. El adaptador LoRA anade una cantidad marginal de memoria. Estas cifras son estimaciones a partir del tamano del modelo base, no datos publicados en la model card.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes de alta concurrencia.
- Cabe holgadamente en GPU de consumo, incluso en GPUs integradas o CPU con llama.cpp si se convierte el modelo fusionado a GGUF.
- Opciones de despliegue: transformers + peft para cargar el adaptador, vLLM o TGI tras fusionar el adaptador con el modelo base, llama.cpp/Ollama tras conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera latencia de decenas de milisegundos por token en GPU consumer, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA SFT+GRPO) | 0,5B | 32.768 (heredado del base) | Especializado; xLAM ETC 79,23%, BFCL 57,12% | no disponible | Hugging Face (40 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Generico, sin especializacion | Apache 2.0 (segun la familia Qwen2.5) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | 32.768 | SFT solo; xLAM ETC 77,61%, BFCL 53,04% | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas externas no esta disponible.

## Limitaciones y advertencias

- Modelo de 0,5B parametros: el rendimiento en conocimiento general y matematicas es bajo (MMLU 38,89%, MATH-500 16,40%), insuficiente para tareas de razonamiento complejo.
- IFEval de 31,42% indica seguimiento de instrucciones con formato estricto limitado; puede incumplir restricciones de formato en prompts largos o complejos.
- Tasa de acierto en abstencion (Irrelevance 53,83%) apenas supera el 50%, por lo que invocara herramientas ante peticiones irrelevantes en casi la mitad de los casos.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar al autor y a la licencia del modelo base (Qwen2.5-0.5B-Instruct se distribuye bajo Apache 2.0, pero el adaptador no declara licencia propia).
- Riesgo de alucinacion en nombres de funciones o argumentos fuera del esquema ofrecido, aunque la exactitud de nombre de funcion es alta (97,38%).
- Es un adaptador LoRA: requiere cargar el modelo base Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Entrenado sobre un dataset mixto propio (uygarkurt/xlam-tool-calling-mixed); puede sobreajustar al estilo de esquemas y herramientas de ese dataset.
- Sin garantias de robustez en produccion: 40 descargas y 0 likes indican validacion externa practicamente nula.
- No se documentan sesgos especificos, pero hereda los del modelo base y del dataset de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo3300-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento (Post-Training Lab): https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
