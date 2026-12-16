# thompson7i/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una cuantización en formato GGUF de un ajuste fino (fine-tune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario thompson7i. El ajuste se realizó mediante un LoRA nativo en BF16 (rango 32) sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que contiene trazas de codificación y depuración generadas por el modelo "Fable 5", y posteriormente se fusionó en FP32 y se exportó a siete cuantizaciones GGUF listas para usar con llama.cpp.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3B parámetros activos por token, lo que permite ejecutarlo en hardware modesto si se descargan las capas de expertos a la RAM del sistema. El contexto y los idiomas soportados no están disponibles en la información proporcionada.

La relevancia de esta ficha radica en que combina un modelo MoE de 35B con una destilación específica para tareas de código y depuración, ofreciendo un formato GGUF compatible con llama.cpp, tool calling nativo en el formato de Qwen4 y una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención y GatedDeltaNet; incluye tabla de embeddings n-gram por capa (engram/PLE) de 20.5B valores |
| Parametros totales | 35.896.231.808 |
| Parametros activos | Aproximadamente 3B (según la model card: "only 3B active parameters per token") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS; LoRA BF16 (rango 32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (siete cuantizaciones) y adapter_bf16.safetensors (LoRA BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con 35.896.231.808 parámetros totales y aproximadamente 3B parámetros activos por token. La model card menciona componentes de atención y GatedDeltaNet, así como una tabla de embeddings n-gram por capa (engram/PLE, `per_layer_token_embd.weight`) de 20.5B valores que el ajuste fino no modifica. Esta tabla debe descargarse por separado y pasarse a llama.cpp con la opción `--ple`; sin ella, el motor no arranca.

El entrenamiento consistió en un LoRA nativo en BF16 de una época (1-epoch) sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que contiene trazas de codificación y depuración del modelo "Fable 5". El LoRA tiene rango 32 y afecta a atención, GatedDeltaNet y experto compartido, con los routers congelados. Posteriormente se fusionó en FP32 dentro de shards BF16 y se exportó a GGUF. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que Q8_0, Q6_K, IQ2_XS e IQ2_XXS se construyeron fusionando `adapter_bf16.safetensors` directamente en los pesos (nota de construcción truncada en la información disponible).

## Capacidades

- Generación de texto y razonamiento orientado a tareas de programación y depuración, según la destilación sobre trazas de Fable 5.
- Tool calling nativo en el formato `<tool_call>` de Qwen4, utilizable con `llama-server --jinja` y clientes compatibles con OpenAI (OpenCode, Cline, Roo).
- Capacidades agénticas y de razonamiento multi-paso, según las etiquetas del modelo ("agentic", "reasoning").
- Soporte de conversación multi-turno (etiqueta "conversational").
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada; la model card no menciona etiquetas think.

## Casos de uso

- Asistente de depuración en el IDE: el modelo puede recibir trazas de error y fragmentos de código, razonar sobre la causa y proponer una corrección, aprovechando la destilación sobre trazas de depuración de Fable 5. Su formato GGUF permite integrarlo en extensiones locales como Cline o Roo sin depender de la nube.
- Generación de código en pipelines de CI/CD: con tool calling nativo en formato Qwen4 y compatibilidad con clientes OpenAI, puede invocarse desde scripts de revisión automática de parches o generación de tests.
- Agente autónomo de programación multi-paso: las etiquetas "agentic" y "reasoning" y el soporte de tool calling permiten encadenar lecturas de ficheros, ediciones y ejecuciones de comandos en un bucle de agente local.
- Ejecución en portátil con GPU de 8 GB: con la cuantización Q4_K_M y `--n-cpu-moe 99`, la atención reside en la GPU y los expertos en RAM del sistema (48 GB o más), lo que permite usar un MoE de 35B en hardware de consumo.
- Servicio local de asistencia a la programación para equipos pequeños: desplegado con `llama-server --jinja` y la tabla engram en RAM, puede atender peticiones de varios desarrolladores en una estación de trabajo con 48 GB de VRAM (Q8_0) o 24 GB (Q4_K_M).
- Ajuste posterior sobre el LoRA incluido: `adapter_bf16.safetensors` permite fusionar esta destilación en otras construcciones de Qwen4-35B-A3B o continuar el ajuste con datos propios de código.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece siete cuantizaciones desde 13.7 GB hasta 39.6 GB, lo que facilita medir el impacto de la cuantización en calidad de código y latencia en un mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según la model card y el tamaño de cada cuantización):
  - Q8_0: 39.6 GB de pesos; recomendado para 48 GB o más de VRAM.
  - Q6_K: 30.5 GB; recomendado para 32 GB de VRAM.
  - Q4_K_M: 22.0 GB; recomendado para 24 GB de VRAM.
  - IQ4_XS: 19.7 GB; recomendado para 20 GB de VRAM.
  - Q3_K_M: 17.4 GB; recomendado para 16 GB de VRAM con `--n-cpu-moe 8`.
  - IQ2_XS: 14.7 GB e IQ2_XXS: 13.7 GB; para 12–16 GB de VRAM o solo CPU, emparejados con la tabla engram IQ4_NL.
- La tabla engram (PLE) vive en RAM del sistema (`-ot per_layer_token_embd=CPU`): 21.8 GB para Q8_0 o 11.5 GB para IQ4_NL. No consume VRAM.
- GPU recomendadas: la model card no nombra modelos concretos (A100, H100, RTX 4090); indica rangos de VRAM. Un portátil con GPU de 8 GB puede ejecutar Q4_K_M con `--n-cpu-moe 99` si dispone de 48 GB o más de RAM.
- Opciones de despliegue: llama.cpp (`llama-server --jinja`), con soporte de `--n-cpu-moe` para descargar expertos a CPU y `--ple` para la tabla engram. Compatible con clientes OpenAI (OpenCode, Cline, Roo). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF (este) | 35.9B totales, ~3B activos | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF (7 cuantizaciones) + LoRA BF16 |
| Qwen/Qwen4-35B-A3B (base) | 35.9B totales, ~3B activos | No disponible | No disponible en la información | No disponible en la información | Pesos del modelo base en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35.9B totales, ~3B activos | No disponible | No disponible en la información | No disponible en la información | GGUF, incluye tabla engram IQ4_NL |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de benchmarks ni de contexto para establecer diferencias de rendimiento.

## Limitaciones y advertencias

- La tabla engram/PLE no está incluida en los GGUFs para ahorrar unos 22 GB por descarga; es obligatoria y debe pasarse con `--ple`. Sin ella, llama.cpp no arranca.
- El repositorio ocupa 157.6 GB en total; hay que descargar solo la cuantización deseada y la tabla engram correspondiente.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia pública de validación por la comunidad.
- No se han publicado resultados de benchmarks; el rendimiento real en código y depuración no está verificado.
- Los idiomas soportados no están disponibles; no se puede garantizar un comportamiento multilingüe.
- La longitud de contexto no está disponible; no se puede planificar su uso en tareas que requieran ventanas largas.
- La model card indica que la fusión del LoRA en Q8_0, Q6_K, IQ2_XS e IQ2_XXS se realizó directamente desde `adapter_bf16.safetensors`; la nota de construcción está truncada en la información disponible.
- El ajuste se basa en trazas de un modelo denominado "Fable 5" cuyo origen y licencia no se detallan; conviene revisar la licencia del dataset DSFFGFG456/fable-5-coding-and-debugging-traces antes de uso comercial.
- Licencia Apache 2.0: permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen4-35B-A3B, cuya licencia no se detalla en la información proporcionada.
- Riesgo de alucinación en código: no hay datos de evaluación que cuantifiquen la tasa de errores; en producción conviene validar las salidas con tests.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/thompson7i/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilación: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Tabla engram IQ4_NL (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Colección Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Colección Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Colección Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
