# wasifb/Qwen4-35B-A3B-AutoRound-W4A16

## Resumen

Qwen4-35B-A3B-AutoRound-W4A16 es una cuantizacion INT4 weight-only del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario wasifb bajo licencia Apache 2.0. Se ha generado con AutoRound de Intel y esta disenada para servir el modelo en una unica GPU de 24 GB mediante vLLM, en concreto una RTX 3090. El modelo base es un transformer MoE de Qwen con 256 expertos enrutados y top-8, atencion hibrida con DeltaNet y una tabla de embeddings n-gram (PLE) de aproximadamente 20.000 millones de parametros.

La particularidad tecnica de esta ficha es la gestion de la tabla n-gram: se mantiene en FP8 E4M3 (copia sin modificar de Qwen/Qwen4-35B-A3B-FP8) y vLLM la lee desde NVMe bajo demanda mediante `--engram-config.disk_offload`, de modo que nunca ocupa VRAM. Los pesos que si residen en la GPU son unos 19 GiB en INT4/BF16, lo que permite ejecutar un modelo de 22.473.119.600 parametros reales en hardware de consumo.

El repositorio incluye ademas la capa MTP (multi-token prediction) actualizada por Qwen el 2026-12-07, que mejora la decodificacion especulativa. Con 368 descargas y creado el 2026-12-04, es un artefacto reciente orientado a despliegue practico en vLLM, no a entrenamiento ni a carga con Transformers (que no puede leer la tabla FP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion dispersa), 40 bloques decoder, 256 expertos enrutados top-8, shared experts, hyper-connections, capa MTP |
| Parametros totales | 22.473.119.600 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, segun nomenclatura del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 175.296 tokens sin MTP; 86.592 tokens con MTP y 1 token de borrador en una RTX 3090 |
| Tipos de cuantizacion | INT4 weight-only (W4A16), grupo 128, simetrico, AutoRound-tuned; tabla PLE en FP8 E4M3; modulos sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards INT4/BF16 + shards FP8 de la tabla PLE) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 bloques decoder. Cada bloque combina atencion con DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a/b`), atencion dispersa con indexer, 256 expertos enrutados con top-8 y expertos compartidos, ademas de hyper-connections. Incluye una capa MTP para decodificacion especulativa y una tabla de embeddings n-gram (PLE) de unos 20.000 millones de parametros, distribuida en 128 shards.

La cuantizacion AutoRound se aplico sobre los expertos enrutados, las proyecciones de atencion q/k/v/o y las proyecciones DeltaNet, con 200 iteraciones y 512 muestras de 2048 tokens de NeelNanda/pile-10k, empaquetado `auto_round:auto_gptq`. La capa MTP se cuantizo con round-to-nearest (AutoRound no la ajusta). Permanecen en BF16 los expertos compartidos, routers, hyper-connections, `in_proj_a/b` de DeltaNet, el indexer de atencion dispersa, proyecciones PLE, `fc_*` y normas del MTP, LM head, embeddings y el vision tower. La tabla PLE es la copia FP8 de Qwen (revision `4d35041f`), senalada como FP8 mediante `text_config.ple_embedding_dtype = "float8_e4m3fn"`. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre etapas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (desactivable mediante el reasoning parser de vLLM).
- Generacion de codigo: el autor mide throughput con prompts de quicksort y de ensayo.
- Tool calling y function calling: soportado con `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Razonamiento multi-paso y agentes: el parser de razonamiento `qwen4` y la capa MTP facilitan flujos iterativos.
- Capacidades multimodales: el repositorio incluye vision tower en BF16, aunque el ejemplo de servicio limita imagen y video a 0; la informacion no detalla el alcance real de vision.
- Decodificacion especulativa con MTP: aceptacion media de 2,38 a 2,98 tokens segun el numero de borradores.
- Capacidades multilingues: no disponible.
- Contexto largo: hasta 175.296 tokens sin MTP.

## Casos de uso

