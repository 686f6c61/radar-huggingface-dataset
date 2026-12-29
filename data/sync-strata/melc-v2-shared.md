# sync-strata/Melc-v2-shared

## Resumen

Melc-v2-shared es el paquete de pesos compartidos de la familia Melc v2 (FITQ v2.0.0), una cuantizacion derivada del modelo base Qwen/Qwen4-35B-A3B. Lo publica el autor sync-strata y contiene el tronco compartido (trunk) en formato GGUF, la tabla PLE/n-gram, la cabeza de borrador MTP para decodificacion especulativa, el tokenizador de Qwen4 y un proyector de vision opcional.

El repositorio no es un modelo autocontenido: sus pesos deben cargarse con el motor Sync-Strata v0.3.0 o superior, un fork de Strata. El payload total es de 15,43 GB (14,37 GiB) repartidos en 15 ficheros, con checksums SHA-256 publicados. Los metadatos del Hub indican 2.825.352.320 parametros en los pesos.

Su relevancia es operativa: permite ejecutar variantes de la familia Melc v2 (S, M, L y XL) reutilizando un unico tronco cuantizado de 2,31 GiB, con soporte opcional de vision mediante el mmproj BF16 y decodificacion especulativa integrada via MTP. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (derivada de Qwen4-35B-A3B); tronco FITQ v2.0.0 Mix4 con GDN a 4,5 bits |
| Parametros totales | 2.825.352.320 (metadatos del Hub para los pesos del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (FITQ v2.0.0 Mix4 GDN 4,5-bit), Q4_K_XL (tabla PLE), Q4_K (cabeza MTP), BF16 (mmproj de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, BIN (dense.bin, experts.bin, draft_vocab.bin), JSON/Jinja (tokenizador) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. Melc v2 aplica sobre el una cuantizacion propia FITQ v2.0.0: un tronco compartido Mix4 con capas GDN (Gated Delta Network) cuantizadas a 4,5 bits, que ocupa 2,31 GiB, junto con una tabla PLE/n-gram extraida de la cuantizacion UD-Q4_K_XL de Unsloth (10,73 GiB) y una cabeza de borrador MTP en Q4_K (dense.bin y experts.bin) para decodificacion especulativa en tiempo de ejecucion.

No se dispone de informacion sobre los datos de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni procesos de RLHF o DPO. La innovacion destacable del paquete es la separacion del tronco compartido entre todas las variantes Melc v2 y la integracion de un proyector de vision BF16 opcional (861 MiB) para habilitar entrada multimodal.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repo.
- Razonamiento multi-paso y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no detallados en la model card).
- Decodificacion especulativa mediante la cabeza MTP Q4_K incluida.
- Vision opcional con el proyector mmproj-Qwen4-35B-A3B-BF16.
- Compatibilidad con endpoints, segun la etiqueta `endpoints_compatible`.
- Tokenizador BPE de Qwen4 con plantilla de chat Jinja incluida.
- Capacidades de tool calling o function calling: no disponible en la informacion proporcionada.
- Idiomas concretos: no disponible.

## Casos de uso

- Servidores de inferencia con endpoints compatibles: el paquete incluye el tokenizador, la plantilla de chat y los pesos compartidos, por lo que puede servir peticiones conversacionales en un endpoint sobre el motor Sync-Strata.
- Despliegue de familias de modelos reutilizando el tronco: las variantes S, M, L y XL comparten el mismo trunk de 2,31 GiB, lo que reduce el espacio en disco y el cacheo en servidores que ofrecen varios tamanos.
- Aplicaciones conversacionales con vision: activando el mmproj BF16 opcional se habilita el procesamiento de imagenes junto con el texto en tareas como descripcion de imagenes o preguntas visuales.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP Q4_K permite generar varios tokens por paso en el motor Sync-Strata, util en escenarios de baja latencia.
- Entornos con memoria limitada: el tronco cuantizado a 4,5 bits permite ejecutar la familia en GPUs de gama media o incluso en CPU con llama.cpp/GGML, con la tabla PLE en Q4_K_XL.
- Investigacion sobre cuantizacion MoE: FITQ v2.0.0 y el formato Mix4 GDN 4,5-bit son un caso de estudio reproducible, con checksums SHA-256 y metadatos de construccion incluidos.
- Integracion en pipelines internos de generacion de codigo y razonamiento, siempre que se valide la calidad de la cuantizacion frente al modelo base Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos 15,43 GB en disco (14,37 GiB) para los pesos; la memoria en VRAM depende de las capas que se carguen y del contexto, no disponible de forma exacta.
- El tronco compartido (2,31 GiB) cabe en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080 con margen para el cache KV.
- La tabla PLE (10,73 GiB) y el mmproj BF16 (861 MiB) pueden residir en RAM o en GPUs de 24 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090, RTX 3090. No se especifican requisitos para GPU de datacenter menores.
- Despliegue: motor Sync-Strata v0.3.0 o superior (fork de Strata). No se indica soporte nativo de vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Melc-v2-shared (FITQ v2.0.0) | 2,825 M en pesos | no disponible | Apache 2.0 | Hugging Face (sync-strata) | Pesos compartidos para familia Melc v2; requiere Sync-Strata |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (A3B activos) | no disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo base sin cuantizar; pesos completos |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales | no disponible | Apache 2.0 | Hugging Face (unsloth) | Cuantizacion GGUF UD-Q4_K_XL; fuente de la tabla PLE y del mmproj |
| Strata (motor) | no aplica | no disponible | MIT | GitHub (Niko1221) | Motor de inferencia original; Sync-Strata es un fork |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con los modelos de la tabla.

## Limitaciones y advertencias

- El repositorio no es un modelo ejecutable por si solo: requiere el motor Sync-Strata v0.3.0 o superior; no se garantiza compatibilidad con llama.cpp, Ollama o vLLM.
- La cuantizacion FITQ v2.0.0 Mix4 a 4,5 bits puede introducir degradacion de calidad frente al modelo base Qwen4-35B-A3B; no hay benchmarks publicados que lo cuantifiquen.
- Los idiomas soportados y la longitud de contexto no se declaran; la model card no los especifica.
- Riesgo de alucinacion habitual en modelos generativos; no hay evaluaciones de seguridad publicadas.
- La vision depende de un mmproj BF16 opcional que debe cargarse aparte.
- La licencia Apache 2.0 cubre el paquete, pero el cumplimiento de las condiciones del modelo base y de los componentes de Unsloth debe verificarse antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Los metadatos del Hub indican 2,825 M de parametros en los pesos, muy por debajo de los 35B del modelo base; se trata de pesos parciales compartidos, no de los pesos completos.

## Enlaces

- Hugging Face: https://huggingface.co/sync-strata/Melc-v2-shared
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Sync-Strata: https://github.com/hiruhiru2005/sync-strata
- Motor Strata original: https://github.com/Niko1221/Strata
- Checksums: SHA256SUMS.txt en el repositorio de Hugging Face
