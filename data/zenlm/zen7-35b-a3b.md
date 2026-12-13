# zenlm/zen7-35b-a3b

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM). Se trata de un transformer disperso de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para razonamiento, generacion de codigo agentico e integracion nativa con herramientas MCP. El checkpoint publicado en Hugging Face incluye los pesos en BF16 safetensors con un total real de 56.823.261.843 parametros almacenados y un tamano de repositorio de 113,7 GB.

Su propuesta diferencial es que todas las capacidades (identidad, alineamiento de rechazo calibrado, soporte de tool calling sobre 19 herramientas MCP canonicas y ejecucion con harness minimo "Freehand") estan integradas directamente en los pesos, sin adaptadores externos. La arquitectura combina 40 capas hibridas con atencion lineal Gated DeltaNet y atencion completa dispersa QSA en una proporcion 3:1, sobre una autopista de hiper-conexion de cuatro flujos, con 256 expertos enrutados y top-8 mas un experto compartido denso.

Es relevante ahora porque apunta a un caso de uso muy concreto: despliegue local y en nube de un agente de codigo con tool calling nativo, licencia Apache 2.0 y soporte declarado para Metal, CUDA y ROCm a traves de hanzo-engine, ademas de variantes GGUF y MLX 4-bit para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 40 capas hibridas (3:1 Gated DeltaNet linear attention + QSA sparse full attention) sobre hiper-conexion de 4 flujos |
| Parametros totales | 56.823.261.843 (safetensors); la model card declara 35B totales |
| Parametros activos | ~3B por token (256 expertos enrutados, top-8 + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal); variantes GGUF y MLX 4-bit publicadas en repos separados; NVFP4 mencionado en mediciones internas |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF y MLX 4-bit en repos aparte |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas hibridas que alternan atencion lineal Gated DeltaNet y atencion completa dispersa QSA en proporcion 3:1, montadas sobre una autopista de hiper-conexion de cuatro flujos. El enrutamiento usa 256 expertos con top-8 mas un experto compartido denso, lo que explica la relacion entre los 35B declarados y los ~3B activos por token. Incorpora ademas un mecanismo de "loop" recurrente opcional que reejecuta el tramo central (capas 12-27) hasta tres veces por token, con mixers entre pasadas y un sesgo de enrutador por pasada; el checkpoint debe incluir `zen7_loop_weights.safetensors` referenciado en `config.json` bajo `zen7_loop` y verificado por sha256 al cargar.

La model card menciona decodificacion especulativa por difusion de bloques DFlash 2, atencion dispersa latente (LSA) y kernels Metal generados por DSL en hanzo-engine. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; solo se indica que el alineamiento de rechazo calibrado (`zen7_align`) esta integrado en los pesos.

## Capacidades

- Generacion de texto y razonamiento general, con modo de multiples pasadas recurrente (passes 1, 2 o 3) configurable por peticion.
- Codigo agentico con soporte nativo de tool calling mediante etiquetas tool call sobre 19 herramientas MCP canonicas: fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills y hanzo.
- Ejecucion con harness minimo Freehand: prompt de runtime de unas 165 palabras, timeouts fijados por el modelo, contexto autogestionado y medidor por turno.
- Razonamiento multi-paso y planificacion mediante las herramientas plan, think y tasks.
- Capacidades multilingues limitadas a ingles, chino y multilingue generico.
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo integrado en pesos.
- Pipeline declarado image-text-to-text en los tags, aunque la model card no detalla capacidades de vision.
- Compatibilidad declarada con endpoints y despliegue nativo en Metal, CUDA y ROCm.

## Casos de uso

