# sitao/X-Tree-ScienceWorld-RLVR-1.5B

## Resumen

X-Tree-ScienceWorld-RLVR-1.5B es un modelo de lenguaje de 1.543.714.304 parametros (~1.5B) desarrollado por el autor sitao, obtenido mediante ajuste fino de Qwen/Qwen2.5-1.5B-Instruct con aprendizaje por refuerzo verificable (RLVR) para actuar como agente en el entorno ScienceWorld. Forma parte del trabajo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*, aceptado en ICLR 2027, que propone minar las rutinas que se repiten en trayectorias de agente y organizarlas en un arbol de habilidades reutilizables sin invocar a un LLM, usando ese arbol para guiar el entrenamiento.

El modelo resuelve el problema de generalizacion de agentes en tareas cientificas interactivas: en lugar de entrenar solo con la recompensa final del episodio, anade una bonificacion por cada habilidad del arbol X-Tree que el episodio ejecuta mientras la puntuacion de la tarea aumenta. Es relevante porque demuestra que un modelo de 1.5B, con un presupuesto de entrenamiento muy reducido (100 pasos de GRPO), puede adquirir comportamiento de agente guiado por experiencia reutilizable, y porque el metodo X-Tree no requiere llamadas a un LLM durante la mineria de habilidades.

La arquitectura subyacente es Qwen2 (transformer decoder-only), con ventana de contexto heredada de Qwen2.5-1.5B-Instruct, licencia Apache 2.0 y pesos en safetensors. El modelo esta orientado exclusivamente a texto en ingles y al dominio ScienceWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), modelo base Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Dataset de entrenamiento | sitao/X-Tree |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre esa base se aplica un calentamiento SFT con 200 trayectorias y despues RLVR con GRPO: 100 pasos, 8 rollouts por tarea, sobre el harness de ScienceWorld de RLVMR y con los tipos de tarea vistos (ajuste G0/G1). La recompensa de un episodio es el resultado de la tarea mas una bonificacion por cada habilidad minada de X-Tree que el episodio ejecuta mientras su puntuacion sube; el peso de la bonificacion decrece a medida que crecen las victorias y, a esta escala, se lee como la tasa de exito del lote completo.

La innovacion tecnica principal es el propio X-Tree: se minan las rutinas recurrentes de las trayectorias del agente y se tokenizan en un arbol de habilidades reutilizables sin llamadas a un LLM, y ese arbol se usa como senal de recompensa adicional durante el RL. El prompt de evaluacion es el de ScienceWorld de RLVMR y lo construye `sciworld/eval/eval_sciworld.py`. La receta completa esta en `sciworld/scripts/run_rlvr.sh` (`SCALE=1.5b FOLD=g01`).

## Capacidades

- Generacion de texto en ingles y razonamiento de dominio cientifico dentro del entorno ScienceWorld.
- Ejecucion de acciones de agente en un entorno interactivo de texto (ScienceWorld), hasta 30 acciones por episodio en la evaluacion.
- Soporte de razonamiento multi-paso orientado a tareas: planificar y ejecutar secuencias de acciones para alcanzar una puntuacion de tarea.
- Reutilizacion de habilidades aprendidas via X-Tree: el modelo ha sido entrenado para ejecutar rutinas recurrentes que hacen subir la puntuacion.
- Formato conversacional (heredado de Qwen2.5-Instruct), compatible con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Evaluacion de agentes en entornos cientificos simulados: el modelo puede resolver tareas de ScienceWorld (experimentos, mediciones, manipulacion de objetos) en hasta 30 acciones, lo que permite usarlo como agente de referencia en benchmarks de agentes en texto.
- Investigacion en RLVR y recompensas basadas en habilidades: sirve como punto de partida reproducible para estudiar como afecta la bonificacion X-Tree al aprendizaje de agentes, dado que la receta de entrenamiento (`run_rlvr.sh`) y los folds G0/G1 estan publicados.
- Ablaciones de escala: al ser un modelo de 1.5B con un presupuesto de 100 pasos de GRPO, es adecuado para experimentos de bajo coste sobre generalizacion a nuevas variaciones de tareas (fold G1).
- Destilacion o generacion de trayectorias: puede generar trayectorias etiquetadas de ScienceWorld que alimenten el minado del arbol X-Tree o el entrenamiento de modelos mayores.
- Prototipado de agentes con presupuesto de computo reducido: cabe en una GPU de consumo, por lo que permite iterar rapidamente sobre prompts y recompensas antes de escalar a modelos mayores.
- Integracion como modulo de agente en pipelines de evaluacion automatica: su formato conversacional y su compatibilidad con transformers y TGI facilitan conectarlo a harnesses de evaluacion existentes como el de RLVMR.

## Benchmarks y rendimiento

La model card describe el protocolo de evaluacion (decodificacion greedy, maximo 30 acciones, exito = puntuacion de tarea 100, folds G0 y G1) y el comando para reproducirlo (`sciworld/eval/run_eval.sh`), pero no publica la tabla de resultados numericos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3.1 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de contexto y lote.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 1.6 GB de pesos; con 4 bits, alrededor de 0.8-1 GB, mas overhead.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente; A100, H100 y L40S quedan sobredimensionadas para un modelo de 1.5B y solo se justifican por throughput agregado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; tambien en GPUs de 8 GB con cuantizacion o contexto corto.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documentan recetas de llama.cpp, Ollama ni vLLM en la informacion disponible, aunque al ser un Qwen2 estandar son compatibles en principio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-RLVR-1.5B | ~1.5B | no disponible | Agente ScienceWorld con RLVR + bonificacion X-Tree | Apache 2.0 | Hugging Face (sitao) |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B | no disponible en esta ficha | Instruct generalista, sin RL de agente | Apache 2.0 | Hugging Face (Qwen) |
| Agentes ScienceWorld de RLVMR | no disponible | no disponible | Agente ScienceWorld con RLVR estandar | no disponible | harness y recetas de RLVMR |

El modelo base Qwen2.5-1.5B-Instruct es el punto de comparacion natural: misma arquitectura, mismo tamano y misma licencia, pero sin el ajuste SFT de 200 trayectorias ni el RLVR con bonificacion X-Tree. Frente al harness RLVMR, la diferencia declarada es la senal de recompensa basada en habilidades reutilizables minadas sin LLM. No se dispone de cifras comparativas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y evaluado solo en ScienceWorld con los tipos de tarea vistos (folds G0/G1); el rendimiento fuera de ese entorno o en tipos de tarea no vistos no esta documentado.
- Idioma: solo ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion: como todo modelo de 1.5B, puede generar acciones o razonamientos plausibles pero incorrectos dentro del entorno; la evaluacion usa un maximo de 30 acciones y exito estricto (puntuacion 100), lo que refleja la dificultad de la tarea.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y de los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo esta especializado en un entorno de investigacion y no se ha validado para produccion.
- El peso de la bonificacion X-Tree a esta escala se lee como la tasa de exito del lote completo, lo que segun la model card es una aproximacion propia de esta escala y no necesariamente trasladable a otros tamanos.
- No se publican resultados numericos de benchmarks en la informacion disponible, por lo que no es posible verificar mejoras frente al modelo base sin ejecutar la evaluacion.
- No se documentan cuantizaciones oficiales ni recetas de despliegue en llama.cpp, Ollama o vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-RLVR-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
