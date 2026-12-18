# sitao/X-Tree-ScienceWorld-RLVR-3B

## Resumen

X-Tree-ScienceWorld-RLVR-3B es un modelo de lenguaje de 3.086 millones de parametros (3,09B) desarrollado por el autor sitao (Sitao Cheng) como parte del articulo de investigacion *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*, aceptado en ICLR 2027. El modelo es un fine-tuning de Qwen/Qwen2.5-3B-Instruct orientado a actuar como agente en el entorno ScienceWorld, un banco de pruebas de razonamiento cientifico interactivo.

La propuesta tecnica de X-Tree consiste en minar las rutinas que se repiten a lo largo de las trayectorias de un agente y tokenizarlas en un arbol de habilidades reutilizables sin invocar a un LLM en el proceso de extraccion. Ese arbol se emplea despues para guiar el entrenamiento por refuerzo, en concreto con GRPO y una recompensa de tipo RLVR que combina el resultado de la tarea con un bonus por cada habilidad del arbol ejecutada mientras la puntuacion de la tarea aumenta.

El checkpoint publicado es una de las tres semillas de entrenamiento que sustentan la media reportada en el articulo (concretamente la semilla mas cercana a esa media). Es relevante ahora porque demuestra que es posible mejorar la generalizacion de agentes de 3B parametros en entornos de razonamiento sin aumentar el tamano del modelo, aplicando una senal de recompensa estructurada derivada de experiencia reutilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tuning de Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | qwen-research (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Dataset de entrenamiento | sitao/X-Tree |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3,09B parametros con atencion causal estandar. Sobre esa base se aplica un calentamiento SFT con 200 trayectorias del entorno ScienceWorld, seguido de un entrenamiento por refuerzo con verificacion de resultado (RLVR) mediante GRPO durante 100 pasos, con 8 rollouts por tarea, sobre el harness de ScienceWorld de RLVMR y con los tipos de tarea vistos en los folds G0/G1.

La innovacion principal reside en la recompensa: X-Tree mina las rutinas recurrentes de las trayectorias en un arbol de habilidades sin realizar llamadas a un LLM, y la recompensa de cada episodio combina el resultado final con un bonus por cada habilidad del arbol ejecutada mientras la puntuacion de la tarea sube. El peso del bonus se reduce a medida que aumentan los aciertos; a esta escala, el peso lee el resultado del propio rollout. La receta completa se encuentra en la seccion 4 y el apendice del articulo, y el script de entrenamiento es `sciworld/scripts/run_rlvr.sh` del repositorio de codigo (con `SCALE=3b FOLD=g01`).

## Capacidades

- Generacion de texto en ingles orientada a agentes interactivos.
- Ejecucion de tareas de razonamiento cientifico en el entorno ScienceWorld (experimentos, manipulacion de objetos, mediciones, deducciones).
- Razonamiento multi-paso con planificacion de acciones hasta un maximo de 30 acciones por episodio en la evaluacion.
- Seguimiento del formato de prompt especifico de RLVMR para ScienceWorld, construido por `sciworld/eval/eval_sciworld.py`.
- Reutilizacion de habilidades extraidas del arbol X-Tree durante la resolucion de tareas.
- Capacidad conversacional (etiqueta `conversational` en el Hub) heredada del modelo base.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en agentes de razonamiento cientifico: el modelo sirve como linea base reproducible para evaluar tecnicas de RLVR en ScienceWorld sobre los folds G0 y G1, usando el script de evaluacion oficial.
- Entrenamiento de agentes con recompensas estructuradas: el checkpoint y la receta de X-Tree permiten reproducir el pipeline completo (minado del arbol, bonus de habilidades, GRPO) en entornos con verificador de resultado.
- Generacion de datos sinteticos de trayectorias: el modelo puede desplegarse para producir rollouts etiquetados por exito en tareas de laboratorio simulado, utiles para destilar modelos mayores o para aumentar datasets de agentes.
- Evaluacion comparativa de tecnicas de RL: al ser una de tres semillas publicadas, permite medir la varianza entre semillas de un mismo metodo frente a baselines SFT o RLVR sin bonus.
- Prototipado de agentes en entornos de bajo coste computacional: con 3,09B parametros es viable ejecutar rollouts masivos en una GPU consumer para experimentos de ablacion.
- Estudio de generalizacion a variaciones de tarea: el fold G1 (tipos vistos con nuevas variaciones) permite analizar hasta que punto las habilidades del arbol transfieren a configuraciones no vistas.
- Referencia para diseno de recompensas en RLVR: el mecanismo de bonus por habilidad ejecutada con incremento de puntuacion es un patron reutilizable en otros dominios con verificador.

## Benchmarks y rendimiento

La model card describe el protocolo de evaluacion (decodificacion greedy, maximo 30 acciones, exito = puntuacion de tarea 100, folds G0 y G1) pero no incluye los valores numericos obtenidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,2 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,1 GB de pesos; en 4 bits, alrededor de 1,6 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3090, RTX 4090, A10G, L4 o superiores son adecuadas. En cuantizacion 4 bits cabe en GPUs consumer de 4-6 GB como RTX 3060.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documentan recetas para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-3B | 3,09B | no disponible | Agente ScienceWorld con RLVR y bonus X-Tree | qwen-research | Hugging Face (sitao) |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | no disponible en la informacion | Instruct generalista, base del anterior | qwen-research | Hugging Face |
| Otros agentes ScienceWorld basados en Qwen2.5-3B | no disponible | no disponible | RLVR/GRPO sin bonus de arbol | no disponible | no disponible |

No se dispone de datos numericos de rendimiento para comparar directamente con alternativas; la comparativa se limita a parametros, licencia y enfoque.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Especializado en el entorno ScienceWorld y en el formato de prompt de RLVMR; fuera de ese dominio su comportamiento como agente no esta validado.
- Riesgo de alucinacion inherente a un modelo de 3,09B parametros, especialmente en tareas fuera de la distribucion de entrenamiento.
- La evaluacion se limita a los folds G0 y G1 (tipos de tarea vistos); no hay datos publicados sobre generalizacion a tipos de tarea no vistos.
- Licencia qwen-research: restringe el uso comercial; es necesario revisar los terminos enlazados en la model card antes de cualquier despliegue en produccion.
- El checkpoint corresponde a una unica semilla de entrenamiento (la mas cercana a la media de tres); el rendimiento puede variar entre semillas.
- No se documentan longitudes de contexto, tipos de cuantizacion soportados ni resultados de benchmarks en la informacion disponible.
- La fecha de creacion del repositorio (2026-12-18) y la referencia al articulo (ICLR 2027) son posteriores a la fecha actual; conviene verificar la vigencia de los enlaces antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Articulo (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
