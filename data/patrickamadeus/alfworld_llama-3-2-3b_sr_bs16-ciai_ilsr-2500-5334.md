# patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2500.5334

## Resumen

alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2500.5334 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct especializado en actuar como agente en el entorno ALFWorld, un banco de pruebas de tareas de manipulación de objetos en texto basado en TextWorld. Lo publica el usuario patrickamadeus en Hugging Face y su interés reside en que aplica la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre un modelo pequeno, con el objetivo de mejorar la tasa de exito en episodios de agente sin necesidad de un modelo de gran escala.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 3B Instruct (3.606.752.256 parametros reales segun los pesos safetensors), con un contexto de entrenamiento de 4.096 tokens. El checkpoint publicado corresponde a la actualizacion 2.500 de un plan de 5.334 actualizaciones (0,94 epocas sobre 42.666 filas de entrenamiento), es decir, un modelo intermedio y no el final del schedule. Los pesos se distribuyen en safetensors y el repositorio ocupa 7,2 GB.

Es relevante ahora porque demuestra que un modelo de 3B puede alcanzar un 82,0% de tasa de exito en el split valid_seen de ALFWorld mediante ajuste supervisado con datos de experiencia temprana (filas de experto y de auto-reflexion), un resultado competitivo para la categoria de agentes ligeros y desplegables en hardware asequible. No obstante, la evaluacion se realizo sobre el mismo conjunto usado para comparar checkpoints, por lo que la cifra debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención causal estandar, sin mezcla de expertos ni mecanismos hibridos. El ajuste es un fine-tune completo (todos los parametros, no LoRA) en bf16 con gradient checkpointing, realizado con LlamaFactory sobre 4 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos. El optimizador es paged AdamW de 8 bits, con learning rate 1e-05, schedule coseno y 3% de warmup, semilla 0, batch de 16 filas por actualizacion (4 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente, de modo que en filas multiturno cada respuesta es un objetivo.

El dataset combina 21.335 filas de experto (procedentes de las walkthroughs doradas de los juegos de entrenamiento de ALFWorld, publicadas en osunlp/early-experience) con 21.331 filas de auto-reflexion del propio release, sumando 42.666 filas. El nombre del checkpoint indica la variante "ILSR" (reflexion del propio release mezclada con filas de experto). No se menciona RLHF ni DPO; el entrenamiento es exclusivamente supervisado. El checkpoint publicado corresponde a la actualizacion 2.500 de 5.334, y no incluye el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas de agente sobre ALFWorld (navegacion, localizacion y manipulacion de objetos descritos en texto).
- Planificacion multi-paso dentro de episodios de hasta 50 pasos, con decisiones condicionadas al historial de observaciones.
- Auto-reflexion: el entrenamiento incluye filas de reflexion, por lo que el modelo esta expuesto a generar analisis de sus propios fallos y a corregir la estrategia.
- Capacidades heredadas de Llama 3.2 3B Instruct (generacion general, codigo basico, matematicas elementales), aunque el fine-tune esta orientado a la tarea de agente y puede degradar el rendimiento general.
- Soporte de tool calling / function calling: no disponible en la informacion; el modelo esta entrenado para emitir acciones de ALFWorld, no para APIs genericas.
- Capacidades multilingues: no disponibles; el entrenamiento se realiza sobre texto en ingles de ALFWorld.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes de texto: servir como baseline reproducible para estudiar el efecto de la experiencia temprana y la auto-reflexion en un modelo de 3B, comparando checkpoints intermedios sobre el split valid_seen.
- Evaluacion de tecnicas de ajuste supervisado: el checkpoint a 2.500 actualizaciones permite analizar la curva de aprendizaje frente al modelo base y frente al checkpoint final del schedule.
- Agente ligero en entornos TextWorld: desplegar el modelo como politica para tareas de manipulacion de objetos en texto donde el coste por inferencia debe ser bajo y el hardware limitado.
- Generacion de datos sinteticos de agente: usar el modelo para producir trayectorias y reflexiones que alimenten pipelines de entrenamiento de modelos mayores, filtrando por tasa de exito.
- Prototipado de sistemas de planificacion con contexto de 4.096 tokens: adecuado para episodios de decenas de pasos donde el historial completo cabe en la ventana.
- Docencia y experimentacion con LlamaFactory y DeepSpeed: el repositorio documenta hiperparametros y configuracion de hardware, lo que facilita reproducir el ajuste en un entorno de 4 GPU.
- Comparacion de metodologias de agente: usar el 82,0% de exito como referencia para contrastar con variantes sin reflexion o con modelos de mayor tamano.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 82,0% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. La cifra de ALFWorld corresponde al checkpoint 2.500 evaluado sobre el mismo conjunto usado para seleccionar checkpoints, por lo que es optimista segun el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o inferencia de alto throughput; RTX 4090, RTX 3090 o A10G para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16; en GPUs de 8 GB solo mediante cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el formato publicado es safetensors, por lo que requiere conversion previa para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2500.5334 | 3,6B | 4.096 (entrenamiento) | 82,0% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | no disponible en la informacion | no disponible | llama3.2 | Hugging Face |
| Alternativas de agente ALFWorld de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no puede completarse.

## Limitaciones y advertencias

- La tasa de exito del 82,0% se mide sobre el mismo conjunto usado para comparar checkpoints (sin split de validacion separado), por lo que es una estimacion optimista y no una medida independiente.
- El checkpoint publicado es intermedio (2.500 de 5.334 actualizaciones); el rendimiento del schedule completo no se reporta.
- El modelo esta especializado en ALFWorld y en texto en ingles; su rendimiento en tareas generales o en castellano no esta documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinacion en la generacion de acciones: el modelo puede emitir comandos no validos o referirse a objetos inexistentes en el entorno.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Llama 3.2, hereda los sesgos del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, obligaciones de atribucion y politicas de uso aceptable; debe revisarse antes de un despliegue en produccion.
- No se incluye el estado del optimizador, lo que impide reanudar el entrenamiento desde este checkpoint de forma exacta.
- No se publican versiones cuantizadas ni datos de latencia o throughput, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SR_bs16-ciai_ILSR.2500.5334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
