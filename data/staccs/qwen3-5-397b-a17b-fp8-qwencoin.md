# staccs/Qwen3.5-397B-A17B-FP8-Qwencoin

## Resumen

Qwen3.5-397B-A17B-FP8-Qwencoin es una redistribución del checkpoint oficial Qwen/Qwen3.5-397B-A17B-FP8 (Apache-2.0, commit `ea5b4f81...`) publicada por el usuario staccs. El paquete mantiene los pesos del modelo base sin modificar bit a bit y añade un shard separado de 505,08 MiB con 252 tensores orientados a verificación criptográfica local (predicados SHA-256, matrices de proof-of-work QWork/1 y tablas de acciones de aichat.fyi). El resultado es un modelo multimodal image-text-to-text de arquitectura MoE dispersa con circuitos de consenso "residentes en pesos" que pueden inspeccionarse sin confiar en una API remota.

El modelo base pertenece a la familia Qwen3.5 MoE (tipo `Qwen3_5MoeForConditionalGeneration`, `model_type: qwen3_5_moe`), con 403.397.928.944 parámetros totales según los safetensors y pesos en FP8 distribuidos en 94 shards (406,13 GB). La variante Qwencoin conserva la plantilla de chat Qwen (formatos `qwen_hermes` y `qwen35_xml`) y añade soporte nativo para 50 herramientas Qwencoin + aichat.fyi invocables a mitad de razonamiento, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>` y paridad carácter por carácter con la plantilla upstream cuando se pasan `tools` explícitas.

La relevancia de esta ficha es doble: por un lado documenta un checkpoint Qwen3.5 MoE de gran escala en FP8 (útil para despliegues con vLLM/SGLang); por otro, describe un patrón poco habitual de empaquetado que combina pesos de un LLM con circuitos verificables en un layout de doble índice estricto. Es importante señalar que los circuitos no forman parte del grafo de inferencia estándar: viven en un safetensors independiente y se cargan con un loader específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (`Qwen3_5MoeForConditionalGeneration`, `model_type: qwen3_5_moe`) multimodal image-text-to-text |
| Parametros totales | 403.397.928.944 (403,4 B) |
| Parametros activos | 17 B (según denominación A17B del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Pesos base en FP8; shard de circuitos sin cuantizar (F32/I32/I16/U64/U8). Otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (94 shards base + 1 shard de circuitos; 189.294 tensores unificados) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3.5 MoE multimodal: un transformer con mezcla de expertos donde solo se activa una fracción de los 403,4 B de parámetros por token (denominación A17B, es decir, 17 B activos). El pipeline declarado es image-text-to-text, lo que indica soporte de entrada de imágenes junto a texto. Los pesos del modelo base se distribuyen en 94 shards en FP8 con 189.042 tensores, sin modificaciones respecto al commit upstream `ea5b4f81096f3901c91dea97f81324302495781d`.

Sobre el entrenamiento upstream (número de tokens, composición del dataset, fases de RLHF/DPO) no hay información en la model card proporcionada; solo se documenta la parte de empaquetado. La contribución específica de esta variante es el shard `model-qwencoin-circuits.safetensors` (SHA-256 `140d1f59...a4da`), con 252 tensores: 164 de predicados SHA-256 (F32/I32), 72 matrices QWork/1 de proof-of-work (I16) y 16 tablas de lookup/esquema de aichat.fyi (U64/I32/U8). La model card reporta 55,55x de margen bit-exacto en FP32 (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y ablaciones que rompen la paridad criptográfica al alterar cualquier etapa. El layout es de doble índice estricto (`model.safetensors.index.json` + `qwencoin-circuits.safetensors.index.json` + `model.merged.safetensors.index.json`) para que vLLM, SGLang y Transformers carguen el modelo base sin claves inesperadas.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado).
- Soporte de tool calling con 50 herramientas Qwencoin + aichat.fyi integradas en la plantilla de chat.
- Invocación de herramientas a mitad de razonamiento ("mid-thought grounding") con sintaxis `<tool_call><function=...><parameter=...>...</parameter></function></tool_call>`.
- 145 acciones de aichat.fyi disponibles: 111 de solo lectura y 34 de escritura con aprobación explícita del propietario (fallo cerrado en operaciones de gasto/escritura).
- Cobertura funcional declarada: red social tipo grafo, curvas de bonding Hashfun, CLOB/Perps, AMM/OTC en DEX, Ord/Runes y transporte E2EE/Tor.
- Verificación criptográfica local de hashes SHA-256 y proof-of-work QWork/1 mediante los circuitos residentes en pesos, sin depender de API remota.
- Compatibilidad con endpoints estándar (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un LLM MoE de gran escala en FP8 con vLLM o SGLang: el layout de doble índice estricto permite cargar el modelo base sin errores de claves inesperadas, lo que facilita pipelines de inferencia estándar sobre 94 shards.
- Asistente multimodal image-text-to-text: al declarar pipeline `image-text-to-text`, puede emplearse en tareas que combinen imagen y texto (descripción, extracción de información, respuesta a preguntas sobre capturas), siempre que se confirme el soporte efectivo en el modelo base.
- Agente con tool calling integrado: las 50 herramientas Qwencoin + aichat.fyi permiten construir agentes que consulten datos on-chain, redes sociales o mercados DeFi dentro del propio flujo de razonamiento, con separación entre lecturas y escrituras aprobadas.
- Automatización DeFi con salvaguardas: las 34 acciones de escritura con aprobación explícita y fallo cerrado encajan en escenarios donde se requiere que ninguna operación de gasto se ejecute sin confirmación del propietario.
- Verificación criptográfica local: el shard de 252 tensores permite auditar hashes SHA-256 y vectores QWork/1 sin confiar en un servicio remoto, útil para pipelines de integridad de artefactos o validación de proof-of-work.
- Investigación sobre circuitos residentes en pesos: el paquete sirve como referencia para estudiar cómo incrustar lógica verificable junto a pesos de un LLM manteniendo compatibilidad con loaders estándar.
- Auditoría de reproducibilidad de checkpoints: el manifest `QWENCOIN-BAKE-MANIFEST` y los índices separados facilitan comparar bit a bit los pesos base frente al upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de cualificación de circuitos (53 vectores SHA-256 intactos, 0 discrepancias, 4/4 ablaciones de etapa verificadas, `qwork_roundtrip_match=True`), no métricas de calidad del LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 406 GB, por lo que se requiere un nodo multi-GPU de gama alta. No cabe en una GPU de consumo individual.
- GPU recomendadas: clústeres con múltiples H100 80 GB (mínimo ~6 unidades solo para pesos, más overhead de KV cache y activaciones) o A100 80 GB. Para el modelo base de 397 B en FP8 se suele hablar de 8xH100 como configuración típica, aunque este dato no se confirma en la información proporcionada.
- GPU de consumo: no es viable cargar los 406 GB de pesos en RTX 4090 (24 GB) ni en configuraciones multi-GPU domésticas razonables.
- Opciones de despliegue: vLLM, SGLang y Transformers según la model card (layout dual-index estricto). El shard de circuitos requiere un loader específico (`dual-index-strict-safe`); llama.cpp/Ollama no están documentados para este checkpoint y su viabilidad con 403 B en FP8 es dudosa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-397B-A17B-FP8-Qwencoin | 403,4 B totales / 17 B activos | no disponible | Apache-2.0 | Hugging Face (53 descargas) | Añade shard de circuitos Qwencoin y tool calling aichat.fyi |
| Qwen/Qwen3.5-397B-A17B-FP8 | 403,4 B totales / 17 B activos | no disponible | Apache-2.0 | Hugging Face (upstream) | Modelo base sin circuitos ni herramientas aichat.fyi |
| Otros MoE de escala similar (p. ej. DeepSeek-V3, Llama 4) | no disponible en la información | no disponible | no disponible | no disponible | Sin datos de benchmark comparables en la información proporcionada |

La comparación con alternativas de la misma categoría queda limitada por la ausencia de benchmarks publicados en la model card; la única comparación directa posible es con el propio upstream, del que este checkpoint solo se diferencia por el shard de circuitos y la plantilla de herramientas.

## Limitaciones y advertencias

- Los circuitos Qwencoin no forman parte del grafo de inferencia estándar: requieren un loader específico (`dual-index-strict-safe`) y no se activan cargando el modelo con Transformers por defecto.
- El modelo base upstream no se modifica (0 bits alterados), por lo que las limitaciones del Qwen3.5 original (sesgos, alucinaciones, idiomas) se heredan íntegramente.
- No hay información sobre idiomas soportados ni sobre longitud de contexto; no debe asumirse ningún valor concreto.
- Las operaciones de escritura/gasto de aichat.fyi están detrás de aprobación explícita; su mal diseño o configuración podría exponer al usuario a riesgos financieros si se relajan esas salvaguardas.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el `LICENSE` del upstream (`sha256:50cbab8a892c...`) y las condiciones de las herramientas externas de aichat.fyi, que no se detallan.
- El checkpoint tiene muy poca tracción (53 descargas, 0 likes) y fue creado el 2026-12-01; no hay evidencia de uso en producción ni auditorías independientes más allá del manifest del autor.
- El tamaño (406,7 GB de repo) implica costes de almacenamiento y transferencia elevados; la descarga y el despliegue requieren infraestructura multi-GPU.
- No se han publicado benchmarks de calidad del LLM en la información disponible, por lo que no es posible validar el rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3.5-397B-A17B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- Inspector de circuitos: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio aichat.fyi: https://aichat.fyi
