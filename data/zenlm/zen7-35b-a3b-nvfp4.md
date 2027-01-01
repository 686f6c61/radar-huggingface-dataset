# zenlm/zen7-35b-a3b-nvfp4

## Resumen

Zen 7 Base 35B-A3B NVFP4 es la edicion de servicio en NVIDIA FP4 del modelo MoE Zen 7 de zenlm, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Deriva del modelo base `zenlm/zen7-35b-a3b` y esta empaquetado para inferencia en precision de 4 bits (NVFP4), lo que reduce el peso en disco a unos 46,9 GB frente a los 157,1 GB del repositorio completo (que incluye ficheros auxiliares y shards sin comprimir).

La arquitectura es un MoE hibrido de 40 capas con 256 expertos enrutados y 8 activos por token, mas pesos de recurrencia en un fichero complementario (`extras/zen7_loop_weights.safetensors`). El contexto maximo declarado en `config.json` es de 1.048.576 posiciones. Esta orientado a generacion de texto, razonamiento cientifico y programacion agentica, con mencion explicita a MCP y flujos de multiples pasos.

Es relevante ahora porque representa uno de los primeros empaquetados FP4 publicados para modelos MoE de este tamano, pensado para GPUs Blackwell y Hopper. La licencia Apache 2.0 facilita el uso comercial, y el etiquetado incluye capacidades de imagen-texto-a-texto, aunque la model card no detalla el modulo de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (40 capas, 256 expertos enrutados, 8 activos por token, `ple_layer_ids = [2]`) |
| Parametros totales | 35B (según etiqueta del modelo; el recuento no esta verificado) |
| Parametros activos | 3B (según etiqueta del modelo) |
| Longitud de contexto | 1.048.576 posiciones (máximo declarado en `config.json`) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA, cuantizacion weight-only con ModelOpt); existen ediciones adicionales MLX 4-bit y GGUF de la familia |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (124.267 tensores en 7 shards; 46.877.917.132 bytes) + fichero complementario `extras/zen7_loop_weights.safetensors` (24.549.824 bytes) |

## Arquitectura y entrenamiento

El modelo emplea un transformer MoE hibrido con 40 capas y 256 expertos enrutados, de los cuales 8 se activan por token. Incorpora pesos de recurrencia ("companion recurrence weights") en un fichero separado, lo que sugiere un mecanismo de bucle adicional sobre las capas estandar. El campo `ple_layer_ids = [2]` indica un modulo PLE (probablemente positional/loop embedding) insertado en la capa 2. La ventana de contexto declarada alcanza 1.048.576 posiciones.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO o tecnicas de refuerzo similares. La model card tampoco detalla innovaciones de decodificacion especulativa ni atencion lineal. La cuantizacion NVFP4 se realizo con NVIDIA ModelOpt y esta disponible en 8 ficheros verificables con `SHA256SUMS`.

## Capacidades

- Generacion de texto conversacional y de proposito general en ingles y chino, con soporte multilingue adicional.
- Razonamiento cientifico y matematico, con evaluacion especifica en las areas de matematiicas, ciencias numericas, ciencias fisicas, ingenieria y sistemas de software.
- Programacion agentica ("agentic-coding") y soporte explicitamente etiquetado de MCP (Model Context Protocol).
- Capacidades multimodales segun las etiquetas (image-text-to-text), aunque la model card no describe el modulo de vision ni su rendimiento.
- Flujos de multiples pasos y uso de herramientas, segun las etiquetas del modelo.
- Contexto muy largo (hasta 1.048.576 posiciones) aprovechable en tareas de recuperacion y resumen de documentos extensos.
- Servido mediante Hanzo Engine (`hanzo-engine serve`) y vLLM (`vllm serve ... --trust-remote-code`).

## Casos de uso

- Atencion al cliente automatizada multilingue: conversaciones multi-turno en ingles y chino con contexto muy largo, util para historicos de cliente extensos y respuestas coherentes dentro de un mismo hilo.
- Revision de codigo en produccion: dado su etiquetado "agentic-coding", puede integrarse en pipelines de CI/CD para analizar diffs, sugerir parches y ejecutar bucles de correccion con tool calling via MCP.
- Asistencia cientifica y analisis numerico: el modelo se evalua en dominios de matematiicas, ciencias fisicas y ciencias numericas, por lo que encaja en herramientas de calculo asistido, derivaciones y verificacion de resultados en un entorno interno.
- Procesado de documentos legales o tecnicos largos: con contexto de 1.048.576 posiciones, permite resumir, extraer clausulas y comparar contratos sin trocear en exceso.
- Agentes autonomos con acceso a herramientas: la combinacion de MCP y MoE con 3B activos reduce el coste por token en cargas de agentes con muchas llamadas sucesivas.
- Despliegue en infraestructura Blackwell/Hopper: al estar empaquetado en NVFP4, es adecuado para servidores con GPU de nueva generacion que buscan maximizar el rendimiento por vatio y el throughput en produccion.
- Chat de producto en aplicaciones SaaS: la licencia Apache 2.0 permite incrustarlo comercialmente sin restricciones adicionales de atribucion sobre el uso.

