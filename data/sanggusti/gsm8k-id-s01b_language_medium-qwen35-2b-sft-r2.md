# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino mediante LoRA publicado por el usuario `sanggusti` como parte de un estudio de *native preference tuning* (configuración `s01b_language_medium`). Se construye sobre el modelo base `Qwen/Qwen3.5-2B` y se entrena con el método RFT-SFT (supervised fine-tuning sobre datos de rejection sampling) en indonesio (`id`), usando el dataset `sanggusti/gsm8k-id-rft` (807 filas, revisión fijada).

El objetivo del checkpoint es mejorar el razonamiento aritmético en indonesio (benchmark GSM8K traducido) sin degradar el rendimiento en inglés, y evaluar la transferencia a variedades lingüísticas relacionadas (javanés, minangkabau y sondanés) como pivotes. La evaluación publicada muestra una mejora de +1,36 puntos porcentuales en indonesio nativo y de +6,07 y +6,44 puntos en javanés y sondanés respectivamente, con una variación mínima en inglés (+0,30 pp).

Se trata de un artefacto de investigación con licencia MIT, orientado a experimentación sobre fine-tuning en lenguas de bajos recursos, no a despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del base `Qwen/Qwen3.5-2B`, etiqueta `qwen3_5_text`); adaptadores LoRA sobre todas las capas lineales |
| Parámetros totales | No disponible (el recuento del Hub no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documenta cuantización) |
| Idiomas soportados | `id` (indonesio) como idioma de entrenamiento; el base soporta multilingüe, no detallado |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,9 GB, librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste LoRA de `Qwen/Qwen3.5-2B` con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos objetivo `all-linear` sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones lineales de atención `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`. El entrenamiento se realizó durante 3 épocas con `batch_size=4`, `learning_rate=2e-4`, scheduler coseno (`scheduler_num_cycles=0.5`), `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `min_lr_ratio=0.0` y `train_on_inputs=True`. La semilla es 22.

El método es RFT-SFT (rejection sampling fine-tuning con supervisión): se parte de un dataset de 807 filas (`sanggusti/gsm8k-id-rft`, revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`) con cobertura 0,807, generado a partir de GSM8K traducido al indonesio. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el foco del estudio es la transferencia entre lenguas de bajos recursos mediante preferencia nativa.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K en indonesio.
- Resolución de problemas matemáticos de varios pasos con la cadena de razonamiento del base.
- Transferencia parcial a variedades relacionadas: javanés, minangkabau y sondanés (evaluada como pivote).
- Mantenimiento del rendimiento en inglés (comprobación de olvido: 0,7938 frente a 0,7908 del base).
- Soporte conversacional según la etiqueta `conversational` del Hub.
- Compatible con `endpoints_compatible` (inferencia vía endpoints de Hugging Face).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Evaluación de investigación en razonamiento matemático multilingüe: usar el checkpoint para medir el impacto del SFT en indonesio frente al base `Qwen/Qwen3.5-2B` sobre el split de `sanggusti/gsm8k-id@4123fdb5`, reproduciendo la tabla de evaluación publicada.
- Estudio de transferencia entre lenguas de bajos recursos: emplear el modelo como pivote para medir cuánto se transfiere el ajuste en indonesio a javanés, minangkabau y sondanés, comparando los deltas de +6,07, +0,68 y +6,44 pp respectivamente.
- Comprobación de olvido catastrófico: usar el checkpoint como referencia para verificar que el ajuste en `id` no degrada el inglés (delta de +0,30 pp sobre `sanggusti/gsm8k-en@7b1298ef`).
- Base para experimentos de preference tuning: el checkpoint sirve como punto de partida para comparar RFT-SFT frente a otros métodos de ajuste (DPO, ORPO, etc.) en el mismo dataset y semilla.
- Prototipado de tutores matemáticos en indonesio: para entornos de bajo coste donde se requiera un modelo de 2B parámetros que resuelva problemas aritméticos escolares en indonesio, con la advertencia de que es un artefacto de investigación.
- Benchmark interno de pipelines de evaluación: integrar el modelo en un arnés de evaluación con `numeric_match_locale`, temperatura 0,0 y `max_tokens=2048`, tal como se documenta en la model card, para validar la reproducibilidad de los resultados.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, decodificación a temperatura 0,0, `max_tokens=2048`, intervalos de Wilson al 95 %, `n=1319` en todos los casos. El delta es el checkpoint menos el base en puntos de precisión.

| Evaluación | Condición | Precisión | Base | Delta | Dataset |
|---|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0,7938 [0,771; 0,815] | 0,7908 | +0,30 | `sanggusti/gsm8k-en@7b1298ef` |
| id | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,6755 [0,650; 0,700] | 0,6619 | +1,36 | `sanggusti/gsm8k-id@4123fdb5` |
| id (pro1) | Nativo sobre la reinstanciación pro1 | 0,6232 [0,597; 0,649] | 0,6096 | +1,36 | `sanggusti/gsm8k-id-pro1@a7e7dae6` |
| jv | Pivote indonesio (entrenado en id) | 0,2957 [0,272; 0,321] | 0,2350 | +6,07 | `sanggusti/gsm8k-jv@2b92d78b` |
| min | Pivote indonesio (entrenado en id) | 0,2843 [0,261; 0,309] | 0,2775 | +0,68 | `sanggusti/gsm8k-min@d468efb6` |
| su | Pivote indonesio (entrenado en id) | 0,3086 [0,284; 0,334] | 0,2441 | +6,44 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repo ocupa 3,9 GB en safetensors; el tamaño real de los pesos no está verificado y no se infiere a partir de ese dato.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real de los pesos del base `Qwen/Qwen3.5-2B`, que no se documenta aquí.
- Opciones de despliegue: la model card declara `library_name: transformers` y la etiqueta `endpoints_compatible`, por lo que el despliegue esperado es vía `transformers` o endpoints de Hugging Face. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2` | No disponible (base 2B) | No disponible | 0,6755 (nativo) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre del base) | No disponible | 0,6619 (nativo) | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio `s01b_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada, por lo que la comparativa se limita al modelo base y a las referencias del propio estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como tal y remite a los informes del estudio para el alcance; no está pensado para producción.
- Riesgo de alucinación: no se documenta; el modelo hereda el comportamiento del base `Qwen/Qwen3.5-2B`.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Cobertura lingüística limitada: el ajuste se realiza solo en indonesio; los resultados en javanés, minangkabau y sondanés son bajos en términos absolutos (0,28–0,31 de precisión), aunque mejoren respecto al base.
- Restricciones de licencia: MIT permite uso comercial, pero al tratarse de un artefacto de investigación conviene revisar la licencia del modelo base antes de cualquier uso comercial.
- El recuento de parámetros del Hub no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir del tamaño del repo (3,9 GB).
- No se documentan longitudes de contexto, cuantizaciones soportadas ni rendimiento en tareas distintas de GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación en sondanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
