# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.5000.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.5000.5474 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo esta especializado en actuar como agente dentro del entorno WebShop, un benchmark de compra online simulada en el que el agente debe navegar por un catalogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. El entrenamiento sigue la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y combina filas expertas del dataset osunlp/early-experience con filas de auto-reflexion generadas por el propio modelo.

Se trata de un checkpoint intermedio: los pesos corresponden a la actualizacion 5.000 de un calendario de 5.474 actualizaciones, lo que equivale a 0,91 epochs sobre 21.894 filas de entrenamiento. El autor reporta una tasa de exito del 38,7% en su conjunto de test de 256 episodios. El modelo no esta pensado como asistente general, sino como artefacto de investigacion para estudiar el aprendizaje de agentes en entornos interactivos con retroalimentacion escasa.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de ajuste fino de Llama 3.2 3B para tareas agenciales; por otro, ilustra las practicas y limitaciones tipicas de los modelos de investigacion publicados en Hugging Face con documentacion minima, sin benchmarks estandar y con un conjunto de evaluacion reducido y potencialmente optimista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base soporta 128.000) |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en bf16); compatible con cuantizacion estandar de llama.cpp/vLLM por derivar de Llama 3.2 |
| Idiomas soportados | no disponible (el modelo base soporta 8 idiomas oficiales; el ajuste fino se realizo sobre datos en ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, full parameters, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |
| Batch | 4 filas por update (1 por GPU) |
| Checkpoint | update 5.000 de 5.474 (0,91 epochs) |
| Descargas | 27 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros con atencion por cabezas agrupadas (GQA) y RoPE. El ajuste fino es completo (no LoRA ni QLoRA): se actualizan todos los parametros en bf16 con checkpointing de gradientes, usando LlamaFactory como framework y DeepSpeed ZeRO-2 sobre 4 GPUs A100 de 40 GB. La tasa de aprendizaje es 1e-05 con schedule coseno y un 3% de warmup, batch efectivo de 4 filas por actualizacion y longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que todas las respuestas del agente son objetivos de entrenamiento.

Los datos proceden del dataset osunlp/early-experience, en su particion `webshop/`: 15.678 filas expertas (demostraciones humanas) y 6.216 filas de auto-reflexion generadas por el propio modelo, sumando 21.894 filas. La metodologia "Early Experience" consiste en que el agente aprenda de su propia experiencia temprana combinada con demostraciones expertas, lo que en este caso se traduce en mezclar las reflexiones del modelo con las trayectorias humanas. El checkpoint publicado corresponde a la actualizacion 5.000 de 5.474, es decir, el modelo no ha completado el calendario de entrenamiento (0,91 epochs). El autor indica que se probaron checkpoints cada 500 actualizaciones y el ultimo, aunque no se aportan las curvas de evaluacion.

## Capacidades

- Generacion de texto y razonamiento multi-turno en el contexto de tareas de compra online simulada (WebShop).
- Navegacion de un catalogo de productos: busqueda por palabras clave, seleccion de resultados y ejecucion de acciones de compra.
- Seguimiento de objetivos expresados en lenguaje natural dentro del entorno WebShop.
- Auto-reflexion: el modelo fue entrenado con filas de reflexion propias, por lo que puede generar razonamientos sobre sus acciones previas.
- Soporte de tool calling / function calling: heredado del modelo base Llama 3.2 Instruct, aunque no se documenta su uso especifico en este ajuste.
- Capacidades multilingues: no documentadas para este checkpoint; el modelo base soporta 8 idiomas, pero el ajuste se realizo sobre datos en ingles.
- No se documenta vision, audio ni modo de razonamiento explicito (thinking mode) especifico para este checkpoint.

## Casos de uso

- Investigacion en aprendizaje de agentes: el modelo sirve como referencia reproducible para estudiar la metodologia Early Experience, comparando el efecto de mezclar filas expertas con auto-reflexiones en la tasa de exito de un agente WebShop.
- Evaluacion de agentes en entornos simulados: se puede integrar en el pipeline de evaluacion de verl-agent para medir la tasa de exito en episodios de hasta 15 pasos sobre el catalogo de 1.000 productos.
- Baseline para ajustes finos posteriores: al ser un checkpoint intermedio de un modelo pequeno, es util como punto de partida para experimentar con otras mezclas de datos o schedules de entrenamiento.
- Estudio de la brecha entre demostraciones humanas y auto-reflexion: permite analizar como influye la proporcion de filas de reflexion (6.216 de 21.894) en el comportamiento final del agente.
- Prototipado de agentes de compra: en un entorno controlado y con datos sinteticos, sirve para validar arquitecturas de agente antes de pasar a catalogos reales.
- Docencia y divulgacion: ejemplo didactico de full fine-tune de un modelo de 3B con DeepSpeed ZeRO-2 en 4 GPUs, con hiperparametros y datos documentados.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| Tasa de exito (success rate) | 38,7% | 256 episodios, seeds 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |
| Epochs completadas | 0,91 | 5.000 de 5.474 actualizaciones sobre 21.894 filas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista. Ademas, los objetivos de test son sinteticos y generados por verl-agent sobre un catalogo de 1.000 productos, mientras que los datos de entrenamiento provienen de demostraciones humanas sobre el catalogo completo, lo que introduce un desajuste de distribucion.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluacion a gran escala; para inferencia, RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) son suficientes en bf16 o cuantizado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16, y en tarjetas con 6-8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al derivar de Llama 3.2, es compatible con las herramientas estandar del ecosistema.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.5000.5474 | 3,6B | 4.096 (entrenamiento) | 38,7% (test propio, 256 episodios) | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128.000 | no disponible para WebShop | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia early-experience (osunlp) | variable | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |

No se dispone de datos publicados de otros checkpoints de la misma receta (por ejemplo, el run original de una sola GPU mencionado en la model card) ni de modelos comparables con tasa de exito WebShop documentada en la informacion proporcionada. La comparacion con el modelo base no es posible en terminos de WebShop porque Llama-3.2-3B-Instruct no ha sido ajustado para esa tarea.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al update 5.000 de 5.474; el modelo no ha completado el calendario de entrenamiento.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se compararon sobre el mismo test, por lo que el 38,7% de tasa de exito esta sesgado al alza.
- Desajuste de distribucion: el test usa objetivos sinteticos de verl-agent sobre un catalogo de 1.000 productos, mientras que el entrenamiento usa demostraciones humanas sobre el catalogo completo.
- Especializacion estrecha: el modelo esta ajustado para WebShop y no se ha evaluado como asistente general; su rendimiento fuera de ese entorno es desconocido.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones o productos inexistentes en el catalogo; en un entorno de agente esto se traduce en episodios fallidos.
- Idiomas: el ajuste fino se realizo sobre datos en ingles; no se documenta el comportamiento en castellano ni en otros idiomas.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso comercial (incluida la clausula de 700 millones de usuarios mensuales) y obligaciones de atribucion; revisar antes de cualquier despliegue en produccion.
- Documentacion minima: no se publican curvas de evaluacion, ablaciones ni resultados de benchmarks estandar, lo que dificulta la reproducibilidad.
- Uso previsto: artefacto de investigacion; no se recomienda su uso en produccion sin una evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.5000.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper de la metodologia (Agent Learning via Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Framework de entrenamiento LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion verl-agent: https://github.com/volcengine/verl
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
