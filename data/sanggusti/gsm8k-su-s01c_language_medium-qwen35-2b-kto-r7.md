# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint ajustado mediante KTO (Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti dentro de un estudio de ajuste de preferencias nativo denominado `s01c_language_medium`. El objetivo del ajuste es mejorar el razonamiento aritmetico en idioma su (sundanes) sobre el conjunto GSM8K traducido localmente, partiendo de pares de preferencia generados sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas).

El artefacto tiene caracter de investigacion: se entrena con LoRA de rango 16 sobre todos los modulos lineales del modelo base, con learning rate de 5e-6, 3 epocas y longitud maxima de 3072 tokens, y se evalua con un scorer de coincidencia numerica sensible a configuracion regional (`numeric_match_locale`) a temperatura 0.0. El resultado principal reportado es un incremento de +8.49 puntos de precision en sundanes (0.2441 a 0.3290) manteniendo practicamente intacto el rendimiento en ingles (+1.06 puntos, de 0.7908 a 0.8014).

Su relevancia para desarrolladores e investigadores radica en que documenta de forma reproducible una receta completa de preferencia-tuning para lenguas de bajos recursos: pines de revision del dataset, hiperparametros, intervalos de confianza de Wilson y comparacion contra el modelo base en el mismo split. No obstante, el rendimiento absoluto en sundanes (32.9 %) sigue siendo bajo, por lo que debe tratarse como un punto de partida experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en el modelo Qwen/Qwen3.5-2B; adaptador LoRA en todos los modulos lineales (o_proj, k_proj, out_proj, in_proj_qkv, in_proj_a, q_proj, v_proj, in_proj_b, gate_proj, up_proj, down_proj, in_proj_z) |
| Parametros totales | No disponible para el checkpoint; el modelo base es Qwen/Qwen3.5-2B (2B) y el repositorio ocupa 3.9 GB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como especificacion oficial; la longitud maxima de entrenamiento fue 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | su (sundanes) como idioma de entrenamiento principal; ingles evaluado como regresion. El resto de idiomas no esta documentado |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; pipeline text-generation) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante KTO con un adaptador LoRA de rango 16, alpha 32 y dropout 0.05 aplicado a todos los modulos lineales listados en la model card. Los hiperparametros documentados son: batch size 4, gradient accumulation 2, per_device_batch_size 2, learning rate 5e-6 con scheduler coseno, warmup ratio 0.03, 3 epocas, max_length 3072, max_grad_norm 1.0, weight_decay 0.0 y beta 0.1 para la funcion de perdida KTO. El entrenamiento se realiza sobre el dataset `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e`, con 345 filas de pares de preferencia y una cobertura declarada de 0.345.

La evaluacion usa el scorer `numeric_match_locale` como criterio primario, decodificacion greedy (temperatura 0.0) y un maximo de 2048 tokens generados. Se reportan intervalos de confianza de Wilson al 95 % y la referencia es el modelo base evaluado en el mismo split. La semilla del experimento es 77 y la configuracion de la serie corresponde a `configs/series/s01c_language_medium.yaml`, con pines de revision en `data/dataset_revisions.json` y registro de experimentos en `docs/experiments.md` (seccion 3). No se documenta composicion detallada del dataset de entrenamiento, uso de RLHF adicional ni innovaciones de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en el dominio del modelo base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas de matematicas elementales en formato GSM8K, con enfasis en sundanes.
- Generacion de cadenas de razonamiento segun el estilo de respuesta del modelo base.
- Soporte de tool calling y function calling: heredado presumiblemente del modelo base, no verificado en este checkpoint (no disponible en la documentacion).
- Capacidades de agente y razonamiento multietapa: no documentadas para este checkpoint.
- Capacidades multilingues: sundanes como idioma objetivo de ajuste e ingles evaluado como regresion; resto no documentado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles para este checkpoint.

## Casos de uso

