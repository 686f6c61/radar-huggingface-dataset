# zooai/zen7-coder-35b-a3b-nvfp4

## Resumen

Zen 7 Coder 35B-A3B NVFP4 es la variante especializada en ingenieria de software y programacion agentica de la familia MoE Zen 7, publicada por zooai (Zoo Labs Foundation) y derivada del modelo canonico zenlm/zen7-coder-35b-a3b-nvfp4. Se trata de un modelo de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, pensado para tareas de codigo, agentes y uso de herramientas (MCP) en entornos de produccion.

Su relevancia inmediata esta en el empaquetado: los pesos se distribuyen cuantizados en NVIDIA NVFP4, un formato de 4 bits que reduce el repositorio a unos 46,9 GB repartidos en siete shards safetensors mas un fichero auxiliar de pesos de recurrencia. Esto lo situa en el rango de despliegue en GPU de centro de datos de gama media y permite servirlo con vLLM o con Hanzo Engine, con una ventana maxima declarada de 1.048.576 posiciones en la configuracion del modelo.

La ficha se apoya unicamente en los metadatos y la model card disponibles: no hay datos publicados de evaluaciones numericas verificables en el repositorio, por lo que las cifras de rendimiento quedan sin confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (transformers con mezcla de expertos); 40 capas, 256 expertos enrutados con 8 activos por token |
| Parametros totales | 35.000 millones (35B), segun la nomenclatura del modelo |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 posiciones (max_position_embeddings en config.json) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA), etiquetado tambien como 8-bit y modelopt en los tags del repositorio |
| Idiomas soportados | Ingles (en) y multilingue (sin listado cerrado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (124.267 tensores en 7 shards), mas extras/zen7_loop_weights.safetensors para los pesos de recurrencia |

Datos adicionales de empaquetado: el repositorio ocupa 46,9 GB; los pesos del modelo suman 46.877.916.132 bytes y los pesos auxiliares 24.549.824 bytes, con un total de 46.902.465.956 bytes en 8 ficheros. Existe un fichero SHA256SUMS para verificacion de integridad.

## Arquitectura y entrenamiento

El modelo es una MoE hibrida de 40 capas con 256 expertos enrutados y 8 activos por token, a los que se anaden 57 tensores densos de especializacion fusionados sobre el tronco de expertos compartido de Zen 7. El campo ple_layer_ids = [2] de la configuracion sugiere el uso de capas de embedding posicional o estructurales adicionales en la capa 2. El modelo base es zenlm/zen7-35b-a3b-nvfp4, del que esta version es un fine-tune especializado en codigo y uso de herramientas, con una relacion de finetune respecto a zenlm/zen7-coder-35b-a3b-nvfp4 como maestro canonico. El tag qsa y la presencia de weights de recurrencia (zen7_loop_weights) apuntan a un mecanismo de atencion o recurrencia propietario no documentado en detalle en la model card.

No hay informacion publicada sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de post-entrenamiento (RLHF, DPO) ni sobre el procedimiento de cuantizacion NVFP4 mas alla de la referencia a modelopt en los tags. Tampoco se describe la decodificacion especulativa ni otros optimizaciones de inferencia. Las unicas referencias de evaluacion son externas: benchmarks HIP-0311 SEI v1.0 y RSI Bench, y diagnosticos Satori Witness Explorer (Cl(4,1) y Cayley-Dickson), enlazados a sitios del proyecto.

## Capacidades

- Generacion de codigo y tareas de ingenieria de software: la especializacion declarada es software engineering y agentic coding.
- Soporte de tool calling y MCP (Model Context Protocol), segun los tags mcp y coding del repositorio.
- Razonamiento agentico multi-paso, implicito en la etiqueta agentic coding y en el pipeline declarado (image-text-to-text, conversacional).
- Multilingue ademas del ingles, aunque sin listado cerrado de idiomas.
- Entrada de imagen junto con texto: el pipeline_tag del repositorio es image-text-to-text, por lo que acepta imagenes como contexto ademas de texto.
- Interaccion conversacional multi-turno.
- Capacidades de pensamiento extendido: no disponible en la informacion proporcionada (no se mencionan etiquetas think).

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo puede actuar como backend de un asistente de codigo con 3B parametros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de 35B y mantiene latencia baja en servidores con vLLM.
- Agentes de software engineering en pipelines de CI/CD: gracias al soporte de MCP y tool calling puede invocar herramientas de build, ejecutar tests y proponer parches dentro de un bucle agentico multi-paso.
- Revision de codigo automatizada en pull requests: con la ventana declarada de 1.048.576 posiciones es viable pasar diffs y contexto de repository amplio en una sola llamada, aunque el contexto efectivo real no esta verificado.
- Generacion de documentacion tecnica y comentarios a partir de codigo fuente y capturas de diagramas de arquitectura, aprovechando la entrada de imagen (pipeline image-text-to-text).
- Asistentes de soporte para desarrolladores: conversaciones multi-turno sobre APIs y errores con tool calling para consultar bases de conocimiento o logs.
- Traduccion y localizacion de codigo y documentacion en entornos multilingues, dado el tag multilingual.
- Prototipado de agentes DeAI/DeSci sobre zoo.network: la distribucion Zoo Labs Foundation Edition esta pensada explicitamente para investigacion colectiva y evolucion federada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a zenlm.io/benchmarks (HIP-0311 SEI v1.0 y RSI Bench) y a diagnosticos en zenlm.io/witness, pero no se incluyen cifras en el repositorio ni en los metadatos consultados. No se debe interpretar la ausencia de datos como evidencia de rendimiento.

## Requisitos de hardware

- El repositorio pesa 46,9 GB en NVFP4 (4 bits por peso), por lo que la VRAM minima para cargar los pesos completos ronda los 48-50 GB, cantidad que no cabe en una GPU consumer de 24 GB (RTX 4090) ni en las de 32-48 GB sin memoria adicional.
- Encaja en GPU de centro de datos de gama alta con 80 GB (A100 80GB, H100 80GB, H200) y en configuraciones multi-GPU o en GPU de 48-64 GB con particionado. No se han publicado cifras de VRAM exactas.
- Opciones de despliegue documentadas: Hanzo Engine (hanzo-engine serve -m zooai/zen7-coder-35b-a3b-nvfp4 --port 36905) y vLLM (vllm serve zooai/zen7-coder-35b-a3b-nvfp4 --trust-remote-code).
- Otros motores (llama.cpp, Ollama, TGI) no estan mencionados en la model card; el formato NVFP4 impone soporte especifico de NVIDIA y de modelopt.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 3B parametros activos por token el coste por token deberia ser inferior al de un modelo denso de 35B, pero no hay mediciones publicadas.
- Repositorio descargable con hf download y verificable con SHA256SUMS.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables de la misma categoria y tamano en el material consultado. Como referencia unicamente de la propia familia, se conocen dos modelos relacionados, sin datos comparativos de rendimiento:

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zooai/zen7-coder-35b-a3b-nvfp4 | este modelo (Zoo Edition) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | HF, 0 descargas al consultar |
| zenlm/zen7-coder-35b-a3b-nvfp4 | maestro canonico | 35B totales, 3B activos | no disponible | Apache 2.0 | HF |
| zenlm/zen7-35b-a3b-nvfp4 | base general del que deriva | 35B totales, 3B activos | no disponible | Apache 2.0 | HF |

Comparativa con modelos de otras familias: no disponible.

## Limitaciones y advertencias

- No hay cifras publicadas de MMLU, HumanEval, GSM8K ni otros benchmarks en el repositorio; evaluar el modelo antes de ponerlo en produccion.
- Riesgo de alucinacion en codigo y en llamadas a herramientas (tool calling) no cuantificado; conviene validar las salidas con tests y revision humana.
- La cuantizacion NVFP4 puede degradar la precision respecto al modelo en precision completa; no se documenta el impacto medido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2027-01-01; se trata de un artefacto recien publicado sin validacion independiente.
- El soporte multilingue solo esta etiquetado como "multilingual" sin listado de idiomas, por lo que el rendimiento en castellano no esta garantizado ni medido.
- La ventana declarada de 1.048.576 posiciones proviene de max_position_embeddings; no se especifica el contexto efectivo ni su calidad en posiciones largas.
- El modelo requiere --trust-remote-code en vLLM y depende de arquitectura qwen4_moe no estandar, lo que reduce la portabilidad a otros motores.
- La licencia Apache 2.0 permite uso comercial, pero la model card incluye un NOTICE con atribuciones de terceros que debe revisarse antes de redistribuir.
- Los pesos de recurrencia se distribuyen como fichero auxiliar separado (extras/zen7_loop_weights.safetensors); omitirlo puede alterar el comportamiento del modelo.
- La distribucion Zoo Labs Foundation Edition esta orientada a investigacion colectiva y evolucion federada en zoo.network; no se detallan implicaciones operativas de esa distribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zooai/zen7-coder-35b-a3b-nvfp4
- Maestro canonico: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Base general de la familia: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- SHA256SUMS: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4/raw/main/NOTICE
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
