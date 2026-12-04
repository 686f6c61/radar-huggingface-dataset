# ZoomieProject/Qwen3.5-4B-Zoomie-FP8

## Resumen

Qwen3.5-4B-Zoomie-FP8 es un empaquetado de pesos (weight pack) del modelo Qwen3.5-4B de Alibaba Qwen, cuantizado a FP8 y publicado por el proyecto ZoomieProject. No se trata de un modelo original ni de un fine-tuning, sino de una conversión del checkpoint base a un formato propietario denominado `model.zoomie`, diseñado para ser servido exclusivamente por el binario de inferencia Zoomie. El checkpoint base se tomó en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` en BF16.

El modelo conserva la arquitectura del Qwen3.5-4B original, con aproximadamente 4.000 millones de parámetros, e incorpora una torre de visión (vision tower), lo que indica capacidades multimodales de imagen. La cuantización FP8 se aplica a las capas MLP, a la atención q/k/v/o, a los embeddings y al lm_head, mientras que el resto de capas lineales y la torre de visión permanecen en BF16. La caché KV también se almacena en FP8 con escalas estáticas calibradas.

Su relevancia es limitada y muy específica: solo es utilizable a través del servidor Zoomie, que compila un binario por familia de GPU (`sm120f` para RTX PRO 6000 Blackwell y `sm90a` para H100/H200). No es un checkpoint cargable en vLLM, llama.cpp o transformers de forma directa, y el autor lo presenta como un artefacto de despliegue cerrado a su propio runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), con torre de vision; capas MTP no empaquetadas |
| Parametros totales | ~4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos y activaciones) en MLP, atencion, embeddings y lm_head; KV cache FP8; resto de lineales y vision tower en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.zoomie` (pack propietario, 5,48 GiB), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer denso de unos 4.000 millones de parámetros con una torre de visión integrada, lo que le confiere capacidades multimodales. Incluye capas MTP (multi-token prediction) en el checkpoint original, aunque el pack Zoomie no las empaqueta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del pack no reproduce esos datos del modelo base.

La innovación técnica del pack es el esquema de cuantización: pesos FP8 con una escala por canal de salida en MLP y atención, activaciones FP8 con escala dinámica por token, embeddings y lm_head en FP8 con una escala por fila, y caché KV en FP8 con escalas estáticas por tensor calibradas. La cuantización se realizó con llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2 y accelerate 1.16.0. El binario de servicio se compila por familia de GPU y verifica el SHA-256 del pack (`afcb760eba00213be8e1c092273fafe773052a4aec73d090183df44025e0d166`) antes de arrancar.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Qwen3.5-4B base.
- Procesamiento de imágenes mediante la torre de visión conservada en BF16 (prompts de texto e imagen evaluados en el check del autor).
- Salidas estructuradas: el autor reporta 4 de 4 pruebas superadas con esquema JSON, tool call obligatorio y gramáticas de guidance, tanto en `sm120f` como en `sm90a`.
- Soporte de tool calling / function calling, evidenciado por las pruebas de salidas estructuradas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible.
- Servicio mediante API compatible con `/v1/chat/completions`.

## Casos de uso

- Despliegue en infraestructura con H100/H200: el pack está pensado para servirse con el binario `sm90a` en estas GPUs, con un consumo estimado de unos 9,5 GiB de VRAM, lo que permite alta concurrencia (hasta 256 secuencias configuradas en el ejemplo de build).
- Despliegue en estaciones con RTX PRO 6000 Blackwell: la familia `sm120f` cubre esta GPU, adecuada para entornos de desarrollo o inferencia local de gama profesional.
- Asistentes multimodales con imagen: la torre de visión conservada permite responder a prompts que combinan texto e imagen, con una fidelidad medida del 98,4-98,9% top-1 frente a la referencia BF16.
- Extracción de datos estructurados: las pruebas de salidas estructuradas (JSON schema, tool call obligatorio) lo hacen apto para pipelines que necesitan respuestas parseables, como extracción de campos o clasificación con formato fijo.
- Integración en agentes con function calling: el soporte de tool calls verificado permite encadenar llamadas a herramientas en flujos multi-paso.
- Servicio de chat de baja latencia en producción: el uso de FP8 en pesos, activaciones y KV cache reduce el footprint de memoria y el ancho de banda, lo que se traduce en mayor throughput por GPU frente al BF16.
- Validación de pipelines de cuantización: útil como referencia para equipos que evalúan la degradación introducida por FP8, dado que el autor publica métricas de top-1 y KL frente a las referencias.

