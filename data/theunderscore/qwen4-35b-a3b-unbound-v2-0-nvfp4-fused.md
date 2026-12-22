# TheUnderscore/Qwen4-35B-A3B-Unbound-v2.0-NVFP4-fused

## Resumen

Qwen4-35B-A3B-Unbound-v2.0-NVFP4-fused es una recuantizacion en formato NVFP4 mixto del finetune nokeepai/Qwen4-35B-A3B-Unbound (revision v2.0), un modelo MoE multimodal de la familia Qwen4 con 35B de parametros totales y 3B activos. El autor, TheUnderscore, aplica nvidia-modelopt 0.48.0 para comprimir los pesos BF16 originales (113,6 GB) hasta 46,9 GB, manteniendo en BF16 la atencion, los embeddings, las normas, el lm_head y los expertos MTP, y cuantizando en FP8 la tabla n-gram (PLE/Engram).

El motivo principal de este empaquetado es la compatibilidad con el runtime ReVolta sobre GPUs SM70 (V100-16GB): fusiona gate_proj y up_proj de cada experto en un unico tensor NVFP4 con escala global compartida, lo que evita el fallback a TurboMind y permite encajar el modelo en 2x V100-16GB con TP=2 y KV en host. Es relevante porque demuestra que un MoE multimodal de 35B puede servirse en hardware Volta de 16 GB con contexto de 131.072 tokens, algo que vLLM estandar no soporta (requiere capability >= 89 para modelopt_mixed).

Se trata de un derivado de cuantizacion, no de un modelo nuevo: hereda las capacidades del finetune base y su licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con MTP y tabla n-gram PLE/Engram |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 131.072 tokens (max_model_len en la configuracion de ejemplo) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 per-tensor en tabla n-gram; BF16 en atencion, embeddings, normas, lm_head y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB), con hf_quant_config.json y quantization_config en config.json |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen4 con 35B de parametros totales y 3B activos, etiquetado como qwen4_moe e image-text-to-text. Incluye una tabla n-gram (PLE/Engram) de aproximadamente 20 GB del payload total, expertos MTP (multi-token prediction) para decodificacion especulativa y hyper-connections. El finetune Unbound v2.0 es una reconstruccion desde cero sobre Qwen/Qwen4-35B-A3B, orientada a eliminar restricciones de contenido (uncensored). No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

