# wasifb/ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16

## Resumen

ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16 es una cuantizacion comunitaria (no oficial) de bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen/Qwen4-35B-A3B orientado a reducir la longitud del razonamiento ("thinking") manteniendo la calidad. La publica el usuario wasifb y utiliza AutoRound de Intel para cuantizar los expertos enrutados a INT4 (W4A16) y las proyecciones DeltaNet y de atencion a INT8.

El objetivo es servir este modelo MoE de 35B parametros totales y 3B activos en una unica GPU de 24 GB (RTX 3090) mediante vLLM, con contexto de 64K, usando offload a disco de la tabla n-gram FP8 (20,5 GB). El repositorio ocupa 43,0 GB en disco, de los cuales 22,5 GB corresponden a pesos INT4/INT8/BF16 y 20,5 GB a la tabla PLE.

El checkpoint es apache-2.0 y esta pensado exclusivamente para vLLM: Transformers no puede cargar la tabla n-gram FP8. Portar a INT8 solo las 130 proyecciones DeltaNet/atencion corrige la deriva observada en builds previos con proyecciones INT4, que multiplicaban por dos los episodios de "narracion del plan" en flujos agenticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (DeltaNet hibrido + atencion + MTP), 40 bloques decodificadores |
| Parametros totales | 35B (256 expertos enrutados, top-8; 3B activos) |
| Parametros activos | 3B |
| Longitud de contexto | 65.536 tokens en una RTX 3090; 131.072 con dos RTX 3090 en tensor parallel 2 |
| Tipos de cuantizacion | Expertos enrutados INT4 (grupo 128, simetrico, AutoRound); proyecciones DeltaNet y atencion INT8 (grupo 128, round-to-nearest); MTP INT4; tabla n-gram FP8 E4M3; resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (packing `auto_gptq`), 5 shards principales + `model_extra_tensors` + 128 shards `model-fp8-ple-*` |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un Mixture of Experts con 256 expertos enrutados (top-8) y 3B de parametros activos, que combina capas DeltaNet con atencion y un modulo de decodificacion especulativa MTP (multi-token prediction). Sobre esa base, BottleCap AI publica ThinkingCap, un fine-tune centrado en reducir el volumen de tokens de razonamiento sin degradar calidad; no se detalla en la informacion disponible la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion AutoRound se aplica a los 40 bloques del decodificador con 200 iteraciones sobre 512 muestras de 2.048 tokens de `NeelNanda/pile-10k`. Las 130 proyecciones DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj` en 30 capas) y de atencion (q/k/v/o en 10 capas) se sustituyen a posteriori por copias INT8 obtenidas por redondeo simple desde los pesos BF16 del modelo base, con un error relativo medido de 0,9 % mediano y 1,5 % maximo. Los expertos compartidos, routers, hiperconexiones, indexador de atencion dispersa, LM head, embeddings y torre de vision permanecen en BF16. La tabla n-gram PLE en FP8 E4M3 se copia sin modificar de Qwen/Qwen4-35B-A3B-FP8 (revision `4d35041f`), ya que la tabla BF16 de ThinkingCap es identica byte a byte a la de Qwen.

## Capacidades

- Generacion de texto en modalidad conversacional y de razonamiento extendido.
- Modo "thinking" configurable (`reasoning_effort=xhigh` recomendado por BottleCap AI).
- Soporte de tool calling y function calling nativo (parser `qwen4`, `--enable-auto-tool-choice`).
- Razonamiento multi-paso para agentes y flujos encadenados.
- Capacidad multimodal en el modelo base (torre de vision presente en el checkpoint), aunque la configuracion recomendada desactiva imagen y video con `--limit-mm-per-prompt '{"image":0,"video":0}'`.
- Decodificacion especulativa MTP disponible en el checkpoint, aunque no cabe en una unica GPU de 24 GB con este build.

## Casos de uso

- Atencion al cliente automatizada: con 64K de contexto y modo thinking reducido, ThinkingCap resulta adecuado para conversaciones multi-turno largas donde se quiere razonamiento breve y respuestas rapidas.
- Agentes de codigo en produccion: el comportamiento agentico con tool calling es el objetivo principal de la cuantizacion; el build con proyecciones INT8 evita la "narracion del plan" observada en INT4, reduciendo episodios problematicos de 8/30 a 1/30 en el test de replay del autor.
- Despliegue en una unica RTX 3090: investigacion y prototipado local de un MoE de 35B activando solo 3B por token, con offload de la tabla n-gram a SSD para no gastar VRAM.
- Automatizacion de tareas con function calling: apropiado para pipelines de agentes que necesiten invocar APIs o herramientas en produccion interna.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia para estudios sobre AutoRound, proyecciones INT4 vs INT8 y offload de tablas PLE en entornos academicos.
- Razonamiento con contexto largo en investigacion: ventana de 131K con dos RTX 3090 en tensor parallel 2 para analisis de documentos extensos o repositorios.
- Asistente de analisis de codigo con flujos reflexivos: el fine-tune busca reducir tokens de "thinking", lo que reduce coste en escenarios donde el modelo razona antes de responder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card del autor incluye comprobaciones funcionales y de calidad, pero no metricas estandar (MMLU, HumanEval, GSM8K). Si se reportan datos de throughput indirectos: un build de Qwen4-35B-A3B con la misma forma de tensores (proyecciones INT8) decodifico a 109,7 tok/s en una RTX 3090 sin MTP, frente a 120,0 tok/s del build con proyecciones INT4. El autor indica que no midio la velocidad de este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada: sirve en una sola GPU de 24 GB (RTX 3090) con 64K de contexto, KV cache en FP8 y offload a disco de la tabla n-gram (20,5 GB). Los pesos activos son 22,5 GB en disco.
- MTP no cabe en una 24 GB: el repack del drafter agota memoria al cargar; servir sin `--speculative-config`.
- Escalado a dos RTX 3090 en tensor parallel 2: soporta 131.072 tokens de contexto, con KV en FP8 y sin MTP.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, `sha256:63a160daa7b2…`); no requiere `--trust-remote-code`. Transformers no puede cargar la tabla n-gram FP8.
- Variables y flags criticos: `--engram-config.disk_offload true`, `--no-enable-extensible-kv-cache`, `--kv-cache-dtype fp8`, `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. No usar `--no-async-scheduling` (coste reportado del 24 % en decodificacion).
- Latencia y throughput: no medidos en este build. Como referencia del autor, un build hermano con la misma forma de tensores rindio a 109,7 tok/s en una RTX 3090.
- Almacenamiento: los 43,0 GB de pesos deben residir en SSD por el offload de la tabla n-gram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16 (este) | 35B totales / 3B activos | 64K (1x RTX 3090) o 131K (2x) | Apache 2.0 | Proyecciones INT8, tabla n-gram FP8 con offload |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B (base BF16) | 35B / 3B | no disponible | Apache 2.0 | Modelo de referencia sin cuantizar |
| wasifb/Qwen4-35B-A3B-AutoRound-W4A16 | 35B / 3B | no disponible | Apache 2.0 | Proyecciones INT4; 120,0 tok/s en RTX 3090 reportado |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B | no disponible | Apache 2.0 | Version oficial FP8 de Qwen; fuente de la tabla n-gram |

