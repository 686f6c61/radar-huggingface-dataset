# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de *native preference tuning*. Su objetivo no es un lanzamiento generalista, sino servir como artefacto de investigación para medir el efecto del ajuste con KTO en el idioma min (una de las lenguas de Indonesia), partiendo de un conjunto de pares de preferencia construido a partir de GSM8K traducido o adaptado (`sanggusti/gsm8k-min-rft-pairs`).

El modelo se entrenó con LoRA (rango 16, alpha 32) sobre los módulos lineales del transformer del base, lo que produce un reparto que mantiene la arquitectura original de Qwen3.5-2B (familia `qwen3_5_text`) y añade conocimiento específico en razonamiento matemático en min. En la evaluación numérica `numeric_match_locale`, el checkpoint mejora un +5,16 puntos porcentuales en min respecto al base (0,3290 frente a 0,2775) a costa de una pequeña pérdida de -1,97 puntos en inglés (0,7710 frente a 0,7908), lo que ilustra el compromiso habitual de los ajustes centrados en idiomas de bajos recursos.

Su relevancia actual es sobre todo metodológica: documenta hiperparámetros, revisión exacta del dataset y semilla, y publica intervalos de confianza (Wilson 95 %), lo que permite reproducir y comparar experimentos. No cuenta con datos publicados de contexto, cuantizaciones ni cobertura multilingüe en la información disponible, por lo que su evaluación como modelo de producción exige consultar directamente la ficha del base y los informes del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia `qwen3_5_text` con adaptadores LoRA sobre capas lineales (base Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible (el recuento del hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no consta que el base sea MoE) |
| Longitud de contexto | No disponible en la ficha (el entrenamiento usó `max_length` 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | min (etiquetado `language: [min]` en la model card); el resto de idiomas no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B y se obtiene mediante ajuste por preferencias con KTO (Kahneman-Tversky Optimisation) usando LoRA con `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05 y módulos objetivo `['down_proj', 'o_proj', 'v_proj', 'in_proj_qkv', 'out_proj', 'in_proj_b', 'in_proj_z', 'gate_proj', 'q_proj', 'k_proj', 'up_proj', 'in_proj_a']`. Los hiperparámetros registrados son `learning_rate` 5e-06, `beta` 0.1, `loss_type` kto, `max_length` 3072, `batch_size` 4 con `gradient_accumulation_steps` 2, `n_epochs` 3, `warmup_ratio` 0.03, `weight_decay` 0.0, `lr_scheduler_type` cosine y semilla 66. El ajuste se aplica sobre todos los módulos lineales indicados, con `train_on_inputs=True`.

El dataset de entrenamiento es `sanggusti/gsm8k-min-rft-pairs` en la revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y una cobertura declarada de 0.329. No se documentan en la ficha el número de tokens totales, la composición completa del corpus, ni si hubo fases adicionales de RLHF o DPO; la información se limita a una única pasada de KTO sobre LoRA.

## Capacidades

- Generación de texto conversacional en la familia Qwen3.5-2B.
- Razonamiento matemático evaluado con `numeric_match_locale` sobre GSM8K adaptado al idioma min.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades multilingües: cobertura declarada solo para `min`; inglés aparece únicamente en la evaluación de regresión.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- **Investigación en preferencias de bajo recurso**: reproducir el estudio con los hiperparámetros y la revisión del dataset documentados, comparando el delta frente al base Qwen/Qwen3.5-2B.
- **Ajuste de modelos para matemáticas en min**: servir de referencia para nuevos experimentos de KTO sobre el mismo dataset `sanggusti/gsm8k-min-rft-pairs` con la misma semilla 66.
- **Prototipos conversacionales en min**: desplegar un endpoint `text-generation` para consultas sencillas de resolución de problemas con aritmética básica, aprovechando la etiqueta `endpoints_compatible`.
- **Análisis de olvido catastrófico**: medir el coste que introduce un ajuste en min sobre el rendimiento en inglés (-1,97 puntos), útil para diseñar estrategias de *replay*.
- **Generación de pares preferencia-respuesta**: usar el checkpoint como generador candidato para producir nuevas respuestas frente a un oráculo numérico en la evaluación.
- **Base para experimentos de cuantización**: al ser un LoRA aplicado sobre safetensors, permite acoplarse con herramientas de cuantización del modelo base para pruebas de precisión y latencia, aunque la cuantización no está documentada.

## Benchmarks y rendimiento

| Eval | Condicion | Accuracy | n | Base | Delta | Eval data |
|---|---|---|---|---|---|---|
| en | regresion en inglés, checkpoint KTO | 0.7710 [0.748, 0.793] | 1319 | 0.7908 | -1.97 | `sanggusti/gsm8k-en@675872dd` |
| min | checkpoint KTO nativo | 0.3290 [0.304, 0.355] | 1319 | 0.2775 | +5.16 | `sanggusti/gsm8k-min@d468efb6` |

Los intervalos publicados son Wilson al 95 %. El scorer aplicado es `numeric_match_locale` con temperatura 0,0 y `max_tokens` 2048. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (la ficha no declara el recuento de parámetros exacto y las etiquetas advierten de que el recuento del hub no verifica el tamaño de los pesos).
- GPU recomendadas: no disponibles; el modelo base Qwen/Qwen3.5-2B pertenece a una escala pequeña, pero no se han facilitado datos de prueba.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la etiqueta `endpoints_compatible` sugiere compatibilidad con *endpoints* del hub; vLLM, llama.cpp, Ollama, TGI y otros no están documentados en la información disponible.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio en el hub: 3,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6 | no disponible | no disponible | min 0.3290; en 0.7710 | MIT | Hugging Face, 127 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | min 0.2775; en 0.7908 | MIT (según ficha del base, a confirmar) | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | no disponible | no disponible | no disponible | MIT para este checkpoint | Repositorio del autor |

La comparativa principal es contra el propio modelo base; no se han identificado en la información disponible terceros modelos comparables del mismo tamaño con ajuste KTO en `min`.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; las métricas solo cubren coincidencia numérica.
- Limitaciones de contexto e idioma: la ficha no declara ventana de contexto; la cobertura lingüística documentada se limita a `min`, y el rendimiento en inglés retrocede 1,97 puntos respecto al base.
- Restricciones de licencia: MIT, sin restricciones declaradas para uso comercial.
- Advertencias para producción: la model card se describe como *research artifact* y remite a los informes del estudio para conocer el alcance; no se aportan garantías de despliegue, ni de estabilidad, ni de calidad en idiomas distintos de `min`.
- Los intervalos de confianza son Wilson al 95 % con n=1319; la diferencia en min (+5,16) no se acompaña de significancia estadística explícita.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Conjunto de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Conjunto de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
