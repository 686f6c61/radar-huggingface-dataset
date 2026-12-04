# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.4500.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.4500.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` especializado en actuar como agente en ALFWorld, un entorno de texto con tareas de manipulacion de objetos en hogares simulados. Lo publica el usuario de Hugging Face `patrickamadeus` y su proposito es demostrar que un modelo pequeno de 3.600 millones de parametros, entrenado con la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), puede alcanzar tasas de exito altas en tareas de planificacion de acciones de horizonte largo.

El modelo no es un asistente general: es un checkpoint de investigacion (actualizacion 4.500 de una agenda de 5.308) orientado a evaluar el paradigma de "experiencia temprana", en el que el modelo base explora acciones alternativas en el entorno y un modelo mayor (Qwen3.8-27B) sintetiza reflexiones a partir de los resultados reales de esas acciones. Esas reflexiones se mezclan con las trayectorias expertas de ALFWorld para el ajuste supervisado.

Su relevancia es metodologica: muestra que con datos de reflexion generados a partir de interacciones reales con el entorno se puede superar el aprendizaje por imitacion puro en agentes de talla pequena, aunque el checkpoint esta pensado para investigacion y no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF oficiales) |
| Idiomas soportados | no disponibles (heredados de Llama 3.2, sin especificar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal estandar, y se somete a un ajuste fino completo (todos los parametros, sin LoRA) mediante LlamaFactory en bf16 con gradient checkpointing. El entrenamiento se ejecuto sobre 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW 8-bit, learning rate de 1e-05, schedule coseno con 3 % de warmup y semilla 0. El lote es de 16 filas por actualizacion (4 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento combinan 21.335 filas expertas (procedentes de las partidas de entrenamiento publicadas de ALFWorld en `osunlp/early-experience`) con 21.122 filas de reflexion generadas por Qwen3.8-27B. Para cada estado experto, el modelo base propuso acciones alternativas que se ejecutaron realmente en el entorno; Qwen3.8-27B (sin modo thinking) redacto tres reflexiones con el prompt de la seccion 4.3 del paper, y se conservo la primera que fuera completa, evitase las palabras prohibidas del release y llevase al modelo base a la accion experta. El total asciende a 42.457 filas (1,70 epocas). El checkpoint publicado corresponde a la actualizacion 4.500 de 5.308 y solo incluye pesos, sin estado del optimizador.

## Capacidades

- Actuacion como agente en entornos textuales tipo ALFWorld: interpreta observaciones, planifica y emite acciones validas paso a paso.
- Razonamiento de horizonte largo con hasta 50 pasos por episodio en la evaluacion.
- Generacion de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Aprendizaje por reflexion: incorpora en su comportamiento patrones derivados de reflexiones sobre acciones alternativas ejecutadas.
- No se documenta soporte de tool calling generico, function calling, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el entrenamiento esta en ingles (ALFWorld).

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el paradigma de "early experience" y comparar checkpoints intermedios sobre `valid_seen` de ALFWorld con la misma receta de evaluacion (semillas 1000+, temperatura 0,4, top-p 1,0, maximo 50 pasos).
- Evaluacion de tecnicas de sintesis de datos: usar las reflexiones generadas por Qwen3.8-27B como caso de estudio para medir el impacto de datos sinteticos filtrados por el propio modelo base.
- Baseline para ajuste fino de modelos pequenos en entornos de texto: sirve como punto de partida para transferir a otros benchmarks de agentes con estructura similar (WebShop, ScienceWorld) y comparar tasas de exito.
- Estudio de escalado de agentes: al ser un modelo de 3.600 millones de parametros, permite analizar la relacion entre tamano, datos de reflexion y rendimiento frente a modelos mayores.
- Analisis de robustez y alucinacion en agentes: util para medir con que frecuencia el modelo emite acciones no validas o bucles en entornos con estado parcialmente observable.
- Docencia y prototipado: por su tamano, se puede desplegar en una unica GPU para demostraciones de agentes basados en lenguaje en laboratorio o aula.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios) | Tasa de exito | 84,4 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas memoria para el contexto (hasta 4.096 tokens) y el runtime; en la practica, entre 8 y 12 GB.
- En cuantizacion de 8 bits, alrededor de 3,6 GB de pesos; en 4 bits, alrededor de 1,8 GB (sin variantes GGUF oficiales publicadas, habria que generarlas).
- GPU recomendadas: A100 40 GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 4090 (24 GB), L40S o A10G.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 12 GB o mas en bf16; en 8 bits, en GPU de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos dos ultimos requiriendo conversion a GGUF), y transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B) | 3,6 B | 4.096 | Agente ALFWorld | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | Asistente general | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld del paper Early Experience | no disponible | no disponible | Agente ALFWorld | no disponible | no disponible |

La comparacion con alternativas especificas de agente ALFWorld no esta disponible en la informacion proporcionada; el modelo base Llama-3.2-3B-Instruct se incluye como referencia de partida, aunque su contexto nativo (128 K) es mayor que la longitud usada en este ajuste (4.096).

## Limitaciones y advertencias

- Checkpoint intermedio (4.500 de 5.308 actualizaciones): no es el modelo final de la agenda de entrenamiento.
- Solo incluye pesos; no hay estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- Evaluacion sin conjunto de validacion separado: la tasa de exito del 84,4 % es optimista.
- Especializado en ALFWorld y en ingles; no se garantiza un comportamiento correcto fuera de ese entorno ni en otros idiomas.
- Riesgo de alucinacion y de acciones invalidas en entornos con estado parcialmente observable, comun en agentes de este tipo.
- Sesgos heredados de Llama-3.2-3B-Instruct y de los datos sinteticos de Qwen3.8-27B, no evaluados por el autor.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribucion.
- Uso previsto de investigacion; no se documentan garantias de robustez para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de experiencia temprana: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
