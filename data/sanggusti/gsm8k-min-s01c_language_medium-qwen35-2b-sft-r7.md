# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA (SFT con datos generados por RFT, rejection fine-tuning) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigación dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 77) orientado a mejorar el razonamiento aritmético en un idioma de bajos recursos: el minangkabau (`min`), una lengua de Indonesia.

El problema que aborda es la degradación de capacidades matemáticas cuando se evalúa en un idioma distinto del inglés: el modelo base obtiene un 27,75 % de acierto en GSM8K traducido a minangkabau, y el ajuste lo eleva a un 38,51 % (+10,77 puntos), a costa de una pérdida de 2,43 puntos en inglés (de 79,08 % a 76,65 %). Es relevante porque documenta de forma reproducible el compromiso entre especialización lingüística y olvido catastrófico en modelos pequeños.

El repositorio ocupa 3,9 GB y contiene pesos en formato safetensors compatibles con `transformers`, con licencia MIT. No es un modelo listo para producción, sino un artefacto de investigación con datos de evaluación acotados a GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (tipo `qwen3_5_text`); módulos LoRA sobre proyecciones lineales |
| Parametros totales | No disponible (el recuento del repo no está verificado; no inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo del ajuste; el modelo base Qwen3.5-2B es multilingüe, pero no se detalla la cobertura |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones específicas de Qwen3.5 `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El entrenamiento usa SFT sobre datos de rechazo (RFT-SFT) con `train_on_inputs=True`, 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup del 3 %, `max_grad_norm` 1,0 y `weight_decay` 0,0.

El conjunto de datos es `sanggusti/gsm8k-min-rft` (revisión `96d00c7c`), con 427 filas y una cobertura de 0,427. La evaluación se realiza con el scorer `numeric_match_locale`, decodificación a temperatura 0,0 y un máximo de 2048 tokens, con intervalos de confianza de Wilson al 95 % sobre 1319 ejemplos. El estudio compara el checkpoint con el base fijado en el mismo split, midiendo tanto la mejora en el idioma objetivo como el olvido en inglés.

## Capacidades

- Generación de texto conversacional en el idioma minangkabau, orientada a problemas aritméticos de estilo GSM8K.
- Razonamiento matemático de varios pasos en minangkabau, con una mejora medida de +10,77 puntos sobre el base.
- Capacidad residual en inglés: 76,65 % en GSM8K en inglés, con una pérdida de 2,43 puntos respecto al base.
- Hereda las capacidades del base Qwen3.5-2B (generación de texto, conversación), aunque no se documentan explícitamente en la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre ajuste fino de bajos recursos: usar el checkpoint como referencia reproducible para estudiar el compromiso entre especialización lingüística y olvido en modelos de 2B.
- Evaluación de técnicas RFT-SFT con LoRA: comparar los hiperparámetros publicados (r=16, alpha=32, 3 épocas) frente a otras configuraciones sobre el mismo dataset de 427 filas.
- Tutoría matemática en minangkabau: el modelo puede resolver problemas aritméticos de primaria en ese idioma, con un 38,51 % de acierto, adecuado para prototipos de asistencia educativa local.
- Generación de datos sintéticos en minangkabau: usar el modelo para producir borradores de problemas y soluciones que luego se filtran manualmente, aprovechando su capacidad en el idioma objetivo.
- Estudio de olvido catastrófico: el par de métricas (min +10,77, en -2,43) sirve para calibrar estrategias de mitigación como mezcla de datos o regularización.
- Benchmarking de modelos multilingües pequeños: incluir el checkpoint como línea base en evaluaciones de GSM8K traducido a lenguas de Indonesia.
- Prototipado de asistentes conversacionales en minangkabau: con 115 descargas y licencia MIT, es viable para experimentos académicos sin restricciones comerciales.

## Benchmarks y rendimiento

| Eval | Condición | Accuracy | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0,7665 [0,743; 0,789] | 1319 | 0,7908 | -2,43 | `sanggusti/gsm8k-en@675872dd` |
| min | Nativo (idioma de train y eval coinciden) | 0,3851 [0,359; 0,412] | 1319 | 0,2775 | +10,77 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo en la reinstanciación pro1 | 0,3525 [0,327; 0,379] | 1319 | 0,2418 | +11,07 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

Scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles según los tags; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K min | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible | No disponible | 0,3851 | 0,7665 | MIT | Hugging Face, 115 descargas |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2775 | 0,7908 | No disponible en la ficha | Hugging Face |
| Alternativas de ajuste en minangkabau | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Acierto bajo en el idioma objetivo: 38,51 % en GSM8K en minangkabau, insuficiente para uso en producción sin supervisión.
- Olvido en inglés: pérdida de 2,43 puntos en GSM8K en inglés respecto al base.
- Evaluación limitada a GSM8K: no hay datos de otros benchmarks ni de tareas generales.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 427 filas (cobertura 0,427), lo que limita la generalización.
- Idiomas: el ajuste se centra en minangkabau; no se documenta el comportamiento en otras lenguas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener condiciones propias que no se detallan aquí.
- No se documentan sesgos, riesgos de alucinación ni restricciones adicionales más allá del aviso de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación (min pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
