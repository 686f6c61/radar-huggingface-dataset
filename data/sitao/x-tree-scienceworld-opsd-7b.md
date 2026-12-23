# sitao/X-Tree-ScienceWorld-OPSD-7B

## Resumen

X-Tree-ScienceWorld-OPSD-7B es un modelo de lenguaje especializado en agentes para el entorno ScienceWorld, desarrollado por sitao (Sitao Cheng y colaboradores) y presentado en el paper de ICLR 2027 "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization". Se construye mediante fine-tuning del modelo base Qwen/Qwen2.5-7B-Instruct (7.615.616.512 parametros) y esta orientado a la resolucion de tareas cientificas interactivas mediante razonamiento multi-paso y uso de herramientas.

Su relevancia reside en la metodologia de entrenamiento: X-Tree extrae rutinas recurrentes de trayectorias de agente y las organiza en un arbol de habilidades reutilizables sin invocar a un LLM, y despues utiliza ese banco de habilidades para guiar la destilacion on-policy (OPSD) combinada con GRPO. El resultado es un agente de 7B que generaliza a variaciones nuevas de tipos de tarea vistos, con una receta reproducible publicada en el repositorio de codigo.

El modelo esta liberado bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con transformers y text-generation-inference. Su alcance es acotado: es un agente de dominio especifico para ScienceWorld, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.615.616.512 parametros. El entrenamiento consta de tres fases segun la model card: un warm start de SFT sobre 200 trayectorias; a continuacion, destilacion on-policy (OPSD) guiada por el banco de habilidades X-Tree; y finalmente GRPO sobre la recompensa de resultado. La funcion de recompensa combinada es la recompensa de outcome mas 0.01 x mean_t g_t (log pi_teacher - log pi_student), donde g_t = sigmoid(5 (delta_t - 0.1)) y delta_t es el mismo log-ratio mantenido fijo. El profesor es la politica SFT congelada que lee la skill card de X-Tree de la tarea en su prompt, mientras que el estudiante solo ve la tarea.

El procedimiento se ejecuta durante 100 pasos de GRPO con 8 rollouts por tarea sobre el harness de ScienceWorld de RLVMR, en el ajuste de tipos de tarea vistos (fold G0/G1). La innovacion tecnica destacable es la construccion del arbol X-Tree, que mina rutinas recurrentes en trayectorias de agente sin llamadas a un LLM y las reutiliza como guia de entrenamiento. La receta completa esta en `sciworld/scripts/run_opsd.sh` del repositorio de codigo con `SCALE=7b FOLD=g01`.

## Capacidades

- Generacion de texto en ingles orientada a la resolucion de tareas del entorno ScienceWorld.
- Razonamiento multi-paso y ejecucion de secuencias de acciones dentro del entorno (hasta 30 acciones en evaluacion).
- Comportamiento de agente interactivo: el modelo recibe observaciones del entorno y emite acciones.
- Aprendizaje guiado por habilidades reutilizables (skill bank X-Tree) durante el entrenamiento, aunque en inferencia el estudiante solo ve la tarea.
- Soporte de tool calling / function calling: no disponible de forma generica; las acciones del entorno ScienceWorld se emiten segun el formato de prompt de RLVMR.
- Capacidades multilingues: limitadas al ingles (language: en).
- Modo thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de agentes en ScienceWorld: el modelo sirve como politica de referencia para reproducir los resultados de los folds G0 y G1 mediante `sciworld/eval/run_eval.sh` con decodificacion greedy y un maximo de 30 acciones por episodio.
- Investigacion en destilacion on-policy: util como estudiante en experimentos que comparan OPSD con GRPO puro sobre tareas de agente, ya que la receta y los hiperparametros estan publicados.
- Estudio de generalizacion a variaciones de tarea: el fold G1 (tipos vistos con variaciones nuevas) permite medir la transferencia de habilidades extraidas por X-Tree.
- Linea base para nuevos metodos de mineria de experiencia: al estar disponible el banco de habilidades en `sitao/X-Tree`, se puede contrastar el efecto de distintos arboles de habilidades sobre el mismo modelo base.
- Desarrollo de agentes de dominio cientifico: el modelo puede integrarse como componente de un pipeline mayor que resuelva tareas experimentales simuladas en ScienceWorld.
- Reproducibilidad de papers: el modelo, el dataset y el codigo permiten replicar los experimentos del paper de ICLR 2027 en entornos de investigacion con GPU unica.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (decodificacion greedy, maximo 30 acciones, exito = task score 100, folds G0 y G1) pero no incluye la tabla de puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB de pesos, por lo que se necesita del orden de 16-18 GB de VRAM considerando overhead de activaciones y cache KV.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16; en GPUs de 16 GB seria necesario cuantizar, aunque no se documentan formatos de cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y despliegue via Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-7B | 7,6B | no disponible | Agente ScienceWorld | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | no disponible | Proposito general | apache-2.0 | Hugging Face |
| Otros agentes ScienceWorld de 7B | no disponible | no disponible | Agente ScienceWorld | no disponible | no disponible |

La comparativa mas directa es con su modelo base Qwen2.5-7B-Instruct: mismo tamano y licencia, pero el modelo base no esta especializado en ScienceWorld ni entrenado con OPSD. No se dispone de datos de benchmarks para comparar rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado para ScienceWorld y no se ha evaluado en tareas generales de texto, codigo o matematicas.
- Solo ingles: el tag de idioma es `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion en acciones del entorno: al ser un agente interactivo, puede emitir acciones invalidas o fuera de la distribucion de entrenamiento.
- Generalizacion limitada a tipos de tarea vistos (folds G0/G1); no hay evidencia publicada sobre tipos de tarea no vistos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios terminos que deben respetarse.
- Dependencia del harness RLVMR y de su formato de prompt: el modelo espera el prompt de ScienceWorld construido por `sciworld/eval/eval_sciworld.py`.
- Longitud de contexto no documentada: no se puede asumir una ventana concreta para conversaciones largas.
- Uso en produccion: el modelo esta pensado para investigacion en agentes; no se documentan garantias de robustez ni de seguridad para despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
