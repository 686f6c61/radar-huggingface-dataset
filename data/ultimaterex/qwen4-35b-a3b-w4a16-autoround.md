# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound es una cuantizacion INT4 del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma el usuario independiente ultimaterex y su objetivo es concreto: hacer que un modelo MoE de 35B parametros totales con 3B activos quepa y funcione en una unica GPU de 24 GB, en concreto una RTX 3090, manteniendo decodificacion especulativa mediante MTP (multi-token prediction).

El resultado son 19,7 GiB de pesos en la GPU y un rendimiento medido de aproximadamente 180 tok/s en decodificacion con MTP=1 y una tasa de aceptacion del borrador del 82%, con un prefill de 4,4K a 7,2K tok/s segun la longitud del prompt. La perplexity sobre 32K tokens de documentacion y codigo es de 3,5142, solo un 1,4% peor que la variante de referencia que necesita dos GPUs de 24 GB, y un 4,4% mejor que un redondeo a vecino mas cercano con el mismo layout.

Es relevante porque demuestra que tecnicas de cuantizacion post-entrenamiento (AutoRound con W4A16, grupo 128, simetrico) combinadas con parches de inferencia especificos permiten desplegar arquitecturas MoE modernas en hardware de consumo. El modelo es solo texto: el vision tower esta incluido pero no se ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion, proyecciones DeltaNet y QSA indexer |
| Parametros totales | 6.440.814.743 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (aproximado, segun nombre del modelo base; no disponible el dato exacto) |
| Longitud de contexto | 32K tokens (pool KV de 34.8K tokens en la configuracion de referencia) |
| Tipos de cuantizacion | INT4 W4A16, grupo 128, simetrico, AutoRound 200 iteraciones; routers, gates, DeltaNet a/b, QSA indexer, hyper-connections, shared experts y norms en BF16; tabla N-gram en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con expertos enrutados, atencion estandar, proyecciones DeltaNet y un indexer QSA (query-sparse attention). Incluye ademas una tabla N-gram (PLE/Engram) de 41 GB en BF16 en el modelo original, que esta cuantizacion conserva en los bytes FP8 propios de Qwen y mantiene en NVMe mediante `--engram-config.disk_offload` de vLLM. Dispone de una capa MTP (multi-token prediction) para decodificacion especulativa.

La cuantizacion AutoRound se aplica a expertos enrutados, atencion y proyecciones DeltaNet en INT4 con grupo 128 y simetria, calibrada con 128 muestras de 2048 tokens y 200 iteraciones. Los componentes sensibles (routers, gates, DeltaNet a/b, QSA indexer, hyper-connections, shared experts y normalizaciones) se mantienen en BF16. La capa MTP toma sus expertos INT4 de la variante Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE. Los scripts de cuantizacion (`quantize_qwen4.py` y `splice.py`) estan incluidos en el repositorio; el primero sirve la tabla N-gram de 41 GB desde un mmap en CPU durante la calibracion.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto en modo chat y completado, con pipeline `text-generation`.
- Razonamiento multi-paso y decodificacion especulativa mediante la capa MTP, que acelera la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision: el tower de vision esta incluido en el repositorio pero el autor indica que no se ha probado.
- Capacidad especial: indexer QSA (query-sparse attention) y tabla N-gram PLE/Engram con offload a disco.

## Casos de uso

