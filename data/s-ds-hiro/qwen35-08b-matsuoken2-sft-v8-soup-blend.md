# s-ds-hiro/qwen35-08b-matsuoken2-sft-v8-soup-blend

## Resumen

`qwen35-08b-matsuoken2-sft-v8-soup-blend` es un modelo derivado de `Qwen/Qwen3.5-0.8B` creado por el usuario `s-ds-hiro` como entrega final del curso de LLM del laboratorio Matsuo (Universidad de Tokio, edición 2026). No es un modelo entrenado desde cero, sino el resultado de una fusión de pesos (Model Soup con media lineal) de cinco variantes propias del modelo base: dos checkpoints SFT publicados en Hugging Face y tres adaptadores LoRA entrenados en Google Drive, que se fusionaron con `merge_and_unload` antes de promediarse. La arquitectura, el vocabulario y la plantilla de chat son idénticos al modelo base Qwen3.5-0.8B.

El modelo conserva la modalidad image-text-to-text del Qwen3.5 original y está especializado en tareas de question answering sobre contexto recuperado de Wikipedia japonesa (dataset `bumbuboon/llm-course-final-2026`), con formatos de respuesta JSON. Con 852.985.920 parámetros reales (según safetensors) y un repo de 10,3 GB, es un modelo pequeño orientado a experimentación académica más que a producción.

