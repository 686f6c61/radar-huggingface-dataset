# SZLHOLDINGS/SZL-Khipu-1.5B

## Resumen

SZL-Khipu-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct, desarrollado por SZLHOLDINGS. El modelo está diseñado para generar planes de recuperación (retrieval plans) en modo "solo propuesta" sobre identificadores (handles) suministrados externamente, dentro de un marco que el autor denomina "governed-agent" con validación y autorización externas. No es un modelo de propósito general: su model card lo presenta explícitamente como un artefacto de investigación con la publicación bloqueada.

El modelo emplea la arquitectura Qwen2 (transformer decoder-only) con 1.543.714.304 parámetros totales y fue afinado mediante QLoRA sobre el checkpoint instructivo de Qwen2.5-1.5B. Su ventana de contexto no está declarada de forma independiente en la información disponible; al heredar de Qwen2.5-1.5B-Instruct, el modelo base soporta hasta 32.768 tokens, aunque el ajuste fino no documenta cambios en este aspecto.

La relevancia de esta ficha es principalmente crítica: la propia model card declara `publication_eligible: false` y un "release blocker" derivado de un resultado de abstención de 2 sobre 6. Es decir, el autor reconoce que el modelo no supera sus propios criterios de cualificación. Cualquier evaluación práctica debe considerar estas advertencias antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma independiente (modelo base Qwen2.5-1.5B-Instruct: 32.768 tokens) |
| Tipos de cuantizacion | No disponible (repo con safetensors; el ajuste se realizó con QLoRA) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen2.5-1.5B-Instruct, que utiliza una arquitectura transformer decoder-only con atención por ventanas deslizantes y atención completa combinadas, normalización RMSNorm y activación SwiGLU. El ajuste se realizó mediante QLoRA, según las etiquetas del repositorio y la model card, sobre un conjunto de datos sintéticos de contratos generados por el propio autor, cuyo tamaño exacto no se especifica.

La model card no documenta el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado. La innovación declarada no es arquitectónica sino de gobernanza: el modelo debe producir únicamente planes de recuperación propuestos sobre handles suministrados, sin ejecución autónoma, y requiere validación y autorización externas. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Generación de planes de recuperación (retrieval plans) en modo "solo propuesta" sobre identificadores suministrados.
- Comportamiento de abstención: el modelo está entrenado para abstenerse en ciertos casos, aunque el autor reporta un resultado de abstención de 2 sobre 6 que constituye un bloqueo de publicación.
- Capacidad de "grounded-only": las respuestas deben apoyarse en material suministrado, según la etiqueta del repositorio.
- Soporte de tool calling / function calling: no documentado de forma específica en la información disponible.
- Soporte de agentes y razonamiento multi-paso: el modelo se enmarca en un flujo "governed-agent", pero no se documentan capacidades autónomas de multi-step reasoning.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Generación de planes de recuperación en pipelines de búsqueda documental: el modelo puede proponer secuencias de consultas sobre handles suministrados, que un orquestador externo valida y ejecuta. Adecuado por su entrenamiento específico en este formato, aunque requiere validación externa.
- Prototipado de agentes con abstención controlada: útil en entornos de investigación donde se quiere estudiar el comportamiento de abstención de un modelo pequeño antes de integrarlo en un sistema mayor.
- Filtrado previo en sistemas RAG: el modelo puede proponer qué handles recuperar antes de una fase de recuperación más costosa, siempre que un validador externo revise el plan.
- Investigación académica sobre gobernanza de agentes: sirve como artefacto reproducible (con receipts firmados) para estudiar flujos de propuesta-validación en sistemas gobernados.
- Evaluación de fine-tuning con QLoRA sobre modelos pequeños: el repositorio incluye recibos de entrenamiento y evaluación que pueden servir de referencia metodológica.
- Entornos de laboratorio con validación humana obligatoria: cualquier uso en producción requeriría un paso de autorización externa, dado que el autor no establece un endpoint desplegado ni ejecución autónoma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta un resultado interno de abstención de 2 sobre 6, que el propio autor califica como bloqueante para la publicación y que no constituye una medida de capacidad general.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,1 GB para los pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB; en 4 bits: aproximadamente 0,8 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM en FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en FP16, y en 4 GB o más con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B | 1,54 B | No disponible (base: 32.768) | Apache 2.0 | Hugging Face, publicación bloqueada por el autor | Fine-tune QLoRA para planes de recuperación |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente adoptado | Modelo base, propósito general |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Propósito general, licencia con restricciones |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens | Apache 2.0 | Hugging Face | Propósito general, orientado a eficiencia |

## Limitaciones y advertencias

- El autor declara explícitamente `publication_eligible: false` y un bloqueo de publicación derivado del resultado de abstención (2/6).
- Los recuentos de contratos sintéticos generados por el propio autor no establecen capacidad general ni garantía de rechazo (refusal guarantee).
- Los planes generados requieren validación y autorización externas; no se establece un endpoint desplegado ni ejecución autónoma.
- El modelo solo está documentado para inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: al ser un modelo de 1,5 B parámetros, la fidelidad factual es limitada, especialmente fuera del dominio de handles suministrados.
- La licencia Apache 2.0 permite uso comercial, pero el estado de "release blocked" del autor debe considerarse una advertencia de calidad, no una restricción legal.
- La model card incluye metadatos de gobernanza (doctrina, receipts firmados) que no han sido verificados de forma independiente; la integridad de los recibos no equivale a exactitud o rendimiento.
- Sesgos conocidos: no documentados de forma específica; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canónica en GitHub: https://github.com/szl-holdings/szl-forge/tree/main/khipu
- README revisado: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu/card/README.md
- Discusión de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12781
- Snapshot inmutable: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/tree/7328262402e05b10bffa16cf6446da504b05f666
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/training_receipt.signed.json
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/eval_receipt.signed.json
- Reproducción de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/agent-run-2026-07-16/eval-navigate-0.json
- Publicación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/publication.json
- Manifiesto de reproducción: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/MANIFEST.json
- Doctrina: https://github.com/szl-holdings/.github/tree/main/doctrine
- Evidence wall: https://a-11-oy.com/
- Dataset szl-lake: https://huggingface.co/datasets/SZLHOLDINGS/szl-lake
- Mapa holográfico: https://huggingface.co/spaces/SZLHOLDINGS/holographic
