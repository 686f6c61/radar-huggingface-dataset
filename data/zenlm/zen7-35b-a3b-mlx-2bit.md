# zenlm/zen7-35b-a3b-mlx-2bit

## Resumen

Zen 7 (35B-A3B) es un modelo de lenguaje de tipo Mixture of Experts (MoE) disperso desarrollado por Hanzo AI y Zoo Labs Foundation (bajo la marca Zen LM). Con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, esta disenado para cargas de razonamiento, codificacion agentica y ejecucion de herramientas MCP en entornos locales y en la nube. La ficha que nos ocupa corresponde a la variante cuantizada a 2 bits en formato MLX, optimizada para Apple Silicon.

El modelo emplea una arquitectura hibrida de 40 capas que combina atencion lineal Gated DeltaNet con atencion completa dispersa QSA en una proporcion 3:1, sobre una estructura de cuatro flujos Hyper-Connection. Incorpora 256 expertos enrutados con top-8 y un experto denso compartido. Su propuesta diferencial es la integracion nativa de soporte de tool calling sobre 19 herramientas MCP canonicas de Hanzo, junto con un modo de ejecucion minimalista denominado Freehand.

Esta variante MLX 2-bit ocupa 17,73 GB en disco y esta pensada para inferencia en hardware Apple con memoria unificada. La licencia Apache 2.0 facilita su adopcion comercial, aunque el ecosistema de herramientas asociado (hanzo-engine) condiciona buena parte de sus capacidades avanzadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet linear attention + QSA sparse full attention), 40 capas, Hyper-Connection de 4 flujos |
| Parametros totales | 55.518.000.128 (segun safetensors); la model card declara 35B |
| Parametros activos | ~3B (256 expertos enrutados, top-8 + experto denso compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit (esta variante MLX); existe variante MLX 4-bit y GGUF |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

Zen 7 combina un esqueleto de 40 capas hibridas que alterna atencion lineal Gated DeltaNet con atencion completa dispersa QSA en proporcion 3:1, montado sobre una via de cuatro flujos Hyper-Connection. La capa MoE cuenta con 256 expertos enrutados con enrutamiento top-8 mas un experto denso compartido, lo que da lugar a unos 3.000 millones de parametros activos por token sobre un total declarado de 35.000 millones. La model card menciona innovaciones como DFlash 2 (decodificacion especulativa por difusion de bloques) y Latent Sparse Attention (LSA), si bien su disponibilidad depende del motor hanzo-engine; las builds MLX ejecutan la red de un solo paso estandar y no soportan el bucle de pases recurrentes.

El modelo incorpora alineamiento calibrado de rechazo (zen7_align) orientado a reducir sobrerrechazos en tareas tecnicas y de seguridad benignas, manteniendo la negativa ante peticiones daninas. Tambien incluye identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso.
- Codificacion agentica con soporte nativo de tool calling sobre 19 herramientas MCP canonicas (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Modo Freehand: ejecucion con harness minimo (prompt de runtime de ~165 palabras), timeouts gestionados por el modelo, contexto autogestionado y medidor por turno.
- Soporte multilingue: ingles, chino y otros idiomas.
- Identidad nativa sin system prompt y alineamiento calibrado de rechazo.
- Integracion con hanzo-engine para aceleracion nativa en Metal, CUDA y ROCm, incluyendo decodificacion especulativa DFlash 2 y LSA.

## Casos de uso

- Asistente de codificacion en local: con ~3B parametros activos y cuantizacion 2-bit, puede ejecutarse en un Mac con memoria unificada suficiente para tareas de autocompletado y refactorizacion asistida sin depender de la nube.
- Agente MCP de automatizacion: el soporte nativo de las 19 herramientas canonicas permite construir agentes que ejecuten comandos, gestionen ficheros, consulten git o naveguen la web dentro de un mismo bucle de razonamiento.
- Pipelines de CI/CD con tool calling: integrable en flujos que requieran invocar herramientas externas (code, exec, git) de forma estructurada mediante etiquetas tool_call.
- Analisis de repositorios: el modo Freehand, con contexto autogestionado, encaja en tareas de exploracion de codebases donde el modelo decide cuando ampliar o recortar contexto.
- Atencion tecnica especializada: su alineamiento calibrado reduce rechazos en consultas tecnicas y de seguridad benignas, lo que resulta util en soporte a desarrolladores.
- Prototipado de agentes de investigacion: combinando las herramientas research, fetch y memory para tareas de recopilacion y sintesis de informacion.
- Despliegue en hardware Apple: la variante MLX 2-bit (17,73 GB) permite servir el modelo en estaciones de trabajo Mac sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 17,73 GB para esta variante MLX 2-bit; el repo ocupa 25 GB.
- GPU recomendadas: no disponibles de forma explicita; la model card menciona aceleracion nativa en Metal, CUDA y ROCm mediante hanzo-engine.
- Compatibilidad con GPU de consumo: la variante 2-bit esta pensada para Apple Silicon con memoria unificada; no se confirma soporte en GPUs de consumo NVIDIA/AMD para este formato concreto.
- Opciones de despliegue: hanzo-engine (serve), mlx-lm (mlx_lm.generate); existe variante GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 35B-A3B (MLX 2-bit) | 35B totales / ~3B activos (55,5B segun safetensors) | no disponible | Apache 2.0 | Hugging Face (MLX, GGUF) |
| Zen 7 35B-A3B (MLX 4-bit) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Zen 7 35B-A3B (GGUF) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| Zen 6 Nano (2B/4B/9B) | 2B, 4B, 9B | no disponible | no disponible | Hugging Face (MLX) |

No se dispone de datos de rendimiento comparativo con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- La model card declara 35B parametros totales, pero los safetensors reportan 55.518.000.128; existe una discrepancia no aclarada.
- Las capacidades avanzadas (bucle recurrente, DFlash 2, LSA) solo estan disponibles en hanzo-engine; las builds MLX ejecutan la red de un solo paso.
- La longitud de contexto no se especifica, lo que dificulta planificar cargas con ventanas largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad.
- El alineamiento calibrado puede no cubrir todos los dominios sensibles; conviene validar el comportamiento en produccion.
- La cuantizacion a 2 bits puede degradar la calidad frente a la variante 4-bit o a los pesos originales.
- El soporte de idiomas declarado se limita a ingles, chino y "multilingue" sin detalle; el rendimiento en castellano no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero las herramientas MCP y hanzo-engine tienen sus propias condiciones que conviene revisar.
- El modelo tiene muy pocas descargas (78) y ningun like, lo que sugiere una adopcion temprana y escasa validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 6 Nano 2B MLX: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- Zen 6 Nano 4B MLX: https://huggingface.co/hanzoai/zen6-nano-4b-mlx
- Zen 6 Nano 9B MLX: https://huggingface.co/hanzoai/zen6-nano-9b-mlx
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- HIPs Hanzo: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPs Zoo: https://zips.zoo.ngo
