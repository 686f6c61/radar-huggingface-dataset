# sitao/X-Tree-WebShop-RLVR-1.5B

## Resumen
X-Tree-WebShop-RLVR-1.5B es un modelo de lenguaje especializado en agentes conversacionales para el entorno WebShop, desarrollado por Sitao Cheng y colaboradores en el marco del articulo ICLR 2027 "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization". Parte del modelo base Qwen/Qwen2.5-1.5B-Instruct (1.777 millones de parametros totales) y se ajusta mediante SFT y aprendizaje por refuerzo con recompensa verificable (RLVR) usando GRPO, incorporando una bonificacion basada en nodos de un arbol de habilidades reutilizables extraido de trayectorias previas.

El modelo resuelve la tarea de navegacion y compra dentro de WebShop, donde un agente debe interpretar instrucciones en lenguaje natural y ejecutar acciones secuenciales (buscar, seleccionar productos, anadir al carrito, finalizar compra) hasta completar el objetivo. Su relevancia radica en que demuestra que un modelo pequeno (1.5B) puede generalizar en tareas de agentes cuando se guia el entrenamiento con experiencia estructurada en forma de arbol, sin necesidad de llamadas adicionales a un LLM durante la mineria de rutinas.

El modelo esta disponible bajo licencia Apache 2.0, en formato safetensors compatible con transformers y text-generation-inference, y esta orientado exclusivamente a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct. El entrenamiento consta de dos fases: un arranque en caliente mediante SFT sobre 500 trayectorias, seguido de RLVR con GRPO sobre la recompensa de resultado de WebShop mas una bonificacion de nodo X-Tree. Esta bonificacion incorpora compuertas de novedad, progreso, recuerdo de opciones y disponibilidad, con un peso por grupo GRPO, lambda0 de 0.75 y w_ref de 0.85.

El proceso de RL se ejecuta durante 150 pasos GRPO, con 16 tareas y 8 rollouts por paso, un maximo de 15 acciones por episodio, tasa de aprendizaje de 1e-6 y perdida KL de 0.01, sobre el arnes de WebShop de verl-agent. La innovacion principal es el arbol X-Tree, que mina rutinas recurrentes de las trayectorias del agente sin llamadas a un LLM y las utiliza para guiar el entrenamiento, favoreciendo la generalizacion eficiente en tareas de agente.

## Capacidades
- Generacion de texto en ingles orientada a interacciones de agente.
- Ejecucion de acciones secuenciales en el entorno WebShop (busqueda, seleccion de productos, compra).
- Razonamiento multi-paso dentro de episodios de hasta 15 acciones.
- Seguimiento de instrucciones en lenguaje natural para completar tareas de compra.
- Capacidad de generalizacion guiada por experiencia estructurada en arbol (X-Tree).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso
- Agente de compras automatizado en WebShop: el modelo interpreta la instruccion del usuario y ejecuta la secuencia de acciones necesaria (buscar, filtrar, seleccionar, comprar) en un maximo de 15 pasos, siendo adecuado por su entrenamiento especifico con RLVR sobre la recompensa de resultado de WebShop.
- Investigacion en aprendizaje por refuerzo para agentes: sirve como referencia reproducible para experimentar con GRPO y bonificaciones basadas en experiencia estructurada, gracias al recipe publico `webshop/scripts/run_rlvr.sh`.
- Evaluacion de generalizacion en agentes pequenos: permite estudiar como un modelo de 1.5B generaliza en tareas de navegacion web cuando se guia con un arbol de habilidades reutilizables.
- Prototipado de pipelines de agentes con verl-agent: el modelo se integra en el arnes de WebShop de verl-agent y puede servir de base para experimentos de RL con recompensas verificables.
- Benchmarking de tecnicas de mineria de experiencia: al no requerir llamadas a un LLM para construir el arbol, es util para comparar metodos de extraccion de rutinas en trayectorias de agente.
- Despliegue ligero en entornos de investigacion: su tamano de 1.5B y formato safetensors permiten inferencia en GPUs de consumo para pruebas de agentes en WebShop.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe el protocolo de evaluacion (muestreo con temperatura 0.4, maximo 15 acciones, exito definido como puntuacion completa de la tarea, promediado sobre 3 ejecuciones de 512 episodios de test) y el comando `run_eval.sh`, pero no incluye cifras de rendimiento.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 1.5B en precision completa (fp32) se situaria en torno a 7 GB, y en fp16/bf16 en torno a 3.5 GB, aunque estos valores son estimaciones genericas no confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por tamano (1.5B) es plausible en GPUs de consumo, pero no se confirma en la informacion.
- Opciones de despliegue: transformers y text-generation-inference (segun los tags del Hub); no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebShop-RLVR-1.5B | 1.777M | no disponible | sin cifras publicadas | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de agentes WebShop | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con su modelo base Qwen2.5-1.5B-Instruct, del que hereda arquitectura y licencia pero al que anade el ajuste SFT y RLVR especifico para WebShop. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un agente de entorno cerrado, el riesgo se limita a la tarea WebShop, pero no hay datos.
- Limitaciones de contexto o idioma: solo soporta ingles y la longitud de contexto no esta especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta especializado en WebShop y su uso fuera de ese dominio no esta validado.
- Caveats para produccion: el modelo esta entrenado para un maximo de 15 acciones por episodio y para el entorno WebShop; no se han publicado cifras de rendimiento ni evaluaciones fuera de ese entorno, por lo que no se recomienda su despliegue en produccion general sin validacion adicional.
- El numero de descargas (39) y likes (0) indica un modelo reciente y poco adoptado, con soporte limitado de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/sitao/X-Tree-WebShop-RLVR-1.5B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
