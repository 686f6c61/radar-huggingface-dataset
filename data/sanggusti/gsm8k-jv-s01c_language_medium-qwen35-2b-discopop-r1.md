# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de investigación derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino con preferencias nativo (DiscOpop, una combinación de DPO y pérdida SFT sobre la respuesta elegida) para el idioma javanés (`jv`). Lo publica el usuario `sanggusti` como parte de un estudio sobre ajuste fino con preferencias en lenguas de bajos recursos, dentro de la serie de experimentos `s01c_language_medium`.

El modelo parte de una base de 2B parámetros de la familia Qwen3.5 y se adapta con LoRA (r=16, alpha=32, todos los módulos lineales) sobre un conjunto de 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs`, con una longitud máxima de 3072 tokens. Su relevancia es metodológica: sirve para medir si el ajuste con preferencias mejora el rendimiento en javanés sin degradar el inglés, y para documentar la brecha entre lenguas de altos y bajos recursos en tareas de razonamiento aritmético (GSM8K).

Los resultados publicados muestran una precisión de 0,2328 en javanés (frente a 0,2350 de la base, una caída de 0,23 puntos) y de 0,7976 en inglés (frente a 0,7908 de la base, una mejora de 0,68 puntos). Es decir, el ajuste no mejora apreciablemente el javanés en este checkpoint y mantiene el rendimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, familia Qwen3.5 de Alibaba); el repositorio declara `qwen3_5_text` y módulos de proyección `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, compatibles con atención lineal o híbrida, aunque el detalle exacto no está documentado en la ficha |
| Parametros totales | 2B (modelo base `Qwen/Qwen3.5-2B`); el recuento del repositorio no está verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento usó `max_length` de 3072 tokens |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | javanés (`jv`) como idioma de entrenamiento; inglés evaluado como regresión; el resto no está documentado |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene por ajuste fino con LoRA sobre `Qwen/Qwen3.5-2B`. Los módulos entrenables son todos los lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*`), con rango 16, alpha 32 y dropout 0,05. El método es DiscOpop, que combina una pérdida DPO (beta 0,1, tau 0,05) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0.

El entrenamiento usa 325 filas del dataset `sanggusti/gsm8k-jv-rft-pairs` (revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`), con cobertura declarada de 0,325. Hiperparámetros: batch size efectivo 4 (per_device 1, acumulación 4), learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup 0,03, weight decay 0,0, 3 épocas, `max_length` 3072, truncación `keep_end` y `train_on_inputs` activado. No se documenta número de tokens totales ni composición completa del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas tipo GSM8K.
- Ajuste específico para javanés (`jv`) mediante pares de preferencia.
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B (el inglés se evalúa explícitamente como regresión).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base, no se documenta en esta ficha).
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Modo de razonamiento extendido: no documentado en esta ficha.

## Casos de uso

- Investigación sobre ajuste con preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, serie `s01c_language_medium`) para medir el efecto de DiscOpop frente a DPO puro o SFT en javanés.
- Evaluación de regresión multilingüe: útil para comprobar que el ajuste en javanés no degrada el inglés, con una precisión medida de 0,7976 en GSM8K-en frente a 0,7908 de la base.
- Replicación de experimentos: los hiperparámetros, revisiones de dataset y configuración de evaluación están documentados, lo que permite reproducir el entrenamiento en entornos con una sola GPU de consumo.
- Estudio de brecha entre lenguas: el par de métricas (0,2328 en javanés frente a 0,7976 en inglés) cuantifica la diferencia de rendimiento en razonamiento aritmético entre una lengua de bajos recursos y el inglés.
- Base para ajustes posteriores en javanés: el adaptador LoRA puede servir como inicialización para experimentos con más datos o con métodos alternativos de preferencia.
- Docencia y formación: ejemplo didáctico de pipeline completo de DPO/SFT con LoRA, evaluación con `numeric_match_locale` e intervalos de Wilson al 95 %.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0 y máximo de 2048 tokens. Intervalos de confianza de Wilson al 95 %.

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7976 [0,775; 0,818] | 1319 | 0,7908 | +0,68 |
| jv | Checkpoint DiscOpop nativo | 0,2328 [0,211; 0,256] | 1319 | 0,2350 | -0,23 |

Datos de evaluación: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-jv@2b92d78b`. No se publican resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia orientativa, un modelo de 2B parámetros en fp16 requiere del orden de 4-5 GB de VRAM solo para pesos; en cuantización de 8 bits, aproximadamente 2-3 GB; en 4 bits, alrededor de 1,5-2 GB. Estas cifras son estimaciones generales y no provienen de la documentación del modelo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en fp16 o cuantizado.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 2B parámetros, aunque el autor no lo confirma.
- Opciones de despliegue: `transformers` (librería declarada), más cualquier runtime compatible con safetensors y arquitectura Qwen3.5 (vLLM, TGI) si la arquitectura está soportada. No se publican pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DiscOpop javanés) | 2B | no disponible | 0,2328 (jv) / 0,7976 (en) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,2350 (jv) / 0,7908 (en) | no disponible en esta ficha | Hugging Face |
| Otros ajustes de la serie `s01c_language_medium` | 2B | no disponible | no disponible | MIT (según la serie) | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia ficha lo declara como tal y remite a los informes del estudio para el alcance.
- El ajuste no mejora el rendimiento en javanés en este checkpoint: la precisión cae 0,23 puntos respecto a la base (0,2328 frente a 0,2350), dentro del intervalo de confianza.
- La precisión absoluta en javanés es baja (23,28 %), muy inferior a la del inglés (79,76 %), lo que refleja la brecha de recursos entre idiomas.
- Dataset de entrenamiento pequeño: 325 filas con cobertura declarada de 0,325, lo que limita la generalización.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 2B, la probabilidad de errores factuales y aritméticos es relevante.
- Idiomas: solo se documenta javanés e inglés; el comportamiento en otras lenguas no está verificado.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben revisarse antes de producción.
- No se publican pesos cuantizados ni guías de despliegue, lo que añade trabajo de integración para uso en producción.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación (javanés): https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
