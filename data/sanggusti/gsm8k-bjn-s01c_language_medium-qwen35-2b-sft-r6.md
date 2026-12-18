# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 66). El objetivo es mejorar el rendimiento en razonamiento matemático de nivel escolar (GSM8K) en banjar (`bjn`), una lengua regional de Indonesia considerada de bajos recursos.

El modelo se entrena con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-bjn-rft` (529 filas) y se publica como adaptador LoRA con licencia MIT. Su relevancia radica en que documenta de forma reproducible una mejora de +7,05 puntos de precisión en banjar (de 0,3450 a 0,4155) sin degradar el rendimiento en inglés (variación de +0,30 puntos), lo que lo convierte en un caso de estudio útil sobre ajuste fino multilingüe en lenguas de bajos recursos.

El repositorio ocupa 3,9 GB y está pensado para investigación más que para despliegue en producción; el propio autor advierte que el idioma de entrenamiento `bjn` es provisional (etiquetado LID por debajo del umbral de 0,90).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, módulo de texto `qwen3_5_text`); adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento publicado no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; capacidades heredadas del modelo base Qwen3.5-2B (no detalladas) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA en formato transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA de rango 16 (`lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El ajuste se realizó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con `warmup_ratio = 0.03`, `weight_decay = 0.0`, `max_grad_norm = 1.0` y `train_on_inputs = True`.

El procedimiento es RFT-SFT: primero se generan trazas de rechazo (rejection sampling) sobre el problema GSM8K en banjar y después se hace SFT sobre las respuestas aceptadas. El dataset de entrenamiento, `sanggusti/gsm8k-bjn-rft` (revisión `790e4430...`), contiene 529 filas con cobertura 0,529. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0, `max_tokens = 2048` e intervalos de confianza Wilson al 95 %. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en banjar y en los idiomas que el modelo base soporte.
- Razonamiento matemático de nivel escolar (GSM8K), con precisión de 0,4155 en banjar y 0,7938 en inglés.
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B (no detallada en la model card).
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Modo de razonamiento (etiquetas think): no disponible explícitamente en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre ajuste fino de bajo rango en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 66, hiperparámetros documentados) para comparar estrategias RFT-SFT frente a SFT puro en banjar.
- Evaluación de olvido catastrófico: el autor incluye una comprobación de regresión en inglés (0,7938 frente a 0,7908 del base), útil para estudiar cómo el ajuste en una lengua de bajos recursos afecta al rendimiento general.
- Tutoría matemática en banjar: el modelo puede resolver problemas aritméticos de varios pasos en esa lengua, con una precisión del 41,55 % en GSM8K, adecuada para prototipos de asistencia educativa regional.
- Reproducción de experimentos de preferencia nativa: el checkpoint forma parte de la serie `s01c_language_medium`, por lo que puede emplearse para replicar y extender el estudio con otros idiomas o semillas.
- Generación de datos sintéticos en banjar: las trazas de razonamiento generadas por el modelo pueden servir para ampliar el dataset `gsm8k-bjn-rft` en pipelines de destilación o aumento de datos.
- Análisis de sesgo y calidad lingüística: al tratarse de un modelo con etiquetado LID provisional, es útil para estudiar los límites de la detección automática de idioma en corpus de bajos recursos.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| bjn | nativo (entrenamiento y evaluación coinciden) | 0,4155 [0,389, 0,442] | 1319 | 0,3450 | +7,05 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo sobre la reinstanciación pro1 | 0,3859 [0,360, 0,412] | 1319 | 0,3161 | +6,97 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresión en inglés (control de olvido) | 0,7938 [0,771, 0,815] | 1319 | 0,7908 | +0,30 | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son Wilson al 95 %; la evaluación se realizó con temperatura 0,0 y `max_tokens = 2048`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,9 GB, pero el recuento de parámetros no está verificado y el tamaño incluye el adaptador y los artefactos del modelo base; no se infiere VRAM a partir del tamaño de pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K bjn | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6` | No disponible | No disponible | 0,4155 (nativo) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,3450 (nativo) | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el autor indica que el etiquetado LID está por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no está garantizada.
- La precisión en banjar (0,4155) es todavía baja en términos absolutos, con un intervalo de confianza amplio ([0,389, 0,442]); no es un modelo fiable para producción matemática en esa lengua.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación.
- El checkpoint es un adaptador LoRA entrenado sobre `Qwen/Qwen3.5-2B`; su uso requiere cargar el modelo base y aplicar el adaptador, lo que añade complejidad de despliegue.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento explícito; no deben asumirse en producción.
- El modelo está orientado a investigación (tag `research`) y no se han publicado pruebas de robustez, seguridad ni sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación (bjn): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (bjn pro1): https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
