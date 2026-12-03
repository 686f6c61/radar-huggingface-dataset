# nkthebass/tinybrainbot-360m-a75m-v6-coder

## Resumen

TinyBrainBot-360M-A75M-v6-Coder es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario independiente nkthebass, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo pequeno entrenado desde cero, con 383,4 millones de parametros totales y aproximadamente 75 millones activos por token, disenado especificamente como asistente de programacion en Python con capacidades conversacionales basicas. Parte del modelo base tinybrainbot-360m-a75m-v6-base y anade una etapa de code annealing de 1.260 millones de tokens sobre la mitad de sus expertos, seguida de un ajuste de instrucciones orientado a codigo.

El modelo destaca por su enfoque de eficiencia extrema: al activar solo 4 de sus 24 expertos por capa, mantiene un coste computacional por token muy bajo, lo que lo hace apto para entornos con recursos limitados o despliegues en CPU. Soporta una ventana de contexto de 4.096 tokens, plantilla de chat conversacional y un modo opcional de razonamiento (think mode) que genera un plan numerado antes del codigo cuando se le indica mediante un system prompt especifico.

Su relevancia actual radica en ser un ejemplo de modelo entrenado integramente desde cero (from-scratch) por un autor individual, con un pipeline de datos que combina mas de quince datasets publicos de codigo (CodeParrot, OpenCoder, Magicoder, CodeFeedback, entre otros) y tecnicas de ajuste con datos de instrucciones y razonamiento verificados. No obstante, sus resultados en benchmarks de codigo son modestos en comparacion con modelos del mismo rango de parametros entrenados a mayor escala, como SmolLM2-360M-Instruct o Qwen2.5-Coder-0.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral, transformer decoder-only, cargable como `MixtralForCausalLM` |
| Parametros totales | 383.429.376 (383M) |
| Parametros activos | ~75M por token (4 de 24 expertos por capa) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | GGUF disponible en el repositorio; cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (segun model card y metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 24 expertos por capa y 4 activos por token, lo que resulta en aproximadamente 75 millones de parametros activos sobre un total de 383 millones. Esta configuracion sigue el patron de los modelos Mixtral, y de hecho el checkpoint se carga mediante la clase estandar `MixtralForCausalLM` de la libreria transformers. El entrenamiento se realizo desde cero sobre el modelo base v6, al que se anadio una etapa de code annealing de 1.260 millones de tokens aplicada sobre la mitad de los expertos, seguida de un ajuste fino de instrucciones especifico para codigo.

Los datos de entrenamiento provienen de una combinacion extensa de datasets publicos: codeparrot/github-code-clean, codeparrot/codeparrot-clean, OpenCoder-LLM/opc-annealing-corpus, OpenCoder-LLM/opc-sft-stage2, m-a-p/CodeFeedback-Filtered-Instruction, m-a-p/Code-Feedback, ise-uiuc/Magicoder-Evol-Instruct-110K, ise-uiuc/Magicoder-OSS-Instruct-75K, glaiveai/glaive-code-assistant-v3, sahil2801/CodeAlpaca-20k, bigcode/self-oss-instruct-sc2-exec-filter-50k, Vezora/Tested-143k-Python-Alpaca, KodCode/KodCode-V1, notbadai/python_functions_reasoning, allenai/rlvr-code-data-python-r1-format-filtered y kd13/CodeDebug-Instruct-v2-Reasoning. La composicion exacta del dataset, el numero total de tokens de preentrenamiento y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. La innovacion tecnica mas destacable es el modo de razonamiento opcional activado por system prompt, que produce un plan numerado dentro de etiquetas `` antes de generar el codigo.

## Capacidades

- Generacion de codigo en Python, con especial enfasis en funciones cortas y preservacion correcta de la indentacion.
- Generacion de texto conversacional y respuesta a instrucciones en formato chat.
- Razonamiento opcional en modo "think": con el system prompt `Think step by step before answering.` genera un plan numerado antes del codigo.
- Exposicion a otros lenguajes de programacion ademas de Python, aunque con menor fiabilidad segun advierte el propio autor.
- Capacidades aritmeticas basicas (evaluado en ArithMark-3 con 52,80 de precision).
- Soporte de contexto de hasta 4.096 tokens para conversaciones multi-turno o funciones de mayor longitud.
- No se menciona soporte de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de agentes, vision, audio ni otras modalidades.

## Casos de uso

- Asistencia de autocompletado de funciones Python: el modelo puede generar funciones cortas y bien indentadas a partir de una descripcion en lenguaje natural, adecuado para integrarse en editores o IDEs ligeros donde el coste por inferencia es critico.
- Generacion de snippets en entornos con recursos limitados: al activar solo 75M de parametros por token, puede desplegarse en CPU o GPUs de gama baja para tareas de generacion de codigo simple en tiempo casi interactivo.
- Educacion y aprendizaje de programacion: su modo think permite mostrar un plan paso a paso antes del codigo, util para explicar la logica de una funcion a estudiantes principiantes.
- Prototipado rapido de scripts Python: para tareas de automatizacion sencillas, conversion de pseudocodigo a codigo o generacion de funciones de utilidad en fases tempranas de desarrollo.
- Chat conversacional tecnico de bajo coste: con 4.096 tokens de contexto puede mantener conversaciones multi-turno sobre problemas de programacion acotados.
- Filtrado o clasificacion de codigo en pipelines de datos: su capacidad de generar y completar codigo Python permite usarlo como componente en tareas de augmentacion o validacion de datasets, aunque con supervision humana dada su tasa de error.
- Experimentacion e investigacion en arquitecturas MoE de bajo parametraje: sirve como banco de pruebas reproducible para estudiar el comportamiento de mezclas de expertos en modelos pequenos entrenados desde cero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). La evaluacion de codigo se realizo con decodificacion greedy, pass@1, sobre HumanEval (164 tareas) y MBPP sanitized test (257 tareas), con la tarea introducida en la plantilla de chat.

