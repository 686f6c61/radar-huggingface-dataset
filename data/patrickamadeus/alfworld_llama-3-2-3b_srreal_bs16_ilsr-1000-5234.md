# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.1000.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.1000.5234 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno ALFWorld, un banco de pruebas de tareas de manipulacion domestica en lenguaje natural. Lo publica el usuario patrickamadeus en Hugging Face y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con reflexiones generadas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

El checkpoint liberado corresponde a la actualizacion 1.000 de un plan de 5.234 actualizaciones, es decir, aproximadamente 0,38 epocas sobre 41.872 filas de entrenamiento (21.335 filas expertas y 20.537 filas de reflexion). Se trata de un modelo de 3.606.752.256 parametros con ventana de 4.096 tokens durante el entrenamiento, pensado exclusivamente para investigacion en agentes y no como modelo conversacional general.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3B ajustado con datos de experiencia temprana puede alcanzar una tasa de exito del 69,5% en 128 episodios del split valid_seen de ALFWorld, un resultado util para estudiar el aprendizaje de agentes con recursos modestos (4 x A100 40GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card (pesos en bf16; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible (heredados de Llama 3.2 Instruct: ingles principalmente, con soporte multilingue oficial de Meta) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |
| Batch | 16 filas por actualizacion (4 por GPU) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct original: un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos ni mecanismos hibridos. El ajuste es completo (todos los parametros), no LoRA, realizado con LlamaFactory en bf16 y checkpointing de gradientes sobre 4 A100 de 40GB con DeepSpeed ZeRO-2 en paralelo de datos. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que todas las respuestas del agente son objetivo de entrenamiento.

Los datos combinan 21.335 filas expertas extraidas de las soluciones doradas de los juegos de entrenamiento de ALFWorld (osunlp/early-experience) con 20.537 filas de reflexion generadas por el propio modelo base: para cada estado experto se propusieron acciones alternativas, se ejecutaron en el entorno y el modelo escribio cinco reflexiones con el prompt de la seccion 4.3 del paper; se conservo la primera reflexion completa, sin palabras prohibidas y que llevaba al mismo modelo a la accion experta. El checkpoint publicado corresponde a la actualizacion 1.000 de 5.234 (0,38 epocas) y solo incluye pesos, sin estado del optimizador.

## Capacidades

- Ejecucion de tareas de agente en ALFWorld: navegacion entre habitaciones, localizacion y manipulacion de objetos (coger, calentar, enfriar, limpiar, examinar) mediante comandos de texto.
- Razonamiento multi-paso con hasta 50 pasos por episodio en la evaluacion.
- Generacion de reflexiones sobre acciones alternativas, habilidad inducida por el entrenamiento con datos de early experience.
- Seguimiento de instrucciones en ingles dentro de un formato de interaccion de agente.
- Generacion de texto y codigo heredada del modelo base Llama 3.2 Instruct, aunque no es el objetivo del ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; el formato de acciones de ALFWorld es texto, no APIs estructuradas.
- Capacidades multilingues: no documentadas para este ajuste.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el metodo de early experience de Zhang et al. comparando este checkpoint con el modelo base sin ajustar en ALFWorld valid_seen, usando los mismos 128 episodios y semillas.
- Estudio de self-reflection: analizar como las reflexiones generadas por el propio modelo y filtradas por resultado mejoran la tasa de exito frente a entrenar solo con filas expertas.
- Baseline de bajo coste para entornos tipo textworld: servir como referencia de 3B parametros en tareas de manipulacion domestica simulada antes de escalar a modelos mayores.
- Evaluacion de robustez de agentes: medir el efecto de la temperatura (0,4 en la evaluacion) y del limite de 50 pasos sobre la tasa de exito.
- Generacion de datos sinteticos de agente: usar el modelo para producir trayectorias y reflexiones que alimenten posteriores iteraciones de entrenamiento.
- Docencia y experimentacion con LlamaFactory y DeepSpeed: el setup documentado (ZeRO-2, paged AdamW 8-bit, lr 1e-05) sirve como receta reproducible de ajuste completo de un 3B en 4 x A100 40GB.
- Despliegue en investigacion de agentes con vLLM o llama.cpp: al ser un Llama 3.2 estandar en safetensors, se puede servir con las herramientas habituales para experimentos de inferencia.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld valid_seen (tasa de exito) | 69,5% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0, checkpoint 1.000/5.234 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras pruebas estandar. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM en bf16: aproximadamente 7,2 GB solo para pesos, mas cache KV y activaciones; en la practica se recomienda al menos 16 GB para inferencia comoda.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU profesionales: A100 40GB u 80GB, H100, L40S; el entrenamiento documentado uso 4 x A100 40GB.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y, con cuantizacion de 4 bits, en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Despliegue: vLLM, TGI, llama.cpp, Ollama y transformers estandar, al tratarse de pesos safetensors de un Llama 3.2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B, update 1.000) | 3,6B | 4.096 | 69,5% | llama3.2 | Hugging Face (38 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible en esta informacion | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de mayor tamano (p. ej. variantes de 7B-8B del mismo metodo) | 7-8B | variable | no disponible en esta informacion | variable | no disponible |

La comparacion cuantitativa con alternativas no puede completarse porque la model card no incluye resultados de otros modelos bajo el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos de la actualizacion 1.000 de 5.234; el modelo no ha completado el plan de entrenamiento.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test, por lo que el 69,5% sobreestima el rendimiento esperado.
- Dominio restringido: entrenado exclusivamente para ALFWorld; su comportamiento fuera de ese entorno no esta caracterizado.
- Riesgo de alucinacion: como todo modelo de 3B ajustado por SFT, puede generar acciones invalidas o inventar objetos y ubicaciones no presentes en el estado del juego.
- Idiomas: la model card no documenta capacidades multilingues para este ajuste; el entrenamiento se realizo sobre datos en ingles.
- Licencia: Llama 3.2 Community License, con las restricciones de uso comercial y de redistribucion de Meta; requiere aceptar los terminos y conservar los avisos de "Built with Llama".
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint.
- Uso en produccion: no recomendado como modelo conversacional general; su valor es experimental en investigacion de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.1000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
