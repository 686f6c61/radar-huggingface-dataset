# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1000.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.1000.5234 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus, orientado a la resolucion de tareas de agente en el entorno ALFWorld (un benchmark de navegacion y manipulacion de objetos en texto). El modelo aprende mediante imitacion supervisada sobre las trayectorias expertas (gold walkthroughs) incluidas en el dataset osunlp/early-experience, siguiendo el metodo "Agent Learning via Early Experience" descrito en el articulo arXiv 2510.08558.

El checkpoint publicado corresponde a la actualizacion 1.000 de un calendario de 5.234 actualizaciones, es decir, aproximadamente 0,75 epocas sobre 21.335 filas de entrenamiento. Se trata, por tanto, de un modelo intermedio de un proceso de entrenamiento mas largo, no de un modelo final convergido. El autor reporta una tasa de exito del 78,9% sobre 128 episodios del split valid_seen de ALFWorld.

Con 3.606.752.256 parametros reales y un repositorio de 7,2 GB en safetensors, el modelo hereda la arquitectura y la licencia Llama 3.2 del modelo base. Su relevancia es acotada: es una pieza de investigacion sobre entrenamiento de agentes, no un modelo de proposito general, y su utilidad practica queda restringida al dominio ALFWorld o a entornos de agente muy similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); el modelo base soporta hasta 128K, no verificado en este checkpoint |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16; no se han publicado versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (hereda el multilingueismo del modelo base, no evaluado) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |
| Checkpoint | actualizacion 1.000 de 5.234 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (todos los parametros, sin LoRA ni adaptadores) del transformer decoder-only Llama-3.2-3B-Instruct. El entrenamiento se realizo con LlamaFactory en bf16 con gradient checkpointing, sobre 4 GPU A100 de 40 GB en paralelo de datos con DeepSpeed ZeRO-2. Se uso paged AdamW de 8 bits con tasa de aprendizaje 1e-05, calendario cosine con 3% de warmup y semilla 0. El tamano de lote fue de 16 filas por actualizacion (4 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre cada turno del asistente en filas multiturno (cada respuesta es un objetivo).

Los datos proceden del dataset osunlp/early-experience, concretamente de las partidas de entrenamiento de ALFWorld con trayectorias expertas extraidas de los gold walkthroughs del propio entorno: 21.335 filas. El checkpoint publicado corresponde a la actualizacion 1.000 de un total de 5.234 (0,75 epocas). No se incluye el estado del optimizador, solo los pesos. El metodo subyacente es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina aprendizaje por imitacion con experiencia temprana del agente. No se reporta uso de RLHF ni DPO.

## Capacidades

- Resolucion de tareas de agente en texto dentro del entorno ALFWorld: navegacion entre habitaciones, localizacion de objetos, manipulacion (tomar, calentar, enfriar, limpiar, examinar) y entrega de objetos.
- Generacion de secuencias de acciones multi-paso con formato de agente (observacion, pensamiento, accion), heredado del modelo base y adaptado por el ajuste.
- Aprendizaje por imitacion de trayectorias expertas: reproduce estrategias de los gold walkthroughs.
- Capacidades generales del modelo base Llama-3.2-3B-Instruct (generacion de texto, razonamiento basico, codigo) potencialmente conservadas, aunque no evaluadas tras el ajuste y probablemente degradadas por el sesgo hacia el dominio ALFWorld.
- Soporte de tool calling / function calling: no disponible de forma nativa en este checkpoint; el formato de accion es especifico de ALFWorld.
- Capacidades multilingues: no disponibles ni evaluadas.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: usar el checkpoint como punto de partida o referencia para estudiar el efecto de la imitacion sobre trayectorias expertas en ALFWorld, comparando la actualizacion 1.000 con checkpoints posteriores del mismo calendario.
- Reproduccion de experimentos: servir como baseline para replicar los resultados del articulo arXiv 2510.08558 o para comparar variantes de datos (por ejemplo, early experience frente a imitacion pura).
- Evaluacion de agentes en entornos textuales: integrar el modelo en el bucle de evaluacion de ALFWorld (valid_seen) para medir tasas de exito con temperatura 0,4 y hasta 50 pasos, tal como describe el autor.
- Generacion de trayectorias sinteticas: emplear el modelo para producir rollouts de agente que sirvan como datos adicionales de entrenamiento o para analisis de errores.
- Estudio de degradacion de capacidades: analizar hasta que punto un ajuste fino de dominio estrecho (ALFWorld) afecta a las capacidades generales del modelo base Llama-3.2-3B-Instruct.
- Prototipado de pipelines de agente: usar el modelo como componente de un sistema mayor que necesite un planificador de acciones en dominios de tipo "textworld" antes de sustituirlo por un modelo mayor.
- Docencia y demos: ilustrar el ciclo completo de ajuste fino de un agente sobre un benchmark concreto con hardware asequible (4 x A100 40GB para entrenamiento).

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ALFWorld valid_seen | Tasa de exito | 78,9% | 128 episodios, hasta 50 pasos, temperatura 0,4, top-p 1,0, worker seeds 1000+ |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se han publicado versiones cuantizadas oficiales, habria que generarlas).
- GPU recomendadas: A100 40GB u 80GB, H100, L40S para despliegue en produccion; el entrenamiento se realizo en 4 x A100 40GB.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 (24 GB) y potencialmente en RTX 4070 Ti / 4080 (16 GB) con cuantizacion; en bf16 cabe en tarjetas de 12 GB o mas con contexto corto.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversion a GGUF), transformers con accelerate. No hay configuracion de despliegue publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL_bs16_IL.1000.5234 | 3,6B | 4.096 (entrenamiento) | 78,9% valid_seen | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | no disponible (no especializado en agentes) | llama3.2 | Hugging Face |
| Otros checkpoints del mismo autor (mismo calendario) | 3,6B | 4.096 | no disponible en la informacion proporcionada | llama3.2 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria (agentes ajustados para ALFWorld) en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 1.000 de 5.234; no es el modelo final del calendario y su rendimiento podria mejorar con mas entrenamiento.
- Evaluacion optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo test, por lo que el 78,9% es una estimacion al alza.
- Dominio muy estrecho: entrenado exclusivamente sobre trayectorias de ALFWorld; fuera de ese entorno es probable que el modelo produzca acciones o formatos invalidos.
- Posible degradacion de capacidades generales: el ajuste fino completo sobre un unico dominio puede erosionar las habilidades conversacionales y de razonamiento del modelo base.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar objetos, ubicaciones o acciones no presentes en la observacion; en ALFWorld esto se traduce en acciones invalidas.
- Sesgos: no evaluados ni documentados por el autor; hereda los sesgos del modelo base.
- Limitaciones de contexto: el entrenamiento uso 4.096 tokens; no se ha verificado el comportamiento con contextos mas largos aunque el modelo base los soporte.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Meta y requisitos de atribucion "Built with Llama"); revisar antes de uso comercial.
- Sin estado del optimizador: solo se publican pesos, por lo que no es posible reanudar el entrenamiento desde este checkpoint.
- Idiomas no documentados: no se ha evaluado el comportamiento multilingue tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.1000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Articulo del metodo: https://arxiv.org/abs/2510.08558 (Agent Learning via Early Experience, Zhang et al.)
- Framework de entrenamiento: https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
