# patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.5474.5474

## Resumen

webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.5474.5474 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para actuar como agente en el entorno WebShop, un banco de pruebas de compra electronica simulada. El modelo no es un asistente general, sino un agente especializado que aprende a navegar un catalogo de productos, buscar articulos y completar pedidos mediante instrucciones en lenguaje natural. Se entrena con la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y con datos del dataset osunlp/early-experience.

La relevancia de esta ficha es doble: por un lado, documenta un experimento reproducible de ajuste fino de agentes sobre una base Llama 3.2 de 3.606 millones de parametros; por otro, sirve de referencia para quienes quieran evaluar como se comporta un modelo pequeno cuando se le especializa en tareas de interaccion con entornos. El checkpoint publicado es el paso 5.474 de una schedule de 5.474 actualizaciones (1,00 epocas sobre 21.894 filas), con una tasa de exito del 35,5% en su conjunto de prueba.

El modelo se distribuye unicamente con pesos en formato safetensors, sin estado del optimizador, y hereda la licencia llama3.2 del modelo base. No se han publicado datos de benchmarks estandar ni una model card con especificaciones detalladas mas alla de la informacion de entrenamiento y resultados descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parametros con atencion causal estandar. El ajuste fino es completo (no LoRA ni adaptadores), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB en paralelo de datos. Se uso el framework LlamaFactory con optimizador paged AdamW de 8 bits, learning rate de 1e-05, schedule coseno con 3% de warmup y semilla 0. El batch fue de 4 filas por actualizacion (1 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento combinan 15.678 filas expertas liberadas de osunlp/early-experience (demostraciones humanas) y 6.216 filas de reflexion del propio release, sumando 21.894 filas sobre las que se completa una epoca. La innovacion metodologica es el uso de "early experience": el agente aprende de sus propias reflexiones mezcladas con las trayectorias expertas, en lugar de solo imitar demostraciones. No se menciona RLHF ni DPO. El checkpoint publicado corresponde al paso 5.474 de 5.474, es decir, el final de la schedule.

## Capacidades

- Navegacion de entornos WebShop: busqueda de productos, seleccion de articulos y finalizacion de pedidos mediante acciones textuales.
- Razonamiento multi-paso dentro de un episodio de hasta 15 pasos.
- Autoreflexion: el modelo ha sido entrenado con filas de reflexion propias del release, lo que le permite revisar y corregir su estrategia.
- Generacion de texto en lenguaje natural para justificar acciones y responder al entorno.
- Capacidad de seguir instrucciones del modelo base Llama 3.2 Instruct, aunque el ajuste la especializa hacia la tarea de agente.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes de compra electronica: el modelo sirve como referencia reproducible para estudiar como un LLM pequeno se desenvuelve en WebShop con la metodologia de early experience, comparando tasas de exito entre checkpoints y configuraciones de datos.
- Evaluacion de ajuste fino completo frente a LoRA: al ser un full fine-tune de 3B sobre 4xA100, permite medir el coste y el rendimiento de esta estrategia en tareas de agente frente a alternativas mas ligeras.
- Baseline para experimentos de reflexion: las filas de reflexion mezcladas con expertas permiten aislar el efecto de la autoreflexion en la tasa de exito de un agente.
- Pruebas de robustez en entornos simulados: util para medir como degrada el rendimiento un agente de 3B cuando cambia el catalogo de productos o la distribucion de objetivos sinteticos.
- Docencia y divulgacion: ejemplo concreto de pipeline LlamaFactory + DeepSpeed ZeRO-2 para ajustar un agente, con hiperparametros y resultados documentados.
- Generacion de trayectorias sinteticas para destilacion: las interacciones del modelo en WebShop pueden servir como datos adicionales para entrenar agentes mas pequenos o para analizar patrones de fallo.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en WebShop | 35,5% | Checkpoint 5.474, 256 episodios, seeds 1000+, catalogo de 1.000 productos, maximo 15 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento es la tasa de exito en el entorno WebShop, y el propio autor advierte que, al no existir un conjunto de validacion separado, la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 40GB o H100 para entrenamiento e inferencia a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion, y en 16 GB o mas en bf16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SR_bs4-ciai (este) | 3.606 M | 4.096 | 35,5% de exito | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.606 M | 128.000 | no disponible | llama3.2 | Hugging Face |
| Agentes WebShop de referencia (p. ej. los del paper de early experience) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base, cuyo rendimiento en WebShop no se ha publicado en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para WebShop y probablemente pierde capacidades generales del base; no debe usarse como asistente general sin evaluacion previa.
- Evaluacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo conjunto de prueba, por lo que el 35,5% puede sobreestimar el rendimiento real.
- Brecha de distribucion: el entrenamiento usa demostraciones humanas sobre el catalogo completo, mientras que la prueba usa objetivos sinteticos sobre 1.000 productos; el rendimiento fuera de ese regimen puede diferir.
- Riesgo de alucinacion: como todo LLM, puede generar acciones o justificaciones no validas en el entorno, especialmente en episodios largos.
- Sesgos: no se han documentado sesgos especificos, pero hereda los del modelo base y los de las demostraciones humanas.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- Idiomas: no se especifican; el ajuste se ha hecho sobre datos en ingles presumiblemente, por lo que el rendimiento en castellano no esta garantizado.
- Sin estado del optimizador: el repositorio solo contiene pesos, lo que limita reanudar el entrenamiento desde este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SR_bs4-ciai_ILSR.5474.5474
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de metodologia (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Framework LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno WebShop: https://github.com/princeton-nlp/WebShop
