# sanggusti/dev-gsm8k-min-grpo-100-r1

## Resumen

`sanggusti/dev-gsm8k-min-grpo-100-r1` es un checkpoint de desarrollo (adaptador LoRA) obtenido al aplicar GRPO (Group Relative Policy Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, con el objetivo de mejorar el rendimiento en GSM8K en el idioma minangkabau (`min`), una lengua regional de Indonesia con muy pocos recursos. El autor lo publica como parte de un estudio de "native preference tuning" y lo etiqueta explícitamente como una ejecución de desarrollo no registrada, sin intención de ser un modelo de producción.

El interés del checkpoint es metodológico: documenta un experimento de ajuste por preferencias con recompensa numérica (`numeric_match_locale`) sobre un modelo de 2B de parámetros en un idioma de bajos recursos. Los resultados reportados muestran una precisión del 25,85 % en minangkabau frente al 79,38 % en inglés sobre el mismo conjunto de evaluación (n = 1319), lo que evidencia una brecha de rendimiento muy marcada entre ambos idiomas.

Al tratarse de un adaptador LoRA sobre Qwen3.5-2B, el modelo hereda la arquitectura y el contexto del modelo base, pero no se documentan en el repositorio los datos de entrenamiento, la configuración de decodificación ni los hiperparámetros completos más allá del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `Qwen/Qwen3.5-2B`) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 2B; el recuento del repo no está verificado) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Minangkabau (`min`) como idioma de entrenamiento; el modelo base soporta multilingüe, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r = 16, alpha = 32, dropout = 0,05) aplicado sobre `Qwen/Qwen3.5-2B`, con módulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y proyecciones específicas del bloque de atención/SSM del base (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El método de ajuste es GRPO, una técnica de optimización de política relativa a grupo que se usa habitualmente para afinar modelos con recompensas verificables (en este caso, coincidencia numérica en GSM8K).

No se registran en el repositorio los datos de entrenamiento utilizados, el número de tokens, la composición del dataset ni si hubo fases adicionales de RLHF o DPO. La evaluación se realizó con el scorer `numeric_match_locale` sobre dos conjuntos: `sanggusti/gsm8k-min@d468efb6` y `sanggusti/gsm8k-en@7b1298ef`, ambos con 1319 ejemplos. No hay referencia del modelo base en la matriz de evaluación, por lo que no se puede calcular la mejora atribuible al ajuste.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos).
- Ajuste específico para el idioma minangkabau (`min`), aunque con rendimiento limitado.
- Conversacional (etiqueta `conversational` en los tags del repositorio).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte multilingüe heredado del modelo base Qwen3.5-2B (no detallado en la model card).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo GRPO con recompensa numérica afecta a un modelo de 2B en minangkabau, comparando la precisión en `min` (25,85 %) frente a `en` (79,38 %).
- Evaluación de brechas lingüísticas: permite medir la caída de rendimiento entre inglés y minangkabau sobre el mismo benchmark GSM8K y con el mismo scorer, lo que resulta útil para diseñar estrategias de aumento de datos o ajuste adicional.
- Línea base para experimentos de LoRA: al estar publicados los hiperparámetros del adaptador (r, alpha, dropout y módulos objetivo), se puede replicar la configuración en otros idiomas o dominios.
- Docencia y formación: ejemplo práctico de un pipeline de GRPO con un modelo pequeño y licencia MIT, adecuado para demostrar el flujo completo de ajuste y evaluación.
- Prototipado de asistentes matemáticos en minangkabau: aunque el rendimiento es bajo, el checkpoint puede usarse para generar borradores y validar la viabilidad de un asistente educativo en ese idioma antes de invertir en un ajuste completo.
- Análisis de calibración y métricas: los intervalos de Wilson reportados (95 %) permiten estudiar la incertidumbre de la evaluación en conjuntos pequeños (n = 1319) y comparar con otros checkpoints de la misma serie.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2585 [0,236; 0,283] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7938 [0,771; 0,815] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son de Wilson al 95 %. No hay referencia del modelo base ni de otros checkpoints de la serie, por lo que no se puede atribuir una mejora concreta al ajuste GRPO. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador LoRA sobre un modelo base de 2B, el requisito vendrá determinado por el modelo base y la cuantización elegida (no documentada).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; dependerá del modelo base Qwen3.5-2B y de la cuantización aplicada.
- Opciones de despliegue: el repositorio declara compatibilidad con `transformers` y con endpoints de inferencia; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (ajustes LoRA/GRPO sobre modelos de 2B para idiomas de bajos recursos), ni referencias del modelo base en la matriz de evaluación.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor indica que es una ejecución de desarrollo fuera del registro, no pensada para producción.
- Datos de entrenamiento no registrados: no se documenta el dataset, el número de tokens ni la composición, lo que impide auditar el ajuste.
- Hiperparámetros incompletos: solo se publican los del adaptador LoRA; faltan los del entrenamiento GRPO (tasa de aprendizaje, número de pasos, tamaño de grupo, recompensa exacta).
- Brecha lingüística muy pronunciada: 25,85 % en minangkabau frente a 79,38 % en inglés sobre el mismo benchmark, lo que sugiere un rendimiento insuficiente para uso real en `min`.
- Sin referencia del modelo base: no se puede determinar si el ajuste mejora o degrada el rendimiento respecto a Qwen3.5-2B original.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 2B ajustados con recompensas numéricas pueden sobreajustar al formato de respuesta esperado.
- Contexto e idiomas: la longitud de contexto no está documentada y el soporte multilingüe depende del modelo base.
- Licencia MIT: permisiva para uso comercial, pero al ser un checkpoint de investigación sin datos de entrenamiento documentados, conviene revisar la procedencia de los datos antes de reutilizarlo en productos.
- Decodificación no registrada: el autor indica que la configuración de decodificación no quedó registrada, lo que dificulta reproducir exactamente las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-grpo-100-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