La cuantizacion se realizo con nvidia-modelopt 0.48.0 (NVFP4QTensor.quantize y FP8QTensor.quantize), en modo data-free basado en amax y con streaming por CPU, un experto cada vez. La innovacion clave es la fusion de gate_proj y up_proj en un unico tensor NVFP4 con escala global compartida (amax / (6 * 448)), requisito del camino skinny MoE SM70 de ReVolta: sin esta fusion, el runtime cae a TurboMind (+1,45 GiB/GPU) y no cabe en 2x16 GB. El esquema es byte a byte equivalente al usado por RadixArk/Venus en sus releases Qwen4-35B-A3B, con input_scale fijado a 1.0, expertos MTP en BF16 y tabla n-gram en FP8 E4M3 per-tensor. El pack incluye el script quantize-nvfp4-qwen4.py que reproduce la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables mediante reasoning_effort ("off", "low", "high").
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base Qwen4, sin benchmarks publicados en esta ficha).
- Decodificacion especulativa mediante MTP con num_speculative_tokens=3 y backend FLASH_ATTN_V100.
- Contexto largo de hasta 131.072 tokens con KV en host (host_store_gib=28 en la configuracion de ejemplo).
- Finetune uncensored: el autor indica que se eliminan restricciones de contenido del modelo original.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de inferencia en hardware Volta: despliegue de un MoE de 35B en 2x V100-16GB con TP=2, KV en host y tabla PLE en RAM, un escenario inviable con vLLM estandar por la restriccion de capability >= 89 para modelopt_mixed.
- Analisis de documentos largos con imagen: el contexto de 131.072 tokens permite procesar informes, contratos o expedientes con figuras adjuntas en una sola pasada, usando el pipeline image-text-to-text.
- Asistentes conversacionales sin filtros editoriales: el finetune Unbound esta orientado a casos donde se requiere menor censura, con parametros recomendados de temperatura 0.7, top_p 0.95, top_k 20 y min-p 0.05 en presets tipo SillyTavern.
- Generacion de codigo asistida con decodificacion especulativa: los expertos MTP con 3 tokens especulativos reducen la latencia en tareas de autocompletado y generacion de codigo en entornos con presupuesto de VRAM ajustado.
- Razonamiento multi-paso con esfuerzo configurable: con reasoning_effort="high" y max_tokens generoso se pueden resolver tareas de planificacion o analisis que requieren cadenas de razonamiento largas.
- Evaluacion comparativa de cuantizaciones: al ser numericamente intercambiable con los packs RadixArk del mismo peso base, sirve para comparar el impacto de la cuantizacion NVFP4 frente a BF16 en tareas de vision-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 46,9 GB en disco; con TP=2 y KV en host se ejecuta en 2x V100-16GB (32 GB de VRAM total). La tabla n-gram PLE (~20 GB) se fija en RAM del host.
- GPU recomendadas: V100-16GB (SM70, probado con ReVolta 0.3.0); GPUs con capability >= 89 (A100, H100, RTX 4090) podrian usar vLLM estandar con modelopt_mixed, aunque no se indica que se hayan probado.
- No cabe en una unica consumer GPU de 16 GB; requiere al menos dos V100-16GB o una GPU con >= 48 GB para el conjunto completo.
- Opciones de despliegue: ReVolta 0.3.0 es el unico runtime probado (vllm serve con tensor-parallel-size 2, gpu-memory-utilization 0.93, max-num-seqs 4, max-model-len 131072, dtype half, kv-cache-dtype float16, cpu-offload-gb 1, cpu-offload-params embed_tokens, kernel-config con long_context_kv en host, kv-transfer-config con OffloadingConnector y TieringOffloadingSpec, speculative-config con method mtp). vLLM estandar no puede cargar modelopt_mixed en SM70.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheUnderscore/Qwen4-35B-A3B-Unbound-v2.0-NVFP4-fused | 35B totales / 3B activos | 131.072 | NVFP4 + FP8 + BF16 mixto | Apache-2.0 | Hugging Face, 32 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound (v2.0) | 35B totales / 3B activos | no disponible | BF16 (113,6 GB) | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 con escalas gate/up independientes | Apache-2.0 | Hugging Face; falla en ReVolta por presupuesto KV (-0,34 GiB) |

La diferencia clave frente al pack NVFP4 upstream es la fusion de gate/up con escala compartida, que restaura el presupuesto KV de clase RadixArk (+1,18 GiB) y permite el despliegue en 2x V100-16GB. Frente al BF16 base, reduce el tamano de 113,6 GB a 46,9 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el finetune es uncensored, lo que puede aumentar la probabilidad de contenido sensible o inapropiado en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion NVFP4 de expertos puede introducir degradacion adicional no medida.
- Limitaciones de contexto o idioma: contexto maximo de 131.072 tokens segun la configuracion de ejemplo; idiomas soportados no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el caracter uncensored del finetune traslada al operador la responsabilidad sobre el contenido generado.
- Requiere ReVolta 0.3.0 en SM70; vLLM estandar no carga modelopt_mixed en esa arquitectura.
- El pack cuantiza especificamente la revision v2.0; cualquier revision posterior del finetune necesita recuantizacion.
- La tabla n-gram PLE (~20 GB) debe fijarse en RAM del host, lo que exige memoria del sistema suficiente ademas de la VRAM.
- El recuento de parametros del nombre (35B/3B) no esta verificado por la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-Unbound-v2.0-NVFP4-fused
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
