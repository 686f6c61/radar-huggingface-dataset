# YF0808/ActView-Qwen3-8B-CWQ

## Resumen

ActView-Qwen3-8B-CWQ es un adaptador LoRA de rango 96 entrenado sobre Qwen3-8B para la tarea de question answering sobre grafos de conocimiento (knowledge graph QA), concretamente sobre el benchmark ComplexWebQuestions (CWQ). Lo publica Yifeng Chen (usuario YF0808) como checkpoint de investigacion asociado al articulo "ActView: Policy-Controlled Evidence Exposure for Knowledge Graph Agents" (AAAI 2027). El adaptador ensena al agente a decidir que evidencia solicitar y, a continuacion, usar esa evidencia para consultar un grafo de conocimiento externo.

El modelo no es un LLM autonomo: es un delta LoRA que debe combinarse con el tokenizer y los pesos base de Qwen3-8B y ejecutarse dentro del runtime ActView, que orquesta las acciones sobre un grafo Freebase alojado en Virtuoso. El repositorio ocupa aproximadamente 1,0 GB y contiene unicamente los parametros entrenables (rank 96, alpha 384), no los pesos completos del modelo base.

Su relevancia es fundamentalmente investigadora: documenta un enfoque de exposicion controlada de evidencia para agentes sobre grafos de conocimiento, con un pipeline reproducible (evaluacion mediante `./actview eval CWQ`) y un conjunto de entrenamiento derivado del split completo de CWQ (26.167 preguntas aceptadas y 519.119 etiquetas de siguiente accion). No esta pensado para uso conversacional generico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; rango 96, alpha 384 |
| Parametros totales | No disponible (adaptador de ~1,0 GB; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3-8B |
| Libreria | peft |
| Pipeline | question-answering |
| SHA-256 del adaptador | `2a7b29209cfdee08ee88138baeff20bdfadfd2f5f1f04ec6350c2020ee5f98e4` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. La contribucion especifica de ActView es un modulo LoRA de rango 96 con alpha 384 entrenado para predecir "siguientes acciones" en un bucle de agente: el modelo aprende a seleccionar que evidencia pedir y a formular consultas sobre el grafo de conocimiento. La receta supervisada utilizo 26.167 preguntas aceptadas y 519.119 etiquetas de siguiente accion extraidas del split de entrenamiento completo de ComplexWebQuestions, con un historial detallado de dos acciones.

El entrenamiento no incluye RLHF ni DPO segun la informacion disponible; es supervision directa sobre etiquetas de accion. Un caveat importante que el propio autor senala: las instrucciones de inferencia del runtime publico difieren de los prompts originales de entrenamiento, por lo que recomienda evaluar el adaptador en un split reservado antes de comparar con los resultados del articulo. El agente depende de la informacion inicial del benchmark y de un grafo externo (Freebase en Virtuoso); no puede ejecutar acciones de grafo por si solo en una sesion de chat generica.

## Capacidades

- Razonamiento de tipo agente para question answering sobre grafos de conocimiento: decide que evidencia solicitar y como consultarla.
- Seleccion de relaciones y formulacion de consultas sobre Freebase mediante el runtime ActView.
- Razonamiento multi-paso con historial de acciones (configuracion de dos acciones detalladas en el entrenamiento).
- Soporte de tool calling / function calling: si, en el sentido de acciones de grafo orquestadas por el runtime ActView (no como function calling generico del modelo base).
- Capacidades multilingues: solo ingles.
- No dispone de vision, audio ni modo de razonamiento extendido especifico del adaptador.
- No es un modelo de chat generico: requiere el runtime y el grafo externo para funcionar.

## Casos de uso

- Evaluacion academica de agentes sobre grafos de conocimiento: reproducir el benchmark CWQ con `./actview eval CWQ --pretrained --sample-size 1` para comparar politicas de exposicion de evidencia frente al articulo original.
- Investigacion en politicas de seleccion de evidencia: usar el adaptador como linea base para estudiar como un LLM decide que informacion pedir antes de consultar un grafo.
- Desarrollo de pipelines de QA complejo sobre Freebase: integrar el adaptador en un sistema que traduzca preguntas multi-salto en consultas SPARQL sobre Virtuoso.
- Experimentos de ablacion de LoRA en tareas de agentes: el rango 96 y alpha 384 documentados permiten reproducir y variar la configuracion de adaptacion.
- Prototipado de asistentes de consulta estructurada: como componente de un sistema mayor que combine recuperacion en grafo con generacion de respuesta final.
- Docencia e investigacion en NLP: ejemplo reproducible de adaptacion PEFT para tareas de razonamiento multi-paso con dependencia de herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las puntuaciones del articulo corresponden a los experimentos originales y que este checkpoint actualizado debe evaluarse en un split reservado antes de establecer comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3-8B. En precision bf16, aproximadamente 16-18 GB; en cuantizacion 8 bits, ~9-10 GB; en 4 bits, ~5-6 GB. El adaptador anade ~1,0 GB de deltas.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 o inferiores con cuantizacion 4/8 bits.
- Cabe en GPU consumer: si, en RTX 4090 (bf16) y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: runtime ActView (obligatorio para las acciones de grafo) sobre el modelo base Qwen3-8B; el base puede servirse con vLLM, TGI o llama.cpp, pero el adaptador necesita el runtime ActView para la logica de agente.
- Requisito adicional: instancia de Freebase en Virtuoso para ejecutar las consultas del benchmark.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActView-Qwen3-8B-CWQ | LoRA r96 sobre 8B | No disponible | KG QA (CWQ) | Apache 2.0 | Hugging Face + runtime ActView |
| Qwen3-8B (base) | 8B | No disponible en esta ficha | LLM generico | Apache 2.0 | Hugging Face |
| Adaptadores LoRA para KGQA (p. ej. sobre Llama) | Variable | No disponible | KG QA | Variable | No disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: requiere Qwen3-8B, el runtime ActView y un grafo Freebase en Virtuoso.
- Las instrucciones de inferencia del runtime publico difieren de los prompts de entrenamiento; las comparaciones directas con el articulo pueden no ser validas sin reevaluar en un split reservado.
- Riesgo de eleccion incorrecta de relaciones y de respuestas incompletas, segun el propio autor.
- Solo ingles; no hay soporte multilingue documentado.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base y los del dataset CWQ.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el grafo, el benchmark y el modelo base tienen terminos propios y descargas separadas.
- No apto para uso conversacional generico ni para produccion sin validacion previa en datos propios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/YF0808/ActView-Qwen3-8B-CWQ
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Runtime ActView (GitHub): https://github.com/esen113/ActView
- Guia de instalacion: https://github.com/esen113/ActView/blob/main/docs/installation.md
- Preparacion de benchmark: https://github.com/esen113/ActView/blob/main/docs/synthesis.md#benchmark-inputs
- Benchmark ComplexWebQuestions: https://github.com/alontalmor/WebAsKB
