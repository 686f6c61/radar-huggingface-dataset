# SS-Labs/Synapse-2-35B-GGUF

## Resumen

Synapse-2-35B-GGUF es la distribucion cuantizada en formato GGUF de Synapse-2-35B, un modelo de lenguaje de arquitectura MoE desarrollado por SS-Labs y derivado de la familia Qwen4 (se etiqueta como `qwen4` y su modelo de referencia es Qwen/Qwen4-35B-A3B). El paquete contiene los pesos del modelo fusionado ("plain merged") en un unico archivo de 36,1 GB con cuantizacion Q4_K_M a 5,12 bits por peso y 912 tensores, pensado para ejecucion local inmediata mediante Ollama, LM Studio y llama.cpp.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware local sin depender de infraestructura de servidor. Segun los metadatos del Hub, los tensores suman 56.376.690.560 parametros totales, aunque el nombre comercial del modelo indica 35B; la model card no aclara la discrepancia entre parametros totales y activos, por lo que la cifra de parametros activos no esta disponible.

Es relevante ahora porque SS-Labs publica una evaluacion comparativa completa de 9 benchmarks (15.117 preguntas) frente al Qwen4-35B-A3B original, con ganancias de +1,58 puntos porcentuales en la macro de 9 benchmarks y una reduccion del 24,7 % en tokens generados, lo que permite evaluar su rendimiento en tareas de razonamiento y matematicas antes de adoptarlo en produccion. Hay que advertir que la arquitectura propietaria de Synapse-2 (router de entropia dinamico y runtime de atencion O(1) de 26,25 MB) no funciona en los motores estandar: los GGUF solo conservan los pesos de expertos fusionados y ejecutan la cache KV O(T) convencional de Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Transformer derivada de Qwen4 (`Qwen4Moe`, pesos de expertos fusionados) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,12 BPW, 912 tensores, 36,1 GB / 33,6 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico) |

## Arquitectura y entrenamiento

El checkpoint base es un modelo MoE de la familia Qwen4 con pesos de expertos fusionados. Los GGUF publicados contienen unicamente esa fusion "plain merged" y se ejecutan con `enable_thinking=False` por defecto, de modo que generan cero etiquetas think en el chat. La model card aclara explicitamente que el router de entropia dinamico propietario y el runtime de atencion plana O(1) de Synapse-2 (26,25 MB por secuencia) no estan incluidos en estos archivos, por lo que Ollama, LM Studio, llama.cpp y vLLM usan la cache KV O(T) estandar de Qwen4.

No se detallan datos de entrenamiento en la informacion disponible: no hay información sobre numero de tokens, composicion del dataset, ni sobre procesos de RLHF, DPO o aprendizaje por refuerzo. La model card menciona una plantilla de chat con `chat_template_kwargs={"enable_thinking": false}` y un parametro `effort` (que el tokenizador nativo de qwen4 ignora silenciosamente, segun la propia nota metodologica del autor). Las trazas de evaluacion se publican en `eval_traces_vllm_all9/`.

## Capacidades

