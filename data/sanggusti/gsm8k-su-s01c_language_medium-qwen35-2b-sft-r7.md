# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA y SFT (RFT-SFT) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio sobre ajuste fino con preferencias nativas en lenguas de bajos recursos. El modelo está especializado en razonamiento aritmético en su (sundanés), evaluado sobre el conjunto GSM8K traducido a ese idioma.

El checkpoint se entrena con 390 filas del dataset `sanggusti/gsm8k-su-rft` durante 3 épocas, con LoRA de rango 16, alpha 32 y dropout 0.05, aplicado a todos los módulos lineales del transformer. La evaluación reportada muestra una mejora de +3,26 puntos porcentuales en precisión sobre el modelo base en la condición nativa (0,2767 frente a 0,2441) y una degradación de -2,50 puntos en inglés, lo que evidencia el compromiso típico de olvido catastrófico en ajustes de bajos recursos.

Es relevante como artefacto de investigación reproducible: incluye hiperparámetros completos, revisiones fijadas de datasets y evaluaciones con intervalos de confianza Wilson al 95 %, lo que permite auditar el efecto del ajuste fino sobre un modelo de 2 mil millones de parámetros en un idioma de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | No verificado (el recuento en HF no está verificado; el repo ocupa 3,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | `su` (sundanés) como idioma de entrenamiento; el modelo base Qwen3.5 soporta multilingüe, pero no se detalla la cobertura |
| Licencia | MIT (según la model card; el campo de licencia de HF figura como no disponible) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer denso de la familia Qwen3.5. Sobre él se aplica un ajuste fino LoRA con rango 16, alpha 32 y dropout 0.05 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, además de los módulos de atención lineal `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que confirma la presencia de capas de atención lineal en la arquitectura base). El entrenamiento usa batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos, warmup ratio 0.03), weight decay 0.0, max_grad_norm 1.0 y 3 épocas, con `train_on_inputs=True`. La semilla es 77 y la configuración de serie es `s01c_language_medium`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con 390 filas y cobertura 0.390. El método se denomina RFT-SFT (rejection fine-tuning seguido de SFT) dentro de un estudio de preferencia nativa. No se indica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las filas indicadas.

## Capacidades

- Generación de texto y razonamiento aritmético en sundanés sobre problemas de tipo GSM8K.
- Resolución de problemas matemáticos de varios pasos con respuesta numérica (evaluado con el scorer `numeric_match_locale`).
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, con regresión medida en inglés.
- Decodificación determinista en evaluación (temperatura 0.0, máx. 2048 tokens).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación de investigación sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de referencia reproducible para medir el efecto de RFT-SFT con LoRA sobre un modelo de 2B en sundanés, con hiperparámetros y revisiones de datos fijadas.
- Análisis de olvido catastrófico: la evaluación en inglés (0,7657 frente a 0,7908 del base) permite cuantificar la degradación en el idioma dominante tras el ajuste, útil para diseñar estrategias de mitigación como mezcla de datos o regularización.
- Prototipado de tutores matemáticos en sundanés: el modelo puede resolver problemas aritméticos de nivel escolar en ese idioma, aunque con precisión del 27,67 %, adecuado solo para experimentación interna.
- Generación de datasets sintéticos de razonamiento matemático en sundanés: las respuestas del modelo pueden filtrarse con el scorer numérico para construir pares de entrenamiento adicionales.
- Estudio de transferencia entre variantes dialectales: la evaluación sobre la reinstanciación `pro1` (0,2661, +5,61 puntos sobre base) permite analizar la robustez del ajuste frente a variaciones de datos.
- Comparación de métodos de ajuste: al compartir configuración de serie (`s01c_language_medium`), este checkpoint se puede contrastar con otras variantes del mismo estudio para aislar el efecto de la receta RFT-SFT.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos Wilson al 95 %, n = 1319 en todas las condiciones.

| Evaluación | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés (olvido) | 0,7657 [0,742, 0,788] | 1319 | 0,7908 | -2,50 |
| su | Nativa (entrenamiento y evaluación en el mismo idioma) | 0,2767 [0,253, 0,301] | 1319 | 0,2441 | +3,26 |
| su (pro1) | Nativa sobre la reinstanciación pro1 | 0,2661 [0,243, 0,291] | 1319 | 0,2100 | +5,61 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parámetros de HF no está verificado y el repo ocupa 3,9 GB (compatible con pesos en fp16/bf16 de un modelo de ~2B, pero no confirmado).
- GPU recomendadas: no disponible; por el tamaño del repo, cabría en GPUs consumer con al menos 8 GB de VRAM en fp16 y menos con cuantización, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí (gama RTX 3060/4060 en adelante), sin confirmación del autor.
- Opciones de despliegue: `transformers` (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K-su | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA RFT-SFT) | No verificado (~2B base) | No disponible | 0,2767 (nativa) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,2441 (nativa) | No disponible | Hugging Face |
| Otras variantes de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope".
- Precisión absoluta baja en sundanés (27,67 %), insuficiente para uso en producción sin validación adicional.
- Olvido catastrófico medido: -2,50 puntos en inglés respecto al base, con intervalos que no se solapan claramente con la mejora en su.
- Dataset de entrenamiento pequeño (390 filas), lo que limita la generalización.
- Licencia MIT declarada en la model card, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- No se documentan sesgos, riesgos de alucinación específicos ni cobertura de idiomas más allá de `su` y la herencia del base.
- No hay información sobre longitud de contexto, cuantizaciones ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (su-pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
