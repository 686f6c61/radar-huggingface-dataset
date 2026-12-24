# sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA fusionado en formato `safetensors` y entrenado con una técnica de preference tuning (DPO con variante sigmoide, según el nombre del run) orientada al idioma javanés (`jv`), dentro de un estudio de ajuste por preferencias denominado `s01a_language_medium`. El propósito declarado es de investigación: evaluar cómo se comporta el ajuste por preferencias en un idioma de bajos recursos como el javanés usando el conjunto de problemas matemáticos GSM8K traducido.

El modelo hereda la arquitectura y el contexto del Qwen3.5-2B (modelo de texto de la familia Qwen 3.5, tipo transformer denso con módulos de proyección `in_proj_z`, `in_proj_qkv`, `in_proj_a` y `in_proj_b`, compatibles con mecanismos de atención híbridos). El repositorio ocupa 3,9 GB, coherente con pesos en precisión nativa del modelo base de 2B. La licencia declarada es MIT y el pipeline es `text-generation` con librería `transformers`, además de estar marcado como compatible con endpoints.

Es relevante porque ejemplifica la experimentación abierta en ajuste por preferencias multilingüe de bajos recursos, con resultados publicados sobre dos benchmarks (javanés e inglés) y trazabilidad de hiperparámetros del adaptador LoRA. No obstante, es un checkpoint de desarrollo (pilot/smoke run) y no debe considerarse una versión final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`qwen3_5_text`) sobre modelo base Qwen/Qwen3.5-2B; ajuste fino con LoRA |
| Parametros totales | No verificado en la información proporcionada (modelo base de 2B; alcance del recuento sin verificar) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en `safetensors`; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | Javanés (`jv`), con evaluación adicional en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (adaptador LoRA fusionado, librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del Qwen/Qwen3.5-2B. El adaptador se configuró con `lora_r = 16`, `lora_alpha = 32` y `lora_dropout = 0.05`, aplicado sobre un conjunto amplio de módulos objetivo: proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones del bloque MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones específicas de la arquitectura Qwen3.5 (`in_proj_z`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `out_proj`). El run se identifica como `s01a_language_medium` y emplea un método de preference tuning tipo DPO sigmoide con tasa de aprendizaje 5e-6 y 3 épocas (según el nombre del repositorio).

La model card indica explícitamente que los datos de entrenamiento no están registrados en el repositorio para este run. El estilo de evaluación (benchmark GSM8K en javanés e inglés, con métrica `numeric_match_locale` y referencia `sanggusti/gsm8k-jv`) sugiere que el entrenamiento se centró en el conjunto GSM8K traducido al javanés, aunque la composición exacta, el número de tokens y si hubo etapas adicionales de RLHF o DPO completo no están documentados. El checkpoint se declara como dev checkpoint (pilot/smoke run), con hiperparámetros más allá de la configuración del adaptador no registrados.

## Capacidades

- Generación de texto conversacional en javanés y en inglés (herencia del modelo base Qwen3.5-2B).
- Modelado de preferencias y ajuste a respuestas deseadas en un idioma de bajos recursos (javanés).
- Razonamiento matemático básico sobre problemas GSM8K, con evaluaciones reportadas en javanés e inglés.
- Evaluación con `numeric_match_locale`, es decir, comparación numérica sensible a la configuración regional.
- Uso como adaptador de investigación: reproduce y compara experimentos de preference tuning con Qwen/Qwen3.5-2B.
- Compatibilidad con librería `transformers` y pipelines de `text-generation`; etiquetado como `endpoints_compatible`.

## Casos de uso

- Investigación en preference tuning multilingüe: usar este checkpoint como línea base experimental para comparar DPO sigmoide con otras variantes sobre Qwen3.5-2B en javanés, reutilizando las métricas y datos de evaluación documentados.
- Estudio de razonamiento matemático en bajos recursos: evaluar cómo responde un modelo de 2B a problemas GSM8K traducidos al javanés y medir la brecha con el rendimiento en inglés (0,2646 frente a 0,8029 según la model card).
- Fine-tuning como adaptador de referencia: el repositorio sirve como punto de partida para validar hiperparámetros LoRA (r=16, alpha=32, dropout=0.05) en el conjunto de módulos objetivo especificados.
- Generación de texto conversacional en javanés para prototipos de asistentes locales: aprovechar el ajuste por preferencias para mejorar la naturalidad de respuestas en javanés en entornos de prueba.
- Evaluación comparativa de benchmarks regionales: integración en pipelines de evaluación que comparan `gsm8k-jv` y `gsm8k-en` con métricas Wilson 95 %.
- Reproducibilidad científica: el repositorio incluye referencias (ledger de experimentos, configuración de serie `s01a_language_medium.yaml`), lo que permite reproducir el experimento y auditar resultados.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0.2646 [0.241, 0.289] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| en | dev eval (fuera de la matriz) | 0.8029 [0.781, 0.823] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Notas: los intervalos son Wilson al 95 %. No hay referencia del modelo base disponible (las evaluaciones de dev quedan fuera de la matriz) y no se registra la configuración de decodificación. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- El tamaño del repositorio es de 3,9 GB, coherente con un modelo de 2B en precisión nativa; el alcance del recuento de parámetros figura como no verificado, por lo que las estimaciones de VRAM son orientativas y no informadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. Modelos de 2B en precisión completa suelen caber en GPUs de consumo, pero el autor no publica requisitos.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no están documentados en la model card; la librería declarada es `transformers` y el repositorio está marcado como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Cuantizaciones a GGUF o INT8/INT4: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`sanggusti/...-qwen35-2b-pref-r1`) | Base 2B (recuento no verificado) | No disponible | GSM8K-jv 0,2646; GSM8K-en 0,8029 | MIT | Hugging Face, 73 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible en esta ficha | Referencia base no registrada en la evaluación | MIT (según el repositorio base) | Hugging Face |
| Alternativas de ajuste por preferencias en bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado comparativas frente a modelos equivalentes de la misma tarea en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de desarrollo (pilot/smoke run): no está validado para producción y sus hiperparámetros más allá del adaptador no están registrados.
- La precisión en javanés (0,2646) es notablemente inferior a la obtenida en inglés (0,8029), lo que indica un rendimiento matemático limitado en el idioma objetivo.
- No hay referencia del modelo base en la evaluación, por lo que el impacto real del ajuste por preferencias no se puede medir con los datos publicados.
- La composición de los datos de entrenamiento no está registrada en el repositorio.
- La longitud de contexto y las cuantizaciones soportadas no se detallan.
- Riesgo de sesgo: el modelo hereda los sesgos del Qwen3.5-2B y del conjunto GSM8K traducido; no se han auditado sesgos en la información disponible.
- Riesgo de alucinación en razonamiento matemático, especialmente en javanés, dado el bajo nivel de acierto reportado.
- Licencia MIT: permite uso comercial, pero al tratarse de un checkpoint experimental es recomendable verificar los términos del modelo base y las condiciones del autor antes de usarlo en producción.
- El repositorio no incluye demos ni documentación adicional sobre el pipeline de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-sigmoid-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación javanés: `sanggusti/gsm8k-jv` (revisión `2b92d78b`)
- Dataset de evaluación inglés: `sanggusti/gsm8k-en` (revisión `7b1298ef`)
- Referencias internas citadas en la model card: `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` (sección 3); no se proporcionan URLs públicas para estos recursos.
