# sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (SFT mediante LoRA) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de investigación sobre ajuste fino con preferencias nativas ("native-preference-tuning") en idiomas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmético en lengua sundanés (`su`) sobre el conjunto GSM8K traducido, partiendo de un modelo base entrenado principalmente en inglés y chino.

El modelo se entrena con 390 filas del dataset `sanggusti/gsm8k-su-rft` durante 3 épocas con LoRA (r=16, alpha=32) sobre todos los módulos lineales, incluidos los módulos de proyección específicos de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). La evaluación reportada muestra una mejora de +2,96 puntos de precisión en sundanés (de 0,2441 a 0,2737) a costa de una regresión de -1,82 puntos en inglés (de 0,7908 a 0,7726).

Su relevancia es metodológica: documenta de forma reproducible (revisión de dataset fijada, semilla 22, hiperparámetros completos, intervalos de Wilson) un caso de ajuste fino de bajo coste para una lengua con poca cobertura, y cuantifica explícitamente el compromiso entre mejora en el idioma objetivo y olvido catastrófico en inglés. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo de entrenamiento; inglés evaluado como referencia de regresión |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y aplicación a todos los módulos lineales, incluidos los módulos de proyección internos de la arquitectura (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que sugiere que el modelo base incorpora componentes de atención con proyecciones separadas de tipo lineal o híbrida. No se dispone de más detalle arquitectónico en la información proporcionada.

El entrenamiento usa 390 filas de `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos, warmup 3 %), 3 épocas, `max_grad_norm` 1,0, weight decay 0 y `train_on_inputs=True`. La semilla es 22. No se menciona RLHF, DPO ni decodificación especulativa. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y máximo 2048 tokens, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de primaria).
- Razonamiento en sundanés (`su`), idioma objetivo del ajuste fino.
- Mantiene parcialmente las capacidades del modelo base en inglés (precisión de 0,7726 en GSM8K en inglés tras el ajuste).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües limitadas al par sundanés-inglés evaluado; no hay datos de otros idiomas.

## Casos de uso

- Investigación sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla, revisión de datos e hiperparámetros fijados) para estudios de SFT con LoRA en sundanés.
- Evaluación del olvido catastrófico: el par de métricas en inglés y sundanés permite medir el compromiso entre mejora en el idioma objetivo y regresión en el idioma original del modelo base.
- Prototipado de tutores de matemáticas en sundanés: con una precisión del 27,4 % en GSM8K, es viable para experimentos de investigación y demostraciones controladas, no para uso educativo real sin supervisión.
- Generación de datos sintéticos en sundanés: el modelo puede producir borradores de problemas aritméticos que luego se filtran manualmente, aprovechando su capacidad de seguir el formato GSM8K.
- Estudio de técnicas de ajuste eficiente (LoRA sobre módulos de proyección específicos de Qwen3.5): los hiperparámetros publicados permiten replicar el experimento y comparar configuraciones de `target_modules`.
- Benchmark de referencia para futuros modelos en sundanés: el resultado de 0,2737 con intervalo de Wilson [0,250, 0,298] sirve como línea base citables en publicaciones posteriores.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0,7726 [0,749; 0,794] | 1319 | 0,7908 | -1,82 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Nativo (entrenamiento y evaluación en su) | 0,2737 [0,250; 0,298] | 1319 | 0,2441 | +2,96 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo sobre la reinstanciación pro1 | 0,2684 [0,245; 0,293] | 1319 | 0,2100 | +5,84 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

Scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable; el recuento de parámetros del repo no está verificado y no se infiere del tamaño de pesos (3,9 GB en el repo).
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamaño real del modelo base Qwen3.5-2B, que no se detalla.
- Opciones de despliegue: `transformers` (librería declarada); no se publican variantes GGUF ni instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: la información proporcionada no incluye resultados de modelos alternativos en GSM8K en sundanés ni especificaciones verificadas de parámetros o contexto. Como referencia cualitativa, el propio modelo base `Qwen/Qwen3.5-2B` aparece en la tabla de evaluación con precisión 0,2441 en sundanés y 0,7908 en inglés, frente a 0,2737 y 0,7726 del checkpoint ajustado. No se han encontrado otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Precisión absoluta baja en sundanés (0,2737): insuficiente para uso en producción sin verificación humana.
- Olvido catastrófico medido: -1,82 puntos en inglés respecto al modelo base.
- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para el alcance.
- Entrenamiento con solo 390 filas: riesgo alto de sobreajuste y de generalización limitada fuera de la distribución de GSM8K.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; en tareas aritméticas el scorer `numeric_match_locale` solo mide coincidencia numérica, no la corrección del razonamiento intermedio.
- Restricciones de licencia: MIT según la model card, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no se detalla en la información disponible y debe verificarse antes de uso comercial.
- Idiomas: solo se evalúan sundanés e inglés; el comportamiento en otros idiomas es desconocido.
- Longitud de contexto y cuantizaciones no documentadas: dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación (sundanés): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (sundanés pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
