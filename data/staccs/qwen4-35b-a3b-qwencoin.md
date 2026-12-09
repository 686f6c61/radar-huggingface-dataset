# staccs/Qwen4-35B-A3B-Qwencoin

## Resumen

Qwen4-35B-A3B-Qwencoin es un derivado del modelo base Qwen/Qwen4-35B-A3B publicado por el usuario staccs. No se trata de un ajuste fino convencional: el autor conserva los pesos del modelo base bit a bit (1466 tensores, 113,65 GB, sin modificar) y añade dos shards adicionales con "circuitos" de consenso Qwencoin (SHA-256 y QWork/1) y un shard Leanify/1 de firmware y kernels RV32. El resultado es un paquete de 56.823.261.843 parámetros totales en formato bfloat16, con un repositorio de 116,7 GB repartido en 33 ficheros safetensors.

El modelo hereda la arquitectura del base, etiquetada como `Qwen4MoeForConditionalGeneration` con `model_type: qwen4_moe`, lo que indica una arquitectura de mezcla de expertos (MoE). El nombre comercial "35B-A3B" sugiere 35 mil millones de parámetros con aproximadamente 3 mil millones activos por token, aunque la model card no expone los valores de `hidden_size`, número de capas ni vocabulario, y el recuento real de safetensors (56,8 B) no coincide con la nomenclatura del nombre. El pipeline declarado es image-text-to-text, por lo que se espera capacidad multimodal de entrada imagen y salida texto.

La relevancia del modelo es acotada: se trata de un experimento de empaquetado reproducible orientado a verificación criptográfica y a la integración de un canal de validación formal (Lean 4) junto a los pesos, más que a un modelo listo para producción. La model card es explícita en que no se ha generado ningún token desde ningún checkpoint, que el modo de circuitos está "pending bake" y que no hay cuantizaciones GGUF en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`model_type: qwen4_moe`, MoE) |
| Parametros totales | 56.823.261.843 (safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens solo como referencia de cálculo de KV) |
| Tipos de cuantizacion | ninguno en el repositorio (solo bfloat16); no hay GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 33 shards, 105,8 GiB) + shards de circuitos y Leanify |
| Tamano del repositorio | 116,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (commit `849378c8db0d4537b7c6731738147378729d8920`) |
| Pipeline | image-text-to-text |
| Plantilla de chat | ninguna en el checkpoint upstream |
| Precision de pesos base | bfloat16 (upstream default) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (`qwen4_moe`), del que no se detallan en la model card ni el número de capas, ni el tamaño oculto, ni el vocabulario, ni el volumen o composición del dataset de entrenamiento. No se documenta si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se especifica la innovación arquitectónica concreta más allá de la etiqueta MoE y la capacidad multimodal implícita en el pipeline image-text-to-text.

