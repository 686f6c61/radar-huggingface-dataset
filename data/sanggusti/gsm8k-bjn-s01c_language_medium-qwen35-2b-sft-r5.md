# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino con LoRA publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de *preference tuning* nativo (`s01c_language_medium`) orientado a lenguas de bajos recursos de Indonesia, en concreto el banjar (`bjn`), y se ha entrenado con la técnica RFT-SFT (rejection fine-tuning seguido de supervisión) sobre el conjunto `sanggusti/gsm8k-bjn-rft`.

El objetivo del modelo es mejorar el razonamiento aritmético en banjar sin degradar el rendimiento en inglés: según la model card, la precisión en `bjn` pasa de 0,3450 en el modelo base a 0,4155 en este checkpoint (+7,05 puntos), mientras que en inglés se mantiene prácticamente igual (0,7915 frente a 0,7908). Es relevante porque documenta de forma reproducible (revisión de dataset fijada, semilla 55, hiperparámetros completos) cómo un ajuste LoRA de bajo coste puede transferir capacidad de razonamiento matemático a un idioma con pocos datos.

El repositorio ocupa 3,9 GB y se distribuye con licencia MIT. No es un modelo de propósito general: es un artefacto de investigación con un alcance de evaluación acotado al benchmark GSM8K en banjar e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `Qwen/Qwen3.5-2B`); adaptadores LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; inglés evaluado como control de olvido |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye mediante LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado a todos los módulos lineales del modelo base, incluidos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*` y `out_proj`. El entrenamiento usa `batch_size=4`, tasa de aprendizaje 2e-4 con scheduler coseno (`scheduler_num_cycles=0.5`, `warmup_ratio=0.03`), 3 épocas, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-bjn-rft` (revisión `790e4430…`), con 529 filas y una cobertura de 0,529. El método se etiqueta como RFT-SFT: primero se generan trayectorias de razonamiento y se filtran por recompensa (rejection fine-tuning) y después se aplica ajuste supervisado sobre las aceptadas. La evaluación emplea el scorer `numeric_match_locale` con decodificación greedy (`temperature=0.0`) y `max_tokens=2048`, con intervalos de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en banjar (`bjn`) e inglés.
- Razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de primaria) con respuesta numérica verificable.
- Salida con trazas de razonamiento intermedias, propias del formato de GSM8K y del modelo base (etiquetas think).
- Ajuste específico para preferencias nativas del idioma de bajos recursos, orientado a reducir la brecha respecto al inglés.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión ni audio en la información disponible.
- Capacidad multilingüe limitada a `bjn` e inglés según la evaluación publicada; no hay datos de otros idiomas.

## Casos de uso

- Investigación en ajuste de modelos para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, revisión de dataset fijada) para medir cuánto mejora el razonamiento matemático en banjar con LoRA y RFT-SFT frente al modelo base.
- Evaluación de olvido catastrófico: el par de métricas `bjn`/`en` permite comprobar si el ajuste en banjar degrada el rendimiento en inglés; aquí el delta en inglés es de +0,08 puntos, lo que lo convierte en un caso de estudio de transferencia sin olvido apreciable.
- Tutoría de matemáticas elementales en banjar: el modelo resuelve problemas verbales de GSM8K con respuesta numérica, adecuado para prototipos de asistencia educativa en ese idioma, con la cautela de que la precisión es del 41,55 %.
- Generación de datos sintéticos en banjar: al producir trazas de razonamiento paso a paso, puede usarse para ampliar corpus de entrenamiento en un idioma con pocos recursos, filtrando después por verificación numérica.
- Benchmarking de métodos de preferencia: comparar RFT-SFT frente a otras variantes del estudio (`s01c_language_medium`) sobre el mismo split de 1319 ejemplos.
- Validación de pipelines de evaluación multilingüe: el scorer `numeric_match_locale` y los intervalos de Wilson publicados sirven como referencia para calibrar harnesses de evaluación en idiomas no ingleses.

## Benchmarks y rendimiento

Evaluación con `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, n=1319 por condición. Intervalos de Wilson al 95 %.

| Eval | Condición | Precisión | Base | Delta | Dataset |
|---|---|---|---|---|---|
| bjn | nativo (idioma de train = eval) | 0,4155 [0,389; 0,442] | 0,3450 | +7,05 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo sobre re-instanciación pro1 | 0,3973 [0,371; 0,424] | 0,3161 | +8,11 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresión en inglés (control de olvido) | 0,7915 [0,769; 0,813] | 0,7908 | +0,08 | `sanggusti/gsm8k-en@675872dd` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del repositorio no está verificado y la model card advierte explícitamente de no inferir el tamaño de los pesos a partir de él. El repo pesa 3,9 GB en safetensors.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; depende del tamaño real de los pesos del modelo base, que no se documenta aquí.
- Opciones de despliegue: la librería declarada es `transformers`; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia gestionados. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K bjn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5`) | No disponible (LoRA sobre Qwen3.5-2B) | No disponible | 0,4155 (nativo) | MIT | Hugging Face, 80 descargas |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,3450 (nativo) | No disponible en esta ficha | Hugging Face |
| Otras variantes del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (según el patrón del estudio) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (ajuste LoRA para lenguas de bajos recursos de Indonesia) en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que la detección de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no está plenamente validada.
- La precisión en banjar es del 41,55 %, insuficiente para uso en producción sin verificación humana o filtrado posterior.
- Riesgo de alucinación en el razonamiento intermedio: el scorer solo verifica la coincidencia numérica final, no la corrección del proceso.
- El alcance de evaluación se limita a GSM8K en `bjn` e inglés; no hay datos de otros dominios ni de otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo se publica como artefacto de investigación y sin garantías.
- No se documentan longitudes de contexto, cuantizaciones ni requisitos de hardware, lo que complica su despliegue en entornos de producción.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (bjn pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