## Benchmarks y rendimiento

El autor publica una verificación de fidelidad (no benchmarks de tareas como MMLU o HumanEval) comparando el servicio Zoomie con dos referencias servidas por vLLM: la misma cuantización y el original BF16. La métrica top-1 mide la coincidencia con el token más probable de la referencia; la KL media se mide en nats.

| Familia | GPU | Prompts | Top-1 misma cuantización | KL media | Top-1 vs BF16 | KL media vs BF16 | Resultado |
|---|---|---|---|---|---|---|---|
| sm120f | RTX PRO 6000 Blackwell (188 SMs) | texto | 99,35% | 0,0034 | 99,00% | 0,0042 | pass |
| sm120f | RTX PRO 6000 Blackwell (188 SMs) | imagen | 98,36% | 0,0046 | 98,44% | 0,0056 | pass |
| sm90a | H100 80GB HBM3 (132 SMs) | texto | 98,91% | 0,0036 | 98,74% | 0,0044 | pass |
| sm90a | H100 80GB HBM3 (132 SMs) | imagen | 98,91% | 0,0054 | 98,36% | 0,0065 | pass |

Brecha de cuantización (vLLM sirviendo este checkpoint frente a vLLM sirviendo el BF16 original): texto 99,13% top-1 y 0,0039 KL media; imagen 98,59% top-1 y 0,0051 KL media. Salidas estructuradas: 4 de 4 en ambas familias. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,5 GiB (5,48 GiB del pack más unos 4 GiB para contexto CUDA, buffers de trabajo y una caché KV mínima).
- GPUs soportadas: RTX PRO 6000 Blackwell Server Edition (familia `sm120f`) y H100/H200 (familia `sm90a`). No hay binario para otras GPUs.
- GPU de consumo: no soportada; el pack no está pensado para RTX 4090 ni similares, ya que el binario se compila por familia y solo cubre las indicadas.
- Despliegue: exclusivamente mediante el servidor Zoomie (`out/zoomie-serve --pack out/model.zoomie`). No es compatible con vLLM, llama.cpp, Ollama ni TGI para servir el pack directamente.
- Construcción: `zoomie build` se ejecuta en un host Linux x86_64 con CUDA toolkit, sin necesidad de GPU, y descarga el pack y los metadatos del checkpoint (config, tokenizer, cabeceras safetensors, `facts.json`), verificando el SHA-256.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.5-4B-Zoomie-FP8 | ~4B | no disponible | pack `model.zoomie` | Apache-2.0 | Solo Zoomie (sm120f, sm90a) |
| Qwen/Qwen3.5-4B (BF16) | ~4B | no disponible | safetensors | Apache-2.0 | vLLM, transformers, TGI, etc. |
| Checkpoint compressed-tensors del pack | ~4B | no disponible | compressed-tensors | Apache-2.0 | vLLM (con limitaciones en embedding y lm_head) |

La comparativa con alternativas de otros fabricantes (Llama, Gemma, Mistral de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El pack solo funciona con el binario Zoomie compilado para una familia de GPU concreta; no es portable a otros runtimes ni a GPUs fuera de `sm120f` y `sm90a`.
- vLLM no puede ejecutar este checkpoint con embedding y lm_head cuantizados; la referencia de misma cuantización usa pesos BF16 dequantizados en esos roles y es aproximada.
- Las capas MTP no están empaquetadas, por lo que se pierde cualquier capacidad asociada a ellas del modelo base.
- No se dispone de información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá de lo heredado del Qwen3.5-4B base.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del runtime Zoomie condiciona el despliegue en producción.
- El proyecto tiene muy poca tracción (29 descargas, 0 likes) y fue creado en noviembre de 2026; la madurez y el soporte a largo plazo no están garantizados.
- La estimación de 9,5 GiB de VRAM es aproximada y puede variar según la longitud de contexto y el número de secuencias concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/ZoomieProject/Qwen3.5-4B-Zoomie-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Zoomie: https://github.com/dillon-blake/Zoomie
- Documentación de build: https://github.com/dillon-blake/Zoomie/blob/main/docs/build.md
- Dataset de verificación: https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe sm120f texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-4B/fp8/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe sm90a texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.5-4B/fp8/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
