# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Abliterated es un checkpoint derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo de mezcla de expertos (MoE) con 95,2B parametros totales y 6,7B activos. Lo publica el usuario onemunanoyo en Hugging Face como un finetune de tipo "abliterated": una edicion de pesos que elimina selectivamente componentes de rechazo en la representacion interna, sin entrenamiento adicional.

El modelo conserva el formato nativo de Mistral: troncal en BF16 y expertos enrutados en MXFP4, distribuido en cuatro shards safetensors que suman 63,29 GB (58,94 GiB). Es multimodal (pipeline image-text-to-text), soporta 48 idiomas y expone una plantilla de chat Jinja con niveles de esfuerzo de razonamiento (`reasoning_effort` con valores low, high y max).

Su relevancia es doble: por un lado, permite experimentar con un MoE de gran tamano pero bajo coste de inferencia (solo 6,7B parametros activos); por otro, sirve como referencia de como se aplica una edicion de pesos abliterated sobre un checkpoint multimodal sin tocar el codificador de vision ni los expertos nativos. Es un checkpoint preview con 121 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de attention linear y atencion estandar, multimodal (image-text-to-text) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados; troncal en BF16; builds GGUF `BF16_MXFP4` y `MXFP4_MOE` en repo hermano |
| Idiomas soportados | 48: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (4 shards `consolidated-*.safetensors`), `params.json`, `tekken.json`, `chat_template.jinja` |
| Tamano del repo | 63,3 GB (63,29 GB / 58,94 GiB en shards) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 95,2B parametros totales y 6,7B activos por token. El checkpoint conserva el formato nativo de Mistral: troncal en BF16 y expertos enrutados en MXFP4 (512 expertos nativos, segun la model card). La model card menciona bloques 16 a 37 con matrices de salida de attention linear y proyecciones latentes de MoE, lo que confirma la presencia de capas de attention linear hibridas con atencion estandar. Tambien existe un cabezal MTP (`mtp_*`) para decodificacion especulativa o multi-token prediction, y un codificador de vision para la tarea image-text-to-text.

El proceso de "abliteration" es una edicion de pesos, no un entrenamiento: la model card indica explicitamente "Weight edit only. No training, fine-tuning, or distillation." Se modificaron 34 matrices (17 matrices de salida de attention linear y 17 proyecciones latentes de MoE) en los bloques 16 a 37, aunque el subconjunto exacto de bloques no se registro. Los tensores no tocados (codificador de vision, cabezal MTP y los 512 expertos enrutados MXFP4) se verificaron con SHA-256 con 0 bytes mutados. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno en 48 idiomas.
- Razonamiento con niveles de esfuerzo configurables via `reasoning_effort` (low, high, max; por defecto high) en la plantilla de chat.
- Comprension de imagenes y texto (pipeline image-text-to-text) gracias al codificador de vision conservado.
- Capacidades de codigo y matematicas: no documentadas explicitamente en la model card, pero esperables en un modelo de la familia Mistral 5.
- Tool calling / function calling: no documentado en la model card; la plantilla de chat Jinja sugiere compatibilidad con servidores estandar, pero no hay confirmacion explicita.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el cabezal MTP y los niveles de esfuerzo de razonamiento apuntan a ese uso.
- Multilingue: 48 idiomas con soporte declarado en la model card.
- Capacidad especial: checkpoint abliterated, es decir, con componentes de rechazo reducidos en la representacion interna.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo cubre 48 idiomas y admite conversacion multi-turno; su tamano activo de 6,7B permite servir varias sesiones concurrentes en una sola GPU de 80 GB.
- Generacion de codigo en pipelines de CI/CD: si se confirma tool calling, podria integrarse como generador de parches o revisiones; la model card no lo documenta, por lo que requiere validacion previa.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite extraer texto de capturas, describir diagramas o clasificar imagenes acompanadas de instrucciones.
- Razonamiento con presupuesto variable: usar `reasoning_effort=low` para consultas rapidas y `max` para tareas complejas, ajustando latencia y coste por peticion.
- Investigacion sobre abliteration: el checkpoint sirve como referencia reproducible de edicion de pesos sobre un MoE multimodal, con hashes SHA-256 por shard y manifiesto completo.
- Evaluacion de modelos MoE de gran tamano con pocos parametros activos: util para comparar tecnicas de cuantizacion MXFP4 y attention linear frente a transformers densos.
- Despliegue en servidores compatibles con Mistral: al conservar `consolidated-*.safetensors`, `params.json` y `tekken.json`, se puede sustituir el ID del modelo base por el de este checkpoint en las instrucciones oficiales de serving de Mistral 5 Nano.
- Fine-tuning posterior: al estar en BF16 con expertos MXFP4, es candidato a LoRA o QLoRA sobre el troncal, aunque la model card no lo documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un archivo `EVALUATION.md` con tablas completas, pero su contenido no se ha incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los shards suman 58,94 GiB en BF16+MXFP4; cargar el checkpoint completo requiere al menos ~60 GiB de VRAM o RAM mapeada, mas overhead de KV cache y activaciones.
- GPU recomendadas: H100 80 GB, A100 80 GB o MI300X para cargar el checkpoint completo en una sola GPU; con tensor parallelism se puede repartir entre 2x A100 40 GB o 2x RTX 4090 24 GB.
- Consumer GPU: no cabe completo en una RTX 4090 (24 GB). Los builds GGUF `MXFP4_MOE` del repo hermano podrian reducir el requisito, pero no hay cifras publicadas.
- Opciones de despliegue: vLLM (ruta de serving indicada en la model card, siguiendo las instrucciones oficiales de Mistral 5 Nano); llama.cpp y Ollama a traves de los builds GGUF del repo hermano; TGI no documentado.
- Latencia y throughput estimados: no disponibles. Los 6,7B parametros activos sugieren un coste por token muy inferior al de un modelo denso de 95B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Abliterated | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | HF, 121 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | HF |
| NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | HF |