## Benchmarks y rendimiento

La model card reporta la evaluacion SEI v1.0 en la pista "weight_only" (`HMEM=OFF`, `PLE=OFF`, `TTT=OFF`, sin herramientas externas) sobre 179 items en 25 familias, con una puntuacion global de 69,75 / 100:

| Dominio | Items | Puntos |
|---|---:|---:|
| Engineering Design | 40 | 17,50 / 20 |
| Mathematics | 35 | 11,56 / 20 |
| Numerical Science | 46 | 12,97 / 20 |
| Physical Science | 34 | 13,56 / 20 |
| Software Systems | 24 | 14,17 / 20 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 157,1 GB en disco, pero los pesos NVFP4 suman 46,88 GB en 7 shards; el fichero complementario de recurrencia anade 24,5 MB.
- La cuantizacion NVFP4 esta disenada para GPUs NVIDIA Blackwell (nativas FP4) y soporta Hopper mediante kernels emulados, segun las etiquetas.
- VRAM estimada para inferencia: unos 50-60 GB considerando pesos mas KV cache con contexto moderado; el contexto de 1.048.576 posiciones exige multiplas GPU o tecnicas de particionado.
- GPUs recomendadas: NVIDIA B200, GB200, H100/H200. En consumer GPU no cabe en una unica RTX 4090 (24 GB); requeriria configuraciones multi-GPU o reduccion adicional de precision (existen ediciones MLX 4-bit y GGUF de la familia para entornos mas modestos).
- Opciones de despliegue documentadas: Hanzo Engine (`hanzo-engine serve -m zenlm/zen7-35b-a3b-nvfp4 --port 36900`) y vLLM (`vllm serve zenlm/zen7-35b-a3b-nvfp4 --trust-remote-code`).
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| zenlm/zen7-35b-a3b-nvfp4 | 35B totales, 3B activos | 1.048.576 | NVFP4, safetensors | Apache 2.0 | Edicion FP4 para Blackwell/Hopper |
| zenlm/zen7-coder-35b-a3b-nvfp4 | 35B (segun etiqueta) | no disponible | NVFP4 | Apache 2.0 | Variante especializada en codigo |
| zenlm/zen7-cyber-35b-a3b-nvfp4 | 35B (segun etiqueta) | no disponible | NVFP4 | Apache 2.0 | Variante orientada a ciberseguridad |
| zenlm/zen7-35b-a3b-mlx-4bit | 35B (segun etiqueta) | no disponible | MLX 4-bit | Apache 2.0 | Pensada para Apple Silicon |
| zenlm/zen7-mini-35b-a3b-GGUF | 35B (segun etiqueta) | no disponible | GGUF | Apache 2.0 | Variante para llama.cpp y Ollama |

No se han encontrado en la informacion disponible comparaciones con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el entrenamiento prioriza ingles y chino, por lo que el rendimiento en otros idiomas, incluido el castellano, puede ser inferior.
- Riesgo de alucinacion: los benchmarks SEI v1.0 se evaluan con "first unaided response" y sin herramientas, por lo que en dominios cientificos el riesgo de respuestas plausibles pero incorrectas sigue siendo relevante.
- Limitaciones de contexto o idioma: el contexto maximo declarado de 1.048.576 posiciones puede degradar el rendimiento en los extremos superiores; el soporte de idiomas adicionales al ingles y chino no esta cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las ediciones derivadas deben cumplir con las atribuciones de `NOTICE` y `LICENSE`.
- Caveats de produccion: la cuantizacion NVFP4 depende de soporte especifico de GPU (Blackwell nativo, Hopper emulado); en hardware no soportado puede fallar o degradar. El recuento de parametros no esta verificado oficialmente y las etiquetas incluyen image-text-to-text sin documentacion tecnica que lo respalde.
- Soporte del tokenizador y del codigo de modelado: requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante coder: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Variante cyber: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Benchmarks: https://zenlm.io/benchmarks
- Satori Witness Explorer: https://zenlm.io/witness
- Pruebas formales: https://proofs.hanzo.ai
- Licencia Apache-2.0: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/NOTICE
- SHA256SUMS: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4/raw/main/SHA256SUMS
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- zoo.network: https://zoo.network
