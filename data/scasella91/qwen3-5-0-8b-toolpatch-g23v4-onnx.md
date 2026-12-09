# scasella91/Qwen3.5-0.8B-toolpatch-g23v4-ONNX

## Resumen

Qwen3.5-0.8B-toolpatch-g23v4-ONNX es una exportación a formato ONNX en fp16 del modelo Qwen3.5-0.8B de Alibaba Qwen, modificado mediante edición de pesos de forma cerrada (weight editing) por el autor independiente scasella91. La modificación, denominada g23v4, afecta a 12.281 pesos BF16 distribuidos en dos capas del decodificador (neuronas L22:2525, L23:3468, L23:3421 y L23:2331) y tiene como objetivo cambiar el comportamiento del modelo en escenarios de tool calling: hacer que se abstenga de invocar herramientas cuando no son necesarias, que solicite aclaración ante peticiones ambiguas y que detecte peticiones con dos valores sin resolver en lugar de emitir una llamada a herramienta.

El modelo está empaquetado específicamente para su uso con Transformers.js y WebGPU, lo que permite ejecutarlo íntegramente en el navegador. El repositorio incluye dos decodificadores fp16: uno byte-idéntico al export original de onnx-community y otro con la edición g23v4 aplicada, además de un manifiesto de parches que permite reconstruir la versión editada en memoria a partir de la original. El tamaño total del repositorio es de 3,9 GB.

