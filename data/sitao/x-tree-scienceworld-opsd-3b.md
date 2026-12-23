# sitao/X-Tree-ScienceWorld-OPSD-3B

## Resumen

X-Tree-ScienceWorld-OPSD-3B es un modelo de agente para el entorno ScienceWorld, desarrollado por el autor de Hugging Face `sitao` (Sitao Cheng y coautores) y asociado al articulo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027). Se trata de un ajuste fino del modelo base Qwen2.5-3B-Instruct (3.085.938.688 parametros) orientado a resolver tareas de ScienceWorld mediante un bucle de acciones, con un maximo de 30 acciones por episodio.

El modelo se entrena en dos fases: un calentamiento SFT sobre 200 trayectorias y, a continuacion, una destilacion on-policy (OPSD) guiada por el banco de habilidades X-Tree, combinada con GRPO sobre la recompensa de resultado. El profesor es la politica SFT congelada que lee la tarjeta de habilidades X-Tree en su prompt, mientras que el estudiante solo ve la tarea. La innovacion clave es que X-Tree extrae rutinas recurrentes de las trayectorias del agente y las organiza en un arbol de habilidades reutilizables sin llamadas a un LLM.

Es relevante porque demuestra que un modelo de 3B parametros puede generalizar a variaciones de tareas vistas en ScienceWorld mediante destilacion guiada por experiencias tokenizadas, reduciendo la necesidad de un profesor mas grande en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | other / qwen-research (enlazada a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3.085.938.688 parametros. El entrenamiento consta de un calentamiento SFT sobre 200 trayectorias de ScienceWorld y una fase posterior de destilacion on-policy (OPSD) con el banco de habilidades X-Tree. La funcion de recompensa combina GRPO sobre la recompensa de resultado con un termino de destilacion de la forma `0.01 × mean_t g_t (log π_teacher − log π_student)`, donde `g_t = sigmoid(5 (δ_t − 0.1))` y `δ_t` es el mismo cociente de logaritmos, mantenido fijo.

El profesor es la politica SFT congelada que recibe en el prompt la tarjeta de habilidades X-Tree correspondiente a la tarea, mientras que el estudiante ve unicamente la tarea. Se ejecutan 100 pasos de GRPO con 8 rollouts por tarea sobre el harness ScienceWorld de RLVMR, con los tipos de tarea vistos en la configuracion de folds G0/G1. La receta completa esta en `sciworld/scripts/run_opsd.sh` con `SCALE=3b FOLD=g01`.

## Capacidades

- Generacion de texto conversacional orientada a agentes en el entorno ScienceWorld.
- Razonamiento multi-paso y ejecucion secuencial de acciones (hasta 30 acciones por episodio en evaluacion).
- Seguimiento de instrucciones y formato de prompt especifico de RLVMR ScienceWorld.
- Capacidad de agente en tareas cientificas simuladas (manipulacion de objetos, experimentos, estados del entorno).
- Entrenado con destilacion on-policy y GRPO, lo que favorece la generalizacion a variaciones de tareas vistas (fold G1).
- No se documentan capacidades de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Agentes en entornos simulados de ciencias: el modelo ejecuta secuencias de acciones sobre ScienceWorld para completar tareas experimentales, aprovechando su entrenamiento especifico con GRPO y destilacion guiada por X-Tree.
- Investigacion en aprendizaje por refuerzo para agentes: sirve como politica estudiante de referencia para reproducir los experimentos OPSD/GRPO del articulo con `SCALE=3b FOLD=g01`.
- Evaluacion comparativa de metodos de destilacion: al estar disponible el checkpoint y la receta de evaluacion (`sciworld/eval/run_eval.sh`), permite medir el efecto de X-Tree frente a otros esquemas de entrenamiento en folds G0 y G1.
- Generacion de trayectorias etiquetadas: puede usarse para producir rollouts de agente en ScienceWorld que alimenten pipelines de analisis o extraccion de rutinas reutilizables.
- Prototipado de agentes de bajo coste: con 3B parametros y pesos safetensors, es viable desplegarlo en GPU de consumo para experimentos de agente en entornos simulados.
- Base para ajuste fino en otros entornos de agentes: el esquema SFT + OPSD + GRPO puede transferirse a dominios con recompensa de resultado verificable.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (decodificacion greedy, maximo 30 acciones, exito = puntuacion de tarea 100, folds G0 y G1) y el comando para reproducirlo, pero no incluye tablas con valores de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16/bf16 para 3.085.938.688 parametros; alrededor de 2-3 GB en cuantizacion de 4 bits (estimacion a partir del tamano del modelo, no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; RTX 4090 y RTX 3090 son suficientes para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-3B | 3.085.938.688 | No disponible | Agente ScienceWorld, OPSD + GRPO | qwen-research | Hugging Face (`sitao/X-Tree-ScienceWorld-OPSD-3B`) |
| Qwen2.5-3B-Instruct (base) | 3.085.938.688 | No disponible en esta ficha | Instrucciones generales | qwen-research | Hugging Face (`Qwen/Qwen2.5-3B-Instruct`) |
| Otros agentes ScienceWorld de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que en la informacion proporcionada no se enumeran otros checkpoints de agente ScienceWorld comparables.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; no hay soporte multilingue documentado.
- Especializado en ScienceWorld y en el formato de prompt de RLVMR; su comportamiento fuera de ese entorno no esta caracterizado.
- Ventana de contexto no documentada en la informacion disponible; el bucle de evaluacion limita a 30 acciones por episodio.
- Riesgo de alucinacion en acciones no validas del entorno: no se reportan tasas de acciones invalidas ni analisis de errores.
- Licencia `qwen-research` (etiqueta `other`): restricciones de uso comercial heredadas de Qwen2.5-3B-Instruct; revisar el enlace de licencia antes de uso en produccion.
- Solo se evalua en folds G0 (tipos de tarea vistos) y G1 (tipos vistos con nuevas variaciones); no hay resultados publicados en la informacion disponible para tipos de tarea no vistos.
- El modelo depende de un harness externo (RLVMR) y de un formato de prompt concreto; integrarlo en otros pipelines requiere reproducir ese formato.
- Sin datos publicados de latencia, throughput ni requisitos de VRAM verificados experimentalmente.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
