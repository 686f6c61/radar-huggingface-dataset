# sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación publicado por el usuario sanggusti, resultado de un ajuste fino por preferencias sobre el modelo base Qwen/Qwen3.5-2B. Pertenece a un estudio de ajuste por preferencias nativo (serie `s01a_language_medium`) en el que se aplica una variante denominada DiscOpop, que combina pérdida DPO con pérdida SFT sobre la respuesta elegida, orientada a idiomas de bajos recursos del ámbito indonesio (código de idioma `su`).

El objetivo del experimento es explorar si el ajuste por preferencias puede mejorar el rendimiento en razonamiento aritmético escolar (GSM8K traducido al `su`) sin degradar el rendimiento en inglés. Se trata, según la propia model card, de un checkpoint de desarrollo (pilot/smoke run), no de un artefacto validado para producción.

Su relevancia es metodológica: documenta hiperparámetros de LoRA, la variante de pérdida y una evaluación con intervalos de confianza de Wilson sobre datos de desarrollo, lo que permite reproducir y comparar el efecto de la afinidad lingüística en modelos pequeños de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5_text`, transformer con atención híbrida según el nombre de los módulos LoRA: `in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b`) |
| Parametros totales | 2B (modelo base Qwen/Qwen3.5-2B); tamaño exacto no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; no se documenta GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | `su` según la model card; la evaluación reporta también inglés (`en`). Lista completa no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se adapta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre un conjunto amplio de módulos de proyección (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos internos `in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b`). El método de entrenamiento es DiscOpop, que suma la pérdida DPO a una pérdida SFT sobre la respuesta elegida de cada par de preferencias, con una tasa de aprendizaje sugerida por el nombre del checkpoint (5e-6) y 3 épocas.

No se registra en el repositorio la composición del conjunto de datos de entrenamiento ni el número de tokens empleados. La model card indica explícitamente que los datos de entrenamiento no están documentados para esta ejecución y que se trata de un checkpoint de desarrollo con hiperparámetros más allá de la configuración del adaptador no registrados.

## Capacidades

- Generación de texto conversacional en el idioma `su`, heredada del ajuste sobre Qwen3.5-2B.
- Razonamiento aritmético de tipo GSM8K: la evaluación registrada mide exactitud por coincidencia numérica (`numeric_match_locale`).
- Evaluación bilingüe documentada: se reportan métricas tanto en `su` como en `en`, lo que indica cierta retención de capacidades en inglés tras el ajuste.
- Tamaño compacto (2B) apto para ejecución en entornos con recursos limitados.
- Capacidades avanzadas del modelo base (tool calling, agentes, multimodalidad, modo de razonamiento con etiquetas think) no están documentadas en la información disponible y no pueden confirmarse para este checkpoint.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (configuración LoRA y método DiscOpop documentados) frente a otras variantes de la serie `s01a_language_medium`.
- Evaluación comparativa de DPO frente a SFT puro: permite medir el efecto de añadir pérdida SFT sobre la respuesta elegida en tareas de razonamiento numérico en `su` e `en`.
- Reproducción de experimentos con datos públicos de evaluación: los datos de validación están fijados por revisión (`sanggusti/gsm8k-su@f1708e79` y `sanggusti/gsm8k-en@7b1298ef`), lo que facilita verificar las métricas reportadas.
- Experimentos de ablación de idioma: el par de exactitudes (0,2343 en `su` frente a 0,7900 en `en`) permite estudiar el impacto de la afinidad lingüística en el rendimiento aritmético del modelo.
- Banco de pruebas para pipelines de ajuste fino: sirve de referencia para validar scripts de entrenamiento LoRA sobre modelos Qwen3.5-2B antes de escalar a ejecuciones completas.
- Generación de texto en `su` en escenarios de baja exigencia: con 2B de parámetros, puede desplegarse en un portátil o en una GPU de consumo para pruebas exploratorias de generación conversacional en ese idioma, aunque la fiabilidad no está garantizada por tratarse de un checkpoint de desarrollo.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son evaluaciones de desarrollo con el scorer `numeric_match_locale` e intervalos de confianza de Wilson al 95 %.

| Evaluación | Condición | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| `su` | dev eval (fuera de la matriz) | 0,2343 [0,212; 0,258] | 1319 | no disponible | no disponible |
| `en` | dev eval (fuera de la matriz) | 0,7900 [0,767; 0,811] | 1319 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval y similares) en la información disponible.

## Requisitos de hardware

- El modelo base tiene 2B de parámetros; el tamaño del repositorio es de 3,9 GB, lo que sugiere pesos en precisión completa o casi completa (safetensors) sin cuantizaciones adicionales publicadas.
- Los requisitos exactos de VRAM no están documentados en la información disponible; como orientación, un modelo de 2B con pesos en fp16 requiere del orden de 4-5 GB de VRAM más la caché KV, cifra que debe considerarse estimación de partida y no dato reportado por el autor.
- Es plausible que quepa en GPU de consumo (RTX 3060, RTX 4070, RTX 4090), aunque el autor no lo confirma.
- Opciones de despliegue: la librería declarada es `transformers` y el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No hay información sobre soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay información suficiente para comparar el rendimiento con alternativas de la misma categoría, ya que no existe línea base publicada en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1 | 2B | no disponible | `su`: 0,2343; `en`: 0,7900 (GSM8K dev) | MIT | Hugging Face, 86 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la serie `s01a_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor advierte de que no es un artefacto validado y de que faltan hiperparámetros por documentar.
- Rendimiento en `su` muy inferior al rendimiento en `en` (0,2343 frente a 0,7900), lo que indica que la adaptación al idioma de bajos recursos sigue siendo incipiente.
- Datos de entrenamiento no registrados en el repositorio: no es posible auditar la composición, el tamaño ni la procedencia del corpus usado.
- Sin línea base (base reference) reportada: no se puede medir con certeza cuánto mejora o empeora respecto a Qwen3.5-2B sin ajustar.
- Riesgo de alucinación en razonamiento numérico, coherente con la exactitud baja en `su`; no se recomienda su uso en aplicaciones donde la precisión aritmética sea crítica.
- Licencia MIT: permite uso comercial y modificación, con la obligación de incluir el aviso de copyright y la licencia.
- No hay información sobre sesgos, límites de contexto efectivos ni capacidades del modelo base (tool calling, agentes) para este checkpoint concreto.
- El recuento de parámetros del repositorio es de 2B según el modelo base, pero no se ha verificado el tamaño exacto de los pesos del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-su-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación en `su`: sanggusti/gsm8k-su en la revisión `f1708e79` (sin URL directa en la información disponible)
- Conjunto de evaluación en `en`: sanggusti/gsm8k-en en la revisión `7b1298ef` (sin URL directa en la información disponible)
- Configuración de la serie (`configs/series/s01a_language_medium.yaml`), pines de datos (`data/dataset_revisions.json`) y registro de experimentos (`docs/experiments.md`, sección 3): referenciados en la model card, sin URL pública disponible.
