# sitao/X-Tree-WebShop-RLVR-3B

## Resumen

X-Tree-WebShop-RLVR-3B es un agente WebShop derivado de Qwen/Qwen2.5-3B-Instruct, desarrollado por Sitao Cheng y colaboradores y publicado junto al articulo de ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. El modelo resuelve tareas de compra en entornos WebShop mediante razonamiento multi-paso y llamadas a acciones, y su interes radica en el metodo de entrenamiento: X-Tree extrae rutinas recurrentes de trayectorias de agente en un arbol de habilidades reutilizables sin invocar a un LLM y usa ese arbol para guiar el aprendizaje por refuerzo.

Se trata de un transformer Qwen2 de 3.397.103.616 parametros (aproximadamente 3,4 mil millones), afinado en dos fases: un calentamiento SFT sobre 500 trayectorias y un entrenamiento RLVR con GRPO sobre la recompensa de resultado de WebShop mas una bonificacion de nodo X-Tree. El modelo esta especializado en tareas de agente en ingles y su relevancia actual es metodologica: muestra como una senal de recompensa estructurada por experiencia reutilizable mejora la generalizacion de agentes pequenos con un presupuesto de entrenamiento reducido (150 pasos de GRPO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base Qwen2.5-3B-Instruct) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Otra, denominada qwen-research (enlazada a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de la familia Qwen2 con 3,4 mil millones de parametros. El entrenamiento se divide en dos etapas: un calentamiento de ajuste supervisado (SFT) sobre 500 trayectorias y, a continuacion, aprendizaje por refuerzo con recompensas verificables (RLVR) mediante GRPO. La recompensa combina el resultado final de la tarea WebShop con una bonificacion de nodo X-Tree que incorpora compuertas de novedad, progreso, recuperacion de opciones y disponibilidad, con un peso por grupo GRPO, lambda0 de 0,75 y w_ref de 0,85.

La innovacion tecnica principal es X-Tree: un procedimiento que mina las rutinas que se repiten entre trayectorias de agente y las organiza en un arbol de habilidades reutilizables, sin realizar llamadas a un LLM durante la construccion del arbol. El arbol se usa despues para guiar el entrenamiento por refuerzo. La configuracion de RL emplea 150 pasos de GRPO, 16 tareas por paso con 8 rollouts cada una, un maximo de 15 acciones por episodio, tasa de aprendizaje de 1e-6 y perdida KL de 0,01, sobre el entorno verl-agent WebShop.

## Capacidades

- Generacion de texto conversacional en ingles orientada a tareas de agente.
- Razonamiento multi-paso con un maximo de 15 acciones por episodio en el entorno WebShop.
- Seleccion de acciones y opciones dentro de un entorno de compra simulado (navegacion, busqueda y compra de productos).
- Aprendizaje guiado por recompensa de resultado y bonificacion estructurada de habilidades reutilizables.
- Soporte de tool calling / function calling: no disponible como capacidad documentada de forma explicita.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo de razonamiento extendido o etiquetas think: no disponible.

## Casos de uso

- Agentes de compra en entornos simulados: el modelo esta afinado especificamente para WebShop, por lo que puede usarse como referencia o linea base en investigacion sobre agentes de navegacion y compra con hasta 15 acciones por episodio.
- Investigacion en aprendizaje por refuerzo para agentes: sirve para reproducir y comparar el metodo X-Tree frente a RLVR estandar con GRPO, ya que el repositorio incluye scripts de entrenamiento (`webshop/scripts/run_rlvr.sh`) y evaluacion (`webshop/scripts/run_eval.sh`).
- Generacion de datos de trayectorias: al ser un agente entrenado con recompensa de resultado, puede utilizarse para producir rollouts etiquetados por exito que alimenten el entrenamiento de agentes mayores o el ajuste de politicas.
- Evaluacion de tecnicas de recompensa estructurada: el modelo permite medir el efecto de bonificaciones basadas en novedad y progreso frente a recompensas puramente terminales en tareas de agente.
- Prototipado de agentes de bajo coste: con 3,4 mil millones de parametros, puede desplegarse en una unica GPU consumer para experimentos rapidos de politica de agente en ingles.
- Base para adaptacion a otros entornos: el pipeline SFT mas RLVR con bonificacion por arbol de habilidades es transferible a otros dominios de agente con recompensa verificable, usando este checkpoint como punto de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (muestreo con temperatura 0,4, maximo de 15 acciones, exito definido como puntuacion completa de la tarea, promedio de 3 ejecuciones de 512 episodios de test) pero no incluye cifras numericas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,4 mil millones de parametros en safetensors (repo de 6,8 GB), la inferencia en bf16 requiere aproximadamente 7 GB de VRAM mas memoria para el contexto, y en cuantizacion de 8 bits o 4 bits se reduce a rangos de 4 GB y 2-3 GB respectivamente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la documentacion; por tamano, cabe en GPU consumer como RTX 3090, RTX 4090 o RTX 4070 Ti en bf16, y en GPUs de datacenter como A100 o H100 para entrenamiento o lotes grandes.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en bf16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles segun los tags del Hub; llama.cpp, Ollama o vLLM no estan documentados en la informacion disponible, aunque el formato safetensors y la arquitectura Qwen2 son compatibles con conversiones habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-RLVR-3B | 3,4 B | No disponible | Agente WebShop (RLVR + X-Tree) | qwen-research | Hugging Face, 38 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,1 B (familia 3B) | No disponible en esta ficha | Instrucciones generales | qwen-research | Hugging Face, ampliamente usado |
| Agentes WebShop de referencia (p. ej. variantes SFT/RLVR sobre modelos 3B) | Variable | No disponible | Agente WebShop | Variable | No disponible en la informacion proporcionada |

La comparativa directa con otros agentes WebShop no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base Qwen2.5-3B-Instruct, del que este checkpoint hereda arquitectura, tamano y licencia.

## Limitaciones y advertencias

- El modelo esta especializado en el entorno WebShop y en ingles; su uso fuera de ese dominio o en otros idiomas no esta respaldado por la documentacion.
- La licencia es "other" con nombre qwen-research, enlazada a la licencia de Qwen2.5-3B-Instruct; conviene revisar las restricciones de uso comercial antes de desplegarlo en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de robustez fuera de WebShop; en tareas abiertas el comportamiento no esta caracterizado.
- La longitud de contexto no esta documentada en la ficha, por lo que no se puede garantizar el manejo de conversaciones o trayectorias largas mas alla del limite de 15 acciones del entorno de entrenamiento.
- El modelo se entreno con 150 pasos de GRPO y 500 trayectorias de SFT; el sobreajuste al entorno WebShop es un riesgo plausible y no se han publicado curvas de generalizacion.
- No se documentan capacidades de tool calling generico, vision, audio ni modo de razonamiento extendido.
- El numero de descargas (38) y la ausencia de likes indican un modelo de investigacion reciente con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-RLVR-3B
- Articulo (arXiv): https://arxiv.org/abs/2609.32993
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
