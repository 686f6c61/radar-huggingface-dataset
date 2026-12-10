# shabonasar/qwen4-35b-a3b-w4a16-hadamard-mtp-ada

## Resumen

Qwen4-35B-A3B W4A16 Hadamard + MTP (for Ada / SM89) es una version cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario shabonasar. Se trata de un checkpoint de pesos optimizado para ejecutarse en la NVIDIA RTX 6000 Ada Generation (arquitectura SM89, 48 GB de VRAM) usando vLLM sin parches, con un unico comando `vllm serve`. El modelo base es un transformer MoE hibrido de Qwen con 40 capas decoder que combinan atencion lineal Gated DeltaNet y atencion dispersa QSA.

La cuantizacion emplea el formato `compressed-tensors` con esquema W4A16: los 256 expertos enrutados y el experto compartido se almacenan en INT4 simetrico con grupo 32, mientras que las proyecciones densas de atencion y GDN se guardan en INT8 por canal. Los pesos ocupan 23,2 GiB en GPU (20,8 GiB del modelo de lenguaje, 1,6 GiB de la capa MTP y 0,8 GiB del tower de vision) frente a unos 68 GiB en bf16. Incorpora rotacion Hadamard en `transform_config` y una tabla de embeddings n-gram en NVFP4 que vLLM mantiene en RAM del host.

El modelo es relevante porque demuestra un camino practico para servir un MoE de gran tamano con contexto muy largo (hasta 600.000 tokens configurados) en una unica GPU profesional de 48 GB, combinando decodificacion especulativa MTP, cache KV en NVFP4 y cuantizacion mixta. Esta calibrado principalmente para ruso e ingles, y el autor advierte que otros idiomas del modelo base no se calibraron ni midieron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas decoder con patron 3 Gated DeltaNet (atencion lineal) + 1 QSA (atencion dispersa con indexer top-k aprendido), hyper-connections, capa MTP y tower de vision |
| Parametros totales | 17.328.908.947 (segun safetensors del checkpoint publicado) |
| Parametros activos | 8 expertos enrutados de 256 por capa, mas un experto compartido (modelo base etiquetado A3B) |
| Longitud de contexto | Hasta 600.000 tokens en la configuracion de ejemplo (`--max-model-len 600000`) |
| Tipos de cuantizacion | W4A16: expertos INT4 simetrico grupo 32 (escala BF16 por grupo); proyecciones densas INT8 por canal; tabla n-gram en NVFP4; cache KV en NVFP4 (E2M1 con escala E4M3 por 16 valores); indexer KV en fp8; estado SSM en bf16 |
| Idiomas soportados | Ruso e ingles probados; multilingue como el modelo base (otros idiomas no calibrados ni medidos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`pack-quantized`), rotacion Hadamard en `transform_config`, tabla n-gram NVFP4 via `ple_embedding_dtype` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE hibrido con 40 capas decoder en un patron repetido de tres capas Gated DeltaNet (GDN, atencion lineal recurrente) y una capa de atencion dispersa QSA con indexer top-k aprendido: 30 capas GDN y 10 QSA. Cada capa incluye una mezcla de expertos con 256 expertos enrutados, 8 activos y uno compartido, ademas de hyper-connections. Una capa incorpora un embedding n-gram (PLE) mediante una tabla de 160 millones de filas (128 shards x 1.250.028 x 128) consultada por n-gramas hash de la entrada. Una capa MTP adicional actua como borrador especulativo.

Esta version cuantizada no reentrena el modelo: transforma los pesos del base. Los expertos (gate_proj, up_proj, down_proj) y el experto compartido pasan a INT4 simetrico con grupo 32 y escala BF16 por grupo; las proyecciones densas de atencion y GDN se almacenan en INT8 por canal. Se aplica rotacion Hadamard para reducir el error de cuantizacion. La calibracion usa aproximadamente mitad ruso y mitad ingles conversacional, tool calls y datos sinteticos, con datasets como Vikhrmodels/GrandMaster-PRO-MAX, IlyaGusev/saiga_scored, wikipedia, mlabonne/open-perfectblend y NousResearch/hermes-function-calling-v1. La capa MTP corresponde a la actualizacion de pesos del 2026-12-07 de Qwen ("Update MTP weights (1207)").

## Capacidades

