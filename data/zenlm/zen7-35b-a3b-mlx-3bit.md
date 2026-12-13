# zenlm/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 (35B-A3B) es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Hanzo AI y Zoo Labs Foundation (Zen LM), presentado como su modelo insignia de pesos abiertos. La variante documentada aqui es una cuantizacion de 3 bits en formato MLX (24,61 GB), pensada para ejecucion local en hardware Apple Silicon. El modelo combina 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, lo que lo situa en la categoria de MoE disperso de alta eficiencia.

La arquitectura emplea 256 expertos enrutados con top-8 routing mas un experto compartido denso, distribuidos en 40 capas hibridas que alternan atencion lineal Gated DeltaNet con atencion completa dispersa QSA (ratio 3:1) sobre una estructura de cuatro flujos Hyper-Connection. El modelo esta orientado explicitamente a coding agentico y a la integracion con el ecosistema MCP (Model Context Protocol) de Hanzo, con soporte nativo de tool calling sobre 19 herramientas canonicas y un modo de ejecucion minimalista denominado Freehand.

Su relevancia actual reside en dos factores: por un lado, ofrece capacidades de razonamiento y coding agentico en un rango de parametros activos muy bajo (3B), lo que reduce coste de inferencia; por otro, la publicacion en MLX 3-bit y GGUF facilita su despliegue en equipos de sobremesa y portatiles de gama alta sin GPU dedicada. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con capas hibridas (Gated DeltaNet linear attention + QSA sparse full attention) y Hyper-Connection de 4 flujos |
| Parametros totales | 55.518.000.128 (55,5B segun safetensors); la model card declara 35B |
| Parametros activos | ~3B por token (top-8 de 256 expertos enrutados + 1 experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (esta variante MLX); existe variante MLX 4-bit y GGUF |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio separado |

Nota: existe una discrepancia entre el nombre comercial (35B-A3B) y el recuento real de parametros en safetensors (55,5B). Se reflejan ambos datos tal como aparecen en la informacion disponible.

## Arquitectura y entrenamiento

Zen 7 es un modelo MoE disperso con 256 expertos enrutados, seleccionando los 8 mas relevantes por token (top-8 routing) mas un experto compartido denso que procesa todos los tokens. Consta de 40 capas hibridas que combinan atencion lineal Gated DeltaNet con atencion completa dispersa QSA en proporcion 3:1, montadas sobre una via de cuatro flujos Hyper-Connection. Esta combinacion busca reducir el coste cuadratico de la atencion completa manteniendo capacidad de recuperacion de contexto largo.

El modelo incorpora varias innovaciones tecnicas declaradas por el autor: decodificacion especulativa por difusion de bloques DFlash 2, Latent Sparse Attention (LSA), kernels Metal generados por DSL y prefill MoE con binning por GPU en el motor propietario hanzo-engine. La model card indica que todas las capacidades (identidad, alineamiento de rechazo calibrado `zen7_align`, conocimiento del ecosistema Hanzo/Lux/Zoo y soporte MCP) estan integradas directamente en los pesos, sin adaptadores externos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general, con enfasis declarado en coding agentico.
- Soporte nativo de tool calling mediante etiquetas tool_call sobre 19 herramientas MCP canonicas: `fs`, `code`, `exec`, `git`, `fetch`, `workspace`, `browser`, `computer`, `ui`, `kai`, `think`, `plan`, `memory`, `tasks`, `tracker`, `coding`, `research`, `skills` y `hanzo`.
- Ejecucion agentica multi-paso con modo Freehand: prompt de runtime de ~165 palabras, timeouts gestionados por el modelo, contexto autogestionado y medidor por turno.
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineamiento de rechazo calibrado (`zen7_align`) que reduce falsos rechazos en tareas tecnicas y de seguridad benignas manteniendo el bloqueo de peticiones daninas.
- Capacidades multilingues en ingles, chino y otros idiomas (categoria multilingual).
- Modo de razonamiento con etiquetas think segun la model card.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de coding agentico en local: el modelo puede ejecutar ciclos de planificacion, edicion y verificacion sobre un repositorio usando las herramientas `code`, `git` y `exec`, con solo 3B de parametros activos por token, lo que permite iteraciones rapidas en un Mac de gama alta.
- Automatizacion de tareas de sistema y DevOps: mediante las herramientas `fs`, `exec` y `workspace` puede inspeccionar ficheros, lanzar comandos y gestionar entornos dentro de un harness MCP controlado.
- Agente de investigacion web: combinando `fetch`, `browser` y `research`, el modelo puede recopilar informacion de multiples fuentes y sintetizarla en un informe estructurado.
- Gestion de tareas y memoria persistente: las herramientas `memory`, `tasks` y `tracker` permiten mantener estado entre sesiones y hacer seguimiento de proyectos de varios pasos.
- Despliegue en portatiles Apple Silicon: la cuantizacion MLX 3-bit (24,61 GB) cabe en equipos con 32 GB o mas de memoria unificada, lo que habilita asistentes de coding sin conexion ni GPU dedicada.
- Integracion en pipelines de CI/CD: el soporte nativo de tool calling y el modo Freehand permiten incrustar el modelo como agente de revision de codigo o de correccion automatica de tests dentro de flujos automatizados.
- Atencion tecnica especializada en seguridad: el alineamiento `zen7_align` reduce rechazos innecesarios en consultas tecnicas legitimas, lo que resulta util en soporte a analistas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: la variante MLX 3-bit ocupa 24,61 GB en disco y requiere al menos 32 GB de memoria unificada en Apple Silicon para inferencia comoda; la variante 4-bit y las GGUF requeriran mas memoria segun el nivel de cuantizacion.
- GPU recomendadas: Apple Silicon (M-series con 32 GB o mas) para la variante MLX; para CUDA/ROCm se indica compatibilidad con hanzo-engine, pero no se detallan modelos concretos de GPU.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo en la informacion disponible.
- Opciones de despliegue: hanzo-engine (`hanzo-engine serve`), mlx-lm (`mlx_lm.generate`), y GGUF mediante el repositorio `zenlm/zen7-35b-a3b-GGUF` (compatible con llama.cpp/Ollama, aunque no se detalla explicitamente).
- Latencia y throughput: no disponibles. El autor menciona aceleracion mediante kernels Metal, prefill MoE con binning por GPU y decodificacion especulativa DFlash 2, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B declarados / 55,5B en safetensors | ~3B | no disponible | Apache 2.0 | HF (MLX 3-bit, MLX 4-bit, GGUF) |
| Modelos MoE dispersos de rango similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Discrepancia entre el nombre comercial (35B) y el recuento real de parametros en safetensors (55,5B): conviene verificar el consumo real de memoria antes de desplegar.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- La model card esta fuertemente orientada al ecosistema propietario de Hanzo (hanzo-engine, MCP, Freehand); parte de las capacidades avanzadas (loop recurrente, decodificacion especulativa DFlash 2) solo estan disponibles en hanzo-engine, no en MLX estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Cobertura idiomatica declarada limitada a ingles, chino y categoria multilingual; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el alineamiento de rechazo calibrado puede no ajustarse a las politicas de seguridad de todos los entornos productivos.
- El modelo incluye identidad y conocimiento del ecosistema Hanzo integrados en los pesos, lo que puede introducir sesgo hacia sus productos en respuestas abiertas.
- El numero de descargas (65) y de likes (0) es muy bajo, lo que sugiere poca validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face (variante MLX 3-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7-coder: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- HIPs (Hanzo Improvement Proposals): https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPs (Zoo Improvement Proposals): https://zips.zoo.ngo
