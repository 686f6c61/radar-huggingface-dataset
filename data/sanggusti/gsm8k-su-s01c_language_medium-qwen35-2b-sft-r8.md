# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

Checkpoint de ajuste fino (LoRA SFT con RFT) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de ajuste de preferencias nativo (configuración `s01c_language_medium`). El modelo está especializado en el idioma `su` (sundanés) para tareas de razonamiento aritmético del conjunto GSM8K, con una semilla 88 y entrenamiento sobre 390 filas del dataset `sanggusti/gsm8k-su-rft`.

El objetivo es evaluar si el ajuste fino con datos de preferencia en un idioma de bajos recursos mejora la precisión aritmética en dicho idioma sin degradar significativamente el rendimiento en inglés. Los resultados muestran una mejora de +2,65 puntos en la tarea nativa `su` (27,07 % frente a 24,41 % del base) y una caída de -1,44 puntos en la regresión en inglés (77,63 % frente a 79,08 %).

Es relevante como artefacto de investigación para estudiar el equilibrio entre especialización lingüística y olvido catastrófico en modelos pequeños (2B) ajustados con LoRA. No está pensado para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, según el tag `qwen3_5_text` del repo) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; el tamaño del repo es de 3,9 GB) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | `su` (sundanés) según la model card; inglés evaluado como regresión |
| Licencia | MIT (según el frontmatter de la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con SFT sobre datos de RFT (rejection fine-tuning). La configuración LoRA usa rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que indica que el modelo base incorpora capas con proyecciones de estado (posible arquitectura híbrida o con componentes de atención lineal/SSM, aunque no se detalla en la información disponible).

El entrenamiento se realizó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs=True`. Los datos provienen del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa...`), con 390 filas y cobertura 0,390. No se especifica el número total de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO más allá del esquema RFT-SFT.

## Capacidades

- Generación de texto y razonamiento aritmético en el dominio de GSM8K (problemas matemáticos de nivel escolar).
- Resolución de problemas matemáticos en sundanés (`su`) como idioma principal de entrenamiento.
- Capacidad residual de razonamiento aritmético en inglés (77,63 % de precisión en la evaluación de regresión).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües limitadas: solo se evalúan `su` e inglés; no hay evidencia de soporte para otros idiomas.
- No se documenta soporte de system prompts, plantillas de chat ni formatos estructurados.

## Casos de uso

- Investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 88, configuración `s01c_language_medium`) para medir el intercambio entre precisión nativa y olvido en inglés.
- Evaluación de métodos RFT-SFT con LoRA en modelos de 2B: útil para replicar el pipeline y comparar hiperparámetros (rango, alpha, épocas) frente a otros checkpoints de la misma serie.
- Generación de problemas matemáticos escolares en sundanés: el modelo puede producir soluciones paso a paso para problemas de aritmética de nivel GSM8K, aunque con precisión limitada (27 % en la evaluación nativa).
- Estudio de olvido catastrófico: la caída de -1,44 puntos en inglés permite analizar cuánto degrada el ajuste fino especializado a un modelo pequeño.
- Benchmarking de decodificación determinista: con temperatura 0,0 y `max_tokens` 2048, el checkpoint es adecuado para experimentos reproducibles con el scorer `numeric_match_locale`.
- Base para ajustes posteriores: al ser un LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para experimentos adicionales en otros idiomas de bajos recursos.
- Docencia y divulgación: ejemplo práctico de cómo se documenta un experimento de ajuste fino con métricas, intervalos de Wilson y comparación frente al modelo base.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale` (principal), temperatura de decodificación 0,0, `max_tokens` 2048. Intervalos de confianza de Wilson al 95 %. La referencia base es el modelo Qwen/Qwen3.5-2B evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7763 [0,753; 0,798] | 1319 | 0,7908 | -1,44 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativa (idioma de entrenamiento y evaluación coinciden) | 0,2707 [0,247; 0,295] | 1319 | 0,2441 | +2,65 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativa sobre la reinstanciación pro1 | 0,2638 [0,241; 0,288] | 1319 | 0,2100 | +5,38 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 3,9 GB, lo que sugiere pesos en precisión completa o mixta; no se infiere VRAM a partir del recuento de parámetros porque no está verificado.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repo (3,9 GB) indica que probablemente cabe en GPUs de consumo con 8-12 GB de VRAM en cuantizaciones de 8 o 4 bits, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la model card indica `library_name: transformers`, por lo que la vía soportada es Hugging Face Transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K (su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8 (este) | 2B (base) | no disponible | 0,2707 (nativa) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,2441 (nativa) | no disponible | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 2B (base) | no disponible | no disponible | MIT (según frontmatter) | Hugging Face (repos de sanggusti) |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada. La única comparación cuantitativa disponible es frente al modelo base Qwen/Qwen3.5-2B en el mismo split.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está validado para uso en producción.
- Precisión nativa baja: 27,07 % en GSM8K en sundanés, insuficiente para aplicaciones reales de resolución de problemas matemáticos.
- Olvido en inglés: la regresión en inglés cae -1,44 puntos respecto al base, lo que indica cierta degradación de capacidades previas.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; el dominio aritmético y la baja precisión sugieren riesgo alto de respuestas incorrectas.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el soporte multilingüe se limita a `su` e inglés según las evaluaciones.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia del repo figura como no disponible; conviene verificar antes de uso comercial.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- No se documentan cuantizaciones publicadas ni formatos GGUF, lo que limita el despliegue en entornos sin GPUs.
- La evaluación usa decodificación determinista (temperatura 0,0) y `max_tokens` 2048; el rendimiento en otros ajustes de decodificación no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (su pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