No se dispone de datos de benchmarks para comparar rendimiento frente a alternativas. La diferencia principal frente al base es la edicion abliterated de 34 matrices en los bloques 16 a 37; frente a la variante GGUF, el formato de pesos (safetensors BF16+MXFP4 frente a GGUF `BF16_MXFP4` y `MXFP4_MOE`).

## Limitaciones y advertencias

- La abliteration reduce componentes de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o fuera de politica; requiere filtros adicionales en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en la informacion disponible.
- El subconjunto exacto de bloques editados (16 a 37) no se registro, lo que dificulta auditar el efecto de la edicion.
- El checkpoint es una preview del modelo base; la model card lo describe como "preview checkpoint", sin garantias de estabilidad.
- Licencia `mistral-5-ecosystem-open-weight-license`: las restricciones de uso comercial deben consultarse en `LICENSE.md`; no se detallan en la informacion proporcionada.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Tool calling y soporte de agentes no documentados explicitamente; deben validarse antes de usarlos en produccion.
- El codigo de la plantilla de chat y el servidor vLLM dependen de la version de Mistral 5 Nano; la model card no registra la version exacta de vLLM.
- El modelo base es de tipo image-text-to-text; los usos solo texto siguen funcionando, pero el coste de carga incluye el codificador de vision.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante GGUF: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Shard 1/4: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/consolidated-00001-of-00004.safetensors
- Shard 2/4: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/consolidated-00002-of-00004.safetensors
- Shard 3/4: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/consolidated-00003-of-00004.safetensors
- Shard 4/4: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/consolidated-00004-of-00004.safetensors
- Tokenizer: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/tekken.json
- Indice de shards: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/consolidated.safetensors.index.json
- Parametros: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/params.json
- Plantilla de chat: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/chat_template.jinja
- Checksums SHA-256: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/SHA256SUMS
- Manifiesto: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/MANIFEST.json
- Guia de uso: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/USAGE.md
- Evaluacion: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/EVALUATION.md
- Licencia: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated/blob/main/LICENSE.md
- Apoyo al autor: https://ko-fi.com/onemunanoyo