- Agente de codigo en local: con ~3B parametros activos y variantes MLX 4-bit y GGUF, puede ejecutarse en estaciones de trabajo y portatiles de gama alta para tareas de edicion, refactorizacion y ejecucion de comandos via las herramientas code y exec.
- Automatizacion de flujos git y CI/CD: el soporte nativo de la herramienta git y de exec permite al modelo inspeccionar repositorios, crear ramas, aplicar parches y validar cambios dentro de un pipeline, sin adaptadores externos.
- Agente de investigacion y navegacion: las herramientas fetch, browser y research habilitan tareas de recuperacion web, extraccion de contenido y sintesis con contexto gestionado por el propio modelo.
- Asistente de operaciones con memoria persistente: las herramientas memory, tasks y tracker permiten mantener estado entre turnos y convertir conversaciones largas en tareas estructuradas.
- Integracion en plataformas MCP existentes: al soportar las 19 herramientas canonicas de Hanzo, puede conectarse a infraestructuras que ya hablan ese protocolo sin reentrenamiento.
- Despliegue en nube con hanzo-engine: el servidor `hanzo-engine serve` expone el modelo en el puerto 36900 con soporte de multiples pasadas por peticion, util para entornos que necesitan equilibrar coste y calidad por consulta.
- Generacion de codigo asistida en IDE: la combinacion de tool calling y contexto autogestionado lo hace adecuado para asistentes que necesitan leer ficheros, ejecutar tests y corregir errores en bucle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una medicion interna preliminar del modo loop (NVFP4, 16 muestras de intervalos de merge y 20 tareas HumanEval+, una sola semilla) en la que las pasadas 2 y 3 no mostraron diferencias frente a la pasada 1 mas alla del ruido de muestreo; el propio autor la califica de experimental.

## Requisitos de hardware

- VRAM estimada para BF16: el checkpoint completo ocupa 113,7 GB, por lo que requiere al menos 120 GB de VRAM o descarga a disco con offloading.
- Variante MLX 4-bit: reduce el peso a aproximadamente 20-25 GB, apta para Apple Silicon con 32 GB o mas de memoria unificada.
- Variantes GGUF: permiten cuantizaciones de 4 y 8 bits para GPUs de consumo; no se detalla la lista exacta de ficheros publicados.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; RTX 4090 (24 GB) viable solo con cuantizacion de 4 bits.
- Opciones de despliegue: hanzo-engine (nativo, con kernels Metal, CUDA y ROCm), transformers, llama.cpp u Ollama mediante GGUF, y MLX en Apple Silicon. No se menciona soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles. La model card advierte de que cada pasada adicional del loop reejecuta 16 de 40 capas, con un coste aproximado del +80 % de trabajo por token en passes=3, y de que las graficas de decodificacion CUDA se desactivan mientras hay un loop cargado.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B declarados / 56,8B en safetensors | ~3B | no disponible | Apache 2.0 | HF (BF16, GGUF, MLX 4-bit) |
| Qwen3-30B-A3B | 30B | ~3B | 128K (segun familia Qwen3) | Apache 2.0 | HF |
| Mixtral 8x7B | 46,7B | ~12,9B | 32K | Apache 2.0 | HF |
| DeepSeek-V3 | 671B | ~37B | 128K | Licencia propia | HF |

La comparacion con Qwen3-30B-A3B es la mas directa por tamano y numero de parametros activos; no obstante, no se dispone de datos de benchmarks de Zen 7 que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- No hay benchmarks publicados que respalden las capacidades declaradas; las afirmaciones de la model card son del autor y no han sido verificadas de forma independiente.
- El modo loop recurrente es experimental: el propio autor indica que no hay estudio de igual computo publicado y que las graficas CUDA se desactivan cuando se carga.
- Idiomas limitados a ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada, lo que impide planificar despliegues con ventanas largas.
- Riesgo de alucinacion no cuantificado; el alineamiento de rechazo calibrado reduce sobre-rechazos, pero no hay evaluacion publica de seguridad.
- El tag image-text-to-text sugiere capacidades multimodales no detalladas en la model card; conviene validarlas antes de usarlas en produccion.
- El ecosistema de herramientas esta fuertemente acoplado a Hanzo MCP y a hanzo-engine; fuera de ese stack el tool calling puede requerir adaptacion.
- La discrepancia entre los 35B declarados y los 56,8B almacenados en safetensors debe tenerse en cuenta al planificar memoria y almacenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de pesos y utilidades del autor para el loop y el motor de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b
- GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- Hanzo HIPS: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS: https://zips.zoo.ngo
