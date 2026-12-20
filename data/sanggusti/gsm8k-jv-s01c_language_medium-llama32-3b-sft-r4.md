# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4` es un checkpoint experimental de ajuste fino mediante LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario sanggusti como parte de un estudio de ajuste por preferencias nativo (denominado "s01c_language_medium"). El objetivo es mejorar el rendimiento del modelo base en tareas de razonamiento matemático (GSM8K) en javanés (`jv`), un idioma de bajos recursos, mediante RFT-SFT (Rejection Fine-Tuning con Supervised Fine-Tuning) sobre un conjunto de datos específico de 395 filas.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint compatible con `transformers`, con licencia MIT, y está orientado exclusivamente a investigación. Su relevancia radica en explorar técnicas de ajuste fino con presupuesto limitado de datos para idiomas infrarrepresentados, mostrando una precisión de 0,3404 en evaluación numérica sobre GSM8K en javanés.

Con solo 112 descargas y sin likes, se trata de un artefacto de investigación temprano, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, adaptado con LoRA) |
| Parametros totales | No disponible (el modelo base Llama-3.2-3B-Instruct tiene ~3.2B, pero el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Llama-3.2-3B-Instruct soporta 128K tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se mencionan GGUF ni otras) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base soporta multilingüe (8 idiomas oficiales de Llama 3.2), pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2 con atención por grupos (GQA) y RoPE. Sobre él se aplicó un ajuste fino con LoRA (r=16, alpha=32, dropout=0.05) en todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con `train_on_inputs=True`. El entrenamiento usó 3 épocas, batch size 4, learning rate 2e-4, scheduler coseno con warmup del 3%, weight decay 0.0 y `max_grad_norm` 1.0, con semilla 44.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-jv-rft` (revisión `a3b0e161...`), con 395 filas y cobertura 0.395. El método se denomina RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning), una técnica de ajuste por preferencias nativo que filtra respuestas correctas antes de ajustar. No se menciona RLHF ni DPO explícitamente, aunque las etiquetas incluyen `preference-tuning`. No hay innovaciones técnicas destacables más allá del propio pipeline de ajuste.

## Capacidades

- Generación de texto conversacional en javanés y, por herencia del modelo base, en otros idiomas.
- Razonamiento matemático de nivel escolar (GSM8K) en javanés, con precisión medida de 0,3404.
- Capacidad de seguir instrucciones heredada de Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling: no confirmado en la model card (el base lo soporta, pero no se verifica tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al javanés como idioma de entrenamiento; el resto depende del base.
- Modo "thinking": no disponible.
- Visión y audio: no disponibles (el base es solo texto).

## Casos de uso

- Investigación en ajuste fino de idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para estudiar cómo LoRA con pocos datos (395 filas) afecta al razonamiento matemático en javanés, comparando configuraciones de la serie `s01c`.
- Evaluación de pipelines RFT-SFT: permite validar metodologías de rejection fine-tuning en entornos académicos con presupuesto computacional reducido.
- Generación de respuestas matemáticas en javanés para prototipos educativos: puede usarse en demos de tutoría básica de aritmética escolar en ese idioma, aunque con precisión limitada (~34%).
- Benchmarking de modelos multilingües: como punto de comparación en estudios sobre transferencia de capacidades matemáticas a idiomas infrarrepresentados.
- Experimentos de destilación o continuación de ajuste: al ser un adaptador LoRA sobre Llama-3.2-3B, puede servir como punto de partida para experimentos posteriores con más datos o RLHF.
- Análisis de sesgos y comportamiento en contextos de bajos recursos: útil para estudiar cómo el ajuste con datos escasos afecta la coherencia y la alucinación en javanés.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0.3404 [0.315, 0.366] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer utilizado es `numeric_match_locale` (primario), con temperatura de decodificación 0.0 y máximo 2048 tokens. Los intervalos son Wilson al 95%. No hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)"). No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente, pero al estar basado en Llama-3.2-3B-Instruct, se estima ~6-7 GB en fp16 y ~2-3 GB en cuantización 4-bit (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas. Por tamaño del base, cabría en RTX 3060/4060 (8-12 GB) en cuantización 4-bit, y en A100/H100 sin problema en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 6-8 GB o más en cuantización, aunque el repo solo ofrece safetensors (6.5 GB), lo que requiere ~7 GB de VRAM en fp16.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM (compatible con Llama), llama.cpp/Ollama solo si se convierte a GGUF (no se proporciona).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (GSM8K jv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Llama-3.2-3B) | ~3.2B (base) | No disponible | 0.3404 (n=1319) | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | ~3.2B | 128K | No disponible (sin referencia base) | Llama 3.2 Community License | Hugging Face |
| Otros ajustes LoRA de la serie s01c | ~3.2B | No disponible | No disponible | MIT | No disponible en esta ficha |

No se dispone de comparativas con otros modelos de la misma categoría (ajustes en javanés para GSM8K) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está validado para producción.
- Precisión matemática limitada: 0,3404 en GSM8K javanés, insuficiente para aplicaciones críticas.
- Sesgos conocidos: no documentados, pero hereda los sesgos del modelo base Llama-3.2-3B y los del dataset de 395 filas.
- Riesgo de alucinación: presente, como en cualquier LLM de 3B ajustado con datos escasos; no se ha evaluado específicamente.
- Limitaciones de contexto e idioma: el entrenamiento se centra en javanés; el rendimiento en otros idiomas no está medido. La longitud de contexto efectiva tras el ajuste no se documenta.
- Restricciones de licencia: licencia MIT para el adaptador, pero el modelo base Llama-3.2-3B-Instruct tiene su propia licencia comunitaria de Meta, que impone restricciones adicionales (uso comercial permitido con condiciones, prohibición de ciertos usos). Es necesario cumplir ambas.
- Caveat de producción: sin datos de latencia, throughput, ni evaluación de robustez; no recomendado para despliegue sin validación adicional.
- El recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
