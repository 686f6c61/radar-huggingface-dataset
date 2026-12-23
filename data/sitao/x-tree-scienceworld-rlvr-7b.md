# sitao/X-Tree-ScienceWorld-RLVR-7B

## Resumen

X-Tree-ScienceWorld-RLVR-7B es un modelo de lenguaje especializado en agentes, desarrollado por sitao (Sitao Cheng y colaboradores) y presentado en el paper de ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. Se trata de un fine-tuning de Qwen/Qwen2.5-7B-Instruct (7.615.616.512 parametros) entrenado con aprendizaje por refuerzo verificable (RLVR) para resolver tareas del entorno ScienceWorld, un benchmark de razonamiento cientifico interactivo.

La innovacion principal es el metodo X-Tree, que extrae sin llamadas a LLM las rutinas que se repiten en las trayectorias de un agente y las organiza en un arbol de habilidades reutilizables. Ese arbol se usa para guiar el entrenamiento mediante una bonificacion (skill bonus) anadida a la recompensa del episodio. El modelo es relevante porque muestra como estructurar experiencia reutilizable mejora la generalizacion de agentes en tareas de varios pasos con presupuesto de acciones limitado (30 acciones por episodio en evaluacion).

El modelo esta publicado en Hugging Face con licencia Apache 2.0, en formato safetensors y con soporte para transformers y text-generation-inference. Su alcance es acotado: es un agente de dominio especifico para ScienceWorld, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 15,2 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parametros. Sobre esa base se aplica un calentamiento SFT con 200 trayectorias y despues RLVR con GRPO: 100 pasos de GRPO con 8 rollouts por tarea, sobre el harness de ScienceWorld de RLVMR y con los tipos de tarea vistos (configuracion de folds G0/G1).

La recompensa de cada episodio combina el resultado de la tarea con una bonificacion por cada habilidad del arbol X-Tree que el episodio ejecuta mientras la puntuacion de la tarea sube. El peso de esa bonificacion decrece a medida que aumentan los aciertos; segun la model card, a esta escala el peso refleja el resultado del propio rollout. El arbol de habilidades se mina sin llamadas a LLM, a partir de las rutinas recurrentes de las trayectorias. La receta completa esta en `sciworld/scripts/run_rlvr.sh` del repositorio de codigo (`SCALE=7b FOLD=g01`).

## Capacidades

- Generacion de texto en ingles orientada a la resolucion de tareas de ScienceWorld mediante acciones interactivas.
- Razonamiento multi-paso y planificacion de secuencias de acciones con un limite de 30 acciones por episodio en evaluacion.
- Comportamiento de agente en entorno interactivo: interpreta observaciones y emite acciones.
- Uso de habilidades reutilizables aprendidas durante el RLVR (arbol X-Tree) para guiar la ejecucion.
- Decodificacion greedy en la evaluacion oficial.
- No se documentan capacidades de tool calling generico, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no disponible: solo se declara ingles.

## Casos de uso

- Investigacion en agentes RLVR: el modelo sirve como referencia reproducible para estudiar como la experiencia estructurada en arbol mejora la generalizacion en tareas de tipos vistos y variaciones nuevas (folds G0/G1).
- Evaluacion de metodos de mineria de habilidades: permite comparar el efecto de la bonificacion X-Tree frente a RLVR sin bonificacion usando el mismo harness de ScienceWorld y el mismo presupuesto de 30 acciones.
- Desarrollo de agentes cientificos simulados: el modelo puede integrarse en entornos ScienceWorld para resolver tareas de quimica, fisica y biologia basicas de forma interactiva.
- Generacion de trayectorias de entrenamiento: sus rollouts pueden usarse para extraer rutinas y construir arboles de habilidades para otros modelos.
- Baseline en benchmarks de agentes: sirve como punto de comparacion para modelos de 7B en tareas de razonamiento cientifico multi-paso.
- Prototipado de pipelines de evaluacion: la receta de evaluacion (`sciworld/eval/run_eval.sh`) permite reproducir resultados con decodificacion greedy y criterio de exito de puntuacion 100.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (decodificacion greedy, maximo 30 acciones, exito = puntuacion de tarea 100, folds G0 y G1) y el comando para reproducirlo, pero no incluye la tabla de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7.615.616.512 parametros, en fp16 se situa en torno a 15 GB de pesos, y el repo ocupa 15,2 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado; por tamano de pesos, encaja en GPUs de 24 GB en fp16 y en GPUs de 16 GB con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: transformers y text-generation-inference (tags del Hub), endpoints compatibles; no se documentan otras.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-7B | 7.615.616.512 | no disponible | apache-2.0 | Agente ScienceWorld con RLVR y bonificacion X-Tree |
| Qwen/Qwen2.5-7B-Instruct | 7.615.616.512 | no disponible | apache-2.0 (modelo base) | Instrucciones generales |
| Otros agentes ScienceWorld de 7B | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de agentes ScienceWorld no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es el post-entrenamiento SFT + RLVR con GRPO y la bonificacion X-Tree.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente para ScienceWorld con tipos de tarea vistos (folds G0/G1); no es un modelo generalista.
- Solo ingles; no se declara soporte multilingue.
- Riesgo de alucinacion en observaciones o acciones fuera de la distribucion de ScienceWorld.
- El exito se mide con puntuacion 100 en un maximo de 30 acciones; el rendimiento fuera de ese protocolo no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen2.5-7B-Instruct.
- No se documentan sesgos especificos ni datos de composicion del entrenamiento mas alla de las 200 trayectorias SFT y los 100 pasos GRPO.
- El modelo es reciente (creado en diciembre de 2026) y tiene muy poca traccion en el Hub (117 descargas, 0 likes), por lo que la validacion comunitaria es escasa.
- No hay datos de cuantizacion publicados; desplegarlo en entornos con VRAM limitada requiere cuantizarlo por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
