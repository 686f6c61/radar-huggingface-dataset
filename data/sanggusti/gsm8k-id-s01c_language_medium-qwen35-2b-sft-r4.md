# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración de serie `s01c_language_medium`, semilla 44). El ajuste se realizó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-id-rft`, orientado a razonamiento aritmético en indonesio (`id`).

El objetivo del modelo es mejorar el rendimiento en tareas de matemáticas de nivel escolar (formato GSM8K) en indonesio y evaluar la transferencia a otras lenguas del archipiélago (javanesa `jv`, sondanesa `su`, minangkabau `min`, banjar `bjn`) y el posible olvido catastrófico en inglés. Es un artefacto de investigación de bajo coste computacional: el adaptador LoRA se entrenó con rango 16 y `alpha` 32 sobre todos los módulos lineales, con 3 épocas y un total de 807 filas de entrenamiento.

Su relevancia radica en que documenta de forma reproducible el efecto de un ajuste ligero sobre un modelo de 2B en un escenario de bajos recursos lingüísticos, con intervalos de confianza Wilson al 95 % y comparación explícita frente al modelo base en cada condición de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`), con módulos de atención lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) y proyecciones estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | Indonesio (`id`) como lengua de entrenamiento; evaluación en `bjn`, `en`, `jv`, `min` y `su` |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de HF aparece como no disponible) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA (r=16, alpha=32, dropout=0.05) sobre todos los módulos lineales, incluidos los específicos de la atención lineal de Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`) y las proyecciones de MLP (`gate_proj`, `up_proj`, `down_proj`) y atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `out_proj`). El entrenamiento se realizó durante 3 épocas con `batch_size` 4, tasa de aprendizaje 2e-4, scheduler coseno con 0.5 ciclos, `warmup_ratio` 0.03, `max_grad_norm` 1.0 y `weight_decay` 0.0, con `train_on_inputs=True`.

El conjunto de datos `sanggusti/gsm8k-id-rft` (revisión `d5054fad...`) contiene 807 filas con cobertura 0.807. El método RFT-SFT combina generación de trayectorias de razonamiento filtradas por corrección (rejection sampling) con ajuste supervisado sobre ellas, lo que permite reforzar cadenas de pensamiento que conducen a la respuesta numérica correcta sin necesidad de un modelo de recompensa separado. La evaluación emplea el scorer `numeric_match_locale` con temperatura 0.0 y hasta 2048 tokens de generación.

## Capacidades

- Generación de texto y razonamiento aritmético de nivel escolar (problemas tipo GSM8K) en indonesio.
- Resolución de problemas matemáticos con cadenas de razonamiento paso a paso (formato de respuesta numérica evaluado con `numeric_match_locale`).
- Transferencia parcial a lenguas relacionadas del indonesio: javanés (`jv`), sondanés (`su`), minangkabau (`min`) y banjar (`bjn`), evaluada en el estudio.
- Capacidad multilingüe residual en inglés, medida como control de olvido catastrófico.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Evaluación comparativa de ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 44, configuración `s01c_language_medium`) para medir el efecto de RFT-SFT sobre un modelo de 2B en indonesio y lenguas relacionadas.
- Investigación sobre transferencia entre lenguas austronesias: los resultados en `jv`, `su`, `min` y `bjn` permiten estudiar si el ajuste en indonesio mejora el razonamiento aritmético en lenguas cercanas sin datos de entrenamiento específicos.
- Estudio de olvido catastrófico: la métrica de regresión en inglés (0.8059 frente a 0.7908 del base) permite cuantificar cuánto se degrada o mejora la capacidad previa tras el ajuste.
- Generación de soluciones matemáticas de nivel escolar en indonesio para prototipos educativos: el modelo produce cadenas de razonamiento y una respuesta numérica final evaluable automáticamente.
- Línea base para experimentos de destilación o ajuste posterior: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse con otros adaptadores o servir de punto de partida en estudios de fusión.
- Validación de pipelines de evaluación numérica multilingüe: el formato de salida y el scorer `numeric_match_locale` permiten integrar el modelo en arneses de evaluación automatizados con intervalos de confianza Wilson.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, n=1319 por condición, intervalos Wilson al 95 %. La columna "Base" es el modelo base evaluado en el mismo split; "Delta" es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | Pivote indonesio (entrenado en id) | 0.3912 [0.365, 0.418] | 1319 | 0.3450 | +4.62 |
| en | Regresión en inglés (control de olvido) | 0.8059 [0.784, 0.826] | 1319 | 0.7908 | +1.52 |
| id | Nativo (entrenamiento y evaluación en id) | 0.6869 [0.661, 0.711] | 1319 | 0.6619 | +2.50 |
| id (pro1) | Nativo sobre la reinstanciación pro1 | 0.6603 [0.634, 0.685] | 1319 | 0.6096 | +5.08 |
| jv | Pivote indonesio (entrenado en id) | 0.2987 [0.275, 0.324] | 1319 | 0.2350 | +6.37 |
| min | Pivote indonesio (entrenado en id) | 0.2911 [0.267, 0.316] | 1319 | 0.2775 | +1.36 |
| su | Pivote indonesio (entrenado en id) | 0.3177 [0.293, 0.343] | 1319 | 0.2441 | +7.35 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3.9 GB en safetensors; el recuento de parámetros no está verificado y no se infiere de ese tamaño.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamaño real de pesos y de la cuantización elegida, datos no publicados.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni variantes GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4` | No disponible (base Qwen3.5-2B) | No disponible | MIT | Hugging Face (72 descargas, 0 likes) | Ajuste LoRA RFT-SFT en indonesio; artefacto de investigación |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre del modelo) | No disponible | No disponible en la información | Hugging Face | Modelo base del que parte este checkpoint; referencia en todas las evaluaciones |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado comparables en la información proporcionada |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está pensado como modelo de producción.
- Precisión modesta en la tarea objetivo: 0.6869 en indonesio nativo y por debajo de 0.40 en las lenguas pivote (`bjn` 0.3912, `su` 0.3177, `jv` 0.2987, `min` 0.2911), con intervalos de confianza amplios.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de calibración; el modelo está ajustado para producir respuestas numéricas y puede generar cadenas de razonamiento plausibles pero incorrectas.
- Cobertura de datos limitada: solo 807 filas de entrenamiento, lo que restringe la generalización fuera de la distribución de GSM8K en indonesio.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgos.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Idiomas: el entrenamiento es exclusivamente en indonesio; el rendimiento en otras lenguas es una transferencia no garantizada.
- Sin soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Conjuntos de evaluación citados en la model card: `sanggusti/gsm8k-bjn@87328ed9`, `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-id-pro1@a7e7dae6`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-su@f1708e79`