## Limitaciones y advertencias

- Cuantizacion comunitaria no oficial: los resultados del modelo base pueden degradarse frente al BF16.
- El MTP no entra en una RTX 3090; hay que servir sin decodificacion especulativa.
- Transformers no soporta este checkpoint por la tabla n-gram FP8; el despliegue es exclusivo de vLLM con la imagen Qwen4.
- El offload de la tabla n-gram (20,5 GB) a disco introduce dependencia de IO; sin SSD puede degradar latencia.
- Configuracion multimodal desactivada por defecto en el ejemplo del autor (`image:0`, `video:0`).
- No hay datos de benchmarks estandar publicados que permitan validar la calidad frente a BF16 o frente a Qwen4-35B-A3B.
- No se especifican idiomas soportados oficialmente en la model card.
- Aunque la licencia es Apache 2.0, el modelo base puede heredar restricciones adicionales del Qwen4-35B-A3B original; verificar antes de uso comercial.
- Riesgo de alucinacion propio de modelos de 3B activos en flujos agenticos, especialmente si se configura con tool calling en dominios criticos.
- La cuantizacion INT8 de proyecciones es round-to-nearest (no AutoRound), con error relativo medido de hasta 1,5 %.

## Enlaces

- Hugging Face: https://huggingface.co/wasifb/ThinkingCap-Qwen4-35B-A3B-AutoRound-W4A16
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-FP8 (fuente de la tabla n-gram): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Build hermano con proyecciones INT4: https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16
- AutoRound (Intel): https://github.com/intel/auto-round
- Licencia: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B/blob/main/LICENSE
