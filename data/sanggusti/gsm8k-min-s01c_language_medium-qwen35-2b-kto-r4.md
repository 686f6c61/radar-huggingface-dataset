# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

Checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste fino por preferencias nativo en lenguas de bajos recursos (en concreto, el idioma min, también conocido como minangkabau). El modelo se entrena con LoRA sobre el conjunto de datos `sanggusti/gsm8k-min-rft-pairs` (329 filas) y busca mejorar el rendimiento en razonamiento matemático (GSM8K) en ese idioma minoritario sin degradar en exceso el rendimiento en inglés.

Se trata de un artefacto de investigación con un alcance muy acotado: la evaluación principal muestra una mejora de +5,16 puntos porcentuales en el split nativo `min` (de 0,2775 a 0,3290) a costa de una regresión de -1,82 puntos en inglés (de 0,7908 a 0,7726). Su relevancia radica en documentar metodológicamente si el ajuste por preferencias con KTO y LoRA puede transferir capacidades de razonamiento a lenguas de muy bajos recursos, más que en ofrecer un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`), ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B |
| Parametros totales | no disponible (el recuento del Hub no está verificado y no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como especificación del modelo; el entrenamiento usó `max_length` de 3072 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/INT8/INT4 no publicadas) |
| Idiomas soportados | min (minangkabau) como idioma de entrenamiento; capacidades heredadas del modelo base en otros idiomas (no especificadas en la ficha) |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, y se ajusta mediante LoRA con rango `lora_r` de 16, `lora_alpha` de 32 y dropout de 0,05, aplicado a todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos `in_proj_*`). El método de optimización es KTO (Kahneman-Tversky Optimization), una variante de optimización por preferencias que no requiere pares emparejados, con `beta` de 0,1 y `loss_type` kto.

El entrenamiento se realizó durante 3 épocas con `batch_size` de 4 (`per_device_batch_size` de 2, acumulación de gradientes de 2), tasa de aprendizaje de 5e-06 con planificador coseno (0,5 ciclos, `warmup_ratio` de 0,03), `max_grad_norm` de 1,0, `weight_decay` de 0,0 y `train_on_inputs` activado, con semilla 44. El conjunto de datos es `sanggusti/gsm8k-min-rft-pairs` en la revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas (cobertura 0,329). La evaluación usa el scorer `numeric_match_locale` con temperatura de decodificación 0,0 y máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento matemático orientado a problemas de tipo GSM8K en minangkabau.
- Razonamiento aritmético de varios pasos en el idioma nativo de entrenamiento (mejora de +5,16 puntos sobre el base en el split `min`).
- Capacidades multilingües heredadas del modelo base Qwen3.5-2B (no detalladas en la ficha del checkpoint).
- Soporte de tool calling / function calling: no disponible como capacidad verificada en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Modo de pensamiento (thinking): no disponible como capacidad verificada; la model card no menciona etiquetas think.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- **Investigación en ajuste fino por preferencias para lenguas de bajos recursos**: utilizar este checkpoint como punto de comparación reproducible en estudios sobre KTO y LoRA aplicados a idiomas como el minangkabau, gracias a sus hiperparámetros documentados y a la semilla fijada (44).
- **Evaluación de regresión cross-lingüe**: emplear el par de métricas en inglés y en `min` para medir cuánta capacidad general se pierde al especializar un modelo pequeño en un idioma minoritario, con datos de evaluación y splits fijados por revisión.
- **Línea base para razonamiento matemático en minangkabau**: usar el checkpoint como referencia inicial para tareas de aritmética escolar en ese idioma antes de aplicar técnicas adicionales (RLHF, DPO, destilación o más datos nativos).
- **Prototipado de asistentes educativos en lenguas minoritarias**: experimentar con un modelo de 2B en entornos de bajos recursos computacionales para generar explicaciones paso a paso de problemas matemáticos en minangkabau, siempre con validación humana.
- **Reproducción de experimentos de la serie `s01c_language_medium`**: replicar el pipeline completo (dataset pinneado, configuración de serie, exportaciones de evaluación) para validar resultados o extenderlos a otras lenguas de la misma familia.
- **Análisis de compromiso entre especialización y rendimiento general**: estudiar la curva de trade-off (mejora en `min` frente a caída en inglés) como caso de estudio metodológico en informes técnicos o artículos de investigación.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n = 1319 en ambos splits. La referencia base es el modelo Qwen/Qwen3.5-2B evaluado en el mismo split; delta en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7726 [0,749; 0,794] | 1319 | 0,7908 | -1,82 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint KTO nativo | 0,3290 [0,304; 0,355] | 1319 | 0,2775 | +5,16 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB en safetensors; el tamaño real de pesos no está verificado y no se infiere de ese dato.
- GPU recomendadas: no disponible como recomendación del autor; por el tamaño del modelo base (2B), cabría esperar despliegue en GPUs de gama media, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? no disponible de forma verificada.
- Opciones de despliegue: la model card indica `library_name: transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4 | no disponible (base 2B) | no disponible (entrenamiento con max_length 3072) | GSM8K-en 0,7726; GSM8K-min 0,3290 | MIT | Hugging Face (45 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre del modelo) | no disponible | GSM8K-en 0,7908; GSM8K-min 0,2775 | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | Hugging Face (no verificados) |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría (ajuste por preferencias para lenguas de bajos recursos).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Regresión en inglés: el ajuste empeora el rendimiento en GSM8K en inglés en 1,82 puntos porcentuales (de 0,7908 a 0,7726).
- Precisión absoluta baja en el idioma nativo: 0,3290 en `min`, lejos de niveles utilizables en producción sin supervisión humana.
- Riesgo de alucinación: no documentado explícitamente, pero esperable en un modelo de 2B ajustado con LoRA sobre 329 filas.
- Sesgos conocidos: no documentados en la información disponible.
- Cobertura de datos muy limitada: 329 filas de entrenamiento (cobertura 0,329 del dataset), lo que restringe la generalización.
- Restricciones de licencia: la model card declara MIT, aunque el Hub no muestra licencia en los metadatos; conviene verificar la licencia del modelo base Qwen/Qwen3.5-2B antes de uso comercial.
- Idiomas: el tag de idioma del Hub es `region:us` y la model card declara `language: [min]`; no hay garantías de calidad fuera de esos idiomas.
- No se documentan cuantizaciones, requisitos de hardware ni soporte de tool calling; no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs (revisión `1294e188107fd28a43e02ba1e38356f1cab8009e`)
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `7b1298ef`)
- Dataset de evaluación en min: https://huggingface.co/datasets/sanggusti/gsm8k-min (revisión `d468efb6`)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
