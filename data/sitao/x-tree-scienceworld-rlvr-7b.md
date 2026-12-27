# sitao/X-Tree-ScienceWorld-RLVR-7B

## Resumen
X-Tree-ScienceWorld-RLVR-7B es un modelo de lenguaje afinado para actuar como agente en el entorno ScienceWorld, desarrollado por Sitao Cheng y colaboradores en el marco del articulo ICLR 2027 "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization". Parte de Qwen/Qwen2.5-7B-Instruct (7.615.616.512 parametros) y se entrena mediante SFT sobre 200 trayectorias seguido de RLVR con GRPO, incorporando una bonificacion por ejecutar habilidades minadas en un arbol X-Tree de rutinas reutilizables.

El modelo resuelve el problema de la generalizacion eficiente de agentes en tareas cientificas interactivas: en lugar de depender solo de la recompensa final, recibe una senal adicional por reutilizar habilidades extraidas de trayectorias previas sin coste de llamadas a LLM. Es relevante porque ofrece una receta reproducible (SFT corto + 100 pasos de GRPO) sobre un modelo base abierto y una licencia permisiva (Apache 2.0).

Por su naturaleza, es un modelo especializado en toma de decisiones secuenciales en texto para ScienceWorld, no un asistente generalista; su idioma de entrenamiento declarado es el ingles y su contexto y cuantizaciones dependen del modelo base Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen2.5-7B-Instruct (familia Qwen2) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (hereda la de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la model card (pesos safetensors; cuantizacion posible via herramientas estandar de Qwen2/GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de unos 7,6 mil millones de parametros con pesos en safetensors y pipeline text-generation. El entrenamiento consta de dos fases: primero un SFT warm start sobre 200 trayectorias de ScienceWorld, y despues RLVR con GRPO sobre el harness de ScienceWorld de RLVMR, restringido a los tipos de tarea vistos en los pliegues de evaluacion G0/G1.

La innovacion en RL consiste en una bonificacion basada en el arbol X-Tree: el metodo mina rutinas recurrentes en las trayectorias del agente y las organiza en un arbol de habilidades reutilizables sin llamadas a LLM; durante GRPO se anade una recompensa extra al resultado por ejecutar habilidades minadas, con mayor peso para habilidades mas profundas. El peso de esta bonificacion decrece a medida que la politica acierta con mas frecuencia (lambda0 = 0.75, w_ref = 0.4). El entrenamiento se realizo en 100 pasos de GRPO con 8 rollouts por tarea, con la configuracion SCALE=7b FOLD=g01.

## Capacidades
- Generacion de texto conversacional orientada a interacciones en ScienceWorld.
- Razonamiento multi-paso y toma de decisiones secuenciales en entornos interactivos (maximo 30 acciones por episodio en evaluacion).
- Uso de rutinas o habilidades reutilizables minadas en el arbol X-Tree durante la ejecucion.
- Capacidad especial de agente cientifico dentro del entorno ScienceWorld con su formato de prompt especifico (construido por sciworld/eval/eval_sciworld.py).
- Modelo ajustado con reinforcement learning (GRPO) sobre recompensa de resultado mas bonificacion por habilidades.
- No hay evidencia en la informacion disponible de soporte de tool calling generico, vision, audio, thinking mode ni de agentes fuera del entorno ScienceWorld.
- Capacidades multilingues limitadas al ingles declarado.

## Casos de uso
- Evaluacion de agentes en ScienceWorld: ejecutar los pliegues G0 y G1 con el script sciworld/eval/run_eval.sh para medir tasa de exito (score 100 en 30 acciones) en tipos de tarea vistos y nuevas variaciones.
- Investigacion en reinforcement learning para agentes: usar el modelo como referencia o punto de partida en experimentos de GRPO con recompensas basadas en habilidades reutilizables.
- Reproduccion de resultados del paper: aplicar la receta sciworld/scripts/run_rlvr.sh con SCALE=7b FOLD=g01 para replicar el experimento sobre Qwen2.5-7B-Instruct.
- Estudio de curriculum y generalizacion: comparar el comportamiento en tareas vistas (G0) frente a variaciones nuevas (G1) para analizar transferencia de rutinas.
- Base para ajuste posterior: servir como checkpoint SFT+RL ya orientado a agente que se puede usar como inicializacion para entornos mas amplios o experimentos de RLVR adicionales.
- Evaluacion comparativa de metodos de tokenizacion de experiencia: usarlo frente a baselines RLVR sin bonificacion X-Tree para medir el impacto del bonus en la eficiencia de aprendizaje.
- Docencia y formacion en agentes: demostrar un flujo completo de SFT corto + GRPO con un modelo abierto de 7 B y harness publico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (maximo 30 acciones, exito si score = 100, pliegues G0 y G1 sobre ScienceWorld de RLVMR) pero no incluye las cifras obtenidas.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card; por tamano (~7,6 B) el peso en bf16 ronda 15 GB, por debajo de 8 GB en cuantizaciones de 4 bits (estimacion estandar para modelos Qwen2.5-7B, no confirmada en la informacion).
- GPU recomendadas: no disponible en la model card. Para entrenamiento/GRPO con 8 rollouts por tarea se necesita memoria muy superior a la de inferencia.
- Compatibilidad con GPU consumer: presumiblemente si en cuantizaciones 4-8 bits (heredado de Qwen2.5-7B), no verificado en la model card.
- Opciones de despliegue: transformers (tag text-generation-inference), endpoints_compatible; compatible con TGI por los tags. Otras opciones (vLLM, llama.cpp, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-7B | ~7,6 B | no disponible | sin datos | Apache 2.0 | Hugging Face (sitao) |
| Qwen/Qwen2.5-7B-Instruct (base) | ~7,6 B | no disponible | sin datos en esta ficha | Apache 2.0 | Hugging Face |
| Otros agentes RLVR de ScienceWorld | no disponible | no disponible | sin datos | no disponible | no disponible |

No se dispone de modelos comparables adicionales con datos verificables en la informacion proporcionada; la comparacion natural es frente al modelo base Qwen2.5-7B-Instruct, que no esta especializado en ScienceWorld.

## Limitaciones y advertencias
- Dominio restringido al entorno ScienceWorld; su utilidad fuera de tareas cientificas interactivas no esta documentada.
- Idiomas: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion: como modelo de lenguaje de 7 B no se descarta, aunque la tarea es de accion en entorno con recompensa.
- Contexto maximo y cuantizaciones aceptadas no estan documentados; conviene heredar y verificar los valores de Qwen2.5-7B-Instruct.
- El formato de prompt debe coincidir con el usado por RLVMR (eval_sciworld.py); usar otro formato puede degradar el rendimiento.
- Entrenamiento con pocas trayectorias en SFT (200) y 100 pasos de GRPO sobre un subconjunto de tipos de tarea (G0/G1); la generalizacion a tareas no vistas (G2/G3 del harness) no esta garantizada.
- Licencia Apache 2.0: uso comercial permitido con atribucion y distribucion de la licencia; revisar condiciones del modelo base Qwen2.5-7B-Instruct.
- Repo de 15,2 GB: requiere espacio de almacenamiento y ancho de banda considerables.

## Enlaces
- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree (y tag dataset:sitao/X-Tree)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
