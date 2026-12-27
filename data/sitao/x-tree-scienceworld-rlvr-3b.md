# sitao/X-Tree-ScienceWorld-RLVR-3B

## Resumen

X-Tree-ScienceWorld-RLVR-3B es un modelo de lenguaje de 3.085.938.688 parametros (aproximadamente 3,09 mil millones) afinado por el usuario sitao sobre la base Qwen/Qwen2.5-3B-Instruct. Se trata de un agente especializado en entornos ScienceWorld, entrenado con aprendizaje por refuerzo verificable (RLVR) mediante GRPO y una bonificacion basada en el arbol de habilidades X-Tree descrito en el articulo ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*.

El modelo resuelve un problema concreto de la investigacion en agentes: la generalizacion eficiente a tareas nuevas mediante la reutilizacion de rutinas que aparecen de forma recurrente en trayectorias de agente. X-Tree extrae esas rutinas sin llamadas a un LLM y las organiza en un arbol de habilidades que guia el entrenamiento por refuerzo. La relevancia actual radica en que ofrece una receta reproducible (script `run_rlvr.sh`, evaluacion en pliegues G0/G1) para entrenar agentes pequenos con RLVR en un entorno cientifico simulado.

El modelo esta disponible en Hugging Face en formato transformers/safetensors, con un tamano de repositorio de 6,2 GB, licencia qwen-research y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other / qwen-research (enlace a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decodificador denso de aproximadamente 3,09 mil millones de parametros. El afinado se realizo en dos fases: un calentamiento SFT sobre 200 trayectorias y, a continuacion, RLVR con GRPO durante 100 pasos, con 8 rollouts por tarea, sobre el entorno ScienceWorld del arnes de RLVMR y con los tipos de tarea vistos (configuracion de pliegues G0/G1).

La innovacion tecnica principal es la bonificacion X-Tree: la recompensa combina la recompensa de resultado con una bonificacion por las habilidades X-Tree que ejecuta un episodio, mayor cuanto mas profunda es la habilidad en el arbol. El peso de la bonificacion decrece a medida que la politica acierta con mas frecuencia (lambda0 = 0.75, w_ref = 0.4). El arbol de habilidades se extrae de forma automatica a partir de rutinas recurrentes en las trayectorias del agente, sin invocar un LLM adicional. La evaluacion se realiza con un maximo de 30 acciones por episodio y exito definido como puntuacion de tarea 100.

## Capacidades

- Generacion de texto en ingles orientada a la resolucion de tareas de agente en el entorno ScienceWorld.
- Razonamiento de multiples pasos y toma de decisiones secuencial mediante acciones sobre el entorno.
- Reutilizacion de habilidades extraidas en forma de arbol X-Tree durante la ejecucion de episodios.
- Formato conversacional compatible con transformers y con text-generation-inference (endpoints compatibles).
- Soporte de agentes en el arnes RLVMR de ScienceWorld mediante el prompt especifico de ese arnes.
- No se documenta soporte de tool calling o function calling generico.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidad multilingue limitada al ingles segun los metadatos.

## Casos de uso

- Investigacion en RLVR para agentes: servir como referencia reproducible para entrenar agentes de 3B con GRPO y bonificaciones basadas en estructuras de habilidades reutilizables.
- Evaluacion de generalizacion en ScienceWorld: ejecutar el script `sciworld/eval/run_eval.sh` sobre los pliegues G0 y G1 para medir el exito con un maximo de 30 acciones.
- Experimentos de ablacion sobre la bonificacion X-Tree: comparar el rendimiento con y sin la bonificacion (lambda0 = 0.75, w_ref = 0.4) para aislar el efecto de las habilidades reutilizables.
- Agentes en entornos cientificos simulados: usar el modelo como politica base para tareas de laboratorio simulado con secuencias de acciones de hasta 30 pasos.
- Despliegue ligero en entornos de investigacion: integrar el modelo en pipelines de transformers o TGI aprovechando que ocupa 6,2 GB en safetensors.
- Generacion de trayectorias para destilacion: producir rollouts etiquetados en tareas de ScienceWorld que alimenten el entrenamiento de modelos mayores o la extraccion de nuevos arboles X-Tree.
- Reproduccion de resultados del articulo: validar la receta del paper con `SCALE=3b FOLD=g01` y comparar con las cifras publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe unicamente el protocolo de evaluacion: maximo de 30 acciones por episodio, exito = puntuacion de tarea 100, en los pliegues G0 (tipos de tarea vistos) y G1 (tipos vistos, variaciones nuevas), mediante `sciworld/eval/run_eval.sh` con las variables `FOLDS="0 1"`. Para cifras concretas es necesario consultar el articulo arXiv:2609.32993.

## Requisitos de hardware

- VRAM estimada: con 3,09 mil millones de parametros, la inferencia en fp16 requiere aproximadamente 6,2 GB solo para pesos; en cuantizacion de 8 bits unos 3,5 GB y en 4 bits unos 2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para fp16: A100, H100 o RTX 4090 con holgura; cualquier GPU de 12 GB o mas puede ejecutar fp16 con margen limitado.
- Cabe en GPU de consumo como la RTX 4090 en fp16; en cuantizaciones de 4 u 8 bits cabria en GPU de 8 GB como la RTX 3060 Ti o RTX 3070 (no se han publicado pesos cuantizados en el repositorio).
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles; no se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-3B | 3,09 mil millones | No disponible | Agente ScienceWorld con RLVR y bonificacion X-Tree | qwen-research | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 mil millones | No disponible en esta ficha | Modelo base generalista de instrucciones | qwen-research | Hugging Face |
| Alternativas de agente RLVR en ScienceWorld de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base Qwen2.5-3B-Instruct, del que hereda arquitectura, tamano y licencia. No se dispone en la informacion proporcionada de otros agentes de la misma categoria con datos comparables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso en castellano no esta respaldado por los metadatos.
- Especializado en ScienceWorld y en el formato de prompt de RLVMR; su rendimiento fuera de ese arnes o de tareas cientificas simuladas no esta documentado.
- Limitado a episodios de 30 acciones en la evaluacion, por lo que no hay garantia de buen comportamiento en horizontes mas largos.
- Riesgo de alucinacion inherente a un modelo de 3B afinado con RL en un dominio estrecho.
- Licencia qwen-research: restricciones para uso comercial; es necesario revisar el enlace de licencia de Qwen2.5-3B-Instruct antes de desplegar en produccion.
- No se han publicado tablas de benchmarks, curvas de entrenamiento ni resultados de generalizacion fuera de los pliegues G0/G1.
- El sesgo de los datos de entrenamiento (solo 200 trayectorias para el calentamiento SFT y el entorno ScienceWorld del arnes RLVMR) no esta analizado.
- No se ofrecen pesos cuantizados oficiales; las estimaciones de VRAM son orientativas.
- El modelo tiene 0 likes y 147 descargas en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-3B
- Articulo (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.32993
- Repositorio de codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