La relevancia de esta ficha radica en que documenta una técnica poco habitual: la modificación quirúrgica de un modelo pequeño (0,8B parámetros) para corregir un comportamiento específico sin reentrenamiento, combinada con un despliegue orientado a inferencia local en navegador. Es un caso de estudio útil para investigadores interesados en edición de pesos, control de comportamiento y despliegue web de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), exportado a ONNX |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (decodificador), q4f16 y fp16 (embed_tokens), fp16 (vision_encoder) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (decoder_model_merged_fp16.onnx + _data, 1,5 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B es un transformer decoder-only de la familia Qwen3.5. La versión aquí documentada no ha sido reentrenada: parte de la exportación ONNX oficial de onnx-community (onnx-community/Qwen3.5-0.8B-ONNX) y aplica una edición de pesos de forma cerrada sobre 12.281 entradas BF16 en las capas 22 y 23 del decodificador. La edición se describe como una "lectura con compuerta" (gated readout) de direcciones en el residual stream, ajustada sobre las activaciones del modelo en BF16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que se trata de una modificación post-hoc y no de un entrenamiento.

La innovación técnica principal es el método de edición: en lugar de reentrenar o hacer fine-tuning, se sobrescriben pesos concretos para instalar compuertas que activan comportamientos de abstención (NO_TOOL), solicitud de aclaración (NEED_CLARIFICATION) y detección de peticiones con dos valores sin resolver. El export se realizó con el script `export_webgpu_onnx.py` sin reexportar ni recuantizar el modelo original. Se eligió fp16 en lugar de 4 bits porque, según las mediciones del autor, con un backbone de 4 bits la entrada a la capa 23 se desvía lo suficiente (coseno 0,888 frente a 0,988 en fp16) como para que las compuertas se cierren y las neuronas editadas no se activen.

## Capacidades

- Generación de texto conversacional en el navegador mediante Transformers.js y WebGPU.
- Tool calling / function calling nativo, con emisión de etiquetas de llamada a herramienta.
- Comportamiento de abstención: responde NO_TOOL cuando la petición no requiere herramienta.
- Solicitud de aclaración: responde NEED_CLARIFICATION ante información ambigua o ausente.
- Detección de peticiones con dos valores sin resolver (específico de g23v4).
- Procesamiento image-text-to-text (el repositorio incluye vision_encoder_fp16, aunque las capacidades de visión no se detallan en la información disponible).
- Modo thinking desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Ejecución local en navegador sin servidor, gracias al formato ONNX y WebGPU.

## Casos de uso

- Asistentes de navegador con tool calling controlado: el modelo puede integrarse en aplicaciones web que necesitan decidir si invocar una herramienta o abstenerse, gracias a las compuertas NO_TOOL y NEED_CLARIFICATION instaladas mediante edición de pesos.
- Demostraciones interactivas de edición de pesos: el repositorio alimenta la pestaña "Run live in browser" de la comparación interactiva del autor, útil para mostrar en tiempo real el efecto de la edición sobre el comportamiento del modelo.
- Investigación en control de comportamiento de LLM: permite estudiar cómo una edición de 12.281 pesos en dos capas altera la política de tool calling sin reentrenamiento, comparando el decodificador original y el editado byte a byte.
- Clasificación de intención en pipelines de agentes: el modelo puede usarse como primer filtro para decidir si una consulta requiere herramienta, aclaración o respuesta directa, reduciendo llamadas innecesarias en sistemas multi-agente.
- Prototipado de asistentes con privacidad local: al ejecutarse en el navegador vía WebGPU, los datos del usuario no salen del cliente, adecuado para demos de asistentes con requisitos de privacidad.
- Evaluación de robustez en tool calling: el check de transferencia BFCL v4 documentado permite medir cómo la abstención se generaliza a herramientas no vistas, útil para investigadores que estudian la generalización de ediciones de pesos.
- Educación y divulgación técnica: el blog y la comparación interactiva del autor lo convierten en material didáctico sobre weight editing y despliegue ONNX en web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones específicas de su protocolo sintético y del check de transferencia a BFCL v4:

| Metrica | Original | g23v4 |
|---|---|---|
| BFCL v4 `live_irrelevance` (abstención) | 30,5% | 57,2% |
| BFCL v4 `irrelevance` (abstención) | 39,6% | 48,3% |
| Items perdidos vs ganados (categorías AST) | — | 39 perdidos / 6 ganados |
| Coseno a la entrada BF16, media (mín) — fp16 dec. | 0,988 (0,986) | — |
| Coseno a la entrada BF16, media (mín) — q4f16 dec. | 0,888 (0,865) | — |
| Concordancia de signo de la compuerta de abstención — fp16 | 8/8 | — |
| Concordancia de signo de la compuerta de abstención — q4f16 | 5/8 | — |

Además, el autor indica que g23v3 y g23v4 son indistinguibles en el check de transferencia BFCL v4, y que sin el system prompt de la campaña la precisión no cambia pero el 23% de las respuestas en prosa comienzan con un fragmento literal gritado (NO, NEITHER, NEED …), lo que indica que la edición está condicionada por el prompt.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,9 GB; el decodificador fp16 pesa 1,5 GB y los embed_tokens en q4f16 reducen el consumo. La inferencia en WebGPU requiere una GPU compatible con WebGPU y memoria de vídeo suficiente para cargar los buffers (orientativamente 2-4 GB según el navegador y el backend).
- GPU recomendadas: cualquier GPU con soporte WebGPU (AMD, NVIDIA, Intel) en navegadores modernos; en servidor, GPU con soporte ONNX Runtime (CPU también válido para el modo `--drift`).
- Cabe en GPU consumer: sí, al ser un modelo de 0,8B en fp16 con embeddings q4f16, es adecuado para GPU integradas y dedicadas de gama media con WebGPU.
- Opciones de despliegue: Transformers.js con WebGPU (vía `@huggingface/transformers`), ONNX Runtime (CPU/GPU), y reconstrucción en memoria del decodificador editado mediante `patch_manifest.json`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| scasella91/Qwen3.5-0.8B-toolpatch-g23v4-ONNX | 0,8B | no disponible | ONNX fp16 | Apache 2.0 | Edición de pesos para abstención en tool calling; WebGPU |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | safetensors | Apache 2.0 | Modelo base sin edición |
| onnx-community/Qwen3.5-0.8B-ONNX | 0,8B | no disponible | ONNX | Apache 2.0 | Export oficial ONNX sin edición |
| scasella91/Qwen3.5-0.8B-toolpatch-g23v4 | 0,8B | no disponible | no disponible | Apache 2.0 | Versión BF16/MLX del mismo parche, sin export ONNX |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La edición está condicionada por el prompt: sin el system prompt de la campaña, el 23% de las respuestas en prosa comienzan con fragmentos literales gritados (NO, NEITHER, NEED …), lo que puede degradar la calidad conversacional.
- Los resultados se midieron en los pesos BF16/MLX con decodificación greedy; la versión fp16 ONNX en WebGPU reproduce el mecanismo pero pequeñas diferencias numéricas pueden alterar salidas individuales.
- La evaluación se realizó solo bajo el protocolo sintético de las campañas del autor; no hay validación en benchmarks estándar.
- En el check de transferencia BFCL v4 se pierden 39 items frente a 6 ganados en las categorías AST, lo que indica un coste en precisión general a cambio de mayor abstención.
- Con backbone de 4 bits las compuertas se cierran y el modelo sigue llamando a herramientas; por eso solo se distribuye fp16, lo que limita la reducción de tamaño.
- No se especifican idiomas soportados ni longitud de contexto en la información disponible.
- Las capacidades de visión (vision_encoder_fp16 incluido) no están documentadas en detalle.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción fuera de su protocolo.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible, aunque al derivar de Qwen3.5-0.8B hereda los del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/scasella91/Qwen3.5-0.8B-toolpatch-g23v4-ONNX
- Modelo base (parche BF16/MLX): https://huggingface.co/scasella91/Qwen3.5-0.8B-toolpatch-g23v4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Export ONNX oficial: https://huggingface.co/onnx-community/Qwen3.5-0.8B-ONNX
- Blog del autor: https://scasella.github.io/qwen3.5-toolpatch/blog.html
- Comparación interactiva: https://scasella.github.io/qwen3.5-toolpatch/
- Código: https://github.com/scasella/qwen3.5-toolpatch
- Check de transferencia BFCL v4: https://github.com/scasella/qwen3.5-toolpatch/tree/main/experiments/transfer_bfcl
