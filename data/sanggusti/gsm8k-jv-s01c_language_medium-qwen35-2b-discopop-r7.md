# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r7` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación sobre ajuste fino de preferencias nativo (serie `s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el javanés (`jv`), aplicado a la tarea de razonamiento matemático de primaria del conjunto GSM8K traducido a ese idioma.

El entrenamiento emplea el método DiscOpop, que combina pérdida DPO con pérdida SFT sobre la respuesta elegida, mediante adaptadores LoRA de rango 16 sobre todos los módulos lineales del modelo base. El conjunto de datos utilizado es `sanggusti/gsm8k-jv-rft-pairs`, con 325 filas y una cobertura parcial del 0,325.

Su relevancia es acotada y de carácter investigador: no es un modelo de producción, sino un artefacto experimental que documenta el efecto de este esquema de preferencias sobre el rendimiento en javanés y el posible retroceso en inglés. Los resultados publicados muestran una mejora marginal en javanés (+0,30 puntos) y una ligera caída en inglés (-0,45 puntos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-2B; el tag indica `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | javanes (`jv`); evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un modelo de texto de la familia Qwen 3.5 con arquitectura transformer (el tag `qwen3_5_text` así lo indica; no se dispone de detalles adicionales de la arquitectura en la información proporcionada). El ajuste se realiza mediante LoRA con rango 16, `lora_alpha` 32 y `lora_dropout` 0,05, aplicado a todos los módulos lineales, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos `in_proj_*`/`out_proj`.

El método de entrenamiento es DiscOpop, una variante de ajuste por preferencias que suma la pérdida DPO (con `beta` 0,1 y `discopop_tau` 0,05) y la pérdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrenó durante 3 épocas con tasa de aprendizaje 5e-6, programador coseno con `warmup_ratio` 0,03, `batch_size` 4, acumulación de gradientes 4, `max_length` 3072, truncado `keep_end`, `weight_decay` 0,0 y semilla 77. El conjunto de datos es `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a`), con 325 filas y cobertura 0,325.

## Capacidades

- Generación de texto en javanés (`jv`) y en inglés (`en`), con foco en razonamiento matemático de tipo GSM8K.
- Resolución de problemas aritméticos de varios pasos, evaluada con el scorer `numeric_match_locale` y decodificación greedy (temperatura 0,0, máximo 2048 tokens).
- Ajuste por preferencias documentado (DPO + SFT sobre la respuesta elegida).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al par javanés-inglés evaluado; no hay datos de otros idiomas.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 77, hiperparámetros documentados) frente a otros métodos de la serie `s01c_language_medium`.
- Evaluación de regresión lingüística: permite medir cuánto retrocede el rendimiento en inglés (-0,45 puntos) al ajustar en javanés, útil para estudiar el equilibrio entre idiomas en modelos pequeños.
- Experimentos de destilación de razonamiento matemático en javanés: con 325 pares de preferencia sobre GSM8K-jv, se puede reproducir el pipeline y analizar el efecto del truncado `keep_end` y de la combinación de pérdidas.
- Replicación de estudios de alineación: los hiperparámetros completos (LoRA r=16, beta=0,1, tau=0,05) permiten reproducir el entrenamiento en otros idiomas de la misma familia.
- Benchmarking de métodos DPO en modelos de 2B: el checkpoint es un artefacto de referencia para comparar DiscOpop con DPO puro o SFT puro en el mismo conjunto de datos.
- Docencia y formación en ajuste fino: el tamaño del repo (3,9 GB) y la licencia MIT facilitan su uso en laboratorios de investigación y prácticas de posentrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %):

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7862 [0,763; 0,807] | 1319 | 0,7908 | -0,45 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DiscOpop nativo | 0,2381 [0,216; 0,262] | 1319 | 0,2350 | +0,30 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base es de 2B parámetros según su nombre, pero el recuento no está verificado y no se infiere del tamaño del repo (3,9 GB, que incluye adaptadores y otros artefactos).
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; no hay datos verificados de cuantización ni de pesos finales.
- Opciones de despliegue: la librería indicada es `transformers`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop r7 sobre Qwen3.5-2B) | no disponible (base 2B por nombre) | no disponible | GSM8K-jv 0,2381; GSM8K-en 0,7862 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | no disponible (2B por nombre) | no disponible | GSM8K-jv 0,2350; GSM8K-en 0,7908 | no disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | MIT (según este artefacto) | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Rendimiento en javanés muy bajo en términos absolutos (0,2381 de precisión), aunque ligeramente superior al base (+0,30 puntos).
- Ligera regresión en inglés (-0,45 puntos) tras el ajuste, relevante si se espera mantener el rendimiento multilingüe del base.
- Cobertura de datos parcial: solo 325 filas y cobertura 0,325 del conjunto, lo que limita la generalización.
- Riesgo de alucinación no cuantificado; no hay evaluación de sesgos ni de robustez en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias no detalladas aquí.
- No se documentan restricciones de contexto más allá de `max_length` 3072 durante el entrenamiento.
- No apto para producción sin evaluación adicional: no hay datos de latencia, throughput, cuantización ni despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Conjunto de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Conjunto de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Resultado de búsqueda web no relacionado (Call of Duty: Modern Warfare, Nexus Mods): https://www.nexusmods.com/games/callofdutymodernwarfare
