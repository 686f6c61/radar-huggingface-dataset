# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4000.5052 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct especializado en actuar como agente en el entorno WebShop, un benchmark de compra online simulada donde el modelo debe navegar un catalogo, seleccionar productos y completar objetivos sinteticos. Lo desarrolla el usuario de Hugging Face patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones autogeneradas a partir de los resultados reales de acciones alternativas del modelo base.

El modelo parte de la arquitectura Llama 3.2 (transformer decoder-only de 3.606.752.256 parametros) y se entrena con supervisión completa en bf16 sobre 20.207 filas: 15.678 filas expertas del dataset osunlp/early-experience y 4.529 filas de reflexion generadas por Qwen3.8-27B. El checkpoint publicado corresponde a la actualizacion 4.000 de una programacion de 5.052 (0,79 epocas), por lo que no es el modelo final de la schedule.

Es relevante como ejemplo reproducible de ajuste de agentes en entornos interactivos con modelos pequenos: demuestra que un modelo de 3B puede alcanzar una tasa de exito del 38,7% en WebShop cuando se le entrena con reflexiones destiladas de un modelo mayor y se le evalua en el protocolo de validacion de verl-agent. Su utilidad practica esta acotada al entorno WebShop y a la investigacion sobre agentes, no al uso general como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento; contexto nativo de Llama 3.2 no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parametros) de Llama-3.2-3B-Instruct, un transformer decoder-only con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. El entrenamiento se realizo con LlamaFactory en bf16 con gradient checkpointing, sobre 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos. Se uso el optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y batch de 4 filas por actualizacion (una por GPU) con longitud maxima de 4.096 tokens. La perdida se calcula en cada turno del asistente, de modo que en filas multiturno cada respuesta es objetivo de entrenamiento.

Los datos combinan 15.678 filas expertas procedentes de las demostraciones humanas del dataset osunlp/early-experience (carpeta webshop/) con 4.529 filas de reflexion escritas por Qwen3.8-27B a partir de resultados reales de acciones alternativas ejecutadas por el modelo base en el entorno. Cada reflexion se genero con el prompt de la seccion 4.3 del paper, con el modo de razonamiento desactivado, y se conservo solo si era completa, evitaba las palabras prohibidas del release y llevaba al modelo base a la accion experta; se tomo la primera valida y se descarto el estado si ninguna lo era. El checkpoint publicado corresponde a la actualizacion 4.000 de 5.052, equivalente a 0,79 epocas sobre las 20.207 filas; se guardaron checkpoints cada 500 actualizaciones y el ultimo, y solo se publican los pesos, sin estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas de agente (seleccion de acciones, busqueda en catalogo, navegacion de paginas).
- Ejecucion de politicas de agente multi-paso en el entorno WebShop: observa el estado, emite una accion y recibe recompensa del entorno.
- Formato de interaccion multiturno heredado de Llama-3.2-3B-Instruct, con perdida en cada turno del asistente.
- Capacidad de seguir instrucciones y objetivos sinteticos definidos por el entorno de evaluacion.
- Soporte de tool calling / function calling: no disponible de forma especifica para este ajuste (el modelo base lo soporta, pero no se documenta en esta ficha).
- Capacidades multilingues: no disponibles de forma especifica; se heredan las del modelo base sin evaluacion.
- Capacidades especiales (vision, audio, modo de razonamiento explicito): no disponibles en este ajuste.

## Casos de uso

- Investigacion sobre aprendizaje de agentes con "early experience": el modelo sirve como punto de partida reproducible para estudiar como las reflexiones destiladas de un modelo mayor (Qwen3.8-27B) mejoran la politica de un modelo pequeno en un entorno interactivo.
- Evaluacion comparativa en WebShop: util para replicar el protocolo de verl-agent (256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0) y comparar variantes de datos o de schedule.
- Baseline de agentes en entornos de compra simulada: permite medir la brecha entre un modelo de 3B ajustado y modelos mayores en tareas de navegacion y seleccion de productos.
- Generacion de datos de reflexion: el modelo puede emplearse para producir trayectorias y acciones alternativas que luego se filtren y reutilicen en nuevos ciclos de entrenamiento, siguiendo la metodologia del paper.
- Estudio de sensibilidad al checkpoint: al publicarse solo el paso 4.000 de 5.052, es util para analizar como evoluciona la tasa de exito a lo largo del entrenamiento y si el checkpoint intermedio es preferible al final.
- Prototipado de pipelines de ajuste con LlamaFactory y DeepSpeed ZeRO-2: el repositorio documenta hiperparametros concretos (lr 1e-05, batch 4, longitud 4.096, semilla 0) que sirven de referencia para reproducir el entrenamiento en 4 x A100 40GB.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| WebShop (protocolo verl-agent) | Tasa de exito | 38,7% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas de proposito general para este ajuste. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (3.606.752.256 parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,6 GB de pesos; en 4 bits, alrededor de 1,8 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100 40GB (usada en entrenamiento), H100, L40S o RTX 4090 para inferencia; el modelo cabe en GPUs de consumo con 12 GB o mas en bf16 y con 8 GB en cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y similares con 12-24 GB; en tarjetas de 8 GB requiere cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque el repositorio solo publica safetensors y no incluye conversiones GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4000.5052 | 3.606.752.256 | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 32 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.210.000.000 aprox. | 128.000 (nativo) | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de referencia (p. ej. los del paper Early Experience) | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

La comparacion con el modelo base es la mas directa: el ajuste sacrifica parte de la capacidad general de Llama-3.2-3B-Instruct para especializarse en WebShop, y no se documentan resultados del base en este benchmark dentro de la informacion disponible. No se dispone de datos de otros ajustes comparables de la misma familia en el repositorio.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para el entorno WebShop y no debe usarse como asistente general sin una evaluacion previa.
- Checkpoint intermedio: los pesos publicados corresponden a la actualizacion 4.000 de 5.052 (0,79 epocas); el modelo final de la schedule no se ha publicado y podria tener un rendimiento distinto.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test, por lo que la tasa de 38,7% es una cota superior.
- Desajuste entre entrenamiento y test: las filas de entrenamiento provienen de demostraciones humanas sobre el catalogo completo, mientras que el test usa objetivos sinteticos sobre un catalogo de 1.000 productos.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones o justificaciones plausibles pero incorrectas dentro del entorno; el filtrado de reflexiones reduce pero no elimina este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo; se heredan los del modelo base y los del corpus de demostraciones humanas de WebShop.
- Idiomas: no se documenta soporte ni evaluacion multilingue especifica para este ajuste.
- Licencia: se rige por la licencia llama3.2 de Meta, que impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de cualquier despliegue en produccion.
- Sin estado del optimizador: solo se publican los pesos, por lo que no es posible reanudar el entrenamiento desde este checkpoint sin reconstruir el estado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4_ILSR.4000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de la metodologia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Entorno de evaluacion verl-agent: no disponible en la informacion proporcionada
- Repositorio de LlamaFactory: no disponible en la informacion proporcionada
