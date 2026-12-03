# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.1000.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.1000.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct orientado a la tarea de agente en el entorno WebShop, un benchmark de compra simulada en el que el modelo debe navegar un catalogo, buscar productos y completar pedidos mediante acciones en lenguaje natural. Lo publica el usuario patrickamadeus en Hugging Face y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), con datos del dataset osunlp/early-experience.

El checkpoint corresponde a la actualizacion 1.000 de una planificacion de 5.248 actualizaciones, es decir, aproximadamente 0,26 epocas sobre 15.678 filas de entrenamiento. Se trata por tanto de un modelo intermedio de investigacion, no de un modelo final optimizado: el autor indica explicitamente que los pesos corresponden a ese paso del entrenamiento y que no se incluye el estado del optimizador.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 parametros reales segun safetensors) y hereda la licencia llama3.2. Su relevancia es acotada: sirve como artefacto reproducible de un experimento de imitation learning sobre trayectorias expertas en WebShop, con una tasa de exito declarada del 7,8% en el conjunto de test del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine, warmup 3%, seed 0 |
| Batch | 4 filas por actualizacion (1 por GPU) |
| Checkpoint | actualizacion 1.000 de 5.248 (0,26 epocas) |
| Filas de entrenamiento | 15.678 filas expertas |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parametros. El entrenamiento se realizo con LlamaFactory en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB, usando paged AdamW de 8 bits, learning rate 1e-05, schedule cosine con 3% de warmup y semilla 0. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que cada respuesta es un objetivo de entrenamiento.

Los datos provienen de las filas expertas publicadas en osunlp/early-experience (directorio webshop/), es decir, demostraciones humanas sobre el catalogo completo de WebShop: 15.678 filas. El checkpoint publicado corresponde a la actualizacion 1.000 de 5.248, lo que equivale a 0,26 epocas. El autor no publica el estado del optimizador. La evaluacion se realiza sobre 256 episodios generados con la validacion de verl-agent (semillas 1000+), sobre un catalogo WebShop de 1.000 productos con objetivos sinteticos, maximo 15 pasos, temperatura 0,4 y top-p 1,0. No existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: busqueda de productos, navegacion por resultados y seleccion de articulos mediante acciones textuales.
- Aprendizaje por imitacion de trayectorias expertas (imitation learning) sobre demostraciones humanas.
- Soporte de conversaciones multiturno, ya que el entrenamiento supervisa cada turno del asistente.
- Capacidades multilingues: no disponibles en la informacion (dependen del modelo base).
- Tool calling / function calling: no disponible en la informacion.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes web: reproducir el experimento de early experience sobre WebShop y comparar la curva de aprendizaje en distintos checkpoints, ya que el autor publica el paso exacto (1.000/5.248) y las condiciones de entrenamiento.
- Baseline de imitation learning: usar el modelo como referencia para evaluar tecnicas de RL o de aprendizaje por refuerzo sobre el mismo entorno, dado que la tasa de exito declarada (7,8%) sirve como punto de partida medible.
- Estudio de degradacion por sobreajuste: al ser un checkpoint intermedio, permite analizar como evoluciona la politica del agente entre actualizaciones y detectar colapso o sobreajuste a las demostraciones.
- Generacion de trayectorias sinteticas para aumentacion de datos: el modelo puede producir secuencias de acciones en WebShop que, filtradas por exito, alimenten posteriores ciclos de entrenamiento.
- Evaluacion de robustez de agentes: probar el modelo con catalogos reducidos (1.000 productos) y objetivos sinteticos para medir la generalizacion fuera de las demostraciones humanas.
- Docencia y prototipado: servir como ejemplo completo y reproducible de un pipeline de SFT para agentes con LlamaFactory, DeepSpeed y un dataset publico.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en WebShop | 7,8% | 256 episodios, catalogo de 1.000 productos, objetivos sinteticos, max. 15 pasos, temperatura 0,4, top-p 1,0, checkpoint 1.000/5.248 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que la puntuacion es optimista porque no hay conjunto de validacion separado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias cortas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso una RTX 4060 Ti de 16 GB en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; el formato publicado es safetensors, por lo que para llama.cpp u Ollama habria que convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL_bs4_IL.1000.5248 | 3.606 M | 4.096 (entrenamiento) | Agente WebShop (imitation learning) | llama3.2 | Hugging Face, 41 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M (aproximado, segun model card oficial) | 128K (model card oficial) | Modelo generalista con instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Checkpoints finales de early-experience (osunlp) | no disponible | no disponible | Agente WebShop | no disponible | no disponible en la informacion |

La comparacion directa con otros checkpoints del mismo experimento no esta disponible en la informacion proporcionada; el autor solo publica este checkpoint intermedio.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 1.000 de 5.248 (0,26 epocas), por lo que no representa el resultado final del entrenamiento.
- Tasa de exito baja: 7,8% en el conjunto de test del autor, insuficiente para uso en produccion como agente de compra real.
- Evaluacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo test, lo que infla la puntuacion del mejor checkpoint.
- Desajuste entre entrenamiento y test: el entrenamiento usa demostraciones humanas sobre el catalogo completo y el test usa objetivos sinteticos sobre un catalogo de 1.000 productos.
- Sesgos conocidos: no disponibles en la informacion; hereda los del modelo base Llama 3.2.
- Riesgo de alucinacion: alto en tareas fuera de WebShop, ya que el ajuste fino esta especializado en ese entorno y el modelo base es de 3B parametros.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; revisar antes de cualquier despliegue.
- Idiomas: no declarados; el ajuste fino se realizo sobre datos en ingles de WebShop, por lo que el rendimiento en castellano no esta garantizado.
- Formato: solo se publican pesos safetensors en bf16; no hay versiones GGUF ni cuantizadas listas para usar.
- Uso previsto: investigacion y experimentacion; no se recomienda su despliegue en sistemas de atencion al cliente o compras reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.1000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion: verl-agent, https://github.com/langfengQ/verl-agent
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