- Generacion de texto y razonamiento conversacional en ruso e ingles, con modo thinking controlable mediante `reasoning_effort` (desactivado por defecto).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), gracias al tower de vision incluido en el checkpoint (0,8 GiB).
- Tool calling y function calling: el autor configura `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en el comando de servicio.
- Razonamiento multi-paso y uso como agente, con parser de razonamiento `qwen4`.
- Decodificacion especulativa mediante la capa MTP integrada (k=2 recomendado).
- Contexto muy largo (hasta 600.000 tokens configurados) con prefix caching activado por defecto.
- Capacidades multilingues heredadas del modelo base, aunque solo ruso e ingles estan calibrados y medidos.

## Casos de uso

- Atencion al cliente automatizada en ruso e ingles: el modelo mantiene conversaciones multi-turno con contexto de hasta 600.000 tokens, adecuado para historiales largos o documentacion de soporte adjunta.
- Generacion de codigo en produccion: soporta tool calling y parser qwen4, por lo que puede integrarse en pipelines que invocan funciones o APIs, con decodificacion especulativa MTP que acelera entre un 13% y un 23% en codigo, JSON y matematicas.
- Agentes multi-paso con acceso a herramientas: la combinacion de `--enable-auto-tool-choice`, parser de razonamiento y contexto largo permite construir flujos de agente que consultan servicios externos y razonan sobre resultados.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o paginas escaneadas junto con texto.
- Analisis de repositorios o bases de codigo extensas: el contexto de 600.000 tokens y el prefix caching permiten cargar grandes fragmentos de codigo y mantener coherencia entre consultas sucesivas.
- Despliegue en infraestructura de una sola GPU: orientado a estaciones con RTX 6000 Ada (48 GB) donde se necesita servir un MoE grande sin cluster, con 23,2 GiB de pesos en GPU y la tabla n-gram en RAM del host (unos 12 GB por instancia).
- Traduccion y asistencia bilingue ruso-ingles: la calibracion cubre ambos idiomas en chat, Wikipedia y tool calls, lo que lo hace apto para tareas de traduccion y redaccion asistida en ese par.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por el autor son relativos a la configuracion de inferencia: el cache KV en NVFP4 cuesta aproximadamente un 7% de velocidad de prefill frente a fp8 sin impacto medible en perplejidad; con `--max-num-batched-tokens 4607` el prefill de 100k alcanza unos 12k tokens/s frente a unos 8k con 2175; y el MTP con k=2 es entre un 13% y un 23% mas rapido que k=1 en codigo, JSON y matematicas para una peticion, aunque con 8 peticiones paralelas en prosa es aproximadamente un 10% mas lento que k=1.

## Requisitos de hardware

- VRAM estimada: 23,2 GiB de pesos en GPU (20,8 GiB modelo de lenguaje, 1,6 GiB MTP, 0,8 GiB vision) mas cache KV; el autor usa `--gpu-memory-utilization 0.90` sobre 48 GB.
- GPU objetivo: NVIDIA RTX 6000 Ada Generation (SM89, 48 GB). El checkpoint esta optimizado especificamente para SM89.
- RAM del host: unos 12 GB libres por instancia de vLLM para la tabla n-gram en NVFP4 (10,7 GiB; 41 GiB en bf16).
- Cabe en GPU consumer: no se indica compatibilidad con GPUs consumer; el autor lo orienta a SM89 profesional de 48 GB y no documenta otros perfiles.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (vLLM `0.1.dev26393+gf247de72b`, FlashInfer 0.7.6, CUDA 13). No se mencionan llama.cpp, Ollama ni TGI.
- Flags recomendados: `--kv-cache-dtype nvfp4`, `--attention-config '{"indexer_kv_dtype":"fp8"}'`, `--mamba-ssm-cache-dtype bfloat16`, `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`, `--max-num-seqs 8`.
- Advertencia del autor: no usar `--moe-backend humming` ni `--linear-backend humming`, ya que en SM89 la ruta de activaciones INT8 resulto aproximadamente 2 veces mas lenta en decode para este modelo.
- Latencia y throughput: solo se documentan los datos relativos de prefill y MTP citados en la seccion anterior; no hay cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shabonasar/qwen4-35b-a3b-w4a16-hadamard-mtp-ada | 17.328.908.947 (checkpoint) | hasta 600.000 tokens | W4A16, INT8 denso, NVFP4 n-gram y KV | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | bf16 (unos 68 GiB) | Apache 2.0 (heredada) | Hugging Face |
| Alternativas de mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Calibracion limitada a ruso e ingles: otros idiomas del modelo base no se calibraron ni midieron, por lo que su calidad en esos idiomas es incierta.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad factual.
- La cuantizacion INT4 de expertos y INT8 de proyecciones densas puede degradar la calidad respecto al bf16; el autor solo reporta que el cache KV NVFP4 no tiene impacto medible en perplejidad, no la cuantizacion de pesos.
- Dependencia estricta de vLLM con soporte Qwen4 y de la imagen concreta probada; otras herramientas de inferencia no estan soportadas segun la model card.
- Requiere `--trust-remote-code` y consume unos 12 GB de RAM del host por instancia para la tabla n-gram.
- El checkpoint esta optimizado para SM89 (RTX 6000 Ada); el rendimiento en otras arquitecturas de GPU no esta documentado y los flags recomendados pueden no ser optimos.
- El modo thinking esta desactivado por defecto; el comportamiento con razonamiento activado no se detalla en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, cuyos terminos adicionales no se detallan en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shabonasar/qwen4-35b-a3b-w4a16-hadamard-mtp-ada
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen Docker de vLLM: https://hub.docker.com/r/vllm/vllm-openai/tags?name=qwen4
- Commit de vLLM probado: https://github.com/vllm-project/vllm/commit/f247de72ba79b767ef778ec3b8ae042f77f56c13
- Dataset Vikhrmodels/GrandMaster-PRO-MAX: https://huggingface.co/datasets/Vikhrmodels/GrandMaster-PRO-MAX
- Dataset IlyaGusev/saiga_scored: https://huggingface.co/datasets/IlyaGusev/saiga_scored
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset mlabonne/open-perfectblend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
