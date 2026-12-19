# Xylolabs/Pine-1-Preview-GGUF

## Resumen

Pine-1-Preview-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Pine-1-Preview, desarrollado por Xylolabs. Se trata de un modelo de mezcla de expertos (MoE) de 35B parametros totales con 3B parametros activos por token, mas una tabla de embeddings n-gram de 20B parametros, afinado a partir de Qwen/Qwen4-35B-A3B para razonamiento, programacion y uso de herramientas en coreano e ingles.

La relevancia de esta publicacion reside en que permite ejecutar un modelo multimodal de 35B-A3B con ventana de contexto de 1.048.576 tokens en llama.cpp sobre hardware de consumo, gracias a cuantizaciones Q8_0 (59,99 GB) y Q4_K_M (35,73 GB), proyector de vision independiente (`mmproj`) y una cabeza nativa de prediccion multi-token (MTP) integrada para decodificacion especulativa. Incluye ademas tablas de embedding por capa (PLE) intercambiables y sidecars MTP de mayor precision.

El repositorio ocupa 138,0 GB y acumula 1.516 descargas. La licencia es Apache-2.0, lo que facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + Sparse Attention) + codificador de vision + MTP nativo |
| Parametros totales | 35B (56.376.690.560 pesos en metadatos del Hub) + 20B de embedding n-gram |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (max_position_embeddings) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ4_NL (PLE), BF16 y Q8_0 (mmproj y MTP) |
| Idiomas soportados | Coreano e ingles (segun la model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj y sidecars MTP/PLE separados |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE hibrida de 40 capas organizadas como 10 bloques de (3 x Gated DeltaNet + 1 x Sparse Attention). La dimension oculta es 2.048; Gated DeltaNet usa 32 cabezas V y 16 QK con dimension de cabeza 128, mientras que Sparse Attention emplea 16 cabezas Q y 2 KV con dimension de cabeza 256. La capa MoE contiene 256 expertos enrutados (8 enrutados + 1 compartido activos, dimension 512). El vocabulario es de 248.320 tokens con LM head no atada. El codificador de vision se mantiene intacto respecto al modelo base.

El post-entrenamiento de Pine-1-Preview consistio en ajuste supervisado y aprendizaje por refuerzo verificable en coreano e ingles. La cabeza MTP nativa (31 tensores, K=1..3) se entreno con los pesos base congelados, con una deriva de logits base de 0,000000 y tasas de aceptacion de tokens del 82,0% (K=1), 74,1% (K=2) y 66,4% (K=3). En la version GGUF, cada archivo principal incorpora la cabeza MTP (blk.40.*), anadiendo 915 MB en Q8_0 y 557 MB en Q4_K_M. El repositorio tambien incluye tablas PLE intercambiables que pueden mantenerse en RAM del sistema mediante `--ple` y `-ot per_layer_token_embd=CPU`.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Programacion y uso de herramientas (tool calling / function calling) segun la model card del modelo base.
- Razonamiento multi-paso y flujos de agente.
- Capacidades multilingues limitadas a coreano e ingles.
- Decodificacion especulativa nativa mediante MTP (K=1..3) con `--spec-type draft-mtp`.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Contexto extremadamente largo (hasta 1.048.576 tokens) gracias a la combinacion de Gated DeltaNet y Sparse Attention.
- Entrada de vision mediante proyector `mmproj` (BF16 o Q8_0).

## Casos de uso

- Atencion al cliente automatizada en coreano e ingles: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M de tokens, lo que permite adjuntar historiales extensos o documentacion de producto sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling y plantilla Jinja, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de pruebas o explicacion de errores.
- Analisis de documentos con imagenes: al aceptar entrada `image-text-to-text`, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados combinados con texto largo.
- Asistentes de investigacion con contexto masivo: la ventana de 1M tokens permite cargar articulos completos o bases de conocimiento extensas para sintesis y preguntas y respuestas.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (35,73 GB) con PLE en RAM del sistema permite ejecutar un modelo de 35B-A3B en equipos con GPU de gama alta para consumidores mediante llama.cpp.
- Servidores de inferencia de baja latencia: la cabeza MTP nativa con aceptacion del 82% en K=1 acelera la decodificacion especulativa sin necesidad de un modelo borrador externo.
- Aplicaciones de razonamiento verificable: el post-entrenamiento con RL verificable orientado a coreano e ingles lo hace util en tareas de matematicas y logica en esos idiomas.

## Benchmarks y rendimiento

La model card de la version GGUF publica metricas de fidelidad de cuantizacion medidas en NVIDIA H200 con llama.cpp (`-ngl 99`, contexto 512) frente a BF16:

| Cuantizacion | Tamano | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Answer check | Notas |
|---|---:|---:|---|---|---|---|---|
| Q8_0 | 59,99 GB | 0,014724 | 0,018401 / 93,91% | 0,006530 / 96,96% | 0,019241 / 94,51% | 7/7 | PLE Q8_0 |
| Q4_K_M | 35,73 GB | 0,025100 | 0,029135 / 92,55% | 0,011420 / 96,09% | 0,034744 / 92,91% | 7/7 | PLE IQ4_NL |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) del modelo base Pine-1-Preview; la model card enlaza a BENCHMARKS.md y accuracy-by-size.csv para datos completos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 GB para Q8_0 y 36 GB para Q4_K_M, mas el proyector de vision (mmproj BF16 o Q8_0) y la cabeza MTP integrada (915 MB en Q8_0, 557 MB en Q4_K_M).
- GPU recomendadas: NVIDIA H200 (usada en las mediciones de precision), A100 80 GB, H100 80 GB para Q8_0; para Q4_K_M son suficientes GPUs de 48 GB o configuraciones con offload parcial.
- GPU de consumo: Q4_K_M cabe en una RTX 4090 (24 GB) solo con offload parcial de capas a CPU; con la tabla PLE en RAM del sistema (`-ot per_layer_token_embd=CPU`) se reduce la VRAM necesaria.
- Opciones de despliegue: llama.cpp (build b12969 o superior, con soporte de `--ple` y `draft-mtp`), llama-server y llama-cli; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP con aceptacion del 82,0% en K=1 sugiere aceleracion significativa frente a decodificacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pine-1-Preview-GGUF | 35B-A3B (+20B n-gram) | 1.048.576 | Apache-2.0 | GGUF | Multimodal, MTP nativo, coreano e ingles |
| Qwen/Qwen4-35B-A3B | 35B-A3B (+20B n-gram) | no disponible | no disponible | safetensors | Modelo base del que deriva Pine-1-Preview |
| Alternativas de 30-40B MoE en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar afinado sobre Qwen4-35B-A3B hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; el uso en produccion requiere verificacion.
- Limitaciones de idioma: el ajuste post-entrenamiento se limita a coreano e ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse LICENSE y NOTICE del repositorio.
- Requiere llama.cpp build b12969 o superior con soporte de `--ple` y `draft-mtp`; versiones anteriores no cargaran correctamente la cabeza MTP ni las tablas PLE.
- El modelo es una version "Preview" y el repositorio ocupa 138 GB, lo que exige espacio en disco considerable.
- La cuantizacion Q4_K_M introduce una divergencia KL media de 0,0251 frente a BF16; para tareas sensibles a precision conviene Q8_0.
- La entrada de vision requiere cargar un archivo `mmproj` adicional; sin el, el modelo solo procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina de Xylolabs: https://xylolabs.com/en/
- Perfil de Hugging Face de Xylolabs: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
