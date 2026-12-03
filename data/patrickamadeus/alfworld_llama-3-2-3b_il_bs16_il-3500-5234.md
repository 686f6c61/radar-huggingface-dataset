# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.3500.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.3500.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno ALFWorld, un banco de tareas de manipulacion de objetos en texto con instrucciones en lenguaje natural. Lo desarrolla el usuario patrickamadeus y se enmarca en el trabajo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que estudia como dotar a modelos pequenos de capacidades agenticas mediante aprendizaje por imitacion sobre trayectorias expertas.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros y se entrena con supervisión completa sobre 21.335 filas expertas extraidas de los walkthroughs dorados de ALFWorld. El checkpoint publicado corresponde a la actualizacion 3.500 de una programacion de 5.234 actualizaciones, es decir, aproximadamente 2,62 epocas sobre el conjunto de entrenamiento. Alcanza una tasa de exito del 77,3% en 128 episodios del split valid_seen de ALFWorld.

Su relevancia es fundamentalmente de investigacion: demuestra que un modelo de 3B, ajustado con imitacion sobre datos expertos, puede resolver tareas de planificacion multi-paso en un entorno de agente textual con una tasa de exito notable, y sirve como linea base y punto de comparacion para metodos de aprendizaje por experiencia temprana. No es un modelo de proposito general ni esta pensado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Llama 3.2 3B: 128K, no verificado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con cuantizacion estandar de llama.cpp/vLLM, no verificada) |
| Idiomas soportados | no disponible (hereda el multilingueismo de Llama 3.2 Instruct; el entrenamiento es en ingles de ALFWorld) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar. El entrenamiento se realizo con LlamaFactory en modo supervised fine-tuning, con todos los parametros actualizados en bf16 y gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos. Se uso el optimizador paged AdamW de 8 bits, learning rate de 1e-05, programacion coseno con 3% de warmup y semilla 0. El batch fue de 16 filas por actualizacion (4 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calculo sobre cada turno del asistente de cada fila, de modo que en las filas multi-turno cada respuesta es un objetivo de entrenamiento.

Los datos provienen del conjunto osunlp/early-experience, concretamente de las partidas de entrenamiento de ALFWorld con filas expertas generadas a partir de los walkthroughs dorados integrados en el propio entorno: 21.335 filas en total. No se aplico RLHF ni DPO; el metodo es aprendizaje por imitacion puro sobre trayectorias expertas, en el marco del articulo sobre aprendizaje por experiencia temprana. El checkpoint publicado corresponde a la actualizacion 3.500 de 5.234 programadas (unas 2,62 epocas) y solo incluye los pesos, no el estado del optimizador.

## Capacidades

- Planificacion multi-paso en entornos textuales: genera secuencias de acciones (ir a, coger, abrir, examinar, calentar, enfriar, limpiar, colocar) para completar tareas de ALFWorld.
- Comprension de instrucciones en lenguaje natural referidas a objetos y ubicaciones dentro del entorno.
- Razonamiento sobre estado del mundo: mantiene coherencia sobre la ubicacion de objetos y el progreso de la tarea a lo largo de episodios de hasta 50 pasos.
- Generacion de acciones en formato de agente (texto estructurado segun el protocolo de ALFWorld).
- Capacidades heredadas de Llama 3.2 Instruct: generacion de texto, razonamiento basico y codigo, aunque degradadas por el ajuste fino especializado.
- Soporte de tool calling: no disponible de forma nativa en este checkpoint; el ajuste esta orientado a acciones de ALFWorld.
- Capacidades multilingues: no verificadas; el entrenamiento es en ingles.

## Casos de uso

- Investigacion en agentes LLM: linea base de imitacion para comparar con metodos de RL, experiencia temprana o self-play en ALFWorld y entornos similares.
- Evaluacion de tecnicas de ajuste fino: referencia reproducible para estudiar el efecto del numero de actualizaciones, tamano de batch y datos expertos en la tasa de exito agentica.
- Destilacion de politicas para entornos textuales: usar el modelo como profesor o generador de trayectorias en dominios con estructura similar a ALFWorld (TextWorld, ScienceWorld, BabyAI textual).
- Estudio de generalizacion sim-a-sim: analizar la transferencia desde partidas de entrenamiento a valid_seen y, potencialmente, a splits no vistos.
- Prototipado de asistentes de tareas domesticas simuladas: validar pipelines de agente (parser de acciones, gestor de estado, bucle de interaccion) antes de invertir en modelos mayores.
- Analisis de fallos y robustez: examinar los episodios fallidos del 22,7% restante para caracterizar modos de error (objetos no encontrados, bucles de accion, pasos agotados).
- Docencia y experimentacion con recursos limitados: un modelo de 3B que cabe en una sola GPU consumer permite reproducir experimentos de agentes sin infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 77,3% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 4.096 tokens, aproximadamente 10-12 GB en total.
- VRAM estimada en cuantizacion 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,5 GB.
- GPU recomendadas: A100 40 GB o H100 para reproducir el entrenamiento; para inferencia basta una RTX 3090, RTX 4090 o similar con 12 GB o mas en bf16.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4090, entre otras, con cuantizacion o en bf16 segun VRAM.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con accelerate.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este) | 3,6B | 4.096 en entrenamiento | 77,3% (valid_seen) | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible | llama3.2 | Hugging Face |
| Alternativas agenticas de 7B-8B en ALFWorld | 7-8B | variable | no disponible en la informacion proporcionada | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion con el modelo base y a la ausencia de cifras publicadas para alternativas.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino sobre ALFWorld degrada previsiblemente las capacidades generales de Llama 3.2 Instruct; no debe usarse como modelo de proposito general.
- Puntuacion optimista: no hay conjunto de validacion separado; el 77,3% se obtuvo sobre el mismo test usado para seleccionar checkpoint, por lo que la cifra real de generalizacion puede ser inferior.
- Checkpoint intermedio: los pesos corresponden a la actualizacion 3.500 de 5.234; la programacion no finalizo y no se incluye el estado del optimizador, lo que limita reanudar el entrenamiento.
- Riesgo de alucinacion: como todo LLM, puede generar acciones o afirmaciones sobre objetos inexistentes en el entorno; el bucle del agente debe validar las acciones contra el estado real.
- Sesgos: no documentados por el autor; hereda los sesgos de Llama 3.2 Instruct y los del corpus de ALFWorld, de dominio acotado.
- Idioma: entrenado en ingles; el rendimiento en castellano no esta verificado.
- Contexto: el entrenamiento usa 4.096 tokens como maximo; no se ha validado el comportamiento con contextos mas largos pese al contexto nativo de 128K del modelo base.
- Licencia: sujeta a la Llama 3.2 Community License; revisar las restricciones de uso comercial y la clausula de nomenglatura "Built with Llama" antes de cualquier despliegue.
- Volumen de uso bajo: 45 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la calidad del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.3500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Entorno ALFWorld: https://alfworld.github.io/
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- DeepSpeed: https://github.com/microsoft/DeepSpeed
