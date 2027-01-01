# zenlm/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B (NVFP4) es un modelo de mezcla de expertos (MoE) especializado en ingenieria de software y programacion agentica, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation y publicado en Hugging Face bajo el identificador `zenlm/zen7-coder-35b-a3b-nvfp4`. Cuenta con 35.000 millones de parametros totales y 3.000 millones activos por token, y se deriva del modelo base `zenlm/zen7-35b-a3b-nvfp4` mediante la fusion de 57 tensores densos de especializacion sobre el backbone MoE compartido.

La distribucion utiliza cuantizacion NVIDIA NVFP4 (FP4 de 4 bits) con 124.267 tensores repartidos en 7 shards, lo que reduce el peso de los ficheros a aproximadamente 46,9 GB frente al tamano del repositorio (212,8 GB, que incluye otras revisiones y artefactos). El pipeline declarado es `image-text-to-text`, lo que indica soporte multimodal de entrada imagen y texto, y la model card menciona compatibilidad con MCP (Model Context Protocol) y el motor de inferencia Hanzo Engine, ademas de vLLM.

Su relevancia radica en combinar un contexto maximo declarado de 1.048.576 posiciones con una huella de memoria reducida gracias a FP4, orientado a tareas de programacion, razonamiento multi-paso y flujos agenticos en entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.048.576 posiciones maximas (segun `config.json`) |
| Tipos de cuantizacion | NVFP4 (FP4, 4 bits); la model card tambien etiqueta el modelo como 8-bit/modelopt |
| Idiomas soportados | Ingles (`en`) y multilingue (etiqueta generica `multilingual`; sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 124.267 tensores, 46.877.916.132 bytes) + pesos de recurrencia en `extras/zen7_loop_weights.safetensors` (24.549.824 bytes) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida de 40 capas con 256 expertos enrutados y 8 activos por token, lo que da lugar a una relacion de activacion aproximada de 3B parametros activos sobre 35B totales. La configuracion incluye `ple_layer_ids = [2]`, un mecanismo de embeddings posicionales por capa, y pesos de recurrencia complementarios (`zen7_loop_weights.safetensors`) que apuntan a un componente recurrente o de bucle junto al transformer. El especialista coder se obtiene fusionando 57 tensores densos de especializacion sobre el backbone MoE compartido de Zen 7.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detalla la innovacion arquitectonica del componente recurrente mas alla de la existencia de los pesos complementarios y de las referencias a diagnosticos `Cl(4,1)` y Cayley-Dickson en el Satori Witness Explorer.

## Capacidades

- Generacion de texto y razonamiento en tareas de ingenieria de software y programacion (etiquetas `coding`, `software-engineering`).
- Razonamiento multi-paso y flujos agenticos orientados a desarrollo.
- Soporte de MCP (Model Context Protocol) para integracion con herramientas y servidores externos.
- Entrada multimodal imagen-texto segun `pipeline_tag: image-text-to-text`.
- Capacidad conversacional multi-turno (`conversational`).
- Contexto largo de hasta 1.048.576 posiciones teoricas, adecuado para repositorios y documentos extensos.
- Capacidades multilingues declaradas de forma generica; el unico idioma explicitamente listado es el ingles.
- Uso de pesos cuantizados NVFP4 para despliegue con menor huella de memoria.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y revisar codigo con hasta 1.048.576 posiciones de contexto, lo que permite incorporar repositorios completos o multiples ficheros en la ventana para tareas de refactorizacion.
- Agente autonomo de CI/CD: con soporte de MCP puede invocar herramientas de compilacion, pruebas y control de versiones para ejecutar bucles de correccion guiados por resultados.
- Generacion y migracion de codigo en produccion: la combinacion de 3B parametros activos por token y cuantizacion NVFP4 reduce el coste por token en pipelines de generacion masiva de codigo.
- Revision de codigo y deteccion de defectos: el contexto largo permite analizar pull requests extensos y comparar contra el historial del repositorio.
- Agentes de razonamiento multi-paso para tareas de software engineering (planificacion, descomposicion de tareas, ejecucion).
- Procesamiento de capturas de pantalla o diagramas en flujos de desarrollo, gracias al soporte `image-text-to-text` (por ejemplo, interpretar una captura de error o un diagrama de arquitectura junto a codigo).
- Documentacion tecnica automatizada a partir de codigo fuente y repositorios dentro del contexto disponible.

## Benchmarks y rendimiento

La model card remite a `zenlm.io/benchmarks` (HIP-0311 SEI v1.0 y RSI Bench) y a `proofs.hanzo.ai`, pero no incluye los valores numericos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en NVFP4 ocupan aproximadamente 46,9 GB (46.902.465.956 bytes entre modelo y pesos complementarios), por lo que se recomienda un minimo de ~48 GB de memoria para cargar solo los pesos, con margen adicional para cache KV y activaciones dada la ventana de contexto maxima de 1.048.576 posiciones.
- GPU recomendadas: NVIDIA Blackwell (generacion B200 o equivalente) es el objetivo natural para NVFP4; GPUs de 48-80 GB como A100 80GB, H100 80GB o H200 pueden alojar los pesos si el backend soporta la cuantizacion.
- Consumer GPU: no cabe en GPUs de consumo de 24 GB (RTX 4090) por el tamano de los pesos; solo seria viable con estrategias de descarga/offload parcial.
- Opciones de despliegue explicitamente citadas: Hanzo Engine (`hanzo-engine serve -m zenlm/zen7-coder-35b-a3b-nvfp4 --port 36905`) y vLLM (`vllm serve zenlm/zen7-coder-35b-a3b-nvfp4 --trust-remote-code`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| Zen 7 Coder 35B-A3B NVFP4 | 35B | 3B | 1.048.576 | Apache 2.0 | Ficha actual; cuantizacion NVFP4; fuente de benchmarks no incluida |
| Zen 7 35B-A3B NVFP4 (`zenlm/zen7-35b-a3b-nvfp4`) | 35B | 3B | no disponible | no disponible en la informacion | Modelo base del que deriva el coder |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han aportado modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- No se han publicado datos de sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de generacion de texto y codigo, requiere verificacion en produccion.
- Idiomas: la unica lengua explicitamente listada es el ingles; la etiqueta `multilingual` no detalla cobertura real ni calidad por idioma.
- La cuantizacion NVFP4 (4 bits) puede degradar la precision en tareas sensibles frente a pesos de mayor precision; conviene validar el rendimiento real por tarea.
- La arquitectura es hibrida con pesos de recurrencia complementarios (`extras/zen7_loop_weights.safetensors`), por lo que el despliegue depende de que el backend cargue ambos ficheros correctamente; el uso con vLLM requiere `--trust-remote-code`.
- La model card emplea etiquetas `8-bit` y `modelopt` junto a `nvfp4`/`fp4`, lo que introduce ambiguedad sobre la precision efectiva de la cuantizacion.
- El contexto maximo de 1.048.576 posiciones es un valor de configuracion; no se acredita en la informacion disponible el rendimiento efectivo a longitudes extremas.
- Licencia Apache 2.0: permite uso comercial con atribucion; deben revisarse el fichero `NOTICE` y las atribuciones de terceros antes de redistribuir.
- El recuento de parametros no ha sido verificado por la plataforma (modelo marcado como no verificado en el recuento).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Fichero de sumas SHA256: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
