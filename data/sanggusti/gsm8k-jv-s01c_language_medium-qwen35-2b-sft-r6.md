# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint experimental de ajuste fino (SFT con LoRA) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el autor `sanggusti` en el marco de un estudio de *native-preference-tuning* (configuración de serie `s01c_language_medium`, semilla 66). El objetivo del modelo es mejorar el rendimiento en razonamiento aritmético en idioma javanés (`jv`), un caso de lengua de bajos recursos dentro de la familia de lenguas indonesias, partiendo de un corpus de entrenamiento derivado de GSM8K traducido al javanés (`sanggusti/gsm8k-jv-rft`, 395 filas).

El checkpoint se presenta como artefacto de investigación, no como modelo de producción. Su relevancia radica en que documenta de forma reproducible (pines de revisión de datasets, hiperparámetros completos, intervalos de confianza Wilson) el efecto de un ajuste fino ligero sobre un modelo de 2B de parámetros: mejora la precisión en javanés en torno a 5,9 puntos porcentuales respecto al base, a costa de una pérdida marginal en inglés (-0,68 puntos). El repositorio ocupa 3,9 GB en formato `safetensors` y la librería declarada es `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5_text`), no disponible el detalle interno |
| Parametros totales | No disponible (el nombre sugiere base de 2B; el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`, presumiblemente fp16/bf16) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el base Qwen3.5-2B es multilingüe, pero el alcance no está documentado |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino supervisado con LoRA (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales relevantes: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`. Este conjunto de módulos (con proyecciones `in_proj_*`) es coherente con una arquitectura híbrida o con atención lineal, aunque la model card no detalla la arquitectura interna del base.

El entrenamiento se realizó durante 3 épocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`, sobre el dataset `sanggusti/gsm8k-jv-rft` (395 filas, revisión fijada). La evaluación usa el scorer `numeric_match_locale` con decodificación greedy (`temperature=0.0`) y `max_tokens=2048`, con intervalos de confianza Wilson al 95 %. El método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT), dentro de un estudio de preferencias nativas.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K en javanés.
- Resolución de problemas matemáticos de varios pasos con respuesta numérica final.
- Capacidad multilingüe heredada del base Qwen3.5-2B (inglés evaluado explícitamente como control de olvido).
- Alineamiento parcial con el formato de respuestas numéricas evaluado por `numeric_match_locale`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 66, hiperparámetros y pines de datos documentados) para medir cuánto mejora un modelo de 2B en javanés con solo 395 ejemplos.
- Evaluación de olvido catastrófico: el par de métricas inglés/javanés permite estudiar el compromiso entre especialización y retención de capacidades del base.
- Tutoría matemática escolar en javanés: el modelo puede resolver problemas aritméticos de primaria en ese idioma, aunque con precisión limitada (~29 % en GSM8K-jv).
- Generación de conjuntos de datos sintéticos en javanés: puede usarse para producir borradores de problemas resueltos que luego se filtran manualmente.
- Línea base en benchmarks multilingües: útil como referencia en estudios comparativos de modelos pequeños (2B) en lenguas indonesias.
- Prototipado de asistentes locales de bajo coste en dispositivos con poca VRAM, siempre que se acepte su naturaleza experimental y su precisión moderada.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7839 [0,761; 0,805] | 1319 | 0,7908 | -0,68 |
| jv | Nativo (entrenamiento y evaluación en javanés) | 0,2942 [0,270; 0,319] | 1319 | 0,2350 | +5,91 |
| jv (pro1) | Nativo sobre la reinstanciación pro1 | 0,2654 [0,242; 0,290] | 1319 | 0,2085 | +5,69 |

Los intervalos son Wilson al 95 %. El delta se expresa en puntos de precisión respecto al base fijado, evaluado sobre el mismo split. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio pesa 3,9 GB en `safetensors`; el nombre del checkpoint indica un base de 2B, pero el recuento de parámetros no está confirmado.
- GPU recomendadas: no disponible en la documentación; por el tamaño del repositorio, cabría esperar ejecución en GPU de consumo con suficiente VRAM, pero no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA SFT) | No verificado (base 2B) | No disponible | 0,2942 (jv nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B (según nombre) | No disponible | 0,2350 (jv nativo) | No disponible | Hugging Face |
| Otros modelos de 2B ajustados a javanés | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al propio base: el ajuste mejora +5,91 puntos en javanés y pierde -0,68 en inglés.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Precisión baja en la tarea objetivo: ~29,4 % en GSM8K-jv, insuficiente para uso en producción sin verificación humana.
- Riesgo de alucinación en razonamiento aritmético: al ser un modelo pequeño (base 2B) con ajuste ligero, puede producir cadenas de razonamiento plausibles pero incorrectas.
- Regresión en inglés: pérdida de 0,68 puntos en el control de olvido; el modelo está sesgado hacia el javanés.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de HF no está disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se documenta javanés como idioma de entrenamiento; el comportamiento en otras lenguas no está evaluado.
- Contexto y cuantizaciones no documentados: no hay datos sobre longitud máxima de contexto ni sobre pesos cuantizados publicados.
- Sin soporte documentado de tool calling, agentes ni modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (javanés): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (javanés pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
