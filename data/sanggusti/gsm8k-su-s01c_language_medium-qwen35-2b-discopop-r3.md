# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3` es un checkpoint de ajuste fino supervisado y por preferencias desarrollado por `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de "native preference tuning" (configuración `s01c_language_medium`, semilla 33) orientado a mejorar el razonamiento matemático en idioma sundanés (`su`), un recurso de bajos recursos dentro de la familia de lenguas indonesias.

El entrenamiento emplea el método DiscOpop, que combina una pérdida DPO con una pérdida SFT sobre la respuesta elegida, aplicada mediante adaptadores LoRA sobre todos los módulos lineales del transformer del modelo base. El conjunto de datos utilizado es `sanggusti/gsm8k-su-rft-pairs` (345 filas), una versión traducida y emparejada del benchmark GSM8K.

Su relevancia es fundamentalmente de investigación: se trata de un artefacto experimental para estudiar el comportamiento del ajuste por preferencias en lenguas de bajos recursos. Los resultados publicados muestran que, en la evaluación nativa en sundanés, el modelo no mejora al base (cae 2,43 puntos), mientras que en inglés se mantiene prácticamente igual (+0,61 puntos), lo que lo convierte en un caso de estudio sobre regresión en el idioma objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, familia `qwen3_5_text`) con adaptadores LoRA sobre módulos lineales |
| Parametros totales | No disponible (el modelo base es Qwen/Qwen3.5-2B; el repo ocupa 3,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo de entrenamiento; evaluación también en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5, mediante LoRA con rango 16, alpha 32, dropout 0,05 y módulos objetivo que cubren todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones internas `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El ajuste se realizó con el método DiscOpop, que suma una pérdida DPO (beta 0,1, tau 0,05) a una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0.

El entrenamiento usó 345 filas del dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0`), con 3 épocas, learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup del 3 %, batch efectivo de 16 (batch 4 × acumulación 4, con batch por dispositivo 1), `max_length` de 3072 y truncado `keep_end`. Se entrenó sobre las entradas (`train_on_inputs=True`). No se documenta en la información disponible el número total de tokens de entrenamiento ni la composición completa del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional en el formato estándar de `transformers` (`text-generation`).
- Razonamiento matemático de tipo GSM8K, con evaluación mediante el scorer `numeric_match_locale` a temperatura 0,0 y hasta 2048 tokens de salida.
- Capacidad multilingüe heredada del modelo base, con foco declarado en sundanés (`su`) y verificación de no regresión en inglés (`en`).
- Ajuste por preferencias (DPO + SFT) orientado a alinear respuestas en el idioma objetivo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación sobre ajuste por preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 33, configuración `s01c_language_medium`) para medir cómo DPO+SFT afecta al rendimiento en sundanés frente al modelo base.
- Evaluación de regresión multilingüe: permite cuantificar el equilibrio entre el idioma objetivo (`su`) y el inglés (`en`) usando el scorer `numeric_match_locale` sobre los splits publicados.
- Reproducción de experimentos: al estar integrado en un estudio con ledger (`docs/experiments.md`), configuraciones de serie y revisiones de dataset fijadas, es adecuado para replicar el pipeline completo de entrenamiento y evaluación.
- Estudio de adaptadores LoRA: los hiperparámetros y módulos objetivo están documentados, lo que facilita analizar el efecto de LoRA de rango 16 sobre todas las proyecciones lineales de un transformer de 2B.
- Prototipado de asistentes matemáticos en sundanés: pese a la caída de rendimiento frente al base, puede usarse como base para iteraciones posteriores de ajuste con más datos o mayor peso de SFT.
- Análisis de fallos en preferencia nativa: el delta negativo en `su` (−2,43 puntos) lo convierte en un caso útil para diagnosticar por qué el ajuste por preferencias degrada tareas de razonamiento en lenguas poco representadas.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %, n = 1319 por condición. El delta es la diferencia en puntos de precisión frente al modelo base evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7968 [0,774; 0,818] | 1319 | 0,7908 | +0,61 | `sanggusti/gsm8k-en@675872dd` |
| su | Nativa en sundanés, checkpoint DiscOpop | 0,2199 [0,198; 0,243] | 1319 | 0,2441 | −2,43 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo (3,9 GB) incluye pesos y artefactos del checkpoint, pero no se detalla el desglose por precisión.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo está etiquetado como `endpoints_compatible` y usa `transformers` con pesos `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3` | Base 2B (adaptadores LoRA) | No disponible (entrenamiento a 3072) | `su`: 0,2199; `en`: 0,7968 | MIT | Hugging Face (120 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | `su`: 0,2441; `en`: 0,7908 | No disponible en la ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT (según la serie) | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (ajuste por preferencias en sundanés sobre bases de 2B) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope".
- Regresión en el idioma objetivo: en sundanés el checkpoint obtiene 0,2199 frente a 0,2441 del base (−2,43 puntos), por lo que no debe asumirse mejora por el ajuste.
- Riesgo de alucinación: no se documenta una evaluación específica de fidelidad; el scorer `numeric_match_locale` solo mide coincidencia numérica.
- Cobertura de datos muy limitada: entrenamiento con 345 filas de un único dataset (`gsm8k-su-rft-pairs`), lo que restringe la generalización.
- Idiomas: el entrenamiento se centra en `su`; el resto de capacidades multilingües dependen del modelo base y no están verificadas.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben revisarse antes de producción.
- `max_length` de entrenamiento de 3072 tokens y truncado `keep_end`: las secuencias más largas pueden perder información al inicio.
- No hay datos de cuantización ni de despliegue en producción documentados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