- Generacion de texto conversacional en modo chat (plantilla de chat incluida, pipeline `text-generation`).
- Razonamiento matematico y resolucion de problemas, con puntuaciones altas en GSM8K (95,98 %) y MATH-500 (94,80 %) en la version bf16 fusionada.
- Generacion de codigo: 92,68 % en HumanEval (152/164) en la version fusionada bf16.
- Seguimiento de instrucciones: 84,10 % en IFEval Loose y 80,41 % en IFEval Strict.
- Conocimiento de dominio amplio: 80,98 % en MMLU-Pro (9.743/12.032) en la version fusionada.
- Razonamiento cientifico avanzado: 71,72 % en GPQA Diamond (142/198).
- Operacion con el modo de pensamiento desactivado: la model card confirma cero etiquetas think en todas las respuestas de la evaluacion.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse en Ollama o LM Studio como chat en un puesto de trabajo o servidor con GPU consumer, con el archivo Q4_K_M de 36,1 GB y latencias medidas en llama.cpp de 25,1 tok/s en CPU y 69,8 tok/s en prompt.
- Generacion de codigo asistida en el editor: con 92,68 % en HumanEval, sirve para autocompletado y generacion de funciones en flujos sin conexion a APIs externas, integrable en LM Studio o en una extension que hable con el servidor llama.cpp.
- Resolucion de problemas de matematicas y ciencia: con 95,98 % en GSM8K, 94,80 % en MATH-500 y 71,72 % en GPQA Diamond, es adecuado para tutoria automatica o generacion de explicaciones paso a paso en modo sin razonamiento visible.
- Evaluacion comparativa de modelos: la model card incluye trazas completas (30.234 respuestas en 15.117 preguntas) que permiten reproducir el setup de evaluacion y comparar contra Qwen4-35B-A3B en infraestructura propia.
- Filtrado y clasificacion de texto con instrucciones complejas: con 84,10 % en IFEval Loose, puede emplearse en pipelines de normalizacion, extraccion estructurada y reformateo de documentos donde se requiere seguir formatos estrictos.
- Despliegue en entornos aislados o sin red: al ser un modelo Apache 2.0 y un unico archivo GGUF, es apto para centros de datos on-premise o entornos con requisitos de confidencialidad, sin dependencia de servicios en la nube.
- Prototipado de agentes con backend OpenAI-compatible: los tags `endpoints_compatible` permiten conectarlo a frameworks que hablan la API de OpenAI, aunque la model card no documenta soporte de tool calling.

## Benchmarks y rendimiento

Los datos de la tabla proceden de la model card y comparan tres configuraciones sobre las mismas 15.117 preguntas: el runtime completo O(1) de Synapse-2 (no presente en los GGUF), el modelo fusionado en bf16 con vLLM O(T) y el Qwen/Qwen4-35B-A3B original en vLLM bf16. La cuantizacion Q4_K_M de llama.cpp no se ha evaluado por separado; el autor estima un desplazamiento de 0,5 a 2 puntos porcentuales respecto a bf16.

| Benchmark | Synapse-2 completo O(1) | Fusionado bf16 (vLLM) | Qwen4-35B-A3B (vLLM) | Diferencia fusionado vs stock |
|---|---|---|---|---|
| GSM8K (1.319) | 96,21 % | 95,98 % | 95,98 % | +0,00 pp |
| MATH-500 (500) | 93,60 % | 94,80 % | 93,80 % | +1,00 pp |
| HumanEval (164) | 92,07 % | 92,68 % | 92,07 % | +0,61 pp |
| IFEval Loose (541) | 83,55 % | 84,10 % | 84,10 % | +0,00 pp |
| IFEval Strict (541) | 80,78 % | 80,41 % | 79,67 % | +0,74 pp |
| MMLU-Pro (12.032) | 80,12 % | 80,98 % | 79,98 % | +1,00 pp |
| GPQA Diamond MC (198) | 70,71 % | 71,72 % | 72,73 % | -1,01 pp |
| AIME 2026 (30) | 50,00 % | 60,00 % | 43,33 % | +16,67 pp |
| HMMT feb 2026 (33) | 33,33 % | 24,24 % | 30,30 % | -6,06 pp |
| IFBench Loose (300) | 29,00 % | 32,00 % | 30,00 % | +2,00 pp |
| IFBench Strict (300) | 24,33 % | 26,33 % | 24,33 % | +2,00 pp |
| Micro (15.117) | 80,92 % | 81,72 % | 80,84 % | +0,88 pp |
| Macro 9 benchmarks (Loose) | 69,84 % | 70,72 % | 69,14 % | +1,58 pp |
| Macro 9 benchmarks (Strict) | 69,02 % | 69,68 % | 68,02 % | +1,66 pp |

