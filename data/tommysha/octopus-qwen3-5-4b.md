# Tommysha/Octopus-Qwen3.5-4B

## Resumen

Octopus-Qwen3.5-4B es un adaptador LoRA de rango 64 entrenado mediante aprendizaje por refuerzo (GRPO con recompensas binarias de resultado) sobre el modelo base Qwen/Qwen3.5-4B. Lo desarrolla Tommysha en el marco del proyecto de investigacion Octopus, presentado en el paper "Octopus: One Brain, Many Branches for Latent-KV Multi-Agent Reinforcement Learning" (arXiv:2611.06956). El modelo no es un LLM autonomo, sino una politica entrenada para coordinar episodios multiagente sobre un DAG radix residente en GPU, usando cinco primitivas de ejecucion (fork, rewind, read_thread, wait y done).

El problema que aborda es el de la busqueda profunda (deep research) con agentes que exploran multiples ramas de razonamiento en paralelo y comparten cache KV. En lugar de un unico agente ReAct con ventana plana, Octopus permite bifurcar la ejecucion y montar paginas KV de ramas hermanas directamente en las capas de atencion completa, sin duplicar cache. Sobre BrowseComp-Plus (830 consultas, BM25 disperso) alcanza un 49,6 % de acierto, frente al 32,1 % de un agente unico GRPO con ventana de 143K y al 26,0 % de un ReAct de 32K.

El modelo es relevante ahora porque demuestra que el entrenamiento RL sobre un backbone pequeno (4B) con una arquitectura hibrida (Gated DeltaNet recurrente + atencion completa) puede superar a baselines de mayor tamano en tareas de investigacion multiagente, y porque publica un zoo completo de checkpoints intermedios y ablaciones que permiten reproducir la curva de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=64, alpha=64) sobre Qwen3.5-4B: 24 capas Gated DeltaNet recurrentes + 8 capas Gated Full-Attention |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor unico; ventana de evaluacion de 143K en el checkpoint single-agent-143k; presupuesto de hilo OCTOPUS_THREAD_BUDGET=143360 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 5,9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer hibrido con 24 capas Gated DeltaNet (recurrentes, de estado lineal) y 8 capas Gated Full-Attention. El LoRA de rango 64 y alpha 64 cubre las 10 proyecciones lineales del backbone: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z y out_proj, es decir, atencion, MLP SwiGLU y capas DeltaNet. El entrenamiento usa GRPO con recompensas puramente binarias de resultado (0/1) y recuperacion BM25 dispersa, sin shaping de proceso. Los datos de entrenamiento provienen del dataset Tommysha/octopus-train, compuesto por OpenResearcher y BrowseComp-Plus con BM25.

La innovacion tecnica central es el montaje KV zero-copy solo en atencion (read_thread): las paginas KV de ramas hermanas se insertan exclusivamente en las 8 capas de atencion completa, con desplazamientos monotonos de posicion RoPE, mientras las 24 capas DeltaNet recurrentes se saltan los tramos montados. Segun la model card, esto retiene el 92,2 % de la informacion de respuesta y reduce el secuestro de tareas entre ramas 21 veces (de 57,9 % a 2,7 %) sin paginas KV adicionales. El entrenamiento sigue una recursion DAG-GRPO con profundidad maxima D_max configurable; el checkpoint estrella (step45) usa D_max infinito y explora 329,2K nodos con 199,0K supervivientes netos. La card reporta la emergencia de roles Commander-Mesh durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a busqueda profunda (deep research).
- Coordinacion multiagente mediante cinco primitivas: fork, rewind, read_thread, wait y done.
- Bifurcacion de episodios sobre un DAG radix residente en GPU con cache KV compartida.
- Montaje KV zero-copy entre ramas hermanas en las capas de atencion completa.
- Uso de herramientas de recuperacion: search y open sobre indice BM25, y primitiva tree para exploracion.
- Entrenamiento con recompensas de resultado binarias, sin necesidad de procesos de shaping.
- Soporte de despliegue en SGLang mediante --lora-paths y carga directa con peft.
- Soporte multilingue: no disponible.
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Investigacion profunda automatizada: el modelo coordina varias ramas de busqueda en paralelo sobre un indice BM25 y consolida respuestas, aprovechando el montaje KV zero-copy para no duplicar cache entre ramas. Es adecuado porque su entrenamiento esta especificamente orientado a BrowseComp-Plus y OpenResearcher.
- Agentes de respuesta a preguntas complejas con evidencia documental: usa search y open para localizar documentos y read_thread para incorporar contexto de ramas hermanas, con una tasa de acierto del 49,6 % en BrowseComp-Plus.
- Sistemas de recuperacion aumentada multi-rama en produccion: el checkpoint depth-1 (step55) alcanza 51,2 % en validacion OpenResearcher y 62,0 % en BrowseComp-Plus con arbol completo, lo que lo hace preferible cuando se quiere menor profundidad de recursion.
- Servicio de inferencia con SGLang: el adaptador se carga como LoRA sobre el backbone Qwen3.5-4B en un runtime SGLang, lo que permite servir la politica junto al modelo base sin un despliegue separado.
- Experimentacion academica en RL multiagente: el zoo de checkpoints (step10 a step69, ablaciones process-gated, single-agent-143k, init-lora) permite reproducir curvas de entrenamiento y comparar variantes de recompensa.
- Analisis de escalado de presupuesto de contexto: comparar el checkpoint single-agent-143k (ventana plana de 143K) con el recursivo permite estudiar cuando la bifurcacion supera al contexto largo; el paper reporta una caida de 21,7 puntos al desactivar fork en los mismos pesos.
- Evaluacion de robustez ante secuestro de tareas entre ramas: la reduccion de 57,9 % a 2,7 % en cross-branch hijacking hace del modelo un banco de pruebas para aislamiento de contexto en sistemas multiagente.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre BrowseComp-Plus (830 consultas, BM25 disperso):

