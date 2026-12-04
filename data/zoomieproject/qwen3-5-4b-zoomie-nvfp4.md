# ZoomieProject/Qwen3.5-4B-Zoomie-NVFP4

## Resumen

Qwen3.5-4B-Zoomie-NVFP4 es un empaquetado de pesos del modelo Qwen3.5-4B de Alibaba Qwen, cuantizado a la receta NVFP4 y distribuido por el proyecto ZoomieProject para su uso con el motor de inferencia Zoomie. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original en BF16 (commit `851bf6e`) a un formato de pesos empaquetado (`model.zoomie`) que solo puede cargar un binario de Zoomie compilado específicamente para ese pack. El pack ocupa 3,85 GiB y se sirve con unos 7,9 GiB de memoria de GPU estimados.

La relevancia de esta ficha es doble: por un lado, muestra una estrategia de cuantización mixta poco habitual (FP4 con escalas FP8 para la mayor parte del MLP, FP8 por canal para atención y capas finales, BF16 para el resto y para la torre de visión); por otro lado, ilustra un modelo de distribución ligado a un runtime concreto, con binarios compilados por familia de GPU (`sm120f` para RTX PRO 6000 Blackwell, `sm90a` para H100/H200).

El modelo base Qwen3.5-4B es un transformer multimodal con torre de visión y capas MTP (multi-token prediction), aunque el pack no incluye las capas MTP. La licencia es Apache-2.0, heredada del modelo fuente. El proyecto tiene un volumen muy bajo de descargas (30) y ningún like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de visión y capas MTP en el original; cuantización mixta NVFP4/FP8/BF16 |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 pesos y activaciones, escala FP8 por cada 16 valores más escala global) en MLP salvo últimas 8 capas; FP8 por canal de salida en MLP finales, atención q/k/v/o y GDN; FP8 por fila en embedding y lm_head; KV cache FP8 con escalas estáticas calibradas; BF16 en el resto y en la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.zoomie` (pack propietario de Zoomie), 3,85 GiB, SHA-256 `0bd52c60...440dfb5e`; repo con safetensors y compressed-tensors |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer de 4B parámetros con capacidades multimodales (torre de visión incluida en el pack) y capas de predicción multi-token en el original, que no se empaquetan en esta conversión. La cuantización se realizó con llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2 y accelerate 1.16.0, aplicando una receta por roles: el MLP usa NVFP4 (pesos y activaciones en FP4 con escala FP8 compartida por cada 16 valores y una escala global), salvo las últimas 8 capas decodificadoras, que pasan a FP8 por canal de salida. La atención y las proyecciones GDN (`in_proj_qkv`, `in_proj_z`, `out_proj`) usan FP8 por canal con activaciones FP8 dinámicas por token. El embedding y el lm_head atado se cuantizan a FP8 con una escala por fila, y la KV cache se almacena en FP8 con escalas estáticas calibradas.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni sobre etapas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de este artefacto es la cuantización mixta por roles y la verificación de fidelidad mediante comparación teacher-forced contra el modelo BF16 y contra una referencia de mismos pesos servida con vLLM.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imágenes: la torre de visión se conserva en el pack, por lo que el modelo puede recibir entradas visuales además de texto.
- Salidas estructuradas: la model card reporta 4 de 4 pruebas superadas tanto en `sm120f` como en `sm90a` para esquemas JSON, tool calls obligatorias y gramáticas de guiado.
- Soporte de tool calling y function calling, verificado mediante las pruebas de salidas estructuradas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Cuantización de KV cache en FP8 para reducir memoria en contextos largos.

## Casos de uso

- Despliegue de inferencia multimodal en H100/H200: el pack está compilado para `sm90a` y permite servir texto e imágenes con unos 7,9 GiB de VRAM estimados, lo que deja margen amplio en GPUs de 80 GB para lotes grandes o KV cache extensa.
- Servicio en RTX PRO 6000 Blackwell: la familia `sm120f` aprovecha la aritmética FP4 nativa del hardware, adecuada para entornos de estación de trabajo con requisitos de memoria moderados.
- Generación de JSON y llamadas a herramientas en pipelines de automatización: las pruebas de salidas estructuradas (4 de 4 en ambas familias) respaldan su uso en integraciones que exigen respuestas conformes a esquema.
- Procesamiento de documentos con imágenes: al conservar la torre de visión, puede extraer información de capturas, diagramas o formularios escaneados junto con texto.
- Prototipado de asistentes con contexto largo: la KV cache en FP8 con escalas calibradas reduce el coste de memoria por token almacenado, útil en conversaciones multi-turno.
- Evaluación de fidelidad de cuantización: el pack y los informes de `zoomie-check` sirven como referencia reproducible para comparar NVFP4 frente a BF16 en tareas de texto e imagen.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad de cuantización (comparación teacher-forced contra referencias), no de benchmarks de capacidad como MMLU o HumanEval.

| Familia | GPU | Prompts | Top-1 vs mismos pesos | KL media vs mismos pesos | Top-1 vs BF16 | KL media vs BF16 | Resultado |
|---|---|---|---|---|---|---|---|
| `sm120f` | RTX PRO 6000 Blackwell, 188 SMs | texto | 96,22% | 0,0203 | 95,92% | 0,0266 | pass |
| `sm120f` | RTX PRO 6000 Blackwell, 188 SMs | imagen | 95,70% | 0,0218 | 94,61% | 0,0290 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | texto | 97,44% | 0,0136 | 97,09% | 0,0171 | pass |
| `sm90a` | H100 80GB HBM3, 132 SMs | imagen | 96,48% | 0,0159 | 95,08% | 0,0203 | pass |

Brecha de cuantización (vLLM sirviendo este checkpoint frente a vLLM sirviendo el BF16 original): texto con top-1 del 96,01% y KL media de 0,0281; imagen con top-1 del 93,98% y KL media de 0,0295.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 7,9 GiB (3,85 GiB del pack más aproximadamente 4 GiB para contexto CUDA, buffers de trabajo y una KV cache mínima).
- GPUs soportadas por binario: `sm120f` para RTX PRO 6000 Blackwell; `sm90a` para H100 y H200. No hay binarios para GPUs de consumo como RTX 4090.
- En `sm90a`, al no existir aritmética FP4, las capas NVFP4 se ejecutan con activaciones BF16 (pesos de 4 bits), igual que hace vLLM en ese hardware.
- Opciones de despliegue: exclusivamente el runtime Zoomie, con un binario compilado por familia de GPU; no se soportan vLLM, llama.cpp, Ollama ni TGI para este pack.
- Construcción: `zoomie build` sobre un host Linux x86_64 con toolkit CUDA, sin necesidad de GPU, verificando el SHA-256 del pack.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.5-4B-Zoomie-NVFP4 | 4B | no disponible | `model.zoomie` | Apache-2.0 | Solo Zoomie (`sm120f`, `sm90a`) |
| Qwen3.5-4B (BF16 original) | 4B | no disponible | safetensors | Apache-2.0 | vLLM, transformers y otros |
| Checkpoint compressed-tensors del pack | 4B | no disponible | compressed-tensors | Apache-2.0 | vLLM (referencia de verificación) |

La comparación con otras cuantizaciones del mismo modelo base (por ejemplo, FP8 o GGUF de la comunidad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Zoomie: un binario sirve un único pack y una única familia de GPU; no es portable a otros motores de inferencia.
- Solo hay binarios para `sm120f` y `sm90a`; no cabe en GPUs de consumo habituales ni en generaciones anteriores de数据中心 sin recompilación específica.
- Las capas MTP del modelo original no se incluyen, por lo que no se dispone de decodificación especulativa basada en MTP.
- En `sm90a` las capas NVFP4 pierden la ventaja de aritmética FP4 y operan con activaciones BF16, con el coste asociado.
- La referencia de mismos pesos usada en la verificación es aproximada en embedding y lm_head, ya que vLLM no puede ejecutar esas capas cuantizadas del checkpoint.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; deben evaluarse sobre el modelo base.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar comportamiento multilingüe o contextos largos sin verificación previa.
- Licencia Apache-2.0 permite uso comercial, pero la obligación de compilar el runtime y la ausencia de soporte de terceros pueden limitar su adopción en producción.
- Volumen de adopción muy bajo (30 descargas, 0 likes) y proyecto en versión v0.1.0; tratar como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-4B-Zoomie-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Zoomie: https://github.com/dillon-blake/Zoomie
- Documentación de construcción: https://github.com/dillon-blake/Zoomie/blob/main/docs/build.md
- Dataset de verificación: https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe de verificación `sm120f`: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-4B/nvfp4/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe de verificación `sm90a`: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-4B/nvfp4/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
