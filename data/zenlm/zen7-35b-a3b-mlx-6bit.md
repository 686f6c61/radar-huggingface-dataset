# zenlm/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM). Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) disperso con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, disenado especificamente para razonamiento, generacion de codigo agentico e integracion nativa con el protocolo MCP (Model Context Protocol) de Hanzo.

La variante documentada aqui es la cuantizacion MLX de 6 bits (zen7-35b-a3b-mlx-6bit), pensada para ejecucion nativa en Apple Silicon mediante la libreria MLX y el motor hanzo-engine. El modelo incorpora una arquitectura hibrida de 40 capas que combina atencion lineal Gated DeltaNet con atencion completa dispersa QSA en una proporcion 3:1, sobre una estructura de cuatro flujos Hyper-Connection.

Su relevancia actual radica en que empaqueta en los propios pesos la identidad del modelo, el alineamiento calibrado de rechazos y el soporte de tool calling sobre 19 herramientas MCP canonicas, sin necesidad de adaptadores externos. La licencia Apache 2.0 facilita su adopcion comercial, aunque la model card no publica resultados de benchmarks ni la longitud exacta de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso hibrido: 40 capas (3:1 Gated DeltaNet linear attention + QSA sparse full attention) sobre 4-stream Hyper-Connection |
| Parametros totales | 55.518.000.128 (segun safetensors); la model card indica 35B-A3B |
| Parametros activos | ~3B por token (256 expertos enrutados, top-8 routing + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (esta variante, 45,18 GB); existe MLX 4-bit y GGUF |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tambien disponible GGUF |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8 mas un experto compartido denso, lo que resulta en aproximadamente 3.000 millones de parametros activos por token sobre un total declarado de 35.000 millones. Las 40 capas hibridas alternan atencion lineal Gated DeltaNet y atencion completa dispersa QSA en una proporcion 3:1, montadas sobre una autopista de cuatro flujos Hyper-Connection. Esta combinacion busca reducir el coste computacional de la atencion en contextos largos manteniendo capacidad de recuperacion precisa.

La model card indica que todas las capacidades estan integradas directamente en los pesos, sin adaptadores externos: identidad nativa sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y un alineamiento de rechazos calibrado (zen7_align) que reduce los rechazos excesivos en tareas tecnicas o de seguridad benignas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El motor hanzo-engine anade optimizaciones propietarias como kernels Metal DSL, prefill MoE con binning por GPU, decodificacion especulativa por difusion de bloques DFlash 2 y Latent Sparse Attention (LSA); las builds MLX ejecutan la red de una sola pasada estandar, sin el bucle de pasadas recurrentes.

## Capacidades

- Generacion de texto y razonamiento general en ingles, chino y otros idiomas (multilingual).
- Codigo agentico: soporte nativo de tool calling mediante etiquetas tool_call sobre 19 herramientas MCP canonicas (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Ejecucion con arnes minimo Freehand: prompt de runtime de ~165 palabras, timeouts fijados por el modelo, contexto autogestionado y medidor por turno.
- Razonamiento multi-paso y planificacion mediante las herramientas think y plan.
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineamiento de rechazos calibrado (zen7_align) para reducir falsos rechazos en tareas tecnicas y de seguridad benignas.
- Capacidades multilingues limitadas a los idiomas declarados (en, zh, multilingual); no se detalla cobertura adicional.
- No se mencionan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Agente de codigo en local: el modelo puede ejecutar tareas de edicion, refactorizacion y ejecucion mediante las herramientas fs, code, exec y git, con un arnes minimo que reduce el consumo de contexto y permite flujos autonomos en Apple Silicon.
- Automatizacion de pipelines CI/CD: el soporte nativo de tool calling sobre exec y git permite integrar el modelo en pasos de build, revision de cambios y generacion de parches dentro de un pipeline.
- Asistente de investigacion y navegacion: las herramientas fetch, browser y research habilitan tareas de recoleccion y sintesis de informacion web con razonamiento multi-paso.
- Gestion de tareas y memoria persistente: las herramientas memory, tasks y tracker permiten construir asistentes que mantienen estado entre turnos y organizan trabajo de larga duracion.
- Desarrollo asistido en escritorio: las herramientas ui y computer, junto con la identidad nativa, posibilitan agentes que interactuan con la interfaz del sistema sin configuracion de system prompt.
- Atencion tecnica especializada en ingles y chino: el modelo puede gestionar conversaciones multi-turno con conocimiento del ecosistema Hanzo y rechazos calibrados para no bloquear consultas tecnicas legitimas.
- Despliegue en portatiles Apple Silicon: la cuantizacion MLX 6-bit (45,18 GB) permite ejecucion local en equipos con memoria unificada suficiente, sin depender de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la variante MLX 6-bit ocupa 45,18 GB en disco y requiere al menos esa cantidad de memoria unificada para cargarse; la variante MLX 4-bit reduce el requisito.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (serie M Ultra) para la build MLX; en CUDA/ROCm el modelo se ejecuta mediante hanzo-engine con kernels Metal, CUDA y ROCm.
- Cabe en GPU de consumo: no en GPUs consumer de 24 GB o menos con la cuantizacion de 6 bits; la build 4-bit o GGUF cuantizado podria ajustarse en equipos con 32-48 GB.
- Opciones de despliegue: hanzo-engine (serve), mlx-lm (mlx_lm.generate), y formatos GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona aceleraciones por decodificacion especulativa DFlash 2 y prefill MoE con binning, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B totales / ~3B activos | no disponible | Apache 2.0 | MLX 6-bit y 4-bit, GGUF | MoE hibrido con MCP nativo |
| Zen 6 Nano (2B/4B/9B) | 2B, 4B, 9B | no disponible | no disponible | MLX | Modelos ligeros para edge y portatiles de 8-16 GB |
| Zen 7 Coder | no disponible | no disponible | no disponible | proximamente | Especialista en codigo agentico |
| Zen 7 Max (2T+) | 2T+ | no disponible | no disponible | roadmap | Entrenamiento descentralizado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican resultados de benchmarks, por lo que el rendimiento real frente a modelos de tamano similar no esta verificado de forma independiente.
- La longitud de contexto no se especifica en la model card; planificar produccion con contexto largo requiere verificacion empirica.
- El soporte multilingue declarado se limita a ingles, chino y la etiqueta generica multilingual; no hay garantia de calidad en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos; el alineamiento zen7_align reduce rechazos excesivos pero no elimina errores factuales.
- La identidad nativa y el conocimiento del ecosistema Hanzo pueden introducir sesgos hacia ese ecosistema en las respuestas.
- El bucle de pasadas recurrentes solo esta disponible en hanzo-engine; las builds MLX ejecutan una sola pasada, lo que puede suponer diferencias de rendimiento frente a la version completa.
- El tamano de 45,18 GB de la cuantizacion 6-bit limita el despliegue a equipos con memoria unificada amplia o GPUs de alta gama.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de las herramientas MCP y del motor hanzo-engine, que pueden tener licencias propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Version GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Version MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 6 Nano 2B MLX: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- Zen 6 Nano 4B MLX: https://huggingface.co/hanzoai/zen6-nano-4b-mlx
- Zen 6 Nano 9B MLX: https://huggingface.co/hanzoai/zen6-nano-9b-mlx
- Repositorio zen7: https://github.com/hanzoai/zen7
- Motor hanzo-engine: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- HIPS: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS: https://zips.zoo.ngo
