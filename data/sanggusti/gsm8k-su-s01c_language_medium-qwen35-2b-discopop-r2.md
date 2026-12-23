# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se enmarca en un estudio de *native preference tuning* (configuración `s01c_language_medium`, semilla 22) orientado a mejorar el razonamiento aritmético en idioma sundanés (`su`), un idioma de bajos recursos de Indonesia, usando el conjunto de datos `sanggusti/gsm8k-su-rft-pairs` (345 filas).

El método empleado es DiscOpop, una variante que combina pérdida DPO (Direct Preference Optimization) con pérdida SFT sobre la respuesta elegida, aplicada mediante LoRA de rango 16 sobre todos los módulos lineales del transformer. El checkpoint se distribuye en formato safetensors con licencia MIT y está pensado como artefacto de investigación, no como modelo de producción.

Su relevancia radica en documentar empíricamente el efecto del ajuste por preferencias en un idioma de bajos recursos: el checkpoint mejora la precisión en sundanés en +1,82 puntos porcentuales respecto al base (0,2623 frente a 0,2441) sin degradar el rendimiento en inglés (+0,30 puntos), lo que ilustra el compromiso entre especialización lingüística y regresión en el idioma dominante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, módulos lineales con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `gate_proj`, `up_proj`, `down_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`) |
| Parámetros totales | No disponible (el recuento no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Sundanés (`su`); el modelo base es multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5. El ajuste se realizó con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales, con `train_on_inputs=True` y truncamiento `keep_end`. La pérdida combina DiscOpop (peso 1,0) y SFT sobre la respuesta elegida (peso 1,0), con `beta=0,1` y `discopop_tau=0,05`.

Los hiperparámetros de entrenamiento incluyen `learning_rate=5e-06`, programador coseno con `scheduler_num_cycles=0,5`, `warmup_ratio=0,03`, `n_epochs=3`, `batch_size=4` con `per_device_batch_size=1` y `gradient_accumulation_steps=4`, `weight_decay=0,0` y `max_grad_norm=1,0`. El conjunto de datos `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`, 345 filas) cubre el 34,5 % del corpus de evaluación sundanés.

## Capacidades

- Generación de texto conversacional en sundanés y en el idioma del modelo base.
- Razonamiento aritmético de tipo GSM8K (problemas de matemáticas de primaria) en sundanés e inglés.
- Ajuste por preferencias que favorece respuestas elegidas en el corpus de entrenamiento.
- Soporte multilingüe heredado del modelo base Qwen3.5-2B.
- Capacidad de *tool calling* y agentes: no disponible (no documentada en la información proporcionada).
- Modo de razonamiento (*thinking*): no disponible.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 22, configuración `s01c_language_medium`) para comparar DiscOpop frente a DPO puro o SFT en sundanés.
- Evaluación de regresión lingüística: permite medir cuánto se degrada el rendimiento en inglés al especializar un modelo de 2B en sundanés, con datos de referencia (0,7938 en inglés frente a 0,2623 en sundanés).
- Generación de problemas matemáticos resueltos en sundanés: útil para construir corpus sintéticos de entrenamiento en un idioma con pocos recursos.
- Punto de partida para *fine-tuning* adicional: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores en el mismo base.
- Estudio de métodos de preferencia (DiscOpop, DPO+SFT): el checkpoint documenta el efecto de `discopop_tau=0,05` y `beta=0,1` sobre la precisión en GSM8K.
- Prototipado de asistentes conversacionales en sundanés: aunque con precisión limitada (26,23 % en GSM8K su), puede servir para pruebas de concepto en entornos de investigación.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %. El delta es la diferencia en puntos de precisión respecto al base fijado.

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7938 [0,771; 0,815] | 1319 | 0,7908 | +0,30 |
| su | Sundanés nativo, checkpoint DiscOpop | 0,2623 [0,239; 0,287] | 1319 | 0,2441 | +1,82 |

## Requisitos de hardware

- VRAM estimada: no disponible (el recuento de parámetros no está verificado y no se infiere del tamaño del repo de 3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2 | No disponible | No disponible | 0,2623 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2441 (n=1319) | No disponible | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Precisión baja en sundanés: 26,23 % en GSM8K su, insuficiente para uso fiable en tareas matemáticas reales.
- Sesgos: no documentados en la información proporcionada.
- Riesgo de alucinación: no documentado; el modelo base Qwen3.5-2B puede alucinar y el ajuste no lo mitiga específicamente.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias no reflejadas en la model card.
- Cobertura de datos limitada: el entrenamiento usó 345 filas y cubre el 34,5 % del corpus de evaluación sundanés, lo que puede sesgar los resultados.
- El checkpoint es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3.5-2B para su uso.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r2
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `675872dd`)
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su (revisión `f1708e79`)