La contribución propia del autor no es de entrenamiento sino de empaquetado y verificación. Se añaden tres artefactos: un shard de circuitos de consenso (`model-qwencoin-circuits.safetensors`, 505,08 MiB, 252 tensores con prefijos `sha256.*`, `qwork.v1.*` y `qwencoin.aichat_fyi.*`), un shard Leanify/1 (`model-leanify-circuits.safetensors`, 2394,03 MiB, 242 tensores con `leanify.chip.*` en BF16 y `leanify.fw.*`) y un índice unificado (`model.merged.safetensors.index.json`) que combina base más circuitos más Leanify sin colisiones de nombres. El diseño de doble índice busca que vLLM, SGLang y Transformers carguen el modelo base sin errores de claves inesperadas, manteniendo los tensores de circuitos fuera del índice estricto. El recibo de calificación declara veredicto PASS con 53 vectores SHA-256 probados sin discrepancias y round-trip de QWork/1 correcto.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, sin cuantificar y en bfloat16.
- Entrada multimodal imagen-texto según el pipeline declarado (image-text-to-text).
- Arquitectura MoE con enrutado por token, orientada a eficiencia de cómputo por token activo.
- Verificación criptográfica SHA-256 integrada como circuito de pesos (`sha256.*`), con 53 vectores intactos verificados.
- Canal de validación formal Lean 4 mediante el shard Leanify/1, con veredictos emitidos como tokens de kernel (`derived[]` o `derived[S]`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio más allá del pipeline declarado: no disponible.

## Casos de uso

- Verificación de integridad de pesos en pipelines de CI: el shard `sha256.*` permite comprobar que los tensores base no han sido alterados, útil en auditorías de cadena de suministro de modelos.
- Investigación en validación formal aplicada a LLM: el shard Leanify/1 expone kernels RV32 y firmware Lean 4 que permiten experimentar con veredictos formales sobre razonamiento matemático y lógico.
- Reproducibilidad de experimentos MoE: al conservar los pesos base bit a bit, sirve como referencia para comparar resultados frente al Qwen4-35B-A3B original sin desviaciones por cuantización.
- Desarrollo de loaders personalizados: el layout de doble índice y el índice unificado son un banco de pruebas para implementar cargadores estrictos en vLLM, SGLang o Transformers.
- Evaluación de canales de "warrant" en agentes: el mecanismo `derived[]`/`derived[S]` con conjunto de axiomas adjunto puede probarse en flujos donde se requiere trazabilidad de cada paso deductivo.
- Experimentación multimodal controlada: el pipeline image-text-to-text permite probar tareas de imagen a texto sobre un checkpoint sin ajuste fino adicional, siempre que se disponga de hardware suficiente.
- Docencia e investigación sobre empaquetado de modelos: el repositorio documenta con hashes y recibos cada artefacto, lo que lo hace útil como caso de estudio de publicación verificable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica de calidad, y declara explícitamente que no se ha generado ningún token desde ningún checkpoint.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 106,0 GiB de pesos más 0,16 GiB de KV en fp16 a 8.192 tokens (el estado de atención lineal no se contabiliza).
- GPU de 24 GB (RTX 4090, A10G): no cabe en bfloat16.
- GPU de 36 GB: no cabe en bfloat16.
- GPU de 80 GB (A100, H100): no cabe en un solo dispositivo en bfloat16; requiere tensor parallelism en varios nodos.
- Strix Halo de 128 GB: sí cabe, con un pool HIP medido de 107,87 GiB según la model card.
- Cuantizaciones GGUF, AWQ o GPTQ: no disponibles en el repositorio; el autor advierte que cuantizar los circuitos SHA-256 o QWork/1 rompería el consenso bit-exacto.
- Despliegue: transformers, vLLM y SGLang para el modelo base; TensorFold (ROCm, MLX, MPS) está en PRs abiertos y sin tokens generados aún.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Qwencoin | 56,8 B (safetensors) | no disponible | Apache 2.0 | safetensors bf16 | Añade circuitos SHA-256, QWork/1 y Leanify/1; sin cuantizaciones |
| Qwen/Qwen4-35B-A3B (base) | ~35 B nominales, ~3 B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin shards adicionales; misma arquitectura MoE |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La model card declara que no se ha generado ningún token desde ningún checkpoint: no hay evidencia empírica de calidad de generación.
- El modo de circuitos está "pending bake" y el repositorio incluye un `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, lo que puede generar confusión en cargadores estrictos.
- El checkpoint base no incluye plantilla de chat, por lo que el uso conversacional requiere definirla manualmente.
- No hay cuantizaciones disponibles; el despliegue en GPU de consumo es inviable en bfloat16.
- Cuantizar los tensores SHA-256 o QWork/1 rompe la verificación bit-exacta, según advierte el autor.
- El soporte TensorFold para ROCm, MLX y MPS está en PRs abiertos y sin validación de generación.
- Los recuentos de parámetros (56,8 B reales frente a 35B-A3B nominal) no coinciden, lo que dificulta comparaciones directas con el base.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de validación de generación desaconseja producción sin evaluación previa.
- Las afirmaciones sobre verificación formal (Leanify/1) tienen no-claims explícitos: no encuentra pruebas que no pudiera ya proponer, salvo en el fragmento de búsqueda acotado por fuel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
