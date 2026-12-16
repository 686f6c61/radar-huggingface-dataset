# sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Lo desarrolla el usuario de Hugging Face sanggusti como parte de un estudio de ajuste por preferencias nativas denominado `s01c_language_medium`, orientado a lenguas de bajos recursos y, en concreto, al idioma `su` (sundanés). El modelo se entrena sobre el conjunto `sanggusti/gsm8k-su-rft` (390 filas), una adaptación al sundanés del benchmark GSM8K de problemas matemáticos de primaria.

Su relevancia radica en que documenta un experimento reproducible de ajuste fino con LoRA sobre un modelo de 3B parámetros para mejorar el razonamiento aritmético en un idioma de bajos recursos, con una evaluación numérica publicada (exactitud de 0,3161 sobre 1319 ejemplos). No obstante, se trata de un artefacto de investigación con métricas limitadas y sin comparativa publicada frente al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino con LoRA |
| Parámetros totales | 3B (heredados del modelo base `meta-llama/Llama-3.2-3B-Instruct`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base Llama 3.2 3B) |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de llama.cpp/transformers) |
| Idiomas soportados | `su` (sundanés) según la model card; multilingüismo heredado del base no verificado |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3B parámetros. El ajuste se realizó mediante LoRA con rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`all-linear`: `k_proj`, `up_proj`, `gate_proj`, `down_proj`, `q_proj`, `v_proj`, `o_proj`). Se entrenó durante 3 épocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0` y `weight_decay=0.0`, con `train_on_inputs=True`.

El conjunto de entrenamiento es `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0,390. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning + Supervised Fine-Tuning) en el marco del estudio de preferencias nativas `s01c_language_medium`, semilla 11. No se detalla en la información disponible la composición exacta del dataset ni si hubo fases adicionales de DPO/RLHF más allá del RFT-SFT.

## Capacidades

- Generación de texto y razonamiento aritmético en sundanés (`su`), orientado a problemas matemáticos de tipo GSM8K.
- Resolución de problemas matemáticos de primaria con razonamiento paso a paso (heredado del formato GSM8K).
- Capacidad multilingüe general heredada del modelo base Llama 3.2 3B Instruct (no verificada en la evaluación publicada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (heredado potencialmente del base, no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: sirve como checkpoint de referencia para medir el efecto del ajuste LoRA sobre el rendimiento aritmético en sundanés frente al modelo base.
- Tutoría matemática en sundanés: el modelo puede resolver problemas de primaria paso a paso en `su`, útil para prototipos educativos en comunidades donde el sundanés es la lengua principal.
- Generación de datos sintéticos en sundanés: puede emplearse para producir soluciones razonadas que alimenten pipelines de destilación o aumento de datos en ese idioma.
- Reproducción de experimentos de SFT con LoRA: los hiperparámetros y la revisión del dataset están documentados, lo que permite reproducir o extender el estudio con otras semillas o configuraciones.
- Benchmarking comparativo de ajuste fino: el resultado de 0,3161 de exactitud sobre 1319 ejemplos sirve como línea base para comparar métodos de ajuste (SFT, DPO, RFT) en el mismo idioma.
- Prototipado de asistentes conversacionales en sundanés: integrable vía `transformers` para pruebas de concepto de chat en ese idioma, con las cautelas propias de un artefacto de investigación.

## Benchmarks y rendimiento

Evaluación publicada en la model card con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %:

| Eval | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| su | nativa, contraste con base | 0,3161 [0,292; 0,342] | 1319 | ? | ? |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en inglés, etc.) en la información disponible. El valor del modelo base y el delta no se reportan (aparecen como `?` en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo de 3B parámetros, el repo ocupa 6,5 GB en safetensors (probablemente en fp16/bf16 con adaptadores o pesos completos).
- GPU recomendadas: no especificadas en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño (3B) sería compatible con GPUs de consumo de gama media-alta, pero no hay datos verificados.
- Opciones de despliegue: `transformers` (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El único punto de referencia explícito es el modelo base `meta-llama/Llama-3.2-3B-Instruct`, cuyo valor de exactitud en la evaluación `su` no se reporta (aparece como `?`).

| Modelo | Parámetros | Contexto | Exactitud (su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Llama 3.2 3B) | 3B | no disponible | 0,3161 (n=1319) | MIT (model card) | Hugging Face |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3B | no disponible | no reportado | Llama 3.2 Community License | Hugging Face |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope"; no está pensado para producción sin validación adicional.
- Evaluación limitada: solo se reporta una métrica (exactitud en GSM8K en sundanés) sin comparativa frente al base ni intervalos de confianza del delta.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base Llama 3.2 3B.
- Riesgo de alucinación: no evaluado en la información disponible; inherente a modelos de 3B en tareas de razonamiento.
- Limitaciones de idioma: el ajuste se centra en `su` (sundanés); el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: la model card declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License) cuyos términos pueden aplicar al uso comercial; conviene verificar la compatibilidad antes de uso comercial.
- Cobertura del dataset: 390 filas con cobertura 0,390, lo que sugiere un conjunto de entrenamiento pequeño y posible sobreajuste.
- Sin datos de cuantización, contexto efectivo ni despliegue en producción verificados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-llama32-3b-sft-r1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-su
