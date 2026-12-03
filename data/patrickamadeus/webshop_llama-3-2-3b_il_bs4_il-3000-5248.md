# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.3000.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.3000.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un benchmark de compra electronica simulada donde el modelo debe navegar un catalogo, buscar productos y completar objetivos sinteticos mediante acciones interactivas. Lo desarrolla el usuario patrickamadeus y se enmarca en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), usando las filas expertas del dataset osunlp/early-experience.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 parametros reales segun los safetensors) y se entrena con supervisión completa en bf16 sobre 15.678 filas de demostraciones humanas, con una ventana maxima de 4.096 tokens. El checkpoint publicado corresponde a la actualizacion 3.000 de una planificacion de 5.248 (0,77 epocas), y reporta una tasa de exito del 21,5% en un conjunto de test de 256 episodios.

Su relevancia es acotada y experimental: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar como el ajuste fino supervisado sobre trayectorias expertas transfiere capacidades de agente a modelos pequenos. La licencia Llama 3.2 y el hecho de que solo se publiquen pesos (sin estado del optimizador) lo sitúan como material reproducible para laboratorio, no como candidato a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Llama 3.2 con 3B parametros, inicializado desde Llama-3.2-3B-Instruct y sometido a un ajuste fino completo (todos los parametros, no LoRA). El entrenamiento se realizo con LlamaFactory en bf16 con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelismo de datos. El optimizador fue paged AdamW de 8 bits con learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El batch fue de 4 filas por actualizacion (una por GPU) y la longitud maxima de 4.096 tokens.

Los datos son las filas expertas publicadas del dataset osunlp/early-experience (subconjunto webshop/), procedentes de demostraciones humanas sobre el catalogo completo de WebShop: 15.678 filas. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que cada respuesta es objetivo de entrenamiento. El checkpoint publicado corresponde a la actualizacion 3.000 de 5.248, es decir, 0,77 epocas. Como innovacion metodologica, el trabajo sigue el enfoque de "Agent Learning via Early Experience", que estudia la transferencia de experiencia temprana a comportamientos de agente; el autor no documenta tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino esta orientado a la tarea WebShop.
- Ejecucion de acciones de agente en un entorno textual de compra: busqueda de productos, navegacion de resultados y seleccion de articulos.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos, con decisiones condicionadas al estado del entorno.
- Seguimiento de objetivos sinteticos expresados en lenguaje natural (el goal del episodio).
- Capacidad multilingue: no disponible (el autor no documenta idiomas).
- Tool calling / function calling: no disponible como capacidad documentada; las acciones se emiten como parte de la interaccion del agente.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de "early experience" comparando este checkpoint con el modelo base para medir la ganancia de la imitacion sobre demostraciones expertas.
- Baseline de WebShop: usar el 21,5% de tasa de exito reportada como referencia para evaluar metodos de RL o de busqueda sobre el mismo entorno y catalogo de 1.000 productos.
- Estudio de transferencia de politicas: analizar como un modelo de 3B ajustado con 15.678 filas expertas generaliza a objetivos sinteticos no vistos, midiendo la brecha entre entrenamiento y test.
- Ablaciones de hiperparametros: el nombre del checkpoint codifica batch, etiqueta de datos y actualizacion, lo que facilita comparar variantes del mismo autor con distinto numero de actualizaciones.
- Analisis de fallos en agentes: inspeccionar trayectorias fallidas para caracterizar modos de error (bucles de busqueda, seleccion erronea de producto) en entornos de comercio electronico simulado.
- Docencia y prototipado: demostrar un pipeline completo de ajuste fino supervisado de un agente en 4 GPU A100 con LlamaFactory y DeepSpeed, reutilizable para otros entornos textuales.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en WebShop | 21,5% | Checkpoint 3.000/5.248, 256 episodios, seeds 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 14 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40GB o H100 para reproducir el entrenamiento (4 x A100 40GB segun la model card); para inferencia basta una RTX 4090 (24 GB) o una RTX 3090 (24 GB).
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: llama.cpp, Ollama y vLLM son compatibles con el formato safetensors de Llama 3.2; TGI tambien es viable. El autor no documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL (este) | 3,6B | 4.096 | Agente WebShop | llama3.2 | Hugging Face, 38 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop de referencia (p. ej. los de verl-agent) | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

La comparacion directa con el modelo base es la mas informativa: este checkpoint sacrifica parte de la generalidad de Llama-3.2-3B-Instruct y su ventana de 128K a cambio de especializarse en WebShop con 4.096 tokens de contexto. No se dispone de datos publicados de otros modelos de agente WebShop en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino esta orientado a WebShop; su rendimiento en tareas generales de texto o codigo puede degradarse respecto al modelo base.
- Puntuacion optimista: no hay conjunto de validacion separado y los checkpoints se compararon sobre el mismo test, por lo que el 21,5% de tasa de exito esta sesgado al alza.
- Desajuste entre entrenamiento y test: las filas de entrenamiento provienen de demostraciones humanas sobre el catalogo completo, mientras que el test usa objetivos sinteticos sobre un catalogo de 1.000 productos.
- Checkpoint intermedio: corresponde a la actualizacion 3.000 de 5.248 (0,77 epocas), no al final del schedule; el autor no publica los pesos finales en esta ficha.
- Solo pesos: no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente donde se dejo.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones o identificadores de producto inexistentes en el entorno.
- Idiomas y sesgos: el autor no documenta idiomas soportados ni evaluacion de sesgos; se heredan los del modelo base Llama 3.2.
- Licencia: Llama 3.2 impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisarla antes de cualquier despliegue productivo.
- Madurez: 38 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni documentacion adicional mas alla de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.3000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
