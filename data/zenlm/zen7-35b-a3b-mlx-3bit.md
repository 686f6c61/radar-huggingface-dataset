# zenlm/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 (35B-A3B) es el modelo insignia de pesos abiertos de Hanzo AI y Zoo Labs Foundation (Zen LM). Se trata de un modelo de mezcla de expertos (MoE) disperso con 55.518.000.128 parametros totales segun los pesos safetensors, aunque la model card lo describe como 35B totales con aproximadamente 3B activos por token. Esta pensado para razonamiento, generacion de codigo agentico y ejecucion con herramientas MCP en entornos locales y en la nube.

La version aqui documentada es una cuantizacion MLX de 3 bits (24,6 GB) orientada a ejecucion nativa en Apple Silicon. El modelo incorpora innovaciones arquitectonicas poco habituales: 40 capas hibridas con atencion lineal Gated DeltaNet y atencion completa dispersa QSA en proporcion 3:1, una autopista de hiperconexion de 4 flujos y una recurrencia central de 3 pasadas incrustada en las capas 12 a 27.

Su relevancia actual radica en que combina soporte nativo de tool calling sobre 19 herramientas MCP canonicas de Hanzo, un modo de ejecucion "Freehand" con prompt de runtime minimo y una alineacion de rechazo calibrada que reduce falsos rechazos en tareas tecnicas benignas. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con 40 capas hibridas (3:1 Gated DeltaNet linear attention + QSA sparse full attention), hiperconexion de 4 flujos y recurrencia central de 3 pasadas (capas 12-27) |
| Parametros totales | 55.518.000.128 (segun safetensors); la model card indica 35B totales |
| Parametros activos | ~3B (top-8 routing sobre 256 expertos enrutados + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (MLX); existen variantes GGUF y MLX 4-bit en el ecosistema Zen |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en otro repositorio |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados, enrutamiento top-8 y un experto compartido denso, lo que da aproximadamente 3B parametros activos por token sobre un total declarado de 35B. La columna vertebral son 40 capas hibridas que combinan atencion lineal Gated DeltaNet con atencion completa dispersa QSA en proporcion 3:1, montadas sobre una autopista de hiperconexion de 4 flujos. Ademas, incorpora una recurrencia central de 3 pasadas en las capas 12 a 27, implementada mediante el fichero `zen7_loop_weights.safetensors` y la clave `config.json["zen7_loop"]`.

La model card indica que todas las capacidades estan integradas directamente en los pesos, sin adaptadores externos: identidad nativa sin system prompt, conocimiento del ecosistema Hanzo/Lux/Zoo y una alineacion de rechazo calibrada (`zen7_align`) que reduce sobre-rechazos en tareas tecnicas y de seguridad benignas manteniendo la seguridad ante peticiones daninas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El modelo declara soporte nativo de decodificacion especulativa por difusion de bloques (DFlash 2) y Latent Sparse Attention (LSA) a traves de hanzo-engine.

## Capacidades

- Generacion de texto y razonamiento general con modo de recurrencia interna de multiples pasadas.
- Codigo agentico: soporte nativo de etiquetas tool call sobre 19 herramientas MCP canonicas de Hanzo (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Ejecucion con agentes multi-paso mediante el modo Freehand: prompt de runtime de aproximadamente 165 palabras, timeouts gestionados por el modelo, contexto autogestionado y medidor por turno.
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineacion de rechazo calibrada para reducir falsos rechazos en tareas tecnicas y de seguridad.
- Capacidades multilingues en ingles, chino y otros idiomas.
- Aceleracion nativa en Metal, CUDA y ROCm mediante hanzo-engine, con kernels Metal generados por DSL, prefill MoE por bins de GPU, decodificacion especulativa DFlash 2 y LSA.
- Compatibilidad con mlx-lm para generacion basica en Apple Silicon.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: la cuantizacion MLX de 3 bits (24,6 GB) permite ejecutar el modelo en Macs con memoria unificada amplia, gestionando tareas de refactorizacion y generacion de codigo sin conexion.
- Automatizacion de flujos de trabajo con herramientas: gracias al soporte nativo de las 19 herramientas MCP, el modelo puede encadenar operaciones de sistema de ficheros, git, ejecucion de comandos y navegacion web en pipelines agenticos.
- Agente de investigacion multi-paso: el modo Freehand y las herramientas research, fetch y browser permiten al modelo planificar, recopilar informacion y sintetizar resultados con contexto autogestionado.
- Atencion tecnica especializada: la alineacion de rechazo calibrada reduce negativas erroneas en consultas tecnicas legitimas de seguridad, lo que lo hace adecuado para soporte a desarrolladores en entornos de ciberseguridad defensiva.
- Generacion de codigo en produccion: la integracion con hanzo-engine y la decodificacion especulativa DFlash 2 permiten servir el modelo con baja latencia en GPUs CUDA/ROCm para tareas de autocompletado y revision de codigo.
- Despliegue en edge y portatiles de gama alta: la variante de 3 bits y las versiones GGUF del ecosistema Zen facilitan su uso en equipos con 24-32 GB de memoria unificada, cubriendo asistentes personales y automatizacion de escritorio.
- Evaluacion de seguridad y red teaming controlado: la combinacion de identidad nativa y alineacion calibrada permite probar comportamientos de rechazo en tareas de analisis sin el sesgo de sobre-rechazo habitual en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio MLX 3-bit ocupa 24,6 GB, por lo que requiere al menos 26-28 GB de memoria unificada o VRAM para cargar los pesos con margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o superior (M2 Max, M3 Max, M4 Max, M2/M3 Ultra); en CUDA, GPU con 32 GB o mas como A100 40 GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) solo con cuantizaciones mas agresivas o con offloading parcial; en Mac con 32 GB o mas es viable de forma nativa via MLX.
- Opciones de despliegue: hanzo-engine (Metal/CUDA/ROCm nativo), mlx-lm, y variantes GGUF del ecosistema para llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona decodificacion especulativa DFlash 2 y prefill MoE por bins de GPU como optimizaciones, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) MLX 3-bit | 55,5B (declarado 35B) | ~3B | no disponible | Apache 2.0 | Hugging Face, MLX/GGUF |
| Zen 7 (35B-A3B) MLX 4-bit | 35B (declarado) | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Zen 6-nano (2B/4B/9B) | 2B-9B | denso | no disponible | no disponible | Hugging Face (hanzoai) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La discrepancia entre los parametros declarados (35B) y los reales en safetensors (55,5B) debe tenerse en cuenta al planificar memoria y despliegue.
- No se detalla la longitud de contexto soportada, lo que impide garantizar ventanas largas en produccion.
- La cuantizacion de 3 bits puede degradar la calidad en tareas de razonamiento complejo y matematicas frente a los pesos completos o a 4 bits.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en dominios fuera del ecosistema Hanzo/Zoo.
- Cobertura idiomatica declarada limitada a ingles, chino y multilingue generico; el rendimiento en castellano no esta documentado.
- La identidad nativa sin system prompt y el conocimiento del ecosistema Hanzo pueden introducir sesgo hacia las herramientas y productos de la organizacion.
- Aunque la licencia es Apache 2.0, conviene revisar las dependencias de hanzo-engine y las herramientas MCP por si tienen condiciones adicionales.
- El modelo depende en gran medida de hanzo-engine para aprovechar sus optimizaciones; en mlx-lm u otros runtimes se pierden las ventajas de DFlash 2 y LSA.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Zen 6-nano 2B: https://huggingface.co/hanzoai/zen6-nano-2b-mlx
- Zen 6-nano 4B: https://huggingface.co/hanzoai/zen6-nano-4b-mlx
- Zen 6-nano 9B: https://huggingface.co/hanzoai/zen6-nano-9b-mlx
- Repositorio hanzo-engine: https://github.com/hanzoai/engine
- Repositorio zen7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- Hanzo HIPs: https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS Zoo: https://zips.zoo.ngo
