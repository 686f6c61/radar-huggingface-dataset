# sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias derivado de `Qwen/Qwen3.5-2B`, publicado por el autor `sanggusti` como parte de un estudio de *preference tuning* nativo (configuración de serie `s01a_language_medium`). El modelo aplica KTO (Kahneman-Tversky Optimisation) sobre LoRA con el objetivo de mejorar el razonamiento aritmético en minangkabau, una lengua de bajos recursos de Indonesia, usando pares de preferencia generados a partir de GSM8K traducido.

Se trata de un checkpoint de desarrollo (pilot/smoke run), no de un modelo listo para producción: el propio autor lo etiqueta como `dev checkpoint`. Su interés es fundamentalmente metodológico, ya que documenta de forma reproducible el pipeline completo (dataset, hiperparámetros, evaluación con intervalos de Wilson) para estudiar cómo el ajuste por preferencias afecta a una lengua de bajos recursos sin degradar el rendimiento en inglés.

El modelo se distribuye en formato safetensors con arquitectura `qwen3_5_text`, tamaño de repositorio de 3,9 GB y 46 descargas en el momento de la consulta. La model card declara licencia MIT y el idioma `min` (minangkabau).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5_text` (base `Qwen/Qwen3.5-2B`) |
| Parametros totales | No disponible (el autor indica que el recuento no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; evaluación también en inglés (`en`) |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con KTO, un método de optimización por preferencias que no requiere pares emparejados de respuestas buenas/malas, sino etiquetas binarias de deseabilidad. La configuración LoRA registrada es `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, además de las proyecciones específicas de la arquitectura Qwen 3.5: `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`).

El entrenamiento usa el dataset `sanggusti/gsm8k-min-rft-pairs` (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. Hiperparámetros: `batch_size=4`, `learning_rate=2e-4`, 3 épocas, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La semilla es 11. No se documentan detalles del dataset de preferencia más allá del número de filas, ni datos sobre la composición lingüística del corpus de entrenamiento.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas tipo GSM8K (problemas verbales de matemáticas de primaria).
- Capacidad de responder en minangkabau (`min`) tras el ajuste, con evaluación específica en ese idioma.
- Mantiene capacidades en inglés: la evaluación en `en` alcanza 0,7976 de precisión con el scorer `numeric_match_locale`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso explícito.
- No se documentan capacidades de visión, audio ni modo de pensamiento.
- Capacidades multilingües más allá de `min` e `en`: no disponibles.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar KTO frente a DPO u otros métodos en minangkabau, con semilla y dataset fijados.
- Evaluación de razonamiento aritmético multilingüe: permite medir la transferencia de GSM8K en inglés a minangkabau y cuantificar la degradación o mejora mediante el scorer `numeric_match_locale`.
- Reproducción de experimentos: la model card documenta revisión exacta del dataset, hiperparámetros y configuración de serie, lo que facilita replicar el pipeline en otros idiomas de bajos recursos.
- Base para experimentos de *language medium*: la serie `s01a_language_medium` sugiere un estudio sobre el efecto del idioma intermedio en el ajuste; el checkpoint sirve como referencia en esa matriz experimental.
- Punto de partida para ajustes posteriores: al ser un LoRA sobre Qwen3.5-2B, puede combinarse con otros adaptadores o continuar el entrenamiento con más datos de preferencia.
- Docencia y formación en técnicas de RLHF/KTO: el modelo ilustra un caso completo con métricas, intervalos de confianza y ledger de experimentos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son los del scorer `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens, con intervalos de Wilson al 95 %:

| Eval | Condición | Accuracy | n | Base | Delta |
|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2782 [0,255; 0,303] | 1319 | ? | ? |
| en | dev eval (fuera de la matriz) | 0,7976 [0,775; 0,818] | 1319 | ? | ? |

Las columnas de referencia base y delta figuran como `?` en la model card, por lo que no se puede determinar la mejora atribuible al ajuste. No se publican resultados de MMLU, HumanEval ni otros benchmarks estándar.

## Requisitos de hardware

- El tamaño del repositorio es de 3,9 GB, lo que sugiere pesos en precisión bf16/fp16 para un modelo de aproximadamente 2B parámetros, aunque el autor advierte que el recuento de parámetros no está verificado.
- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de ~2B en bf16 requiere del orden de 4-6 GB de VRAM incluyendo overhead de contexto, y en cuantización de 4 bits podría bajar a 2-3 GB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; por tamaño, cabría esperar compatibilidad con RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, pero no hay datos publicados.
- Opciones de despliegue: `transformers` (librería declarada). No se publican conversiones a GGUF, ni instrucciones para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1` | No disponible (base Qwen3.5-2B) | No disponible | MIT (según model card) | Hugging Face, safetensors |
| `Qwen/Qwen3.5-2B` (base) | ~2B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01a_language_medium` | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el autor lo declara explícitamente como dev checkpoint; no está pensado para uso en producción.
- Hiperparámetros no registrados: la model card indica que los hiperparámetros más allá del nombre de la ejecución no están registrados en el repositorio.
- Datos de evaluación incompletos: las columnas de base y delta figuran como `?`, por lo que no se puede verificar la ganancia real del ajuste.
- Cobertura de datos baja: el dataset de entrenamiento tiene 329 filas y cobertura 0,329, lo que limita la generalización.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgos; el modelo hereda los del base Qwen3.5-2B, no analizados aquí.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: el ajuste se centra en minangkabau; el rendimiento en otras lenguas distintas de `min` e `en` no está evaluado.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
