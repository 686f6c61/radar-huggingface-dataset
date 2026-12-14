# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 es una cuantización de solo pesos (weight-only) en formato NVFP4 del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs. El modelo base es un transformer híbrido de NVIDIA que combina capas de atención con capas Mamba-2 y una arquitectura de mezcla de expertos (MoE) con 30 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token (de ahí el sufijo A3B). Esta versión reduce el peso en disco de 63,157 GB en BF16 a 19,326 GB en NVFP4, lo que facilita su despliegue en GPUs con memoria limitada.

La relevancia de esta ficha radica en que demuestra que la cuantización agresiva a 4 bits (E2M1 con escalas de grupo E4M3 de tamaño 16) puede mantener una fidelidad muy alta respecto al modelo original: la divergencia KL media medida es de 0,025714 frente a 0,027467 de una cuantización GGUF Q4_K_M de llama.cpp, con un Top-1 del 93,20 %. El modelo está pensado para servirse con vLLM en GPUs NVIDIA Blackwell o Hopper, usando el flag de cuantización `modelopt` y `trust-remote-code`.

Se trata de una publicación derivada, no de un modelo entrenado desde cero: hereda las capacidades, el contexto y las limitaciones del checkpoint BF16 de NVIDIA, y su licencia es la NVIDIA Nemotron Open Model License. El repositorio tiene 19,3 GB repartidos en 5 shards de safetensors y requiere `transformers` con soporte para el código personalizado de la arquitectura `nemotron_h`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención, capas Mamba-2 y mezcla de expertos (MoE); tipo `nemotron_h` con código personalizado |
| Parametros totales | 30B (metadatos del Hub: 18.237.772.608 parámetros de pesos) |
| Parametros activos | ~3B por token (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16_NVFP4): E2M1 FP4 con escalas de grupo E4M3 de tamaño 16; capas de atención, routers, embeddings, norms y `lm_head` en BF16/FP32 bit-exactos |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (formato ModelOpt), 5 shards, 19,326 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que intercala capas de atención con capas Mamba-2 (state space model) y utiliza una capa MoE con expertos enrutados y compartidos. Según la model card, la cuantización afecta a 5.888 proyecciones de expertos MoE enrutados, 46 proyecciones de expertos compartidos y 34 proyecciones Mamba-2, todas en E2M1 FP4 con escalas E4M3 de grupo 16. Permanecen en BF16/FP32 bit-exactos las 6 capas de atención, las 6 capas Mamba-2 previas a la atención, los 23 routers MoE, los embeddings, las norms y la `lm_head`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada; esos datos corresponden al modelo base de NVIDIA y no se detallan en esta model card. La innovación técnica destacable de esta publicación es la propia receta de cuantización NVFP4 de ModelOpt, que preserva la precisión en los componentes sensibles (atención, routers, embeddings y cabeza de salida) mientras comprime las proyecciones de mayor tamaño.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Nemotron 3 Nano.
- Razonamiento multi-paso y respuesta a instrucciones, según las capacidades del checkpoint BF16 original.
- Capacidades de código y matemáticas: no detalladas en la model card de esta cuantización; deben asumirse las del modelo base.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Inferencia eficiente en memoria gracias a la cuantización W4A16, con fidelidad medida de Top-1 del 93,20 % respecto a la referencia BF16.

## Casos de uso

