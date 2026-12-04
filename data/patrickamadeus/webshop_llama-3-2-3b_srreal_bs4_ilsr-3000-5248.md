# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.3000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.3000.5248 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un benchmark de compra online simulada donde el modelo debe navegar un catalogo, seleccionar productos y completar objetivos expresados en lenguaje natural. Lo desarrolla el usuario de Hugging Face patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina demostraciones expertas con reflexiones autogeneradas por el modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El modelo parte de la arquitectura Llama 3.2 Instruct de 3.606.752.256 parametros (3B) y se entrena mediante supervised fine-tuning completo con LlamaFactory en bf16, sin RLHF ni DPO adicional. El checkpoint publicado corresponde a la actualizacion 3.000 de un schedule de 5.248, es decir, aproximadamente 0,57 epocas sobre 20.992 filas de entrenamiento. Su relevancia es acotada: es un artefacto de investigacion sobre aprendizaje de agentes con experiencia temprana, no un modelo de proposito general.

La unica metrica reportada es una tasa de exito del 27,3% en 256 episodios de validacion del entorno WebShop de verl-agent (catalogo de 1.000 productos, objetivos sinteticos, maximo 15 pasos, temperatura 0,4). No se publican resultados en benchmarks estandar de lenguaje ni de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del modelo base no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, inicializado desde meta-llama/Llama-3.2-3B-Instruct. El ajuste fino es completo (todos los parametros), en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se usa el optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup, semilla 0 y un batch efectivo de 4 filas por actualizacion (una por GPU), con longitud maxima de 4.096 tokens. La perdida se calcula en cada turno del asistente, de modo que en filas multiturno cada respuesta es un objetivo de entrenamiento.

Los datos combinan 15.678 filas expertas liberadas de osunlp/early-experience (demostraciones humanas del entorno WebShop) con 5.314 filas de reflexion escritas por el propio modelo base. Para generar estas reflexiones, el modelo base propone acciones alternativas para cada estado experto, cada una se ejecuta en el entorno real y el modelo redacta cinco reflexiones con el prompt de la seccion 4.3 del paper; se conserva una reflexion si es completa, evita las palabras prohibidas del release y lleva al mismo modelo a la accion experta. La innovacion tecnica central es, por tanto, el uso de experiencia real de acciones alternativas para generar senales de aprendizaje, en lugar de solo imitar la trayectoria experta.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Actuacion como agente en entornos tipo WebShop: interpretar objetivos de compra, navegar un catalogo y emitir acciones paso a paso.
- Razonamiento multi-paso con autoevaluacion: el entrenamiento incluye reflexiones sobre acciones alternativas, lo que favorece la reconsideracion de decisiones.
- Soporte de conversaciones multiturno con perdida supervisada en todas las respuestas del asistente.
- Capacidad de tool calling / function calling: no documentada especificamente para este ajuste; la herencia del modelo base no se ha verificado en la model card.
- Capacidades multilingues: no evaluadas en este ajuste.
- Modo thinking explicito, vision o audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el pipeline de "early experience" y comparar el checkpoint 3.000 con otros checkpoints del mismo schedule para estudiar la curva de aprendizaje.
- Agente de compra simulado en WebShop: evaluar politicas de navegacion de catalogo y seleccion de producto en el entorno de verl-agent con objetivos sinteticos.
- Generacion de datos de reflexion: usar el modelo como generador de reflexiones sobre trayectorias alternativas para aumentar datasets de agentes.
- Baseline en experimentos de imitation learning: servir como referencia de ajuste fino supervisado puro frente a metodos con RL o busqueda.
- Estudio de sensibilidad a hiperparametros: el nombre del artefacto codifica batch, etiqueta de datos y actualizacion, lo que facilita ablaciones sistematicas.
- Prototipado de agentes de navegacion web de bajo coste: con 3B parametros puede desplegarse en una sola GPU para pruebas rapidas de prompts y formatos de accion.
- Analisis de robustez ante objetivos sinteticos: medir la brecha entre entrenamiento con demostraciones humanas sobre el catalogo completo y evaluacion sobre un subconjunto de 1.000 productos.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 27,3% | 256 episodios, catalogo de 1.000 productos, objetivos sinteticos de verl-agent, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluacion por lotes; RTX 4090 (24 GB) suficiente para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 o similares con 24 GB en bf16; en GPUs de 16 GB requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF, y transformers con PyTorch para evaluacion en el entorno WebShop.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal (este) | 3,6B | 4.096 en entrenamiento | Agente WebShop | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Proposito general | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints del mismo autor (mismo schedule) | 3,6B | 4.096 | Agente WebShop | llama3.2 | Hugging Face, mismo repo de autor |

No se dispone de datos de benchmarks de modelos comparables de agentes WebShop en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion altamente especializado: su rendimiento fuera del entorno WebShop no esta evaluado y probablemente sea inferior al del modelo base.
- Tasa de exito del 27,3%: mas de dos tercios de los episodios de validacion no se completan con exito.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se seleccionan sobre el mismo test.
- Desajuste de distribucion: entrenamiento con demostraciones humanas sobre el catalogo completo y evaluacion con objetivos sinteticos sobre 1.000 productos.
- Checkpoint intermedio: 3.000 de 5.248 actualizaciones (0,57 epocas); no es el modelo final del schedule.
- Riesgo de alucinacion y de acciones invalidas en el entorno, inherente a un modelo de 3B ajustado con SFT.
- Sesgos: no documentados, pero heredados del modelo base y de las demostraciones humanas de WebShop.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos de Meta antes de cualquier despliegue productivo.
- Idiomas: sin evaluacion multilingue especifica.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.3000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de la metodologia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Entorno de evaluacion verl-agent: no disponible como enlace directo en la informacion proporcionada