| Metodo / sistema | Backbone | Herramientas | Explorado / ruta critica | Acierto BrowseComp-Plus |
|---|---|---|---|---|
| Single-Agent ReAct (ventana 32K) | Qwen3.5-4B | BM25 (search+open) | 32,6K / 1.043 | 26,0 % |
| Multi-Agent Fork (0-shot sin entrenar) | Qwen3.5-4B | BM25 (search+open+tree) | 38,1K / 1.590 | 26,3 % |
| Single-Agent GRPO (ventana plana 143K) | Qwen3.5-4B | BM25 (search+open) | 40,8K / 4.075 | 32,1 % |
| Context-Summary RL (Shao et al., 2026) | Qwen3.5-9B | BM25 (search+open+sum) | <= 32,0K | 42,1 % |
| CLM + SCR RL (Shao et al., 2026) | Qwen3.5-9B | BM25 (search+open+ret) | <= 32,0K | 42,5 % |
| Octopus Recursive DAG-GRPO (step45, D_max=inf) | Qwen3.5-4B | BM25 + fork/read_thread | 329,2K / 199,0K | 49,6 % |
| Octopus Depth-1 DAG-GRPO (step55, D_max=1) | Qwen3.5-4B | BM25 + fork/read_thread | no disponible | 62,0 % (arbol completo) / 49,6 % |

Validacion en OpenResearcher (500 consultas, BM25 disperso):

| Checkpoint | D_max | Acierto validacion |
|---|---|---|
| Octopus Recursive step45 (estrella) | infinito | 46,6 % (57,2 % en arboles completados) |
| Octopus Depth-1 step55 | 1 | 51,2 % |
| Single-Agent GRPO 143K step40 | 1 | 43,2 % (lineal) / 46,5 % (fork) |
| Init LoRA (0-shot) | — | 40,0 % (lineal) / 41,6 % (fork) |

Otros datos reportados: desactivar fork en los mismos pesos reduce la precision emparejada en 21,7 puntos (50,8 % a 29,1 %); el montaje KV retiene el 92,2 % de la informacion de respuesta y reduce el hijacking de 57,9 % a 2,7 % con 0 paginas KV extra.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 5,9 GB (adaptador LoRA); el backbone Qwen3.5-4B debe sumarse aparte. En FP16 el backbone de 4B requiere aproximadamente 8 GB solo para pesos, mas cache KV y overhead del runtime.
- GPU recomendadas: no disponible en la informacion. Por tamano del backbone, una GPU de 24 GB (RTX 4090, A10G, L4 de 24 GB) seria suficiente para inferencia en FP16; para servir el DAG multiagente con montaje KV conviene una GPU con memoria holgada (A100 40/80 GB, H100) por el coste de cache compartida.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) y RTX 3090 (24 GB) con el backbone en FP16 o cuantizado, aunque la card no lo confirma.
- Opciones de despliegue: SGLang con --lora-paths octopus=Tommysha/Octopus-Qwen3.5-4B; carga directa con la libreria peft. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BrowseComp-Plus | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Octopus-Qwen3.5-4B (recursivo step45) | 4B + LoRA r=64 | ventana de evaluacion 143K | 49,6 % | apache-2.0 | Hugging Face (adaptador PEFT) |
| Octopus-Qwen3.5-4B (depth-1 step55) | 4B + LoRA r=64 | ventana de evaluacion 143K | 62,0 % (arbol completo) | apache-2.0 | Hugging Face (checkpoint en subcarpeta) |
| Single-Agent GRPO 143K (mismo backbone) | 4B + LoRA | 143K plana | 32,1 % | apache-2.0 | Hugging Face (checkpoint en subcarpeta) |
| Context-Summary RL (Shao et al., 2026) | 9B | <= 32K | 42,1 % | no disponible | no disponible |
| CLM + SCR RL (Shao et al., 2026) | 9B | <= 32K | 42,5 % | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el backbone Qwen3.5-4B y el runtime SGLang con soporte de montaje KV para aprovechar sus capacidades; cargado solo con peft se comporta como un adaptador de generacion de texto sin las primitivas multiagente.
- Dependencia fuerte del entorno: los resultados reportados asumen indice BM25 disperso, dataset OpenResearcher/BrowseComp-Plus y las cinco primitivas de ejecucion; fuera de ese entorno el rendimiento puede degradarse de forma no caracterizada.
- Riesgo de alucinacion: no se reportan tasas de alucinacion ni evaluaciones de veracidad factual independientes del acierto en BrowseComp-Plus.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la evaluacion se limita a consultas en el dataset de referencia.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el adaptador hereda las condiciones del backbone Qwen3.5-4B, que deben verificarse por separado.
- El checkpoint estrella usa recursion infinita (D_max=inf) y explora 329,2K nodos, lo que implica un coste computacional y de memoria elevado en produccion; para despliegues con presupuesto limitado la card sugiere el checkpoint depth-1.
- El modelo esta entrenado con recompensas binarias sin shaping de proceso, lo que puede producir politicas fragiles ante distribuciones de consultas distintas a las de entrenamiento.
- Repo pequeno en adopcion (84 descargas, 1 like en el momento de la consulta), sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Tommysha/Octopus-Qwen3.5-4B
- Paper arXiv: https://arxiv.org/abs/2611.06956
- Paper de referencia (Shao et al., 2026): https://arxiv.org/abs/2609.37725
- Pagina del proyecto: https://shatianming5.github.io/octopus/
- Codigo y runtime de serving: https://github.com/shatianming5/octopus
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/Tommysha/octopus-train
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
