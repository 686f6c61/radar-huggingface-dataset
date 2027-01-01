# yusuf1789/gemma-4-E4B-tr-agent-rl-GGUF

## Resumen

Gemma 4 E4B TR-Agent-RL GGUF es la distribucion cuantizada en formato GGUF del modelo `yusuf1789/gemma-4-E4B-tr-agent-rl`, un ajuste fino sobre `google/gemma-4-E4B-it` orientado a agentes conversacionales con tool calling, function calling y generacion de codigo en turco e ingles. Lo desarrolla el usuario yusuf1789 y se publica bajo licencia Gemma. El modelo resuelve el problema de disponer de un asistente agentico afinado linguisticamente para turco que mantenga el rendimiento en instrucciones y codigo del modelo base de Google.

El ajuste se realizo sin SFT (zero SFT), combinando DPO con un esquema GRPO de tres recompensas (IFEval, tests unitarios Python de MBPP y tool calling/refusal en ingles y turco). Segun la model card, el modelo alcanza dominancia Pareto 5/5 frente a `gemma-4-E4B-it` de Google en conocimiento en turco, seguimiento de instrucciones, function calling y codigo Python, con un 82,9 % en HumanEval+.

La version publicada incluye cuatro cuantizaciones GGUF (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas desde los pesos fusionados en BF16 mediante `llama.cpp`, pensadas para despliegue local en GPU de consumo desde 8 GB de VRAM. Es relevante ahora porque permite ejecutar un modelo agentico afinado para turco en hardware modesto, con soporte de contexto de hasta 64K o 128K segun la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B), con canal de razonamiento think |
| Parametros totales | 7.463.013.674 (aproximadamente 7,46 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K–64K recomendado; hasta 64K–128K segun cuantizacion |
| Tipos de cuantizacion | Q8_0 (7,97 GB), Q6_K (6,17 GB), Q5_K_M (5,72 GB), Q4_K_M (5,30 GB) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma License (`gemma`) |
| Formato de pesos | GGUF (tambien existe el modelo base en BF16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y es un ajuste fino del autor sobre el modelo intermedio `yusuf1789/gemma-4-E4B-tr-agent-rl`. Segun la model card, el entrenamiento se hizo con cero SFT, combinando DPO y un esquema GRPO con tres recompensas: IFEval (seguimiento de instrucciones), tests unitarios Python de MBPP (codigo) y un conjunto de tool calling y refusal en ingles y turco. El entrenamiento es de tipo RLVR (RL con recompensas verificables) y multi-reward RL.

La arquitectura subyacente es la de Gemma 4 E4B, de tipo transformer, con un canal de razonamiento interno (thinking channel) que en `llama.cpp` se expone mediante las variables `reasoning_content` y `content` cuando se usa el flag `--jinja`. El repositorio GGUF pesa 25,2 GB en total y contiene las cuatro cuantizaciones convertidas directamente desde los pesos fusionados en BF16 con `llama.cpp`. No se proporciona informacion sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Seguimiento de instrucciones estricto (IFEval).
- Tool calling y function calling, con evaluacion BFCL v3.
- Razonamiento agentico multi-paso y refusal en contextos de herramientas.
- Generacion de codigo Python, con evaluacion HumanEval y HumanEval+.
- Canal de razonamiento interno (etiquetas think) separado del contenido final cuando se usa `--jinja`.
- Conocimiento general en turco (Global-MMLU en turco).
- Compatible con endpoints y despliegue conversacional (`pipeline_tag: text-generation`).

## Casos de uso

- **Asistente de atencion al cliente en turco**: el modelo gestiona conversaciones multi-turno en turco con contexto de hasta 64K tokens, con capacidad de invocar funciones para consultar pedidos o abrir incidencias mediante tool calling.
- **Agente de automatizacion con herramientas**: integrado en un orquestador que expone APIs (busqueda, calculo, acceso a bases de datos) usando function calling, con un 84,33 % en BFCL v3 que respalda la fiabilidad de la invocacion.
- **Generacion de codigo Python en pipelines de CI/CD**: sirve como asistente de codigo en revisiones de PR o generacion de tests, con 84,8 % en HumanEval pass@1 y 82,9 % en HumanEval+.
- **Chatbot de documentacion tecnica bilingue turco-ingles**: atiende consultas en ambos idiomas sobre manuales internos con un contexto de 64K tokens que permite incluir documentacion extensa.
- **Despliegue en edge o portatil**: la cuantizacion Q4_K_M (5,30 GB) cabe en una GPU de 8 GB, lo que permite ejecutar un asistente agentico local sin conexion.
- **Evaluacion y generacion controlada con instrucciones estrictas**: el 84,77 % en IFEval Inst Strict lo hace util para tareas de formateo rigido (JSON, plantillas, extraccion estructurada).
- **Modulo de razonamiento en agentes multilingues**: sirve como base para agentes que deben alternar entre turco e ingles con tool calling, gracias a su entrenamiento especifico en refusal y seleccion de herramientas.

## Benchmarks y rendimiento

Resultados verificados por el autor con `llama-server Q8_0` y `temp=0.0`:

| Benchmark | TR-Agent-RL (este modelo) | TR-Tool DPO (base) | TR-Tool GRPO (solo IFEval) | Gemma 4 E4B-it (Google) | Qwen3.5-4B (no-think) | NVIDIA-Nemotron-3-Nano-4B |
|---|---:|---:|---:|---:|---:|---:|
| Global-MMLU (tr, 300) | 73,33 % | 75,33 % | 71,00 % | 72,67 % | 55,33 % | 44,67 % |
| IFEval Prompt Strict (541) | 79,11 % | 78,74 % | 78,56 % | 77,63 % | 80,59 % | 72,09 % |
| IFEval Inst Strict (834) | 84,77 % | 84,29 % | 84,53 % | 83,57 % | 86,09 % | 71,82 % |
| BFCL v3 Avg (300) | 84,33 % | 84,33 % | 83,67 % | 84,33 % | 79,00 % | no disponible |
| HumanEval pass@1 (164) | 84,8 % | 84,8 % | 84,1 % | 84,1 % | 87,8 % | 91,5 % |
| HumanEval+ pass@1 (164) | 82,9 % | 80,5 % | 82,3 % | 82,3 % | 84,1 % | 86,6 % |
| Turkish Agentic Tool Suite (10) | 10/10 | 10/10 | 10/10 | 5/10 | no disponible | no disponible |

## Requisitos de hardware

- **VRAM estimada para inferencia (16K–64K de contexto)**:
  - Q8_0 (7,97 GB): 12 GB de VRAM, por ejemplo RTX 3060 12 GB.
  - Q6_K (6,17 GB): 8–12 GB de VRAM, con contexto mas largo.
  - Q5_K_M (5,72 GB): 8 GB de VRAM, o 12 GB con contexto de 64K–128K.
  - Q4_K_M (5,30 GB): 8 GB de VRAM para despliegue en edge.
- **GPU recomendadas**: RTX 3060 12 GB como minimo para Q8_0; GPUs con 8 GB (RTX 3070, RTX 4060, RTX 4070) para Q4_K_M y Q5_K_M. No se han publicado datos para A100, H100 o RTX 4090.
- **Cabe en GPU de consumo**: si, desde 8 GB de VRAM con Q4_K_M o Q5_K_M; 12 GB para Q8_0.
- **Opciones de despliegue**: `llama.cpp` (via `llama-server`), y por extension del formato GGUF, otros runtimes compatibles como Ollama. La model card solo documenta `llama.cpp` con los flags `--jinja`, `-fa on`, `--cache-type-k q8_0` y `--cache-type-v q8_0`.
- **Latencia y throughput**: no se han publicado metricas de latencia ni de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Gemma 4 E4B TR-Agent-RL (este modelo) | 7,46B | 16K–64K (hasta 128K) | 82,9 % | 84,33 % | Gemma | GGUF en HF |
| Gemma 4 E4B-it (Google) | 7,46B | no disponible | 82,3 % | 84,33 % | Gemma | oficial en HF |
| Qwen3.5-4B (no-think) | 4B | no disponible | 84,1 % | 79,00 % | no disponible | HF |
| NVIDIA-Nemotron-3-Nano-4B | 4B | no disponible | 86,6 % | no disponible | no disponible | HF |

El modelo destaca en tool calling (BFCL v3 84,33 %) y en turco (10/10 en Turkish Agentic Tool Suite frente a 5/10 de Gemma 4 E4B-it), aunque Qwen3.5-4B y NVIDIA-Nemotron-3-Nano-4B superan en HumanEval+.

## Limitaciones y advertencias

- **Licencia Gemma**: el uso comercial esta sujeto a los terminos de la Gemma License, que imponen condiciones de atribucion y restricciones de uso; hay que revisarla antes de desplegar en produccion.
- **Idiomas**: el ajuste esta orientado a turco e ingles; el rendimiento en otros idiomas no esta verificado.
- **Riesgo de alucinacion**: es un modelo de 7,5B; aunque tiene buenos resultados en IFEval y tool calling, no se han publicado datos de tasas de alucinacion especificas.
- **Caveat de despliegue en `llama.cpp`**: la model card advierte de que no se debe pasar `--reasoning-budget 0`, porque trunca el canal de razonamiento de Gemma 4 y filtra texto crudo `"Thinking Process:"` al contenido; hay que usar `--jinja` para separar `reasoning_content` y `content`.
- **Contexto variable**: la ventana de contexto efectiva depende de la cuantizacion; en Q8_0 el margen para 16K–64K es mayor, pero menos que en Q5_K_M con 128K.
- **Datos de entrenamiento no disponibles**: no se conoce el numero de tokens ni la composicion del dataset, lo que limita la evaluacion de sesgos.
- **Sesgos**: no se han publicado analisis de sesgos; al estar entrenado sobre datos de Gemma y un ajuste especifico de turco e ingles, puede heredar sesgos del modelo base.
- **Repositorio nuevo**: con 0 descargas y 0 likes en el momento de la consulta, el modelo no tiene validacion independiente por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl-GGUF
- Modelo base en Hugging Face: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl
- Modelo original de Google (referenciado en la model card): https://huggingface.co/google/gemma-4-E4B-it
- Repositorio `llama.cpp`: no incluido en la informacion disponible
- Paper o blog del modelo: no disponible
- Demos: no disponible