| Modelo | Parametros | HumanEval | MBPP |
|---|---|--:|--:|
| TinyBrainBot-360M-A75M-v6-Coder (directo) | 383M (75M activos) | 12,8 | 24,9 |
| TinyBrainBot-360M-A75M-v6-Coder (think mode) | 383M (75M activos) | 12,8 | 17,9 |
| TinyBrainBot-360M-A75M-v5.1-Python | 383M (75M activos) | 14,6 | 32,7 |
| SmolLM2-360M-Instruct | 362M | 16,5 | 33,5 |
| SmolLM2-135M-Instruct | 135M | 7,9 | 10,9 |
| Qwen2.5-Coder-0.5B-Instruct | 494M | 52,4 | 46,3 |

| Benchmarks generales (0-shot, conjunto completo) | acc_norm | acc bruta |
|---|--:|--:|
| HellaSwag | 41,08 | 34,85 |
| ARC-Easy | 60,02 | 63,13 |
| ARC-Challenge | 35,49 | 32,94 |
| PIQA | 68,61 | 68,01 |
| ArithMark-3 | 52,80 | 52,80 |
| Open SLM Leaderboard Intelligence Index | 30,98 | 28,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 383M de parametros, en precision FP16 requiere aproximadamente 0,8 GB de VRAM; en cuantizacion de 8 bits alrededor de 0,4 GB, y en 4 bits en torno a 0,2 GB (estimaciones teoricas a partir del numero de parametros; no se proporcionan cifras oficiales).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090, asi como GPUs de portatil con 4 GB o mas de VRAM. Tambien puede ejecutarse en CPU gracias a su bajo numero de parametros activos.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM en cuantizacion, y en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (carga como `MixtralForCausalLM`), llama.cpp y Ollama mediante los ficheros GGUF del repositorio, y text-generation-inference (el modelo tiene el tag `text-generation-inference` y `endpoints_compatible`). vLLM no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El bajo numero de parametros activos (75M) sugiere una latencia reducida, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|--:|--:|--:|---|---|
| TinyBrainBot-360M-A75M-v6-Coder | 383M (75M activos) | 4.096 | 12,8 | 24,9 | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| SmolLM2-360M-Instruct | 362M | 8.192 (segun model card de HuggingFaceTB; no confirmado en esta ficha) | 16,5 | 33,5 | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct | 494M | 32.768 (segun model card de Qwen; no confirmado en esta ficha) | 52,4 | 46,3 | Apache 2.0 | Hugging Face |
| TinyBrainBot-360M-A75M-v5.1-Python | 383M (75M activos) | no disponible | 14,6 | 32,7 | Apache 2.0 | Hugging Face |

El modelo se situa por debajo de SmolLM2-360M-Instruct y muy por debajo de Qwen2.5-Coder-0.5B-Instruct en las tareas de codigo evaluadas, e incluso su predecesor v5.1-Python obtiene mejores resultados en Python. Su ventaja relativa es la exposicion a mas lenguajes y un contexto mas amplio que versiones anteriores, no el rendimiento bruto.

## Limitaciones y advertencias

- Rendimiento modesto en codigo: 12,8 en HumanEval y 24,9 en MBPP, por debajo de modelos del mismo tamano como SmolLM2-360M-Instruct (16,5 y 33,5) y de su propio predecesor v5.1-Python (14,6 y 32,7).
- El modo think no mejora los resultados en HumanEval (12,8 en ambos modos) y empeora en MBPP (17,9 frente a 24,9), por lo que su utilidad practica es limitada.
- Fiabilidad baja fuera de Python: el autor advierte que otros lenguajes "parecen correctos y a menudo son erroneos".
- Alto riesgo de alucinacion y de codigo incorrecto: los propios ejemplos sin editar del autor incluyen respuestas erroneas; no debe usarse en produccion sin validacion humana o tests automatizados.
- Idioma limitado al ingles: no se declara soporte de castellano ni de otros idiomas.
- Contexto reducido de 4.096 tokens, insuficiente para ficheros o conversaciones largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datasets publicos de codigo es probable que herede sesgos de dichas fuentes, pero no se documentan.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de muy bajo rendimiento en codigo, su uso en produccion comercial conlleva un riesgo elevado de errores.
- Resultados de benchmarks no verificados de forma independiente (marcados como `verified: false` en el model-index).
- Modelo de nicho con solo 591 descargas y 2 likes en el momento de la consulta, lo que implica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-coder
- Modelo base: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v6-base
- Version predecesora Python: https://huggingface.co/nkthebass/tinybrainbot-360m-a75m-v5.1-python
- SmolLM2-360M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Qwen2.5-Coder-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Ejemplos de codigo sin editar: `code_samples.md` (referenciado en el repositorio del modelo)
- Ejemplos de modo think sin editar: `think_samples.md` (referenciado en el repositorio del modelo)
