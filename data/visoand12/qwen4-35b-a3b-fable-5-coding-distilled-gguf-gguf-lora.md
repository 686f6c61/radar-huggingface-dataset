# visoand12/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF-GGUF-LoRA

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF es una adaptacion LoRA de un solo epoch del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor, visoand12, ha destilado el estilo de trabajo de codigo y depuracion de un profesor denominado "Fable 5" sobre un dataset de trazas de codigo y debugging (DSFFGFG456/fable-5-coding-and-debugging-traces), y ha publicado el resultado como adaptador LoRA en BF16 mas siete cuantizaciones GGUF listas para llama.cpp.

El modelo combina dos ideas: por un lado, la eficiencia de un MoE con solo 3B parametros activos, que permite ejecutarlo en GPU de consumo descargando expertos a RAM del sistema; por otro, un ajuste fino orientado a tareas de programacion y agentes, con soporte nativo de tool calling en formato de etiquetas tool_call de Qwen4. Es relevante porque demuestra un flujo completo de destilacion de un profesor propietario a un modelo abierto ejecutable en local, con licencia Apache 2.0 y un rango de cuantizaciones que cubre desde estaciones de trabajo de 48 GB de VRAM hasta portatiles con 8 GB.

Un detalle tecnico critico: los GGUF publicados omiten la tabla de embeddings n-gram por capa (engram/PLE, per_layer_token_embd.weight, de unos 20.500 millones de valores), porque el ajuste fino no la modifica. El usuario debe descargarla por separado y pasarla con la opcion --ple de llama.cpp; sin ella, el modelo no arranca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y capas GatedDeltaNet; incluye tabla de embeddings n-gram por capa (engram/PLE) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_XS, IQ2_XXS; adaptador LoRA en BF16 (rango 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (siete cuantizaciones) y safetensors (adapter_bf16.safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. Incorpora capas GatedDeltaNet (un mecanismo de atencion lineal o hibrilo) junto con atencion clasica, y una tabla de embeddings n-gram por capa (engram/PLE) de aproximadamente 20.500 millones de valores que actua como memoria de patrones de tokens a nivel de capa. El ajuste fino se aplico como un LoRA nativo en BF16 de rango 32 sobre atencion, GatedDeltaNet y el experto compartido, manteniendo congelados los routers de los expertos.

El entrenamiento consistio en un solo epoch sobre el dataset DSFFGFG456/fable-5-coding-and-debugging-traces, que contiene trazas de codigo y depuracion generadas por un profesor denominado Fable 5. El adaptador se fusiono en FP32 sobre los shards BF16 del modelo base y se exporto a siete cuantizaciones GGUF (de Q8_0 a IQ2_XXS). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las cuantizaciones Q8_0, Q6_K, IQ2_XS e IQ2_XXS se construyeron fusionando directamente adapter_bf16.safetensors sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento orientado a codigo: el ajuste fino destila el estilo "leer el problema, razonar, corregir, explicar" de las trazas del profesor.
- Programacion y depuracion: entrenado especificamente sobre trazas de codigo y debugging.
- Tool calling nativo: soporta el formato de etiquetas tool_call de Qwen4 mediante llama-server --jinja, compatible con clientes OpenAI (OpenCode, Cline, Roo y similares).
- Uso agentico y razonamiento multi-paso: el modelo esta etiquetado como "agentic" y "reasoning" y orientado a flujos de trabajo con herramientas.
- Capacidades multilingues: no disponible; la model card no documenta idiomas soportados.
- Capacidades especiales: no se documentan vision ni audio. La model card no menciona modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en editores y entornos de desarrollo (OpenCode, Cline, Roo) mediante llama-server con --jinja, ofreciendo autocompletado, explicacion de codigo y correccion de errores sin enviar datos a la nube.
- Depuracion automatizada de errores: dado que el ajuste fino se realizo sobre trazas de debugging, el modelo es adecuado para analizar stack traces, proponer hipotesis de causa raiz y sugerir parches en ciclos iterativos.
- Agentes de codigo multi-paso: con tool calling nativo, puede encadenar llamadas a herramientas (lectura de ficheros, ejecucion de tests, busqueda en repositorio) en pipelines agenticos.
- Integracion en CI/CD: el modelo puede ejecutarse en un runner con GPU de 24 GB (Q4_K_M) para revision de pull requests, generacion de tests o explicacion de fallos de build.
- Despliegue en portatiles y equipos sin GPU dedicada: con IQ2_XS o IQ2_XXS (13,7-14,7 GB) y la tabla engram en IQ4_NL (11,5 GB), puede ejecutarse en CPU o en GPU de 12-16 GB, lo que permite uso en entornos de desarrollo personales.
- Destilacion y personalizacion: el adaptador adapter_bf16.safetensors permite fusionar este ajuste en otras builds de Qwen4-35B-A3B o servir de base para nuevos ajustes.
- Servicio de atencion tecnica a desarrolladores: con contexto largo (no documentado) y razonamiento de codigo, puede gestionar conversaciones multi-turno sobre APIs y errores de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, sin contar la tabla engram que reside en RAM):
  - Q8_0: 39,6 GB.
  - Q6_K: 30,5 GB.
  - Q4_K_M: 22,0 GB.
  - IQ4_XS: 19,7 GB.
  - Q3_K_M: 17,4 GB.
  - IQ2_XS: 14,7 GB.
  - IQ2_XXS: 13,7 GB.
- RAM adicional obligatoria para la tabla engram/PLE: 21,8 GB con Q8_0 (recomendada) o 11,5 GB con IQ4_NL. Se carga en RAM del sistema con -ot per_layer_token_embd=CPU.
- GPU recomendadas segun la model card:
  - 48 GB+ VRAM: Q8_0.
  - 32 GB VRAM: Q6_K.
  - 24 GB VRAM: Q4_K_M (opcion por defecto).
  - 20 GB VRAM: IQ4_XS.
  - 16 GB VRAM: Q3_K_M con --n-cpu-moe 8.
  - 12-16 GB VRAM o solo CPU: IQ2_XS / IQ2_XXS con tabla engram IQ4_NL.
- GPU de consumo: cabe en RTX 4090 (24 GB) con Q4_K_M; en portatiles con 8 GB de VRAM se recomienda Q4_K_M con --n-cpu-moe 99 (atencion en GPU, expertos en RAM del sistema, que debe tener 48 GB o mas).
- Opciones de despliegue: llama.cpp (llama-server con --jinja para tool calling), y cualquier cliente compatible con OpenAI. No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled (este) | 35B totales / 3B activos | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF y LoRA BF16 en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (cuantizaciones del base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |
| banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF (tabla engram) | no aplica (tabla auxiliar) | no disponible | no disponible | no disponible | GGUF en Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia obligatoria de la tabla engram/PLE: los GGUF publicados omiten per_layer_token_embd.weight; sin descargar la tabla y pasar --ple, llama.cpp no arranca. Esto anade 11,5-21,8 GB de RAM y un paso extra de configuracion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; el ajuste de un solo epoch sobre trazas de un profesor puede heredar errores del dataset.
- Sesgos conocidos: no disponibles; el dataset de destilacion no esta documentado en detalle.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar su comportamiento en conversaciones largas o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen4-35B-A3B y del dataset de trazas debe verificarse por separado; la model card enlaza la licencia al repositorio del base.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y no hay benchmarks publicados; se recomienda validacion propia antes de usarlo en produccion.
- El ajuste fino deja congelados los routers de los expertos, por lo que la especializacion en codigo se concentra en atencion, GatedDeltaNet y el experto compartido, no en el enrutamiento.
- La cuantizacion IQ2_XXS (13,7 GB) puede degradar de forma notable la calidad en tareas de codigo; la model card la recomienda solo para equipos con 12-16 GB de VRAM o CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/visoand12/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF-GGUF-LoRA
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de destilacion: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Tabla engram Q8_0 (recomendada): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-PLE-Q8_0-GGUF
- Cuantizaciones de Unsloth con tabla engram IQ4_NL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Coleccion Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Coleccion Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Coleccion Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Todas las colecciones del autor: https://huggingface.co/banyohavlusu23/collections