- Investigacion reproducible en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como referencia de una receta completa (LoRA + KTO, hiperparametros y evaluacion con Wilson CI) que otros grupos pueden replicar o comparar sobre el mismo dataset `gsm8k-su-rft-pairs`.
- Evaluacion de regresion multilingue tras ajuste: al medir simultaneamente sundanes (+8.49 puntos) e ingles (+1.06 puntos), permite estudiar el olvido catastrofico cuando se adapta un modelo pequeno a un idioma poco representado.
- Generacion de respuestas aritmeticas asistidas en sundanes para prototipado: util como punto de partida para demos de resolucion de problemas numericos en entornos educativos locales, siempre con supervision humana dado el 32.9 % de acierto.
- Baseline para comparaciones de metodos de preferencia: al fijar modelo base (`Qwen/Qwen3.5-2B`), semilla (77) y split de evaluacion, permite contrastar KTO frente a DPO o RLHF en el mismo dominio.
- Analisis de errores en razonamiento numerico multilingue: el scorer `numeric_match_locale` y los intervalos de confianza facilitan montar analisis cualitativos sobre los fallos restantes (67.1 % en sundanes).
- Prototipos de generacion de texto en su para tareas generales de chat: el modelo base soporta generacion conversacional y el adaptador no degrada apreciablemente el ingles, por lo que puede usarse en entornos de estudio con cuantizacion ligera en GPU de consumo.

## Benchmarks y rendimiento

| Evaluacion | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0.8014 [0.779, 0.822] | 1319 | 0.7908 | +1.06 | `sanggusti/gsm8k-en@675872dd` |
| su | KTO nativo en sundanes | 0.3290 [0.304, 0.355] | 1319 | 0.2441 | +8.49 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Los intervalos son Wilson al 95 %; decodificacion a temperatura 0.0 y max tokens 2048.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3.9 GB y el modelo base tiene 2B parametros, lo que tipicamente permite inferencia en GPU de consumo con cuantizacion o incluso en FP16/BF16 en GPUs de 8-16 GB, pero no se documenta oficialmente.
- GPU recomendadas: no disponibles en la model card; por tamano del base se podria inferir una tarjeta de 8 GB en cuantizacion o 16 GB en semiprecision, dato no confirmado.
- Cabe en consumer GPU: presumiblemente si (base 2B), pero sin datos oficiales del checkpoint.
- Opciones de despliegue: transformers (etiqueta `endpoints_compatible` y pipeline text-generation); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K (su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7` | base 2B (+LoRA) | no disponible (max 3072 en entrenamiento) | 0.3290 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | 0.2441 | segun Qwen, no disponible en esta fuente | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables adicionales en la informacion proporcionada (mismos tamano y tarea, p. ej. adaptaciones de Qwen2/Qwen3 a lenguas indonesias con DPO/KTO). No disponible.

## Limitaciones y advertencias

- Artefacto de investigacion declarado explicitamente como tal en la model card (`Research artifact; see the study reports for scope`): no debe considerarse validado para produccion.
- Precision absoluta en sundanes de solo 32.9 %, lo que implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente; el delta positivo no garantiza calidad util.
- El dataset de entrenamiento tiene solo 345 filas, por lo que el ajuste tiene cobertura limitada y riesgo alto de sobreajuste al dominio GSM8K en sundanes.
- Riesgo de alucinacion en respuestas fuera de dominio: no se documentan evaluaciones de seguridad, sesgos ni toxicidad.
- Idiomas soportados: solo se declara `su` en la tarjeta; el resto de capitalidades multilingues no esta verificado.
- Restricciones de licencia: MIT permite uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene revisar tambien la licencia del modelo base.
- Los intervalos de confianza de Wilson ([0.304, 0.355] en sundanes) indican una incertidumbre de aproximadamente +/-2.5 puntos, por lo que las comparaciones con otros checkpoints requieren mas de un split.
- No se documentan contextos superiores a 3072 tokens ni evaluaciones fuera del entorno GSM8K; no asumir uso extrapolado a contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs (revision `3dd765e0105497c49c4352713cac1dffc24f576e`)
- Dataset de evaluacion en sundanes: `sanggusti/gsm8k-su` (revision `f1708e79`)
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en` (revision `675872dd`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Configuracion de la serie: `configs/series/s01c_language_medium.yaml` (referencia en la model card)
- Registro de experimentos: `docs/experiments.md`, seccion 3 (referencia en la model card)
- Pines de revision de datasets: `data/dataset_revisions.json` (referencia en la model card)
