# sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r5` es un adaptador LoRA de ajuste por preferencias (DPO con pérdida sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como artefacto de investigación. Forma parte de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`, orientado a mejorar el rendimiento en balinés (`ban`), una lengua de bajos recursos de Indonesia, sobre el conjunto de datos matemáticos GSM8K traducido a ese idioma.

El problema que aborda es la degradación de capacidades de razonamiento aritmético en lenguas de bajos recursos: el modelo base obtiene un 18,27 % de precisión en el split balinés de GSM8K, y este checkpoint sube hasta el 20,77 %, un incremento de +2,50 puntos, sin degradar el inglés (79,23 % frente a 79,08 % del base). Se trata de un experimento controlado y reproducible (semilla 55, revisiones de dataset fijadas, ledger de experimentos), no de un modelo listo para producción.

El repositorio ocupa 3,9 GB e incluye pesos en formato safetensors, con licencia MIT y compatibilidad con endpoints de Hugging Face. El alcance es exclusivamente de investigación: el autor lo declara explícitamente como "research artifact".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo de texto `qwen3_5_text`), ajustado mediante LoRA |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible como contexto máximo de inferencia; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Balinés (`ban`) como idioma objetivo; inglés evaluado como control de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`, pipeline `text-generation`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones internas `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). El método de alineación es DPO con función de pérdida sigmoide (`beta` = 0,1), sobre el dataset `sanggusti/gsm8k-ban-rft-pairs` (revisión `c8727510...`, 364 filas, cobertura 0,364).

Hiperparámetros relevantes: 3 épocas, `learning_rate` 5e-6 con scheduler coseno (0,5 ciclos, `warmup_ratio` 0,03), `batch_size` efectivo de 16 (4 × acumulación 4, `per_device_batch_size` 1), `max_grad_norm` 1,0, `weight_decay` 0,0, `train_on_inputs` activado y truncado `keep_end` a 3072 tokens. La evaluación usa el scorer `numeric_match_locale` con temperatura 0,0 y hasta 2048 tokens de generación, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en balinés e inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento aritmético de problemas verbales (GSM8K) con respuesta numérica evaluable.
- Capacidad multilingüe limitada al par balinés-inglés evaluado; no hay evidencia de otras lenguas.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido (thinking), visión, audio ni otras modalidades.
- El ajuste es de preferencias: no añade capacidades nuevas, sino que reorienta la distribución de respuestas del base hacia las preferidas en el dataset.

## Casos de uso

- Investigación en alineación de lenguas de bajos recursos: reproducir el experimento `s01c_language_medium` con la semilla 55 y las revisiones fijadas para comparar configuraciones de DPO (sigmoide frente a otras pérdidas) en balinés.
- Evaluación comparativa de checkpoints: usar el par base/checkpoint para medir el efecto del DPO en GSM8K balinés (20,77 % frente a 18,27 %) y en inglés (79,23 % frente a 79,08 %) con el scorer `numeric_match_locale`.
- Estudio de regresión multilingüe: analizar cuánto se degrada o mejora el inglés al ajustar preferencias en una lengua de bajos recursos, con intervalos de Wilson para decidir si la diferencia es significativa.
- Línea base para ajustes posteriores: servir como punto de partida (adapter) para experimentos de RFT o de mezcla de datos en balinés antes de escalar a modelos mayores.
- Docencia y divulgación técnica: ilustrar un flujo completo de DPO con LoRA (target modules, beta, learning rate, truncado `keep_end`) sobre un modelo de 2B accesible en hardware de consumo.
- Generación de problemas aritméticos en balinés para ampliar datasets: el modelo puede producir respuestas candidatas que luego se filtran con el scorer numérico, aunque su precisión del 20,77 % exige verificación humana o automática estricta.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| ban | Checkpoint DPO-sigmoide nativo | 0,2077 [0,187; 0,230] | 1319 | 0,1827 | +2,50 | `sanggusti/gsm8k-ban@cfd6043c` |
| en | Regresión en inglés, checkpoint DPO | 0,7923 [0,770; 0,813] | 1319 | 0,7908 | +0,15 | `sanggusti/gsm8k-en@675872dd` |

Intervalos de confianza de Wilson al 95 %. Decodificación con temperatura 0,0 y máximo de 2048 tokens. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Al tratarse de un ajuste sobre un modelo de 2B en safetensors, el repo ocupa 3,9 GB; la inferencia en `float16`/`bfloat16` requeriría del orden de 4-6 GB de VRAM, pero es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible. Por tamaño del base (2B), cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores, siempre como estimación.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con 8 GB o más, sujeto a verificación.
- Opciones de despliegue: `transformers` (librería declarada), endpoints compatibles de Hugging Face (etiqueta `endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K balinés | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DPO r5) | No disponible (base 2B) | No disponible (entrenamiento 3072) | 0,2077 | MIT | Hugging Face |
| Base `Qwen/Qwen3.5-2B` | 2B (según nombre) | No disponible | 0,1827 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | MIT (previsible) | No disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (ajustes DPO en lenguas de bajos recursos) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo declara explícitamente; no está validado para producción.
- Precisión baja en la tarea objetivo: 20,77 % en GSM8K balinés, lejos de ser fiable para uso matemático real.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de seguridad; el ajuste DPO puede aumentar la fluidez sin garantizar corrección.
- Cobertura de datos reducida: 364 filas de preferencias con cobertura 0,364 sobre el dataset; el efecto observado (+2,50 puntos) tiene intervalos amplios ([0,187; 0,230]).
- Idiomas: solo se evalúan balinés e inglés; el comportamiento en otras lenguas es desconocido.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue.
- El recuento de parámetros del Hub no está verificado; no debe usarse para dimensionar infraestructura.
- No hay versiones cuantizadas ni pesos GGUF, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-ban-s01c_language_medium-qwen35-2b-dpo-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencias: https://huggingface.co/datasets/sanggusti/gsm8k-ban-rft-pairs
- Dataset de evaluación (balinés): https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
