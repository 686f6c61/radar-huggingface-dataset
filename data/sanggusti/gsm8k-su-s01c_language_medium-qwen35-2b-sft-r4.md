# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino (LoRA, SFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación. Forma parte de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`) cuyo objetivo es evaluar cómo se comporta un modelo de 2B de parámetros al ser especializado en una lengua de bajos recursos, identificada en la model card como `su` (sundanés), mediante datos de entrenamiento de GSM8K traducidos o adaptados a ese idioma.

El problema que aborda es el ajuste de modelos pequeños a tareas de razonamiento aritmético en idiomas con pocos datos: el checkpoint se entrena con 390 filas del dataset `sanggusti/gsm8k-su-rft` (revisión fijada) y se evalúa con el scorer `numeric_match_locale` sobre GSM8K en inglés y en `su`. El resultado principal es una mejora de +3,11 puntos de precisión en `su` (de 0,2441 a 0,2752) a costa de una regresión de -1,52 puntos en inglés (de 0,7908 a 0,7756), un compromiso típico de "olvido catastrófico" en ajustes multilingües.

Es relevante ahora como ejemplo reproducible de fine-tuning LoRA de bajo coste sobre un modelo de 2B, con hiperparámetros, revisiones de dataset y métricas de evaluación documentadas de forma explícita. No obstante, se trata de un artefacto de investigación con precisión absoluta baja en el idioma objetivo (27,5 %) y sin datos publicados sobre licencia del checkpoint, idiomas completos ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`), ajuste fino mediante LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el tamaño del repo es de 3,9 GB) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT (según el frontmatter de la model card) |
| Formato de pesos | safetensors |
| Biblioteca | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), 390 filas |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, todos los módulos lineales) |
| Semilla | 44 |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 (tag `qwen3_5_text`). Sobre él se aplica un ajuste fino supervisado (SFT) con LoRA de rango 16 y alpha 32, con dropout 0,05 y módulos objetivo que incluyen las proyecciones lineales de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de las proyecciones específicas del bloque de atención del modelo base (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`). El entrenamiento usa 390 filas del dataset `sanggusti/gsm8k-su-rft`, con `batch_size` 4, `learning_rate` 2e-4, scheduler coseno con `warmup_ratio` 0,03, 3 épocas, `weight_decay` 0,0 y `max_grad_norm` 1,0. Se entrena con `train_on_inputs=True`.

El método se denomina RFT-SFT (Rejection Fine-Tuning seguido de SFT, según la nomenclatura del estudio) y forma parte de una serie de experimentos de "native-preference-tuning" con configuraciones como `s01c_language_medium`. La evaluación se realiza con el scorer `numeric_match_locale`, decodificación con temperatura 0,0 y un máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 %. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto en el idioma `su` (sundanés) y en inglés, orientada a tareas de razonamiento aritmético de tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos en formato de respuesta numérica, evaluada con `numeric_match_locale`.
- Ajuste específico para el idioma de bajos recursos `su`, con mejora medida de +3,11 puntos sobre el modelo base en esa condición.
- Capacidad de mantener el rendimiento en inglés con una regresión limitada (-1,52 puntos), lo que indica cierta retención de capacidades multilingües.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documentan capacidades de contexto largo ni de instrucciones generales más allá de la tarea de evaluación.

## Casos de uso