Eficiencia: el modelo fusionado genera un 24,7 % menos de tokens totales que el stock (5,74 M frente a 7,62 M) y reduce las truncaciones por longitud en MMLU-Pro de 129 a 12 (10,8 veces menos). El autor documenta correcciones de grader en tres casos de HMMT y dos de MATH-500.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M ocupa 36,1 GB (33,6 GiB), por lo que la inferencia con la cache KV de Qwen4 requiere al menos una GPU con ~40 GB libres o descarga parcial a RAM.
- GPU recomendadas: para el despliegue en bf16 con vLLM se usaron 4x L40S con TP=4 (tal como documenta la model card); para cuantizacion Q4_K_M se recomienda una A100 80GB, H100 o una configuracion multi-GPU de consumo para compensar la ventana de contexto.
- GPU consumer: no cabe en una RTX 4090 (24 GB) sin descarga de capas a RAM o cuantizacion mas agresiva; probablemente tampoco en una RTX 5090 de 32 GB en su configuracion completa.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (este ultimo usado en la evaluacion con la imagen `vllm/vllm-openai:qwen4`).
- Rendimiento medido: 25,1 tok/s de generacion y 69,8 tok/s de prompt en CPU con llama.cpp (no se especifica el hardware exacto); no se documenta latencia ni throughput en GPU con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Synapse-2-35B-GGUF Q4_K_M | 56,4B totales (metadatos), 35B en nombre | no disponible | no cuantizado (bf16: 80,98 %) | no cuantizado (bf16: 92,68 %) | Apache 2.0 | GGUF en HF, 3.855 descargas |
| SYnapse-2-35B fusionado bf16 | 56,4B totales | no disponible | 80,98 % | 92,68 % | Apache 2.0 | HF |
| Qwen/Qwen4-35B-A3B | 35B (A3B, ~3B activos segun nomenclatura) | no disponible | 79,98 % | 92,07 % | no disponible en esta ficha | HF |
| Synapse-2-35B completo O(1) | 56,4B totales | no disponible | 80,12 % | 92,07 % | Apache 2.0 | solo en runtime privado |

El modelo de referencia Qwen/Qwen4-35B-A3B es el comparador directo publicado por el autor; el runtime completo de Synapse-2 no esta disponible como GGUF, por lo que no es desplegable en llama.cpp.

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 56.376.690.560 parametros totales frente a los 35B del nombre comercial; no hay explicacion en la model card.
- Funcionalidades no transportadas: el router de entropia dinamico y el runtime de atencion O(1) de Synapse-2 no estan en el GGUF; solo estan los pesos fusionados y la cache KV O(T) de Qwen4.
- Brecha de cuantizacion: la cuantizacion Q4_K_M no esta evaluada por separado; se estima una perdida de 0,5 a 2 pp frente a bf16, con riesgo de mayor degradacion en tareas de matematicas de respuesta larga (AIME, HMMT).
- Resultados mixtos: HMMT feb 2026 cae a 24,24 % frente a 30,30 % del modelo stock, y GPQA Diamond queda 1,01 pp por debajo; el modelo no domina todas las categorias.
- Idiomas: no hay informacion sobre idiomas soportados; la model card no documenta multilingüismo.
- Contexto: longitud de contexto no disponible; no se han publicado pruebas de degradacion con contextos largos.
- Tool calling y agentes: no documentados, por lo que no se recomienda su uso en pipelines que dependan de function calling sin validacion previa.
- Sin etiquetas think: el modo de razonamiento se desactiva por defecto; el parametro `effort` se ignora silenciosamente en el tokenizador nativo, segun la propia model card.
- Likelihood de alucinacion: no evaluada en la informacion disponible; como en cualquier modelo de 35B, se recomienda verificacion en dominios sensibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4 tiene su propia licencia que conviene revisar antes de redistribuir pesos derivados.
- Fiabilidad del benchmark: los resultados provienen del propio autor y se auditaron manualmente varios grader; no hay evaluacion independiente.
- Datos de descarga: 3.855 descargas y 0 likes en el momento de la consulta; no hay senales de adopcion amplia de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/SS-Labs/Synapse-2-35B-GGUF
- Modelo base: https://huggingface.co/SS-Labs/Synapse-2-35B
- Trazas de evaluacion (dentro del repo): ./eval_traces_vllm_all9/ y ./eval_traces_vllm_all9/audited_track1_comparison.json
- Modelo comparador: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- vLLM: https://github.com/vllm-project/vllm
