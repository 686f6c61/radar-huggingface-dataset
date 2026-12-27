# sitao/X-Tree-WebArena-7B

## Resumen

X-Tree-WebArena-7B es un modelo de lenguage especializado en navegacion web autonoma (web agent) desarrollado por sitao, derivado de Qwen/Qwen2.5-7B-Instruct mediante ajuste fino supervisado y aprendizaje por refuerzo offline. Forma parte del trabajo de investigacion presentado en el articulo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027), cuyo codigo y metodologia publican los autores. El modelo esta pensado para resolver tareas de WebArena, un entorno de evaluacion de agentes web con sitios replicados de comercio electronico, foros y gestion de contenido.

El modelo tiene 7,6 mil millones de parametros con pesos en formato safetensors y una ventana de contexto de 32.768 tokens, heredada de la familia Qwen2.5-7B. Su entrenamiento combina SFT sobre unas 4.000 trayectorias con GRPO offline sobre nodos de un arbol de habilidades reutilizables (X-Tree) extraido de las trayectorias no usadas en el SFT. Es relevante ahora porque propone una receta de RL offline sin llamadas a un LLM juez para mejorar la generalizacion de agentes web, un area donde los modelos generalistas suelen fallar por falta de experiencia especifica en interacciones con interfaces.

El modelo esta publicado en Hugging Face con licencia Apache 2.0, se distribuye unicamente con soporte para ingles y esta orientado a text-generation con uso experimental en agentes. La evaluacion se realiza sobre las 694 tareas deterministas de WebArena con un maximo de 30 pasos por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

X-Tree-WebArena-7B parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parametros con atencion de ventana deslizante y ventana de contexto de 32.768 tokens. El modelo conserva la arquitectura original del base y aplica un proceso de ajuste en dos fases desarrollado en el articulo X-Tree.

La primera fase es SFT sobre aproximadamente 4.000 trayectorias de WebArena. La segunda fase es GRPO offline sobre nodos del arbol X-Tree de profundidades 1 a 3, construido a partir de las trayectorias no utilizadas en el SFT. Cada nodo es una instancia de RL en la que el modelo recibe el prefijo correcto (gold prefix) y debe generar las acciones del nodo. La recompensa puntua coincidencias de paso y anade un bono de completado que crece con la profundidad del nodo, incentivando la produccion de secuencias mas largas y complejas. X-Tree extrae rutinas recurrentes de las trayectorias en forma de arbol sin necesidad de llamadas a un LLM adicional, lo que reduce el coste computacional del proceso de extraccion de experiencia reutilizable.

## Capacidades

- Generacion de texto y razonamiento orientado a la resolucion de tareas web paso a paso.
- Ejecucion de acciones en entornos WebArena (clics, formularios, navegacion entre sitios).
- Seguimiento de instrucciones multi-paso con un maximo de 30 pasos por tarea en la evaluacion.
- Generacion de llamadas a herramientas compatible con el formato de Qwen2.5-7B-Instruct.
- Razonamiento multi-turno en conversaciones con contexto largo (hasta 32.768 tokens).
- Capacidad multilingue: unicamente ingles declarado en la model card.
- No dispone de vision, audio ni modo de pensamiento extendido (etiquetas think) segun la informacion disponible.

## Casos de uso

- Automatizacion de tareas en portales web internos: el modelo actua como agente que rellena formularios y navega por flujos de gestion de contenido, aprovechando su contexto de 32.768 tokens para mantener el estado de la tarea durante multiples pasos.
- Investigacion en agentes web: reproduccion de experimentos de WebArena con el script `webarena/eval/run_eval.sh` del repositorio, midiendo la tasa de exito sobre las 694 tareas deterministas.
- Generacion de trayectorias sinteticas como datos de entrenamiento: las acciones producidas por el modelo pueden filtrarse y usarse para ampliar datasets de agentes web.
- Integracion en pipelines de testing de aplicaciones web: el modelo puede servir como agente de pruebas que ejecutan casos de aceptacion expresados en lenguaje natural sobre entornos replicados.
- Asistentes para tareas de comercio electronico: busqueda de productos, comparacion y gestion de carritos dentro de sitios compatibles con la interfaz de WebArena.
- Evaluacion comparativa de metodos de RL offline: el modelo sirve como referencia para comparar tecnicas de GRPO offline con y sin extraccion de experiencia reutilizable mediante X-Tree.
- Soporte a tareas de administracion de foros y wikis: publicacion, edicion y organizacion de contenido en entornos que exponen una interfaz web accesible por el agente.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card referencia el articulo *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027, arXiv:2609.32993) para los resultados completos de evaluacion sobre las 694 tareas deterministas de WebArena, pero los valores concretos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB para los pesos, mas el coste de la cache KV, lo que tipicamente requiere GPUs de 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4,5 GB de pesos, mas cache KV.
- GPU recomendadas para produccion en precision nativa: A100 40/80 GB, H100 80 GB, L40S, L4 (con cuantizacion).
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 o con cuantizacion; en RTX 3090 (24 GB) y tarjetas de 16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers y text-generation-inference (etiquetados en el Hub como `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama y vLLM no estan documentados explicitamente en la informacion proporcionada, aunque al ser compatibles con pesos safetensors de Qwen2 pueden convertirse al formato GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para la evaluacion se requiere que los sitios de WebArena esten levantados en el entorno local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebArena-7B | 7,6 B | 32.768 | Agente web con SFT + GRPO offline sobre X-Tree | Apache 2.0 | Hugging Face (sitao/X-Tree-WebArena-7B) |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Modelo base generalista instruido | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-7B-Instruct) |
| Modelos WebArena especializados de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no se detallan otros modelos comparables de la misma categoria (agentes web de ~7B); la unica comparacion directa posible es con su modelo base Qwen2.5-7B-Instruct, del cual hereda arquitectura, contexto y formato de contexto, diferenciandose por el ajuste en WebArena mediante SFT y GRPO offline.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos del modelo; al derivar de Qwen2.5-7B-Instruct hereda los sesgos propios del modelo base, no evaluados en la informacion proporcionada.
- Alucinacion: el modelo genera acciones sobre entornos web; puede emitir acciones invalidas o elementos inexistentes en la pagina, especialmente en sitios fuera del dominio de entrenamiento (WebArena).
- Cobertura de idiomas: unicamente ingles; no hay evaluacion multilingue.
- Dominio restringido: entrenado especificamente sobre WebArena, por lo que su generalizacion a sitios web reales o fuera de la distribucion de entrenamiento no esta demostrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los autores recomiendan revisar el cumplimiento de las politicas de los sitios de WebArena usados como entorno de evaluacion.
- Caveat de evaluacion: la evaluacion depende de las 694 tareas deterministas y del limite de 30 pasos; el rendimiento en tareas con mas pasos o en sitios dinamicos no esta reportado.
- Requiere infraestructura especifica: la evaluacion exige levantar los sitios WebArena, lo que anade complejidad de despliegue frente a modelos de texto convencionales.
- No hay resultados de benchmarks publicados en la informacion disponible; la idoneidad debe validarse mediante reproduccion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-WebArena-7B
- Articulo (arXiv): https://arxiv.org/abs/2609.32993
- Codigo en GitHub: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