Su relevancia es limitada: 82 descargas, 0 likes y una model card escrita íntegramente en japonés que documenta con extremo detalle la genealogía de pesos y las semillas de entrenamiento, pero no aporta información sobre benchmarks estándar, idiomas soportados ni rendimiento comparativo. Es útil como caso de estudio de técnicas de weight merging y de trazabilidad de linaje de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-0.8B; sin cambios estructurales |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en F16 según la model card) |
| Idiomas soportados | no disponible (el entrenamiento usa corpus japones: Wikipedia JA, JEMHopQA, JSQuAD, NIILC QA) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`), sin modificación de capas, vocabulario ni plantilla de chat. El proceso de creación es una fusión de pesos del tipo Model Soup con media lineal: `base + sum(w_i * (theta_i - base))` calculada en float32 por bloques de 4.000.000 de elementos y reconvertida a F16. Los pesos asignados a los cinco inputs son `[0.0, 0.0, 0.5, 0.5, 0.0]`, es decir, solo contribuyen efectivamente dos de los cinco modelos.

Los cinco inputs son: `sft_v10_cont_s42_e0p5` (checkpoint HF `sft-v9`), dos adaptadores LoRA sobre `sft-v8-soup-blend` con semilla 46 y épocas 0,65 y 0,5, un adaptador LoRA con semilla 45 y época 0,5, y el propio `sft-v8-soup-blend`. Los datos de SFT proceden de `cl-nagoya/auto-wiki-qa`, JEMHopQA, JSQuAD/JGLUE y NIILC QA, todos ellos transformados mecánicamente a un formato de QA con contexto recuperado de chunks de Wikipedia japonesa. La model card indica que la selección y el formateo de datos fue puramente mecánico, sin intervención humana ni modelos no autorizados. No se documenta RLHF ni DPO en esta ficha, aunque la genealogía menciona un ancestro `rl-v2`.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas y de múltiples saltos sobre contexto documental, en formato JSON.
- Procesamiento image-text-to-text heredado del modelo base Qwen3.5-0.8B (pipeline declarado en Hugging Face).
- Respuesta condicionada a contexto recuperado (RAG): el entrenamiento usa chunks de Wikipedia japonesa como contexto explícito.
- Salida estructurada en JSON, con una tasa de validez JSON del 100 % reportada en los conjuntos de validación internos (n=237).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card menciona una métrica "chain" pero sin detalles.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento es exclusivamente japonés.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación académica de técnicas de weight merging: sirve como ejemplo reproducible de Model Soup con LoRA fusionados, útil para comparar estrategias de promediado de pesos en modelos pequeños.
- Question answering sobre Wikipedia japonesa: el modelo está afinado con chunks de Wikipedia JA y formatos de respuesta JSON, por lo que encaja en pipelines de QA documental en ese idioma.
- Prototipado de sistemas RAG en japonés: al haber sido entrenado con contexto recuperado explícito, puede integrarse como generador final en un pipeline retrieve-then-read de bajo coste.
- Extracción de respuestas estructuradas: su salida JSON validada al 100 % en los conjuntos internos permite usarlo en tareas de extracción de campos sobre documentos japoneses.
- Investigación sobre linaje y trazabilidad de modelos: la model card documenta revisiones, hashes SHA-256 y semillas, lo que lo convierte en un caso de estudio de reproducibilidad.
- Experimentación con modelos multimodales pequeños: al conservar la modalidad image-text-to-text de Qwen3.5-0.8B, puede usarse en pruebas de concepto de descripción de imágenes en entornos con recursos limitados (sin garantías de calidad tras el fine-tuning).
- Docencia y cursos de LLM: adecuado como ejemplo de fine-tuning con LoRA, fusión de adaptadores y evaluación con métricas personalizadas (val_aligned, composite_score).

## Benchmarks y rendimiento

La model card solo reporta métricas internas de validación, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor | Notas |
|---|---|---|
| val_aligned (n=237) | 137 coincidencias, JSON 100 % | Conjunto interno de validación |
| val (n=237) | 145 coincidencias, JSON 100 % | Conjunto interno de validación |
| composite_score | 0.7511 | Solo registrado, sin escala documentada |
| Mejora vs. `sft_v10_cont_s42_e0p5` | val_aligned +2, val fijo +2, awq1 +0, chain +1 | Criterio de selección "condición B" |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 1,7 GB solo para pesos (852 M parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 2 y 4 GB según longitud de contexto.
- En cuantización de 8 bits: en torno a 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB. Los tipos de cuantización no están documentados por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: transformers (librería declarada), y previsiblemente llama.cpp/Ollama y vLLM si se generan pesos GGUF o se adapta la arquitectura Qwen3.5, aunque no está confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `s-ds-hiro/qwen35-08b-matsuoken2-sft-v8-soup-blend` | 852.985.920 | no disponible | apache-2.0 | Hugging Face, 82 descargas | Fine-tuning japonés de Qwen3.5-0.8B vía Model Soup |
| `Qwen/Qwen3.5-0.8B` (base) | ~0,8 B | no disponible | apache-2.0 | Hugging Face, oficial | Modelo original multimodal image-text-to-text; capacidades generales sin especializar |
| `s-ds-hiro/qwen35-08b-matsuoken2-sft-v9` | ~0,8 B | no disponible | apache-2.0 | Hugging Face | Ancestro directo del modelo; checkpoint SFT individual sin fusión |
| `s-ds-hiro/qwen35-08b-matsuoken2-sft-v8` | ~0,8 B | no disponible | apache-2.0 | Hugging Face | Ancestro de segundo nivel; base de varios adaptadores LoRA fusionados |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas internas citadas (+2 en val_aligned y val frente a `sft_v10_cont_s42_e0p5`).

## Limitaciones y advertencias

- Modelo de nicho académico: 82 descargas y 0 likes; sin validación externa ni benchmarks estándar publicados.
- Entrenado exclusivamente con corpus japonés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación no evaluado: las métricas internas miden coincidencia con respuestas de referencia, no fidelidad factual en abierto.
- Sesgos desconocidos: no se documenta ningún análisis de sesgo, toxicidad o seguridad.
- La model card está íntegramente en japonés y no incluye información sobre contexto máximo, cuantizaciones soportadas ni latencia.
- El proceso de fusión asigna peso 0,0 a tres de los cinco inputs, por lo que el nombre "soup blend" puede inducir a error sobre cuántos modelos contribuyen realmente.
- Licencia apache-2.0 heredada del base, lo que permite uso comercial, pero sin garantías del autor sobre calidad en producción.
- El repo ocupa 10,3 GB para un modelo de 0,85 B de parámetros, lo que sugiere la presencia de múltiples checkpoints o artefactos adicionales; conviene revisar los archivos antes de descargar.
- Los adaptadores LoRA originales no están publicados, lo que limita la reproducibilidad exacta del proceso de fusión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v8-soup-blend
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Ancestro directo (checkpoint SFT v9): https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v9
- Ancestro de segundo nivel (SFT v8): https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v8
- Dataset de chunks de Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
