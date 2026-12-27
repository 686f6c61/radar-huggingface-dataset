# sitao/X-Tree-ScienceWorld-OPSD-1.5B

## Resumen

X-Tree-ScienceWorld-OPSD-1.5B es un modelo especializado en agentes para entornos de ciencia, desarrollado por el autor sitao a partir de Qwen/Qwen2.5-1.5B-Instruct. Forma parte del trabajo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027), cuyo objetivo es generalizar agentes de forma eficiente mediante la extraccion de rutinas reutilizables de trayectorias y su uso como guia durante el entrenamiento.

El modelo se ha entrenado en dos fases: un calentamiento mediante SFT sobre 200 trayectorias y una posterior destilacion en politica (OPSD) combinada con GRPO sobre recompensas de resultado en el entorno ScienceWorld. La innovacion principal es el banco de habilidades X-Tree: el profesor lee el banco en su prompt y el estudiante solo ve la tarea, de modo que el estudiante aprende sin necesidad de invocar un LLM adicional durante la mineria de habilidades.

Con 1.543.714.304 parametros, un contexto heredado de la familia Qwen2.5 y licencia Apache 2.0, es un modelo pequeno orientado a experimentacion con agentes instruccionales, razonamiento paso a paso y benchmarks de interaccion tipo ScienceWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parametros. Sobre esta base se realiza primero un SFT warm start con 200 trayectorias del entorno ScienceWorld. A continuacion se aplica un entrenamiento de OPSD (on-policy self-distillation) en el que se combina GRPO con una recompensa basada en resultado y un termino de destilacion por token condicionado por una compuerta, con coeficiente c = 0.01 y suavidad de compuerta beta = 5. En este esquema, el profesor consulta un banco de habilidades X-Tree en su prompt mientras que el estudiante no accede a el, lo que obliga al estudiante a interiorizar las habilidades. El entrenamiento se ejecuta durante 100 pasos de GRPO con 8 rollouts por tarea sobre el arnes de ScienceWorld de RLVMR, en el ajuste G0/G1.

## Capacidades

- Generacion de texto en ingles con estilo conversacional.
- Razonamiento multi-paso orientado a tareas de agente en entornos ScienceWorld.
- Planificacion secuencial de acciones en un entorno de simulacion cientifica (acciones sobre objetos, navegacion, mediciones).
- Aprendizaje por refuerzo con recompensas de resultado, integrado en el ciclo de entrenamiento.
- Capacidad de actuar como estudiante en un esquema de destilacion de profesor a alumno con prompt de estudiante reducido.
- No se documenta soporte de tool calling, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Investigacion en agentes de razonamiento: util como base para reproducir experimentos de ScienceWorld y comparar tecnicas de RL y destilacion.
- Evaluacion de generalizacion de habilidades: permite medir la transferencia del banco X-Tree a variaciones de tareas (folds G0/G1) en un entorno controlado.
- Entrenamiento de destilacion autopropagada: sirve como modelo estudiante para experimentos OPSD donde el profesor consulta habilidades reutilizables y el estudiante no.
- Prototipado de pipelines de agente con GRPO: su integracion en transformers y su tamano de 1.5B facilitan ciclos rapidos de experimentacion en GPU de gama alta.
- Generacion de trayectorias sinteticas en simulacion cientifica para generar datos de entrenamiento adicionales.
- Benchmark de referencia educativa: permite comparar estrategias de RL contra modelos base de 1.5B en tareas interactivas.
- Demo de servicios ligeros de generacion de texto en ingles con inferencia de bajo coste mediante text-generation-inference.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el protocolo de evaluacion (hasta 30 acciones, exito = puntuacion 100, folds G0 y G1 en ScienceWorld) pero no incluye cifras numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.543.714.304 parametros y precision fp16, el requisito orientativo es de unos 3 GB de VRAM para pesos, sin contar cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; el tamano del modelo es compatible con GPUs consumidoras tipo RTX 3060/4060, RTX 4090, A10, A100 y H100, aunque no se confirma.
- Cabe en GPU consumidora: si, por el tamano de 1.5B, aunque no se documenta ninguna medicion concreta.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), endpoints_compatible; no se confirma soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-1.5B | 1.543.714.304 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Modelos ScienceWorld publicados por RLVMR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado unicamente en ingles; el soporte multilingue no disponible.
- Sesgos: no se documentan sesgos conocidos, pero hereda los del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de 1.5B; no se ha medido en este fine-tune.
- Uso especifico: los resultados estan calibrados para el dominio ScienceWorld; su comportamiento fuera de ese dominio no esta documentado.
- Contexto: la longitud de contexto no se especifica en la model card; hay que verificarla antes de usarlo en tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial y derivados, siempre manteniendo avisos de atribucion y licencia; no se indican restricciones adicionales en la model card.
- El modelo hace parte de un paper academico y una receta de entrenamiento concreta (G0/G1, 100 pasos GRPO); los resultados pueden no reproducirse fuera de ese protocolo.
- No se documenta soporte de tool calling, multimodalidad ni modo de pensamiento.

## Enlaces

- [Hugging Face: sitao/X-Tree-ScienceWorld-OPSD-1.5B](https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-1.5B)
- [Paper en arXiv](https://arxiv.org/abs/2609.32993)
- [Pagina Hugging Face del paper](https://huggingface.co/papers/2609.32993)
- [Codigo en GitHub](https://github.com/sitaocheng/X-Tree)
- [Project page](https://sitaocheng.github.io/xtree/)
- [Dataset X-Tree](https://huggingface.co/datasets/sitao/X-Tree)
- [Modelo base Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