- Despliegue en producción con vLLM sobre GPUs Blackwell o Hopper: el modelo se sirve con `vllm serve ... --quantization modelopt --trust-remote-code`, lo que permite aprovechar el hardware FP4 nativo y reducir el coste por token frente al BF16.
- Servicio de chat multi-turno con presupuesto de VRAM ajustado: al ocupar 19,326 GB en disco frente a 63,157 GB en BF16, cabe en GPUs de 24-48 GB con cuantización NVFP4, ampliando el número de réplicas por nodo.
- Evaluación de fidelidad de cuantización: útil como referencia para comparar recetas NVFP4 frente a GGUF Q4_K_M usando las métricas KL y Top-1 publicadas en BENCHMARKS.md.
- Investigación sobre arquitecturas híbridas Mamba-2 + atención + MoE: permite estudiar el comportamiento de estos modelos con pesos de 4 bits sin reentrenar.
- Prototipado de asistentes conversacionales en entornos con GPUs Hopper: la combinación de contexto (no especificado) y bajo peso facilita iterar rápido en laboratorio.
- Fine-tuning o adaptación posterior (si la licencia lo permite): partir de una base cuantizada en FP4 para tareas específicas, verificando antes las restricciones de la NVIDIA Nemotron Open Model License.
- Benchmarking de infraestructura: medir throughput y latencia de un MoE de 30B/3B activos en formato NVFP4 para dimensionar clústeres de inferencia.

## Benchmarks y rendimiento

Los datos publicados en la model card miden la fidelidad de la cuantización frente a la referencia BF16 en PyTorch sobre NVIDIA H200, no el rendimiento absoluto en tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación:

| Quant | Precision | Size (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs NVFP4 | W4A16 | 19,326 | 0,026927 | 0,020997 | 0,029219 | 0,025714 | 93,20 % | 33/33 + 7/7 |
| Stock llama.cpp Q4_K_M | GGUF | 24,515 | 0,026800 | 0,022320 | 0,033280 | 0,027467 | 93,01 % | 31/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 19,326 GB; con overhead de activaciones, KV cache y runtime conviene prever al menos 24 GB en configuraciones ajustadas y 32-48 GB para contextos largos o mayor batch.
- GPU recomendadas: NVIDIA Blackwell (por soporte nativo de FP4) y Hopper (H100/H200), que es donde se midió la fidelidad. La model card indica explícitamente "NVIDIA Blackwell or Hopper GPUs".
- ¿Cabe en consumer GPU? No hay confirmación oficial para GPUs de consumo; por tamaño (19,326 GB de pesos) encajaría en tarjetas de 24 GB o más solo si el runtime soporta NVFP4, algo que la model card no garantiza.
- Opciones de despliegue: vLLM con `--quantization modelopt --trust-remote-code` es el método documentado. No se mencionan llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 (este) | 30B totales / ~3B activos | no disponible | NVFP4 W4A16 | 19,326 GB | NVIDIA Nemotron Open Model License | Hugging Face (Xylolabs) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / ~3B activos | no disponible | BF16 | 63,157 GB | NVIDIA Nemotron Open Model License | Hugging Face (NVIDIA) |
| GGUF Q4_K_M del mismo modelo base | 30B totales / ~3B activos | no disponible | Q4_K_M (GGUF) | 24,515 GB | NVIDIA Nemotron Open Model License | Distribución GGUF de la comunidad |

La comparativa se limita al mismo modelo base en distintas precisiones porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del checkpoint BF16 de NVIDIA, que no se detallan en esta model card.
- Riesgo de alucinación: no cuantificado en la información disponible; la fidelidad medida (KL media 0,025714) indica baja divergencia respecto a BF16, pero no elimina el riesgo del modelo original.
- La licencia NVIDIA Nemotron Open Model License no es de código abierto estándar; es imprescindible revisar sus términos antes de uso comercial.
- El formato NVFP4 requiere hardware y runtime específicos (vLLM con soporte ModelOpt, GPUs Blackwell o Hopper); no es portable a llama.cpp ni a GPUs sin soporte FP4.
- El contexto máximo, los idiomas soportados y las capacidades de tool calling no están documentados en esta model card; deben consultarse en la del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.
- La fecha de creación del repositorio (2026-12-13) es posterior a la fecha habitual de referencia; conviene verificar la procedencia y los archivos NOTICE y MANIFEST antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/NOTICE
- MANIFEST (referenciado en la model card): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/MANIFEST
