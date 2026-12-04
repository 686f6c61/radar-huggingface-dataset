# patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.5248.5248

## Resumen

webshop_Llama-3.2-3B_IL_bs4_IL.5248.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para actuar como agente en el entorno WebShop, un benchmark de compra de productos en una tienda web simulada. El modelo se entrena mediante aprendizaje por imitacion (imitation learning) sobre las filas expertas del dataset osunlp/early-experience, es decir, sobre demostraciones humanas de navegacion y compra en el catalogo de WebShop. No es un modelo de proposito general, sino un artefacto experimental de investigacion sobre agentes.

El ajuste se ejecuto con LlamaFactory en modo full fine-tune, en bf16 y con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2. El checkpoint publicado corresponde a la actualizacion 5.248 de un calendario de 5.248 actualizaciones (1,34 epocas sobre 15.678 filas de entrenamiento). El modelo conserva la arquitectura y el tokenizador del Llama-3.2-3B-Instruct original, con 3.606.752.256 parametros reales segun los pesos safetensors.

Su relevancia es acotada: sirve como referencia reproducible para estudiar como un modelo de 3B se comporta como agente cuando se le entrena por imitacion en un entorno con objetivos sinteticos. El autor reporta una tasa de exito del 36,7% en su conjunto de test, aunque advierte que la seleccion de checkpoint se hizo sobre ese mismo conjunto, por lo que la cifra es optimista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento (maximo configurado); contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (hereda el tokenizador del Llama-3.2-3B-Instruct; el autor no declara idiomas) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Llama-3.2-3B-Instruct sin cambios estructurales: transformer decoder-only con atencion causal estandar y tokenizador Llama 3. El ajuste es de todos los parametros (full fine-tune), no LoRA ni adaptadores, en bf16 y con gradient checkpointing. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El batch es de 4 filas por actualizacion (una por GPU) y la longitud maxima de secuencia es de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que todas las respuestas son objetivos de entrenamiento.

Los datos provienen de las filas expertas publicadas en osunlp/early-experience, concretamente del subdirectorio webshop/, con 15.678 filas de demostraciones humanas sobre el catalogo completo. El metodo sigue el trabajo Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558). El checkpoint publicado corresponde a la actualizacion 5.248 de 5.248, equivalente a 1,34 epocas. No se incluye el estado del optimizador, solo los pesos. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion; el interes tecnico esta en el procedimiento de ajuste por imitacion sobre trayectorias expertas de agente.

## Capacidades

- Generacion de texto y razonamiento basico heredados del Llama-3.2-3B-Instruct.
- Actuacion como agente en el entorno WebShop: seleccion de acciones de busqueda y compra sobre un catalogo de productos simulado.
- Seguimiento de instrucciones multi-turno, con perdida calculada sobre todos los turnos del asistente.
- Generacion de codigo y matematicas basicas: capacidad residual del modelo base, no reforzada por este ajuste.
- Soporte de tool calling / function calling: no documentado en la model card; no se puede confirmar.
- Soporte de agentes y razonamiento multi-paso: si, pero limitado al formato de acciones de WebShop y a un maximo de 15 pasos por episodio en la evaluacion.
- Capacidades multilingues: no declaradas; el ajuste se hizo sobre datos en ingles del entorno WebShop.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre aprendizaje por imitacion en agentes: el modelo sirve como checkpoint de referencia para comparar tecnicas de ajuste (imitation learning frente a RL) en el benchmark WebShop, gracias a que el autor documenta hiperparametros y calendario de entrenamiento.
- Reproduccion de experimentos de early experience: util para validar el metodo de Zhang et al. (arXiv 2510.08558) sobre un modelo de 3B y comprobar la tasa de exito reportada del 36,7%.
- Baseline para agentes de compra en entornos simulados: permite medir la brecha entre un agente entrenado por imitacion y uno entrenado con refuerzo antes de invertir en infraestructura mayor.
- Estudio de generalizacion de agentes: al entrenar con demostraciones humanas sobre el catalogo completo y evaluar con objetivos sinteticos sobre 1.000 productos, sirve para analizar la transferencia entre distribuciones de datos.
- Prototipado de pipelines de evaluacion de agentes: el formato de nombre y la configuracion de test (256 episodios, semillas 1000+, temperatura 0,4, top-p 1,0) facilitan montar evaluaciones reproducibles con verl-agent.
- Docencia y formacion: ejemplo concreto de full fine-tune de un modelo de 3B con DeepSpeed ZeRO-2 en 4 GPU A100 de 40 GB, util para explicar el coste real de entrenar agentes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| WebShop (test del autor) | Tasa de exito | 36,7% | 256 episodios, semillas 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se compararon sobre el mismo conjunto de test, por lo que el 36,7% es una estimacion optimista.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (3,6B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB de pesos, con overhead adicional; en 4 bits, alrededor de 2 GB de pesos.
- GPU recomendadas: A100 40GB u 80GB, H100, L40S para servicio; el entrenamiento se realizo en 4 x A100 40GB con DeepSpeed ZeRO-2.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y similares con 12 GB o mas en bf16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors. Al no publicarse GGUF, habria que convertirlo para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IL (este) | 3,6B | 4.096 en entrenamiento | Agente WebShop (imitation learning) | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | contexto nativo del modelo base | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Agentes WebShop de verl-agent | no disponible | no disponible | Agente WebShop (evaluacion con RL) | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de otros agentes WebShop en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa fiable. El modelo base Llama-3.2-3B-Instruct sirve como referencia de capacidades generales, pero no es un agente WebShop entrenado.

## Limitaciones y advertencias

- El 36,7% de tasa de exito es optimista: no hay conjunto de validacion separado y el checkpoint se eligio sobre el mismo test.
- El modelo esta especializado en WebShop; su uso fuera de ese entorno degrada sus capacidades generales respecto al Llama-3.2-3B-Instruct original.
- Entrenado solo con demostraciones expertas en ingles sobre el catalogo completo, pero evaluado con objetivos sinteticos sobre 1.000 productos: existe desajuste entre distribuciones de entrenamiento y test.
- Riesgo de alucinacion en acciones y productos inexistentes, especialmente fuera del formato de acciones de WebShop.
- Sesgos: no documentados por el autor; hereda los del modelo base y los de las demostraciones humanas del dataset.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue en produccion.
- Solo se publican pesos safetensors; no hay GGUF ni versiones cuantizadas oficiales, lo que limita el despliegue en entornos de bajos recursos sin conversion previa.
- No incluye estado del optimizador, por lo que no es reanudable para continuar el entrenamiento desde el checkpoint.
- El repositorio tiene 29 descargas y 0 likes: es un artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IL_bs4_IL.5248.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- verl-agent (evaluacion de agentes): https://github.com/volcengine/verl
