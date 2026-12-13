# zenlm/zen7-35b-a3b-mlx-8bit

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM), publicado bajo licencia Apache 2.0. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) dispersa con 35B parametros totales y aproximadamente 3B activos por token, disenado especificamente para razonamiento, generacion de codigo agentico e integracion nativa con herramientas MCP (Model Context Protocol). Esta ficha cubre la variante MLX de 8 bits, orientada a ejecucion en hardware Apple Silicon.

La relevancia del modelo reside en su enfoque "todo en los pesos": identidad nativa sin system prompt, alineacion de rechazo calibrada y soporte de tool calling para 19 herramientas canonicas de Hanzo MCP, sin necesidad de adaptadores externos. Su arquitectura combina atencion lineal Gated DeltaNet con atencion dispersa QSA en 40 capas hibridas, lo que reduce el coste computacional en contextos largos.

El repositorio MLX 8-bit ocupa 77,3 GB y declara 55.518.000.128 parametros en los ficheros safetensors, un dato que no coincide con los 35B anunciados en la model card; esta discrepancia debe tenerse en cuenta al planificar el despliegue. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa hibrida: 40 capas (3:1 Gated DeltaNet linear attention + QSA sparse full attention), 4-stream Hyper-Connection |
| Parametros totales | 35B declarados en model card; 55.518.000.128 en safetensors (dato discrepante) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta variante MLX); existe variante MLX 4-bit y GGUF |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

Zen 7 emplea una MoE dispersa con 256 expertos enrutados, enrutamiento top-8 mas un experto compartido denso. Las 40 capas hibridas alternan atencion lineal Gated DeltaNet con atencion completa dispersa QSA en una proporcion 3:1, montadas sobre una via de Hyper-Connection de 4 flujos. Esta combinacion busca reducir el coste cuadratico de la atencion en secuencias largas manteniendo capacidad de recuperacion exacta.

El modelo incorpora innovaciones de inferencia propias del ecosistema Hanzo: decodificacion especulativa por difusion de bloques DFlash 2, Latent Sparse Attention (LSA) y kernels Metal generados por DSL en `hanzo-engine`. La model card menciona "loop" de pasadas recurrentes disponible solo en Hanzo Engine; las builds MLX ejecutan la red de una sola pasada. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. La alineacion se describe como "calibrada" (`zen7_align`) para reducir rechazos excesivos en tareas tecnicas benignas.

## Capacidades

- Generacion de texto, razonamiento y codigo agentico.
- Tool calling nativo con etiquetas tool_call sobre 19 herramientas MCP canonicas: fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills y hanzo.
- Ejecucion "Freehand" con harness minimo: prompt de runtime de ~165 palabras, timeouts fijados por el modelo, gestion autonoma de contexto y medidor por turno.
- Identidad nativa Zen 7 sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineacion de rechazo calibrada para tareas tecnicas y de seguridad.
- Multilingue con soporte declarado de ingles, chino y otros idiomas.
- Integracion con `hanzo-engine` para aceleracion nativa Metal, CUDA y ROCm.

## Casos de uso

- Agente de codigo en terminal: el modelo puede encadenar lecturas de ficheros (fs), ediciones (code) y ejecucion (exec) mediante tool calling nativo, con gestion autonoma de contexto en modo Freehand, lo que lo hace adecuado para tareas de refactorizacion multi-paso.
- Automatizacion de repositorios Git: a traves de la herramienta git puede inspeccionar historial, crear ramas y generar mensajes de commit, integrandose en pipelines de CI/CD.
- Investigacion web asistida: las herramientas fetch, browser y research permiten construir flujos de recopilacion y sintesis de informacion con trazabilidad por turno.
- Orquestacion de tareas y planificacion: las herramientas plan, tasks y tracker habilitan agentes que descomponen objetivos en subtareas y monitorizan su progreso.
- Asistencia tecnica multilingue: con soporte de ingles y chino puede atender consultas tecnicas en ambos idiomas, util para equipos distribuidos.
- Ejecucion local en Apple Silicon: la variante MLX 8-bit permite desplegar el modelo en estaciones de trabajo Mac con memoria unificada amplia, sin depender de servicios en la nube.
- Desarrollo de skills y memoria persistente: las herramientas skills y memory permiten agentes que acumulan conocimiento entre sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo MLX 8-bit ocupa 77,3 GB, por lo que se requiere al menos esa cantidad de memoria unificada en Apple Silicon (configuraciones de 96 GB o 128 GB).
- GPU recomendadas: no se especifican en la informacion disponible; la variante MLX esta pensada para Apple Silicon. Para CUDA/ROCm se indica compatibilidad con `hanzo-engine`, sin modelos de GPU concretos.
- Cabe en GPU de consumo: no confirmado; el tamano de 77,3 GB descarta GPUs consumer de 24 GB en esta cuantizacion. La variante MLX 4-bit o el GGUF podrian reducir el requisito, pero no se aportan cifras.
- Opciones de despliegue: `hanzo-engine serve`, `mlx_lm.generate`, y presumiblemente llama.cpp/Ollama via el repo GGUF (no confirmado en la informacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La propia model card referencia otros miembros de la familia Zen (zen6-nano 2B/4B/9B, zen7-coder proximamente, zen7-max en hoja de ruta), pero sin cifras comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 35B-A3B (MLX 8-bit) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face |
| zen6-nano 2B/4B/9B | 2B-9B | no disponible | no disponible | Hugging Face |
| zen7-coder | no disponible | no disponible | no disponible | proximamente |
| zen7-max | 2T+ | no disponible | no disponible | hoja de ruta |

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 35B totales pero los safetensors contienen 55.518.000.128 parametros; verificar antes de dimensionar infraestructura.
- Longitud de contexto no documentada, lo que impide garantizar comportamiento en ventanas largas.
- Idiomas: solo ingles y chino declarados explicitamente; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La alineacion "calibrada" reduce rechazos, lo que puede aumentar la exposicion a contenido sensible en tareas de seguridad; requiere validacion propia.
- El modo de pasadas recurrentes ("loop") solo esta disponible en Hanzo Engine; las builds MLX ejecutan una sola pasada, con posible perdida de capacidades.
- Dependencia de herramientas MCP propietarias del ecosistema Hanzo para explotar el tool calling completo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar terminos de las herramientas MCP asociadas.
- Modelo reciente (creado en diciembre de 2026) con solo 58 descargas y 0 likes: ecosistema y validacion externa muy limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- zen6-nano 2B MLX: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- zen6-nano 4B MLX: https://huggingface.co/hanzoai/zen6-nano-4b-mlx
- zen6-nano 9B MLX: https://huggingface.co/hanzoai/zen6-nano-9b-mlx
- Repositorio zen7-coder: https://github.com/hanzoai/zen7
- Hanzo Engine: https://github.com/hanzoai/engine
- Hanzo AI: https://hanzo.ai
- Hanzo HIPs: https://hips.hanzo.ai
- Zoo Labs ZIPs: https://zips.zoo.ngo
- Zoo Labs Foundation: https://zoo.ngo
