# shabonasar/qwen4-35b-a3b-w4a16-hadamard-mtp-ada

## Resumen

Qwen4-35B-A3B W4A16 Hadamard + MTP (for Ada / SM89) es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario shabonasar. Se trata de un checkpoint de pesos cuantizados pensado para ejecutarse en la NVIDIA RTX 6000 Ada Generation (arquitectura SM89, 48 GB de VRAM) sobre la imagen oficial de vLLM con soporte para Qwen4, sin necesidad de parches ni compilaciones personalizadas. El objetivo es reducir el peso del modelo de aproximadamente 68 GiB en bf16 a unos 23,2 GiB en GPU, manteniendo las activaciones en 16 bits (esquema W4A16 / W8A16).

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas decoder que alternan tres capas de Gated DeltaNet (atencion lineal) por cada capa de atencion dispersa QSA, con 256 expertos enrutados (8 activos mas uno compartido) por capa. Incorpora ademas una capa MTP (multi-token prediction) que actua como borrador para decodificacion especulativa y una tabla de embeddings de n-gramas (PLE) de 160 millones de filas. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision del modelo base.

La relevancia de esta publicacion es practica: demuestra una ruta de despliegue cuantizada para un modelo MoE hibrido de gran contexto en hardware de una sola GPU profesional de 48 GB, con configuracion de vLLM documentada y verificada. El autor reporta que en SM89 este esquema W4A16 fue mas rapido que cualquier variante W4A8 disponible en vLLM en el momento de la publicacion. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet (atencion lineal) + 10 capas QSA (atencion dispersa con indexer top-k aprendido), 40 capas decoder, hyper-connections, capa MTP |
| Parametros totales | 17.328.908.947 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | 8 expertos enrutados activos de 256 por capa, mas un experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | Hasta 600.000 tokens configurados en el ejemplo de despliegue (`--max-model-len 600000`) |
| Tipos de cuantizacion | W4A16 (expertos INT4 simetrico, grupo 32) y W8A16 (proyecciones densas INT8 simetrico por canal); tabla n-gram en NVFP4; KV cache en NVFP4 E2M1 con escala E4M3 cada 16 valores; indice de atencion dispersa en FP8; estado recurrente GDN en bf16 |
| Idiomas soportados | Ruso e ingles (probados); multilingue como el modelo base, sin calibracion ni medicion en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`), rotacion Hadamard en `transform_config`, tabla n-gram NVFP4 via `ple_embedding_dtype` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atencion lineal y atencion dispersa: 40 capas decoder en un patron repetido de tres capas Gated DeltaNet (GDN) y una capa de atencion dispersa QSA con un indexer top-k aprendido (30 GDN y 10 QSA). Cada capa contiene una mezcla de expertos con 256 expertos enrutados, 8 activos y uno compartido, ademas de hyper-connections. Una capa adicional incorpora una tabla de embeddings de n-gramas (PLE) de 160 millones de filas (128 shards de 1.250.028 x 128) consultada mediante n-gramas hash de la entrada. Una capa MTP sirve como borrador para decodificacion especulativa.

La cuantizacion aplica INT4 simetrico con grupo 32 a las proyecciones gate/up/down de los 256 expertos y del experto compartido en las 40 capas, con escalas BF16 por grupo y activaciones BF16. Las proyecciones de atencion (q, k, v, o) de las 10 capas QSA y las proyecciones de salida de las capas GDN se almacenan en INT8 simetrico por canal con rotacion Hadamard; el resto de proyecciones GDN (in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, conv) tambien en INT8 por canal sin Hadamard. La calibracion usa datos aproximadamente mitad en ruso (Vikhrmodels/GrandMaster-PRO-MAX, IlyaGusev/saiga_scored, Wikipedia) y mitad en ingles (chat, tool calls y datos sinteticos como mlabonne/open-perfectblend y NousResearch/hermes-function-calling-v1). No se documenta en la informacion disponible si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles, con soporte multilingue heredado del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), conservando la torre de vision de 0,8 GiB.
- Tool calling y function calling nativos, con parser `qwen4` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso como agente, con modo de pensamiento configurable por peticion mediante `reasoning_effort` (desactivado por defecto en el ejemplo de despliegue).
- Decodificacion especulativa integrada mediante la capa MTP (k=1 resulto mas rapido que k=2 y k=3 en la RTX 6000 Ada).
- Contexto largo de hasta 600.000 tokens con prefix caching activado por defecto.
- Capacidad de atencion dispersa con indexer aprendido, que reduce el coste computacional en secuencias largas.

## Casos de uso

- Atencion al cliente automatizada en ruso e ingles: el modelo puede mantener conversaciones multi-turno con contexto de hasta 600.000 tokens, lo que permite arrastrar historiales extensos o documentacion de producto sin truncar, y el modo de razonamiento se puede desactivar para reducir latencia en respuestas simples.
- Generacion de codigo y asistencia en IDE: soporta tool calling y function calling, por lo que puede integrarse en pipelines que invocan herramientas externas (ejecucion de tests, consulta de repositorios) y en flujos de CI/CD para revision automatica de cambios.
- Agentes autonomos multi-paso: la combinacion de tool calling, razonamiento configurable y contexto largo permite construir agentes que planifican, consultan APIs y mantienen estado durante tareas prolongadas.
- Procesamiento de documentos con imagenes: al conservar la torre de vision, puede extraer informacion de capturas, formularios o diagramas y combinarla con texto en un mismo flujo.
- Analisis de corpus largos en ruso: con calibracion mitad en ruso y contexto de 600k tokens, es adecuado para resumen y extraccion sobre documentacion extensa, articulos de Wikipedia o expedientes.
- Despliegue en una sola GPU profesional: con 23,2 GiB de pesos en GPU y la tabla n-gram en RAM del host via UVA, encaja en una RTX 6000 Ada de 48 GB y deja margen para KV cache y batches concurrentes, lo que facilita entornos de inferencia dedicados sin cluster.
- Servicio de inferencia compatible con OpenAI: la imagen `vllm/vllm-openai:qwen4` expone una API compatible, lo que permite sustituir backends existentes sin cambiar clientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones de velocidad de despliegue: el KV cache en NVFP4 cuesta aproximadamente un 7% de velocidad de prefill frente a FP8 sin impacto medible en perplejidad; con `--max-num-batched-tokens 2175` el prefill de 100k tokens cae de unos 12k a unos 8k tokens/s; y el backend `humming` resulto aproximadamente 2 veces mas lento en decode en SM89 para este modelo. No se proporcionan cifras de MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al modelo base.

## Requisitos de hardware

- VRAM estimada: 23,2 GiB de pesos en GPU (20,8 GiB del modelo de lenguaje, 1,6 GiB de la capa MTP y 0,8 GiB de la torre de vision), frente a unos 68 GiB en bf16.
- RAM del host: aproximadamente 12 GB libres por instancia de vLLM para la tabla de embeddings de n-gramas (10,7 GiB en NVFP4), que vLLM mantiene en RAM fijada y lee por UVA.
- GPU objetivo: NVIDIA RTX 6000 Ada Generation (SM89, 48 GB). No se documenta compatibilidad verificada con otras GPU.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el checkpoint esta optimizado explicitamente para SM89 de 48 GB.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (vLLM `0.1.dev26393+gf247de72b`, FlashInfer 0.7.6, CUDA 13); se indica que cualquier version posterior de vLLM con soporte Qwen4 deberia funcionar igual. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo datos parciales de prefill (aproximadamente 12k tokens/s en prefill de 100k con la configuracion recomendada); throughput de decode no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shabonasar/qwen4-35b-a3b-w4a16-hadamard-mtp-ada | 17.328.908.947 (checkpoint cuantizado) | hasta 600.000 tokens configurados | W4A16 + W8A16, KV NVFP4 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible en la informacion proporcionada | no disponible | bf16 (aproximadamente 68 GiB) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La calibracion cubre principalmente ruso e ingles; el resto de idiomas del modelo base no se calibraron ni midieron por separado, por lo que la calidad en otras lenguas puede degradarse respecto al modelo original.
- Al ser una cuantizacion INT4/INT8, existe una perdida de precision no cuantificada en benchmarks publicos; el autor solo menciona que el KV cache NVFP4 no tiene impacto medible en perplejidad.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad factual en la informacion disponible.
- El checkpoint esta optimizado para SM89 (RTX 6000 Ada); no se garantiza su funcionamiento ni su rendimiento en otras arquitecturas, y el autor advierte de no usar los backends `humming` en esta GPU.
- Requiere `--trust-remote-code` y una imagen concreta de vLLM con soporte Qwen4, lo que limita la portabilidad a otros motores de inferencia.
- El despliegue consume aproximadamente 12 GB de RAM del host por instancia para la tabla n-gram, un requisito que debe tenerse en cuenta en entornos contenerizados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si anaden restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shabonasar/qwen4-35b-a3b-w4a16-hadamard-mtp-ada
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de Docker de vLLM: https://hub.docker.com/r/vllm/vllm-openai/tags?name=qwen4
- Commit de vLLM referenciado: https://github.com/vllm-project/vllm/commit/f247de72ba79b767ef778ec3b8ae042f77f56c13
- Dataset Vikhrmodels/GrandMaster-PRO-MAX: https://huggingface.co/datasets/Vikhrmodels/GrandMaster-PRO-MAX
- Dataset IlyaGusev/saiga_scored: https://huggingface.co/datasets/IlyaGusev/saiga_scored
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset mlabonne/open-perfectblend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
