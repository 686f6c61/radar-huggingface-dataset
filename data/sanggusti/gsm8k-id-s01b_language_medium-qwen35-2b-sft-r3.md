# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino mediante LoRA y RFT-SFT (rejection sampling fine-tuning con supervisión) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario de Hugging Face `sanggusti` como parte de un estudio de investigación sobre "native preference tuning" orientado a lenguas de bajos recursos, en concreto el indonesio (`id`). El objetivo es mejorar el razonamiento aritmético en indonesio (benchmark GSM8K traducido) sin degradar el rendimiento en inglés.

El modelo se entrenó con 807 filas del dataset `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 3 épocas, LoRA de rango 16 y alpha 32 sobre todos los módulos lineales. La evaluación reportada muestra una mejora de +2,20 puntos de precisión en indonesio nativo (0,6619 → 0,6839) y un mantenimiento prácticamente neutro en inglés (+0,23 puntos), además de mejoras en lenguas pivote indonesias como javanés (+5,61), sondanés (+4,85) y minangkabau (+1,36).

Es relevante porque documenta de forma reproducible (revisiones pinneadas, hiperparámetros completos, intervalos de Wilson) el efecto de un ajuste fino ligero sobre un modelo de 2B en un escenario de bajos recursos, y porque muestra el compromiso entre especialización lingüística y olvido catastrófico. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento no está verificado; el repo pesa 3,9 GB) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluación en inglés, javanés, minangkabau y sondanés |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). Sobre él se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj`, `gate_proj`, `down_proj` y proyecciones específicas del bloque de atención (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que sugiere una atención con componentes de estado lineal o híbridos. El entrenamiento se realizó con `train_on_inputs=True`, learning rate 0,0002 con scheduler coseno, warmup ratio 0,03, weight decay 0,0, batch size 4 y 3 épocas, semilla 33.

El método se denomina RFT-SFT (rejection sampling fine-tuning con supervisión) dentro del estudio `s01b_language_medium`. Los datos de entrenamiento son 807 filas de `sanggusti/gsm8k-id-rft`, una versión en indonesio del benchmark GSM8K. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens, comparando contra el modelo base fijado en el mismo split.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Razonamiento aritmético de varios pasos sobre problemas tipo GSM8K, con mejora medida en indonesio nativo (+2,20 puntos) y en lenguas pivote indonesias.
- Capacidad de transferencia entre lenguas indonesias: el ajuste en `id` mejora javanés, minangkabau y sondanés sin entrenamiento específico en esas lenguas.
- Mantenimiento del rendimiento en inglés (regresión prácticamente nula: +0,23 puntos).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe más allá del indonesio y el inglés evaluados.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, hiperparámetros fijados) para estudiar el equilibrio entre especialización lingüística y olvido catastrófico en modelos de 2B.
- Evaluación de transferencia entre lenguas indonesias: permite medir cuánto de la mejora en indonesio se propaga a javanés, sondanés o minangkabau usando los splits `gsm8k-jv`, `gsm8k-su` y `gsm8k-min` del autor.
- Tutoría de matemáticas básicas en indonesio: el modelo puede resolver problemas aritméticos de primaria en indonesio con una precisión del 68,4 % en el benchmark, adecuado para prototipos de asistencia educativa en ese idioma.
- Línea base para estudios de preference tuning: el método RFT-SFT puede compararse contra DPO u otras variantes sobre el mismo dataset y modelo base.
- Experimentos de cuantización y despliegue ligero: al derivar de un modelo de 2B, es candidato para probar cuantizaciones GGUF/4-bit en entornos con poca VRAM, aunque el autor no publica dichas variantes.
- Análisis de regresión multilingüe: el split de inglés (`gsm8k-en`) permite auditar el olvido de capacidades previas tras el ajuste.

## Benchmarks y rendimiento

Resultados reportados por el autor con el scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens e intervalos de Wilson al 95 %. La columna "Base" es el modelo base evaluado en el mismo split y "Delta" es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7930 [0,770, 0,814] | 1319 | 0,7908 | +0,23 |
| id | Nativo (entrenamiento y evaluación en `id`) | 0,6839 [0,658, 0,708] | 1319 | 0,6619 | +2,20 |
| id (pro1) | Nativo sobre la reinstanciación `pro1` | 0,6444 [0,618, 0,670] | 1319 | 0,6096 | +3,49 |
| jv | Pivote indonesio (entrenado en `id`) | 0,2911 [0,267, 0,316] | 1319 | 0,2350 | +5,61 |
| min | Pivote indonesio (entrenado en `id`) | 0,2911 [0,267, 0,316] | 1319 | 0,2775 | +1,36 |
| su | Pivote indonesio (entrenado en `id`) | 0,2926 [0,269, 0,318] | 1319 | 0,2441 | +4,85 |

Los splits de evaluación corresponden a `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-id-pro1@a7e7dae6`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-su@f1708e79`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base es de 2B parámetros, pero el autor advierte que el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles. Por el tamaño del modelo base (2B) y el repo (3,9 GB), en principio cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, pero esto es una estimación no confirmada por el autor.
- Opciones de despliegue: la librería declarada es `transformers`; los tags incluyen `endpoints_compatible`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI, ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de referencia es el propio modelo base `Qwen/Qwen3.5-2B`, frente al que se reportan las mejoras de la tabla de benchmarks. No hay datos sobre otros modelos ajustados para GSM8K en indonesio ni sobre variantes equivalentes de otros autores.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Rendimiento bajo en lenguas pivote: las precisiones en javanés, minangkabau y sondanés rondan el 29 %, lejos de ser utilizables en aplicaciones reales, pese a las mejoras relativas.
- Precisión moderada incluso en indonesio nativo: 68,4 % en GSM8K, con un intervalo de confianza que abarca aproximadamente el 65,8 %–70,8 %.
- Riesgo de alucinación: no se documenta ninguna evaluación de alucinación ni de fidelidad factual; al ser un ajuste sobre un modelo de 2B, el riesgo es relevante.
- Sesgos conocidos: no se documentan análisis de sesgos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- Longitud de contexto: no disponible; la evaluación usa un máximo de 2048 tokens de generación, pero no se especifica la ventana de contexto del modelo.
- Idiomas: el tag de idiomas de la ficha de Hugging Face figura como "no disponible"; la model card declara únicamente `id`.
- Recuento de parámetros no verificado: el propio aviso de Hugging Face indica que no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros.
- Sin soporte documentado de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Splits de evaluación: https://huggingface.co/datasets/sanggusti/gsm8k-en, https://huggingface.co/datasets/sanggusti/gsm8k-id, https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1, https://huggingface.co/datasets/sanggusti/gsm8k-jv, https://huggingface.co/datasets/sanggusti/gsm8k-min, https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
