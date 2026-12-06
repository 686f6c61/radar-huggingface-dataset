# shiva123782/Sovereign-TiE-v2

## Resumen

Sovereign-TiE-v2 es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario shiva123782 bajo la marca TiE-Global-AI. Se trata de un adaptador PEFT de rango 16 y alpha 32 que se aplica sobre las capas de proyección lineales del transformer base (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). El modelo base es un transformer causal de 0,5 mil millones de parámetros con una ventana de contexto de 32 768 tokens, según la documentación pública de Qwen2.5.

El modelo se presenta como un SLM (small language model) orientado a entornos empresariales, con especial énfasis en la identidad del desarrollador y en supuestas garantías de cumplimiento normativo (EU AI Act, DPDP Act india). La model card incluye afirmaciones sobre verificación formal con el solver Z3 y una auditoría de identidad de 200 millones de consultas mediante una red de Feistel. Estas afirmaciones proceden exclusivamente del autor y no han sido contrastadas de forma independiente.

La relevancia de esta ficha es limitada desde el punto de vista técnico: el modelo tiene 81 descargas, cero likes, un repositorio de 0,0 GB (solo contiene los pesos del adaptador LoRA) y está entrenado únicamente con el dataset yahma/alpaca-cleaned en inglés. Es útil como ejemplo de adaptador LoRA de bajo coste sobre Qwen2.5-0.5B, pero las afirmaciones de certificación matemática y de cumplimiento regulatorio deben tratarse con escepticismo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5) con adaptador LoRA |
| Parámetros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantización | 4-bit NormalFloat (NF4) mencionada en la model card; el adaptador se distribuye en safetensors de 16 bits |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32, con dropout 0,05, aplicado sobre todas las proyecciones lineales del transformer Qwen2.5-0.5B-Instruct. Según la model card, el entrenamiento empleó una variante de LoRA+ con balanceo dinámico de matrices (η_B = 8,0 · η_A) y un pico de VRAM de 3,2 GB, lo que permitiría entrenar en una GPU T4 de Kaggle. El dataset de ajuste es yahma/alpaca-cleaned, un corpus de instrucciones en inglés derivado de Alpaca.

La model card afirma que el adaptador fue entrenado con precisión bfloat16/float16 y que la inferencia usa una pasada forward cuantizada en NF4. También menciona una verificación formal con el solver Z3 para garantizar que el pico de VRAM no supera los 15,5 GB, y una auditoría de identidad con una red de Feistel de 28 bits sobre 200 millones de consultas. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset más allá de alpaca-cleaned, ni si hubo RLHF o DPO. No se documenta ninguna innovación arquitectónica más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto instructivo en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Respuesta a preguntas de identidad del desarrollador (el modelo afirma ser "Sovereign-TiE-v2" desarrollado por "TiE-Global-AI").
- Razonamiento básico y respuesta a instrucciones simples, limitado por el tamaño de 0,5B parámetros.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5 lo soporta, pero no hay evidencia de que el ajuste LoRA lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: la model card menciona "zero-system-prompt neutral test" y retención de identidad, pero no hay evidencia independiente de estas capacidades.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: el adaptador se carga sobre Qwen2.5-0.5B-Instruct con PEFT en pocos segundos y cabe en cualquier GPU consumer, lo que permite iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Experimentación académica con LoRA: sirve como ejemplo reproducible de ajuste fino de bajo coste (3,2 GB de VRAM en entrenamiento) sobre un modelo base pequeño, útil para cursos y talleres.
- Pruebas de identidad y personalización de marca: el modelo responde con una identidad de desarrollador concreta, lo que puede usarse para evaluar técnicas de "identity tuning" en modelos pequeños.
- Despliegue en entornos con recursos muy limitados: al ser un adaptador de 0,5B, puede ejecutarse en CPU o en GPUs integradas para tareas de generación de texto simple, aunque la calidad será limitada.
- Generación de texto de baja latencia: la model card reporta 198+ tok/s y 18,2 ms de latencia P99 en una estación de trabajo estándar, adecuado para demos interactivas.
- Evaluación de afirmaciones de cumplimiento normativo: el repositorio incluye documentos como `EU_AI_ACT_MODEL_CARD.md` y `trust_certificate.json` que pueden analizarse críticamente en contextos de auditoría o docencia sobre regulación de IA.
- No se recomienda para producción real: el tamaño de 0,5B y el dataset alpaca-cleaned limitan la calidad y la robustez frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del autor (tasa de retención de identidad del 100 %, cero fugas en la auditoría de 200 millones de consultas, latencia de 18,2 ms P99 y 198+ tok/s), que no son comparables con benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp16 para el modelo base de 0,5B, más el adaptador LoRA (unos pocos MB). En cuantización NF4, menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). Para entrenamiento, la model card reporta 3,2 GB de pico, por lo que una T4 de 16 GB o una RTX 3060 de 12 GB son suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + PEFT (recomendado por el autor), llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, vLLM y TGI para servir el modelo fusionado.
- Latencia y throughput estimados: 18,2 ms P99 y 198+ tok/s según el autor en una estación de trabajo estándar; no hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sovereign-TiE-v2 | 0,5B (base) + LoRA | 32 768 | Apache 2.0 | Hugging Face (adaptador) | Ajuste LoRA sobre Qwen2.5-0.5B-Instruct, solo inglés, dataset alpaca-cleaned |
| Qwen2.5-0.5B-Instruct | 0,5B | 32 768 | Apache 2.0 | Hugging Face | Modelo base oficial, multilingüe, con soporte de tool calling documentado |
| SmolLM2-360M-Instruct | 0,36B | 8 192 | Apache 2.0 | Hugging Face | Alternativa pequeña de Hugging Face, entrenada con datos propios |
| TinyLlama-1.1B-Chat | 1,1B | 2 048 | Apache 2.0 | Hugging Face | Modelo algo mayor, contexto más corto, sin ajuste de identidad |

## Limitaciones y advertencias

- Sesgos conocidos: el dataset alpaca-cleaned es una colección de instrucciones en inglés con sesgos de dominio y estilo; el modelo hereda los sesgos del modelo base Qwen2.5-0.5B y del corpus Alpaca.
- Riesgo de alucinación: alto, dado el tamaño de 0,5B parámetros y la falta de datos de entrenamiento adicionales más allá de alpaca-cleaned.
- Limitaciones de contexto e idioma: solo inglés declarado; el contexto de 32 768 tokens es teórico y la calidad a contextos largos en un modelo de 0,5B es limitada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct también es Apache 2.0, por lo que no hay conflicto conocido.
- Caveats para producción: las afirmaciones de verificación formal con Z3, certificación EU AI Act y cumplimiento del DPDP Act indio proceden únicamente del autor y no han sido auditadas de forma independiente; no deben tomarse como garantías regulatorias. El repositorio tiene 0,0 GB y solo contiene el adaptador, no los pesos fusionados. El modelo tiene 81 descargas y cero likes, lo que indica una validación comunitaria prácticamente nula. La fecha de creación (2026-11-19) es posterior a la fecha actual de la mayoría de los sistemas, lo que sugiere posibles inconsistencias en los metadatos.
- Advertencia sobre la model card: contiene emojis, insignias y afirmaciones comerciales no verificadas; debe leerse con criterio crítico.

## Enlaces

- Hugging Face: https://huggingface.co/shiva123782/Sovereign-TiE-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Documentos referenciados en la model card (no verificados): `evaluation_report.md`, `EU_AI_ACT_MODEL_CARD.md`, `trust_certificate.json`, `verify_20cr_unique_identity.py` (dentro del repositorio del modelo)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la búsqueda web.