- Despliegue en estacion de trabajo con una sola RTX 3090: el modelo permite servir una API compatible con OpenAI en el puerto 8017 mediante vLLM, con 19,7 GiB de pesos en GPU y el resto de la tabla N-gram en NVMe, lo que encaja en entornos de desarrollo con una unica tarjeta de 24 GB.
- Prototipado de asistentes conversacionales de contexto largo: con 32K tokens de ventana y un pool KV de 34.8K, se pueden mantener conversaciones multi-turno con documentos extensos sin truncar.
- Generacion de codigo en local: el modelo se ha evaluado en perplexity sobre documentacion y codigo (3,5142), lo que lo hace adecuado para autocompletado y generacion en pipelines de desarrollo sin enviar datos a la nube.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts de AutoRound y un parche de vLLM (`mtp-meta-init.patch`), util para investigadores que quieran reproducir o adaptar el proceso a otros modelos MoE.
- Servicio de inferencia de bajo coste: con ~180 tok/s en decodificacion y 4,4K-7,2K tok/s de prefill, sirve para aplicaciones interactivas donde el coste por GPU es critico.
- Investigacion sobre decodificacion especulativa: la configuracion MTP con 82% de aceptacion del borrador sirve como banco de pruebas para estudiar el equilibrio entre velocidad y calidad en GPUs de consumo.
- Procesamiento por lotes de documentos: el prefill de hasta 7,2K tok/s permite procesar lotes de prompts de 2K-28K tokens en una sola GPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Decodificacion (MTP=1) | ~180 tok/s, 82% de aceptacion del borrador |
| Decodificacion sin MTP | ~129 tok/s |
| Prefill | 4,4K-7,2K tok/s (prompts de 2K-28K) |
| Contexto | 32K (pool KV de 34.8K tokens) |
| Perplexity (32K tokens docs+codigo) | 3,5142 |

Comparativa de perplexity entre checkpoints:

| Checkpoint | GPUs | PPL |
|---|---|---|
| Tech2wild W4A16 (BF16 attention, g32) | 2x 24 GB | 3,4645 |
| Este modelo | 1x 24 GB | 3,5142 (+1,4%) |
| Mismo layout, round-to-nearest | 1x 24 GB | 3,6172 (+4,4%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GiB de pesos en GPU; el resto de la tabla N-gram (FP8) se sirve desde NVMe.
- GPU probada: 1x RTX 3090 (24 GB). Requiere Ampere o posterior.
- Turing (por ejemplo, 2080 Ti) no funciona: Marlin MoE necesita FP16 en esa arquitectura y el QSA de Qwen4 necesita BF16.
- Despliegue: vLLM con la imagen Docker `vllm/vllm-openai:qwen4` (soporte upstream en vllm-project/vllm#71659, aun no fusionado). Requiere Docker con runtime NVIDIA.
- Variables y flags clave: `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128`, `--kv-cache-memory 1300000000` en lugar de `--gpu-memory-utilization`, y el parche `vllm-patch/mtp.py` para evitar OOM en la inicializacion del borrador MTP.
- Latencia y throughput: ~180 tok/s de decodificacion con MTP y 4,4K-7,2K tok/s de prefill en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | GPUs | Licencia |
|---|---|---|---|---|---|
| Este modelo (ultimaterex) | 35B-A3B (6.44B en safetensors) | 32K | W4A16 AutoRound | 1x 24 GB | Apache 2.0 |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 35B-A3B | 32K | W4A16 (BF16 attention, g32) | 2x 24 GB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 | no disponible | Apache 2.0 |

No se dispone de datos de benchmarks estandar para comparar rendimiento mas alla de la perplexity indicada.

## Limitaciones y advertencias

- Solo texto: el tower de vision esta incluido pero no se ha probado.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- La cuantizacion INT4 introduce una perdida de calidad medible (+1,4% de perplexity frente a la variante de referencia de dos GPUs).
- Requiere una imagen Docker dia-0 de vLLM y un parche no oficial; el soporte upstream (#71659) no esta fusionado, lo que supone riesgo de mantenimiento.
- No funciona en GPUs Turing; requiere Ampere o posterior.
- La tabla N-gram se sirve desde NVMe, lo que introduce dependencia de almacenamiento y puede afectar a la latencia en el primer acceso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de sesgo publicadas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los scripts de terceros deben revisarse por separado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante de referencia: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- PR de soporte vLLM: https://github.com/vllm-project/vllm/pull/71659
