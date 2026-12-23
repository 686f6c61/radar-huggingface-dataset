# sanggusti/dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1

## Resumen

`dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1` es un checkpoint de investigación publicado por el usuario `sanggusti` en Hugging Face, consistente en un adaptador LoRA afinado sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste por preferencias nativo (native-preference-tuning) en su configuración `s01c_language_medium`, con el idioma de entrenamiento `ban` (balinés) y el método RFT-SFT (Rejection Fine-Tuning combinado con Supervised Fine-Tuning) aplicado mediante LoRA.

El modelo está orientado a tareas de razonamiento aritmético de tipo GSM8K en un idioma de bajos recursos, y su evaluación se reporta sobre conjuntos de desarrollo en `ban` y en inglés. Se trata de un checkpoint de desarrollo (pilot/smoke run), no de un modelo de producción: el propio autor advierte de que los hiperparámetros más allá de la configuración del adaptador no están registrados en el repositorio y que los datos de entrenamiento no se documentan.

Su relevancia es metodológica: sirve como pieza reproducible de un estudio comparativo sobre ajuste por preferencias en lenguas de bajos recursos, con métricas de evaluación y particiones de datos referenciadas de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Balinés (`ban`) como idioma de entrenamiento; evaluación también en inglés (`en`). El resto de idiomas del modelo base no se documenta |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

Hiperparámetros del adaptador LoRA documentados en la model card:

| Parametro | Valor |
|---|---|
| lora_r | 16 |
| lora_alpha | 32 |
| lora_dropout | 0.05 |
| target_modules | `k_proj`, `v_proj`, `o_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `gate_proj`, `up_proj`, `out_proj`, `down_proj`, `q_proj`, `in_proj_z` |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA de rango 16 y alpha 32 sobre el modelo base `Qwen/Qwen3.5-2B`, que pertenece a la familia Qwen3.5 con arquitectura de transformer de texto (`qwen3_5_text`). Las capas objetivo del adaptador incluyen proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones del módulo MLP (`gate_proj`, `up_proj`, `down_proj`) y proyecciones internas adicionales (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que indica que el adaptador cubre tanto bloques de atención como bloques recurrentes o de mezcla de estado presentes en la arquitectura base.

El método de entrenamiento es RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) en el marco de un estudio de ajuste por preferencias nativo, con configuración de serie `s01c_language_medium` y datos de evaluación anclados a revisiones concretas (`sanggusti/gsm8k-ban@6ae1b537` y `sanggusti/gsm8k-en@7b1298ef`). La model card indica explícitamente que los datos de entrenamiento no están registrados en el repositorio para esta ejecución, y que no se dispone de referencia del modelo base en la matriz de evaluación (las evaluaciones de desarrollo quedan fuera de la matriz). No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del esquema RFT-SFT declarado.

## Capacidades

- Generación de texto conversacional en el idioma de entrenamiento (`ban`) y en inglés, heredada del modelo base.
- Razonamiento aritmético de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias mediante RFT-SFT, orientado a mejorar la calidad de las respuestas en el idioma objetivo.
- Soporte de conversación multi-turno (etiqueta `conversational` en los tags del repositorio).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Capacidades del modelo base Qwen3.5-2B (código, matemáticas, tool calling, agentes) no verificadas en este checkpoint concreto; no se documentan en la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) para este checkpoint.

## Casos de uso

- Investigación reproducible sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación dentro de la serie `s01c_language_medium`, con particiones de evaluación y revisiones de datos fijadas, lo que permite replicar experimentos y medir deltas frente a otras configuraciones de la misma matriz.
- Evaluación de razonamiento aritmético en balinés: permite medir la precisión de un modelo de 2B parámetros en problemas GSM8K traducidos o adaptados al idioma `ban`, usando el scorer `numeric_match_locale` y los intervalos de Wilson reportados.
- Estudio de transferencia cross-lingüe: al evaluar el mismo checkpoint en `ban` y en `en` sobre conjuntos de desarrollo equivalentes (1319 ejemplos cada uno), se puede analizar cuánto rendimiento en inglés se conserva tras el ajuste en una lengua de bajos recursos.
- Base para experimentos de destilación o ajuste adicional: al ser un adaptador LoRA de rango 16 sobre Qwen3.5-2B, puede combinarse o sustituirse por otros adaptadores en pipelines de investigación sin necesidad de reentrenar el modelo base completo.
- Prototipado de asistentes conversacionales en balinés: aunque es un checkpoint de desarrollo, puede emplearse en entornos de prueba para validar flujos conversacionales y calidad lingüística antes de invertir en un ajuste a mayor escala.
- Referencia negativa o línea base en benchmarks: dado que el autor reporta precisión de 0.2669 en `ban` y 0.7763 en `en`, el checkpoint es útil como línea base documentada para comparar futuras iteraciones de la serie.

## Benchmarks y rendimiento

Datos reportados en la model card (scorer `numeric_match_locale`, intervalos de confianza de Wilson al 95 %, n = 1319 en ambos casos):

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| ban | dev eval (fuera de la matriz) | 0.2669 [0.244, 0.291] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-ban@6ae1b537` |
| en | dev eval (fuera de la matriz) | 0.7763 [0.753, 0.798] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible. La model card indica que no hay referencia del modelo base disponible para calcular deltas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3.9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir de ese dato. Como referencia estructural, el modelo base declarado es Qwen3.5-2B, de 2 mil millones de parámetros, pero no se documentan requisitos de memoria para este checkpoint.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: la librería declarada es `transformers`, con pesos en safetensors y compatibilidad con endpoints (`endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints de la misma serie ni de modelos comparables en la información proporcionada. La model card menciona una matriz de evaluación y una configuración de serie (`configs/series/s01c_language_medium.yaml`), pero no incluye resultados de modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1 | no disponible (base Qwen3.5-2B) | no disponible | ban 0.2669; en 0.7763 (GSM8K dev) | MIT | Hugging Face |
| Alternativas de la misma serie | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor advierte de que no es un modelo de producción y que los hiperparámetros más allá de la configuración del adaptador no están registrados en el repositorio.
- Datos de entrenamiento no documentados: no se registra la composición del dataset, el número de tokens ni el proceso de filtrado, lo que impide auditar el entrenamiento.
- Sin referencia del modelo base: no se reportan deltas frente a Qwen3.5-2B, por lo que no se puede atribuir la mejora o el deterioro de rendimiento al ajuste.
- Rendimiento bajo en el idioma objetivo: la precisión en `ban` es de 0.2669 (IC 95 %: 0.244-0.291), lo que indica que el modelo falla en aproximadamente tres de cada cuatro problemas GSM8K en balinés.
- Brecha lingüística pronunciada: la precisión en inglés (0.7763) es casi tres veces mayor que en balinés, lo que sugiere que el ajuste no ha cerrado la brecha de capacidades entre idiomas.
- Riesgo de alucinación: no se documenta evaluación de fidelidad factual ni de tasas de alucinación; al ser un modelo de 2B parámetros afinado con SFT, el riesgo persiste.
- Sesgos conocidos: no se documentan análisis de sesgos para este checkpoint.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias que deben verificarse antes de su explotación.
- Contexto e idiomas: la longitud de contexto no está documentada y el soporte multilingüe fuera de `ban` y `en` no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-ban-rft-s01c-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluación en balinés: `sanggusti/gsm8k-ban@6ae1b537`
- Conjunto de evaluación en inglés: `sanggusti/gsm8k-en@7b1298ef`
- Configuración de serie referenciada en la model card: `configs/series/s01c_language_medium.yaml`
- Registro de revisiones de datos: `data/dataset_revisions.json`
- Registro del estudio: `docs/experiments.md`, sección 3