- Evaluación de investigación sobre olvido catastrófico: el checkpoint sirve como punto de comparación controlado (semilla 44, hiperparámetros fijos) para medir cuánto rendimiento en inglés se pierde al especializar un modelo de 2B en `su`, usando las métricas de `en` y `su` ya publicadas.
- Reproducción de experimentos de fine-tuning LoRA: los hiperparámetros y las revisiones de dataset están fijados, lo que permite reproducir el ajuste en un entorno con `transformers` y comparar curvas de entrenamiento.
- Estudio de técnicas de preferencia/RFT en lenguas de bajos recursos: el checkpoint es un artefacto intermedio de la serie `s01c_language_medium` que puede usarse como base para experimentos posteriores de DPO o RLHF en `su`.
- Benchmarking de razonamiento aritmético multilingüe: se puede ejecutar el scorer `numeric_match_locale` sobre GSM8K en `su` y en `en` para validar la reproducibilidad de los resultados reportados (0,2752 en `su`, 0,7756 en `en`).
- Generación de respuestas numéricas en tareas educativas en `su`: con la precisión actual (27,5 %), es adecuado solo para prototipos y no para producción real en atención al usuario.
- Análisis de compromiso entre idiomas en modelos pequeños: útil para decidir si un modelo de 2B ajustado con 390 filas es suficiente para una tarea concreta o si conviene escalar a un modelo mayor o a más datos.
- Validación de pipelines de evaluación con intervalos de Wilson: el checkpoint permite probar infraestructura de evaluación (decodificación a temperatura 0, exportación de logs, comparación con base fijado) antes de aplicarla a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos de evaluación disponibles provienen de la model card del autor, con el scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens e intervalos de Wilson al 95 %:

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| `en` | Regresión en inglés (chequeo de olvido) | 0,7756 [0,752, 0,797] | 1319 | 0,7908 | -1,52 |
| `su` | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2752 [0,252, 0,300] | 1319 | 0,2441 | +3,11 |
| `su` (pro1) | Nativo sobre la reinstanciación `pro1` | 0,2472 [0,225, 0,271] | 1319 | 0,2100 | +3,71 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completo sin adaptación, etc.) en la información disponible. Los datos anteriores corresponden a GSM8K adaptado a `su` y `en` con datasets fijados por revisión (`sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-su@f1708e79`, `sanggusti/gsm8k-su-pro1@3dfc5940`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repo es de 3,9 GB en safetensors, lo que sugiere que el checkpoint en precisión completa o media ocupa ese orden de magnitud. No se debe inferir el número de parámetros ni la VRAM a partir de este dato.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repo (3,9 GB), es plausible que quepa en GPUs de consumo con 8-16 GB de VRAM en cuantizaciones de 8 o 4 bits, pero esto no está confirmado por el autor.
- Cabe en GPU de consumo: no confirmado; ver advertencia anterior.
- Opciones de despliegue: la model card indica `library_name: transformers` y pipeline `text-generation`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el checkpoint se deriva de `Qwen/Qwen3.5-2B`, pero no se han facilitado métricas de ese modelo base en los mismos conjuntos de evaluación más allá de las cifras "Base" incluidas en la tabla de benchmarks (0,7908 en `en` y 0,2441 en `su`). No se conocen alternativas comparables con datos verificables en la información disponible.

| Modelo | Parametros | Contexto | Precisión `su` | Precisión `en` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4`) | No disponible | No disponible | 0,2752 | 0,7756 | MIT (model card) | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2441 | 0,7908 | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Precisión absoluta baja en el idioma objetivo: 0,2752 en `su` (27,5 %), insuficiente para uso real en tareas de razonamiento aritmético.
- Olvido catastrófico parcial: la regresión en inglés es de -1,52 puntos, lo que indica que el ajuste degrada ligeramente capacidades previas.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se documenta explícitamente; dado el tamaño del modelo (base de 2B) y la precisión baja en `su`, el riesgo en producción es alto.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el idioma de entrenamiento es únicamente `su` y la evaluación se limita a `en` y `su`.
- Restricciones de licencia: la model card declara MIT en el frontmatter, pero la ficha de Hugging Face no muestra licencia en los metadatos; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de cualquier uso comercial.
- Datos de entrenamiento muy reducidos: 390 filas, lo que limita la generalización y hace que los resultados dependan fuertemente de la semilla y de la revisión del dataset.
- Tamaño del repo (3,9 GB) y parámetros no verificados: no se debe inferir el número de parámetros ni los requisitos de VRAM a partir del recuento no verificado.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento extendido; no asumir que las tiene.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación `su-pro1`: https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
