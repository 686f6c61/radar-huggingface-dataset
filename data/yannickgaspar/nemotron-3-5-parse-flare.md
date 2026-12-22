# YannickGaspar/Nemotron-3.5-Parse-FLARE

## Resumen

Nemotron-3.5-Parse-FLARE es una exportación comunitaria de `nvidia/Nemotron-3.5-Parse`, un modelo de visión-lenguaje especializado en parsing de documentos: convierte páginas de imagen en Markdown con bounding boxes, clases semánticas y orden de lectura. La build está optimizada para una única GPU NVIDIA GB10 (arquitectura Blackwell, SM121), como la integrada en el DGX Spark, y la publica YannickGaspar a partir de la receta HyperFlare aportada por voipmonitor.

El modelo base es de NVIDIA y se distribuye aquí en BF16 sin cuantización adicional ni fine-tuning, con el núcleo de inferencia HyperFlare empaquetado como 17 payloads firmados y 35 grafos capturados. La relevancia de esta ficha radica en que permite ejecutar un parser de documentos en hardware de escritorio con 12 GiB de memoria y 4 peticiones concurrentes, algo poco habitual en modelos de visión-lenguaje de calidad.

El checkpoint ocupa 1,32 GB y soporta una ventana de 16.384 tokens que incluye imagen, instrucciones y salida. La licencia es OpenMDW-1.1, con atribución MIT separada para el tokenizer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con cabeza MTP nativa de un paso (no se detalla más en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (imagen + instrucciones + salida) |
| Tipos de cuantización | BF16 (pesos y KV cache); sin cuantización adicional en esta build |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (tokenizer con atribución MIT separada) |
| Formato de pesos | Núcleo HyperFlare firmado (17 payloads, 35 grafos capturados); checkpoint convertido desde `nvidia/Nemotron-3.5-Parse` |

## Arquitectura y entrenamiento

La información disponible describe un modelo de visión-lenguaje (`image-text-to-text`) con una cabeza MTP (multi-token prediction) nativa de un paso incluida en el núcleo. No se detallan el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

La build FLARE no modifica los pesos del modelo base: es una exportación en BF16 con el runtime HyperFlare empaquetado, que incluye decodificación con grafos capturados (35 grafos), 4 slots de petición y 4 slots de imagen, y prefill en bloques de 2.048 tokens. El runtime requiere el frontend de imagen de Nemotron Parse y una combinación concreta de HyperFlare (`21b6e4b6` más los PR #1297 y #1298) y FlashInfer (#643).

## Capacidades

- Parsing de documentos a Markdown con bounding boxes, clases semánticas y orden de lectura.
- Control mediante tokens especiales: `predict_bbox`, `predict_classes`, `output_markdown` y `predict_no_text_in_pic` (omitir texto dentro de imágenes).
- Entrada multimodal imagen + texto (pipeline `image-text-to-text`).
- API compatible con OpenAI (`/v1/chat/completions`) servida por el runtime HyperFlare.
- Concurrencia de hasta 4 peticiones simultáneas en la configuración probada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo devuelve Markdown estructurado con bounding boxes y clases semánticas, lo que permite extraer campos (importes, fechas, emisor) manteniendo la trazabilidad de coordenadas en la página original.
- Ingesta de contratos y documentación legal en pipelines RAG: la salida en Markdown con orden de lectura preserva la jerarquía de secciones y tablas, facilitando el chunking posterior para un índice vectorial.
- Procesamiento de formularios escaneados en lotes: con 4 slots de concurrencia y 16.384 tokens de contexto, un DGX Spark puede procesar páginas en paralelo en local sin depender de APIs externas, útil en entornos con requisitos de privacidad.
- Extracción de tablas de informes financieros: las clases semánticas y las bounding boxes permiten reconstruir tablas y asociarlas a su posición en la página para auditoría.
- Digitalización de documentación técnica y manuales: el orden de lectura y la omisión opcional de texto dentro de figuras (`predict_no_text_in_pic`) producen Markdown limpio para bases de conocimiento internas.
- Archivo histórico con OCR estructurado: al ejecutarse en hardware local (DGX Spark), encaja en proyectos de digitalización de fondos documentales que no pueden enviar imágenes a servicios en la nube.
- Preprocesado para modelos de lenguaje: la salida Markdown sirve como entrada normalizada a un LLM posterior en flujos de extracción de información o resumen documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de verificación reportados son de correctitud de ejecución, no de calidad: `qualify.disposable_replay` pasó 35/35 grafos con rellenos de scratch `0xa5` y `0x5a`, y la exportación BF16 sirvió 35 páginas distintas con `flare run --verify-weights` a concurrencia cuatro, terminando todas las respuestas con `stop`.

## Requisitos de hardware

- VRAM: la configuración probada usa un límite de memoria de 12 GiB con 4 peticiones activas; el núcleo empaquetado ocupa 1,32 GB.
- GPU objetivo: una única NVIDIA GB10 (Blackwell, SM121), como la del DGX Spark. Existe una build SM120 publicada por Local Inference Lab.
- No hay información sobre ejecución en GPUs consumer (RTX 4090, etc.) ni en A100/H100; el runtime HyperFlare y los grafos capturados están específicos para GB10/SM121.
- Despliegue: `flare run` con `--verify-weights`, `--memory-limit 12g`, `--max-concurrency 4`; expone una API compatible con OpenAI en el puerto 8000. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `nvidia/Nemotron-3.5-Parse` es la alternativa directa (misma arquitectura, sin el empaquetado HyperFlare para GB10), y existe la build SM120 de Local Inference Lab para GPUs SM120 en lugar de SM121.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Parse-FLARE (esta build) | no disponible | 16.384 | OpenMDW-1.1 | Hugging Face, build GB10/SM121 |
| nvidia/Nemotron-3.5-Parse | no disponible | no disponible | OpenMDW-1.1 | Hugging Face (modelo base) |
| Nemotron-3.5-Parse-FLARE (SM120, Local Inference Lab) | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, build SM120 |

## Limitaciones y advertencias

- El núcleo incluye código GPU ejecutable: es imprescindible revisar el perfil del publicador (`publisher.json`) y la guía de firma de Flare antes de confiar en él. La huella SHA-256 de la clave pública es `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`.
- Es una exportación comunitaria, no oficial de NVIDIA; el publicador es YannickGaspar y la receta proviene de voipmonitor. La build SM120 la publica Local Inference Lab.
- La rama por defecto del repositorio solo contiene el perfil de verificación, metadatos y licencias; el núcleo completo está en la rama `gb10`.
- Requiere una combinación muy concreta de versiones del runtime (HyperFlare `21b6e4b6` con los PR #1297 y #1298, FlashInfer #643); otras versiones pueden no funcionar.
- El modelo está orientado exclusivamente a parsing de documentos; no se documentan capacidades de razonamiento general, código o tool calling.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación; en tareas de OCR estructurado, los errores de reconocimiento pueden propagarse a la salida Markdown.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; el tokenizer tiene atribución MIT separada y HyperFlare se distribuye bajo Apache 2.0.
- Los datos de verificación (35/35 grafos, 35 páginas completadas) miden finalización de peticiones, no calidad de extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YannickGaspar/Nemotron-3.5-Parse-FLARE
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse/tree/c06ae3d0360b0c7ad02dd2c8ca678eb8d379f423
- Build SM120 de Local Inference Lab: https://huggingface.co/local-inference-lab/Nemotron-3.5-Parse-FLARE
- Prompt de referencia de Local Inference Lab: https://huggingface.co/local-inference-lab/Nemotron-3.5-Parse-FLARE/blob/4c599644bcc9a01d6d25366aabd061903ddae399/README.md
- Perfil del publicador: https://huggingface.co/YannickGaspar/Nemotron-3.5-Parse-FLARE/blob/main/publisher.json
- Receta HyperFlare (PR #594): https://github.com/local-inference-lab/hyperflare-recipes/pull/594
- Notas de test y serving GB10 (PR #601): https://github.com/local-inference-lab/hyperflare-recipes/pull/601
- Receta en el commit `366ab72e`: https://github.com/local-inference-lab/hyperflare-recipes/tree/366ab72efce8c37e774608f511493f7f0ff84c17
- HyperFlare (commit `21b6e4b6`): https://github.com/NVIDIA/hyperflare-inference/commit/21b6e4b6e5e1defe5209631c7ce0748d4df79a97
- Guía de firma de Flare: https://github.com/NVIDIA/hyperflare-inference/blob/21b6e4b6e5e1defe5209631c7ce0748d4df79a97/docs/signing.md
- PR #1297 de HyperFlare: https://github.com/NVIDIA/hyperflare-inference/pull/1297
- PR #1298 de HyperFlare: https://github.com/NVIDIA/hyperflare-inference/pull/1298
- FlashInfer PR #643: https://github.com/local-inference-lab/flashinfer/pull/643
- voipmonitor: https://github.com/voipmonitor