- Asistente de codigo en estacion de trabajo: con una RTX 3090 de 24 GB y vLLM se obtienen entre 200 y 284 tokens/s en decodificacion, suficiente para autocompletado y refactorizacion interactiva en local.
- Atencion al cliente con contexto largo: la ventana de 86.592 tokens con MTP permite mantener historiales extensos y documentacion de producto en una sola GPU de consumo.
- Agentes con tool calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrar el modelo en pipelines de agentes que invocan APIs y ejecutan pasos encadenados.
- Procesamiento de documentos extensos: la ventana de 175.296 tokens sin MTP sirve para resumir contratos, informes o expedientes completos sin trocear.
- Despliegue en infraestructura de bajo coste: el offload de la tabla PLE a NVMe evita comprar GPUs de 80 GB; basta una RTX 3090 con SSD.
- Generacion de codigo en CI/CD: el throughput medido (hasta 283,9 tokens/s con 4 borradores en prompts de codigo) permite tareas de revision automatica y generacion de tests en pipelines.
- Prototipado de investigacion: al ser Apache 2.0 y caber en hardware de consumo, es util para experimentar con arquitecturas MoE hibridas sin clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta mediciones de decodificacion en una RTX 3090 (390 W, FP8 KV, thinking off):

| Borradores MTP | MTP anterior (ensayo / codigo, tok/s) | MTP actualizado (ensayo / codigo, tok/s) | Longitud media de aceptacion |
|---|---|---|---|
| 2 | 200,8 / 239,9 | 210,8 / 258,3 | 2,38 |
| 3 | 179 / 214 | 204,6 / 281,3 | 2,84 |
| 4 | 165 / 206 | 197,9 / 283,9 | 2,98 |

## Requisitos de hardware

- VRAM estimada: unos 19 GiB de pesos en GPU; con KV cache FP8 y contexto de 86.592 tokens cabe en 24 GB con `--gpu-memory-utilization 0.95`.
- La tabla PLE de 20,5 GB se lee desde NVMe mediante `--engram-config.disk_offload`; se recomienda SSD por la latencia de lectura.
- GPU probada: una RTX 3090 (Ampere sm_86, 24 GB, 390 W).
- GPU recomendadas: RTX 3090 como minimo validado; otras GPUs de 24 GB o mas podrian funcionar, pero no estan verificadas en la informacion disponible.
- Consumer GPU: si, en RTX 3090; no hay datos para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente vLLM con imagen `vllm/vllm-openai:qwen4` (build de vllm-project/vllm#71659). Transformers no puede cargar la tabla FP8.
- Latencia y throughput: 210,8 a 283,9 tokens/s de decodificacion segun prompt y numero de borradores MTP.
- Ajustes relevantes: `--no-enable-extensible-kv-cache` aporta 41-120 % mas contexto a igual velocidad; `--no-async-scheduling` cuesta un 24 % de decodificacion; sin MTP se puede usar `--max-model-len 175296`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AutoRound-W4A16 (este) | 22,47B reales | 175.296 sin MTP | INT4 W4A16 + PLE FP8 | Apache 2.0 | vLLM en 24 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | BF16 | Apache 2.0 | Requiere mas VRAM; no disponible el dato exacto |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B nominal | no disponible | FP8 | Apache 2.0 | vLLM; fuente de la tabla PLE |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con vLLM (imagen Qwen4); Transformers no puede leer la tabla PLE en FP8.
- El rendimiento depende de que los archivos de la tabla PLE esten en un SSD; en HDD la latencia de lectura penalizara la inferencia.
- La cuantizacion INT4 puede degradar calidad frente al modelo base; no hay benchmarks publicados que cuantifiquen la perdida.
- La capa MTP se cuantizo con round-to-nearest, no con AutoRound, por lo que su precision puede ser inferior a la del resto.
- El repositorio incluye claves duplicadas `mtp.layers.40.*` en `extra_config` como workaround de vLLM; cambios de version pueden romper la carga.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados no documentados; no se garantiza calidad fuera de los idiomas del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El vision tower esta presente pero el ejemplo de servicio lo desactiva; su funcionamiento no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Revision MTP anterior: https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16/tree/5c860bf013e71e72589f3e2eae02185d07730119
- AutoRound: https://github.com/intel/auto-round
- PR de vLLM: https://github.com/vllm-project/vllm/pull/71659
