# sitao/X-Tree-ScienceWorld-RLVR-1.5B

## Resumen

X-Tree-ScienceWorld-RLVR-1.5B es un modelo de agente especializado en el entorno ScienceWorld, desarrollado por Sitao Cheng y colaboradores y presentado en el paper de ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. Se trata de un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct (1.543.714.304 parametros) entrenado con aprendizaje por refuerzo verificable (RLVR) mediante GRPO, en el que la recompensa combina el resultado de la tarea con un bonus por ejecutar habilidades reutilizables extraidas de trayectorias previas (el arbol X-Tree).

El modelo resuelve un problema concreto: la generalizacion eficiente de agentes en entornos interactivos de texto con presupuesto de pasos limitado. En lugar de depender de llamadas a un LLM para descubrir rutinas, X-Tree mina sin coste de inferencia los patrones que se repiten en las trayectorias y los usa para guiar el entrenamiento, de modo que el agente aprende a reutilizar habilidades en tareas nuevas del mismo tipo.

Es relevante ahora porque demuestra que un modelo de 1.5B parametros, desplegable en una GPU de consumo, puede alcanzar comportamiento de agente competente en ScienceWorld cuando se le dota de una senal de recompensa estructurada en lugar de escalar el tamano del modelo. La licencia es Apache 2.0 y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado para uso como agente |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en safetensors; al ser Qwen2 son compatibles con cuantizacion estandar GGUF/AWQ/GPTQ, aunque el autor no lo documenta) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 3.1 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar. Sobre esa base se aplica un calentamiento SFT con 200 trayectorias de ScienceWorld y, a continuacion, RLVR con GRPO durante 100 pasos, con 8 rollouts por tarea, sobre el harness de ScienceWorld de RLVMR y con los tipos de tarea vistos (configuracion de folds G0/G1).

La innovacion tecnica es la recompensa aumentada con el bonus de habilidades X-Tree: la recompensa de un episodio es su resultado final mas un bonus por cada habilidad minada del arbol X-Tree que el episodio ejecuta mientras la puntuacion de la tarea aumenta. El peso del bonus se reduce a medida que crecen los aciertos; a esta escala, el peso refleja la tasa de exito del lote completo. Las habilidades del arbol se extraen sin llamadas a un LLM, lo que reduce el coste del pipeline de datos. El checkpoint publicado es una de las tres semillas de entrenamiento del paper, concretamente la mas cercana a la media reportada.

## Capacidades

- Generacion de texto y razonamiento orientado a la resolucion de tareas interactivas de texto.
- Actuacion como agente en entornos con acciones discretas y observaciones en lenguaje natural (ScienceWorld): seleccion de acciones paso a paso.
- Razonamiento multi-paso con presupuesto de hasta 30 acciones por episodio en la evaluacion del autor.
- Reutilizacion de habilidades: el entrenamiento con el bonus X-Tree favorece la ejecucion de rutinas que ya han funcionado en tareas del mismo tipo.
- Formato conversacional (chat template de Qwen2.5-Instruct) y prompt especifico de ScienceWorld de RLVMR.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; el modelo esta especializado en el protocolo de acciones de ScienceWorld, no en APIs genericas.
- Capacidades multilingues: limitadas al ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Evaluacion de agentes en entornos scientificos simulados: el modelo puede ejecutarse directamente con el harness de RLVMR (`sciworld/eval/run_eval.sh`) para reproducir los resultados en los folds G0 y G1, sirviendo como linea base de 1.5B para comparar metodos de RL para agentes.
- Investigacion en RLVR y recompensas estructuradas: util como punto de partida para experimentar con bonus de habilidades, curricula o recompensas densas en entornos de texto, ya que el recetario completo (`run_rlvr.sh`, `SCALE=1.5b FOLD=g01`) esta publicado.
- Prototipado de agentes en GPU de consumo: con 1.5B parametros y safetensors, cabe en tarjetas de 8-16 GB y permite iterar sobre politicas de agente sin infraestructura de cluster.
- Generacion sintetica de trayectorias de ScienceWorld: el modelo puede usarse para producir rollouts que alimenten pipelines de destilacion o de minado de habilidades con X-Tree.
- Demostracion de generalizacion a variaciones nuevas: el fold G1 evalua tipos de tarea vistos con variaciones nuevas, por lo que el modelo sirve para medir robustez ante cambios en el enunciado y en el estado inicial.
- Benchmarking de metodos de minado de experiencia: al ser una semilla concreta del paper, permite comparar tecnicas de tokenizacion de experiencia frente a la recompensa de resultado puro.
- Educacion y divulgacion: ejemplo reproducible de un pipeline SFT + GRPO sobre un entorno de agentes, con codigo, datos y checkpoint abiertos.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe la metodologia de evaluacion (decodificacion greedy, maximo 30 acciones, exito = puntuacion de tarea 100, folds G0 y G1) y remite al paper para los resultados, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.1 GB en FP16/BF16 (pesos de 1.54B parametros), en torno a 1.6-2 GB en cuantizacion de 8 bits y 1-1.2 GB en 4 bits.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM en FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo no aprovecha el exceso de memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna con 8 GB o mas, incluso en 4 bits en tarjetas de 4 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y, al derivar de Qwen2.5, es compatible con llama.cpp, Ollama y vLLM si se convierte a GGUF o se sirve con el backend de Qwen2; el autor no documenta estas rutas.
- Latencia y throughput estimados: no disponibles. La evaluacion usa decodificacion greedy con hasta 30 acciones por episodio, lo que sugiere episodios cortos y coste bajo por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-1.5B | 1.5B | no disponible | Agente ScienceWorld con RLVR y bonus X-Tree | Apache 2.0 | Hugging Face (sitao) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens (segun documentacion de Qwen2.5; no verificado en la informacion proporcionada) | Instrucciones generales | Apache 2.0 | Hugging Face (Qwen) |
| Agentes ScienceWorld de 1.5B con RLVR sin bonus X-Tree | 1.5B | no disponible | Agente ScienceWorld con recompensa de resultado | no disponible | no disponible |

La comparativa directa con otros agentes ScienceWorld del mismo tamano no esta disponible en la informacion proporcionada; el paper reporta la media de tres semillas frente a la configuracion sin bonus, pero las cifras no se incluyen en la model card.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para el formato de prompt y el espacio de acciones de ScienceWorld (RLVMR); fuera de ese entorno su comportamiento como asistente general no esta garantizado y probablemente degrade respecto al Qwen2.5-1.5B-Instruct original.
- Solo ingles: la model card declara unicamente `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones o justificaciones plausibles pero invalidas en el entorno; la evaluacion exige puntuacion 100 y hasta 30 acciones, lo que penaliza episodios largos o erroneos.
- Presupuesto de acciones limitado: los resultados se miden con un maximo de 30 acciones; tareas que requieran secuencias mas largas no estan cubiertas.
- Generalizacion acotada: la evaluacion se limita a los folds G0 (tipos vistos) y G1 (tipos vistos con variaciones nuevas); no hay evidencia publicada de generalizacion a tipos de tarea no vistos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct impone sus propios terminos, que deben revisarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente del checkpoint.
- El checkpoint es una sola semilla de tres; el rendimiento puede variar respecto a la media del paper.
- No se documentan longitudes de contexto, cuantizaciones soportadas ni requisitos de hardware en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
