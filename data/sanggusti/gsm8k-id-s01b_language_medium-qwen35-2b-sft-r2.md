# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (LoRA, método RFT-SFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de preferencia nativa (`native-preference-tuning`) centrado en idiomas con pocos recursos. El objetivo concreto es mejorar el rendimiento en aritmética de nivel escolar en indonesio (`id`) sobre el conjunto GSM8K traducido, manteniendo al mismo tiempo el rendimiento en inglés como control de olvido catastrófico.

El entrenamiento se realizó sobre el dataset `sanggusti/gsm8k-id-rft` (807 filas, revisión fijada), con LoRA de rango 16 aplicado a todos los módulos lineales (`all-linear`), 3 épocas, learning rate 2e-4 y decodificación greedy (temperatura 0.0). Los resultados publicados muestran una mejora de +1,36 puntos de precisión en indonesio nativo (0,6755 frente a 0,6619 del base) y de +0,30 puntos en inglés, lo que indica que el ajuste no degrada la capacidad en inglés.

Es relevante ahora porque documenta de forma reproducible un experimento de ajuste fino en un idioma de bajos recursos con métricas de regresión y de transferencia a idiomas pivote (javanés, minangkabau, sundanés), un patrón de evaluación poco habitual en checkpoints comunitarios. No obstante, se trata de un artefacto de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | indonesio (`id`) como idioma de entrenamiento; inglés evaluado como control; el base Qwen3.5-2B es multilingüe, pero no se detalla la cobertura |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de Hugging Face aparece como no disponible) |
| Formato de pesos | safetensors (tamaño del repo: 3,9 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de 2.000 millones de parámetros. Sobre él se aplicó un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo que incluyen proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`) además de proyecciones específicas de la arquitectura (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`), lo que sugiere un bloque de atención con proyecciones adicionales propias de Qwen3.5.

El entrenamiento usó 807 filas de `sanggusti/gsm8k-id-rft` (revisión `d5054fad`), con `batch_size=4`, 3 épocas, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación a temperatura 0.0 y un máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. No se documenta el número total de tokens de entrenamiento ni la composición completa del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (GSM8K) en indonesio e inglés.
- Resolución de problemas matemáticos de varios pasos con respuesta numérica final, evaluada mediante coincidencia numérica sensible a la configuración regional.
- Transferencia parcial a idiomas pivote indonesios (javanés, minangkabau, sundanés) pese a entrenarse solo en `id`.
- Capacidad multilingüe heredada del base Qwen3.5-2B (no cuantificada en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso genérico: no disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado para este checkpoint.
- Visión, audio u otras modalidades: no disponibles (el pipeline es `text-generation`).

## Casos de uso

- Evaluación de ajuste fino en idiomas de bajos recursos: usar el checkpoint como referencia reproducible para medir cuánto mejora un LoRA pequeño (r=16) en GSM8K-indonesio frente al base, con intervalos de confianza ya publicados.
- Investigación sobre olvido catastrófico: el par de métricas indonesio/inglés (0,6755 frente a 0,7938) permite estudiar si el ajuste en un idioma degrada el rendimiento en otro; útil para diseñar experimentos de regularización multilingüe.
- Estudio de transferencia entre idiomas pivote: los resultados en javanés (+6,07 puntos), sundanés (+6,44) y minangkabau (+0,68) sirven para analizar cuánto se transfiere el ajuste en indonesio a lenguas relacionadas.
- Tutoría matemática básica en indonesio: el modelo puede resolver problemas aritméticos de varios pasos con respuesta numérica, adecuado para prototipos de asistencia educativa en ese idioma.
- Generación de datos sintéticos de razonamiento: usar el checkpoint para producir cadenas de razonamiento en indonesio que alimenten posteriores rondas de SFT o RFT sobre el mismo dominio.
- Comparación de métodos de preferencia: al ser un checkpoint de la serie `s01b_language_medium` con semilla 22, permite comparar RFT-SFT con otras variantes de la misma serie manteniendo base y datos constantes.
- Validación de pipelines de evaluación numérica: el scorer `numeric_match_locale` y los splits fijados por revisión hacen del checkpoint un banco de pruebas para verificar implementaciones de evaluación.

## Benchmarks y rendimiento

Evaluación con `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %, n=1319 en todos los casos. La columna «Base» es el modelo base fijado evaluado en el mismo split; «Delta» es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | Base | Delta |
|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7938 [0,771; 0,815] | 0,7908 | +0,30 |
| id | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,6755 [0,650; 0,700] | 0,6619 | +1,36 |
| id (pro1) | Nativo sobre la reinstanciación pro1 | 0,6232 [0,597; 0,649] | 0,6096 | +1,36 |
| jv | Pivote indonesio (entrenado en id) | 0,2957 [0,272; 0,321] | 0,2350 | +6,07 |
| min | Pivote indonesio (entrenado en id) | 0,2843 [0,261; 0,309] | 0,2775 | +0,68 |
| su | Pivote indonesio (entrenado en id) | 0,3086 [0,284; 0,334] | 0,2441 | +6,44 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el recuento de parámetros no está verificado y no se infiere del tamaño del repo (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el checkpoint está en formato safetensors y usa la librería `transformers`, por lo que es desplegable con el stack estándar de Hugging Face (Transformers, TGI, vLLM). No se documenta compatibilidad con llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural, el único punto de comparación documentado es el propio modelo base `Qwen/Qwen3.5-2B`, frente al cual este checkpoint mejora +1,36 puntos en GSM8K-indonesio nativo y +0,30 en inglés, sin degradación apreciable en el control de olvido.

| Modelo | Parámetros | Contexto | GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | no disponible | no disponible | 0,6755 | MIT (según model card) | Hugging Face, safetensors |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | 0,6619 | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no está pensado para producción.
- Rendimiento bajo en idiomas pivote: las precisiones en javanés (0,2957), minangkabau (0,2843) y sundanés (0,3086) son inferiores al 31 %, insuficientes para uso fiable fuera del indonesio.
- Riesgo de alucinación en razonamiento matemático: incluso en el idioma de entrenamiento la precisión es del 67,55 %, por lo que aproximadamente uno de cada tres problemas se resuelve de forma incorrecta.
- Sesgo de dominio: el ajuste se limita a GSM8K (problemas aritméticos escolares); no hay evidencia de mejora en otras tareas de razonamiento o generación.
- Cobertura de idiomas no documentada: la model card declara `id`, pero no se detalla el comportamiento en el resto de idiomas del base.
- Restricciones de licencia: la model card indica MIT, aunque el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base Qwen3.5-2B antes de un uso comercial.
- Datos incompletos: no se documentan longitud de contexto, cuantizaciones soportadas, número de tokens de entrenamiento ni requisitos de hardware.
- Semilla y configuración específicas: el checkpoint corresponde a la semilla 22 de la configuración `s01b_language_medium`; los resultados no son necesariamente representativos de otras semillas o configuraciones de la serie.
- Etiquetas think: no se documenta si el checkpoint conserva el modo de razonamiento extendido del base; la evaluación se realizó con temperatura 0.0 y 2048 tokens máximos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (javanés): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (minangkabau): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (sundanés): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (reinstanciación pro1): https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
