# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4000.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4000.5474 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno WebShop, un benchmark de compra online simulada. Lo desarrolla el usuario de Hugging Face patrickamadeus y forma parte de una linea de experimentos sobre "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), una metodologia que entrena agentes con trayectorias de experiencia temprana y auto-reflexion en lugar de depender unicamente de demostraciones humanas.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 3.606.752.256 parametros y una ventana de contexto de 4.096 tokens, que es la longitud maxima usada durante el entrenamiento. El checkpoint publicado corresponde a la actualizacion 4.000 de un calendario de 5.474 actualizaciones (0,73 epocas sobre 21.894 filas de entrenamiento) y solo incluye los pesos, sin el estado del optimizador.

Su relevancia es acotada pero concreta: es un artefacto de investigacion reproducible que documenta con detalle la receta de entrenamiento (LlamaFactory, bf16, DeepSpeed ZeRO-2 sobre 4 x A100 40GB) y reporta una tasa de exito del 37,1% en 256 episodios de validacion del entorno WebShop. No es un modelo de proposito general, sino un agente especializado en una tarea de interaccion multi-turno con herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16/fp32) |
| Idiomas soportados | no disponible (hereda los de Llama 3.2 Instruct; no declarado por el autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Fine-tuning | Completo (todos los parametros), bf16, gradient checkpointing |
| Framework de entrenamiento | LlamaFactory + DeepSpeed ZeRO-2 |
| Hardware de entrenamiento | 4 x A100 40GB |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine, 3% warmup |
| Batch | 4 filas por actualizacion (1 por GPU) |
| Checkpoint | Actualizacion 4.000 de 5.474 |
| Descargas / likes | 28 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion causal estandar, RoPE y las innovaciones propias de la familia Llama 3.2 (GQA en las capas de atencion). El ajuste es completo, no LoRA ni QLoRA: se actualizan los 3.606 millones de parametros en bf16 con gradient checkpointing para reducir el consumo de memoria. El entrenamiento se ejecuto sobre 4 A100 de 40GB con DeepSpeed ZeRO-2 en paralelo de datos, batch efectivo de 4 filas por actualizacion y longitud maxima de 4.096 tokens.

Los datos combinan 15.678 filas expertas del dataset osunlp/early-experience (demostraciones humanas del entorno WebShop) con 6.216 filas de reflexion generadas por el propio modelo, sumando 21.894 filas sobre las que se completaron 0,73 epocas. La perdida se calcula sobre cada turno del asistente en filas multi-turno, de modo que cada respuesta intermedia es un objetivo de entrenamiento. No se aplico RLHF ni DPO; el ajuste es puramente supervisado (SFT). La innovacion metodologica es el uso de auto-reflexion mezclada con filas expertas, siguiendo el paradigma de "Early Experience" del paper citado.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados de Llama 3.2 3B Instruct.
- Actuacion como agente en el entorno WebShop: interpreta observaciones del entorno y emite acciones de busqueda y compra.
- Soporte de tool calling y function calling a nivel de formato de chat de Llama 3.2 Instruct (no validado especificamente por el autor en esta ficha).
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Auto-reflexion: el modelo fue entrenado con filas de reflexion propias, lo que le permite generar analisis de sus acciones previas.
- Capacidades multilingues: no declaradas explicitamente por el autor; se asumen las del modelo base.
- No dispone de vision, audio ni modo de pensamiento explicito documentado.

## Casos de uso

- Investigacion en aprendizaje de agentes: sirve como checkpoint de referencia para reproducir y comparar la metodologia de Early Experience en WebShop, ya que la receta de entrenamiento y los hiperparametros estan documentados al detalle.
- Evaluacion de agentes en entornos simulados: se puede integrar en el pipeline de validacion de verl-agent para medir tasas de exito en episodios de 15 pasos sobre catalogos de 1.000 productos.
- Generacion de trayectorias sinteticas: el modelo puede producir episodios de interaccion para aumentar datasets de entrenamiento de otros agentes, aprovechando su entrenamiento en filas de reflexion.
- Estudio de auto-reflexion en LLM: permite analizar como el entrenamiento con filas de reflexion propias afecta al comportamiento del agente frente a un modelo entrenado solo con demostraciones expertas.
- Prototipado de asistentes de compra conversacionales: aunque no es un modelo de produccion, sirve para validar flujos de busqueda y seleccion de productos en un entorno controlado antes de escalar a un modelo mayor.
- Baseline en experimentos de fine-tuning: al ser un full fine-tune de Llama 3.2 3B, es un punto de comparacion util para medir el impacto de tecnicas como LoRA o DPO sobre la misma tarea.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito WebShop | 37,1% | 256 episodios, seeds 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el checkpoint se selecciono comparando sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista y no hay conjunto de validacion separado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en bf16/fp16 (tamano del repo), unos 3,6-4 GB en cuantizacion de 8 bits y alrededor de 2-2,5 GB en 4 bits.
- GPU recomendadas: A100 40GB u H100 para entrenamiento o inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 8 GB de VRAM en bf16 (RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 en adelante) y en GPU con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, transformers con accelerate; el formato publicado es safetensors, por lo que requiere conversion a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo de 3B, se espera un throughput alto en una sola GPU, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4000.5474 | 3,6B | 4.096 | Agente WebShop | llama3.2 | Hugging Face (28 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Proposito general | llama3.2 | Hugging Face (ampliamente usado) |
| Modelos de agente WebShop de osunlp/early-experience | no disponible | no disponible | Agente WebShop | no disponible | Hugging Face |

La comparacion con otros checkpoints de la misma familia de experimentos (por ejemplo, la variante bs16-ciai mencionada en la model card) no esta disponible con datos numericos en la informacion proporcionada. Frente al modelo base, este checkpoint sacrifica generalidad y ventana de contexto (4.096 frente a 128K) a cambio de especializacion en la tarea de agente.

## Limitaciones y advertencias

- El checkpoint esta a la actualizacion 4.000 de 5.474: no es el modelo final del calendario de entrenamiento.
- El autor reconoce que no hay conjunto de validacion separado y que la tasa de exito del 37,1% es optimista por seleccion sobre el mismo test.
- El test usa metas sinteticas sobre un catalogo de 1.000 productos, mientras que el entrenamiento usa demostraciones humanas sobre el catalogo completo: hay desajuste de distribucion entre train y test.
- Riesgo de alucinacion y de acciones invalidas en el entorno, propio de un modelo de 3B ajustado con SFT y sin RL.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para tareas que requieran historiales largos.
- Idiomas soportados no declarados; el entrenamiento se hizo sobre datos de WebShop en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, clausula de nombre y umbral de usuarios activos mensuales).
- Modelo de investigacion con 28 descargas y 0 likes: no hay garantias de mantenimiento ni soporte.
- Solo se publican pesos; no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.4000.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Zhang et al., "Agent Learning via Early Experience", arXiv 2510.08558 (https://arxiv.org/abs/2510.08558)
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion: verl-agent (https://github.com/volcengine/verl)
