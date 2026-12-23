# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

Checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a idiomas de bajos recursos, en concreto el javanés (`jv`), dentro del conjunto de lenguas indonesias. El método empleado es DiscOpop, una variante de DPO que combina la pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El modelo se ha entrenado con LoRA sobre un dataset de 325 pares de preferencia derivados de GSM8K en javanés (`sanggusti/gsm8k-jv-rft-pairs`), con el objetivo de mejorar el razonamiento aritmético en ese idioma sin degradar el rendimiento en inglés. Es relevante como artefacto de investigación reproducible: documenta hiperparámetros completos, pines de revisión de datos y evaluación con intervalos de confianza Wilson al 95 % tanto en javanés como en inglés.

El resultado medido es modesto: la precisión en javanés pasa de 0,2350 a 0,2381 (+0,30 puntos) mientras el inglés retrocede de 0,7908 a 0,7862 (-0,45 puntos). Se trata, por tanto, de un experimento de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, módulo de texto `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento del repo no está verificado; no debe inferirse) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (la longitud máxima de entrenamiento fue 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B es multilingüe, pero no se detallan los idiomas evaluados |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección de entrada `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`). El entrenamiento usa el método DiscOpop, que suma una pérdida DPO (beta 0,1, tau 0,05) y una pérdida SFT sobre la respuesta elegida, ambas con peso 1,0.

Los hiperparámetros registrados son: 3 épocas, learning rate 5e-06 con scheduler coseno (0,5 ciclos, warmup 3 %), batch efectivo de 16 (batch 4 × acumulación 4, con batch por dispositivo 1), weight decay 0,0, max_grad_norm 1,0, `max_length` 3072, truncado `keep_end` y `train_on_inputs` activado. El conjunto de datos tiene 325 filas con una cobertura declarada de 0,325, fijado a la revisión `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0` del dataset `sanggusti/gsm8k-jv-rft-pairs`. No se detalla la composición del dataset ni si hubo fases adicionales de RLHF.

## Capacidades

- Generación de texto conversacional en javanés y en el resto de idiomas del modelo base.
- Razonamiento aritmético de tipo GSM8K, objetivo principal del ajuste.
- Ajuste fino por preferencias que favorece respuestas elegidas en pares de comparación.
- Compatibilidad con la librería transformers y con endpoints compatibles (según los tags del repositorio).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste fino por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible dentro de la serie `s01c_language_medium`, con hiperparámetros, pines de datos y métricas documentados.
- Evaluación de regresión multilingüe: permite medir cuánto retrocede el inglés (0,7862 frente a 0,7908 del base) al especializar un modelo de 2B en javanés, un dato útil para diseñar estrategias de ajuste que preserven capacidades.
- Experimentos de ablación de métodos de preferencia: al compartir configuración con otros checkpoints de la misma serie, se puede aislar el efecto de DiscOpop frente a DPO puro o SFT.
- Prototipado de tutores de matemáticas elementales en javanés: el modelo aborda problemas GSM8K en ese idioma, aunque con una precisión del 23,81 %, adecuada solo para pruebas internas.
- Generación de pares de preferencia sintéticos: el checkpoint puede emplearse para producir candidatos que alimenten posteriores rondas de anotación o filtrado en un pipeline de RFT.
- Estudio de la transferencia entre idiomas: comparar el comportamiento en `jv` y en `en` con el mismo scorer (`numeric_match_locale`) a temperatura 0,0 y 2048 tokens máximos de decodificación.
- Base para ajustes posteriores con LoRA: al estar los adaptadores entrenados sobre módulos lineales estándar, el checkpoint puede servir de inicialización para nuevas rondas de ajuste en javanés.

## Benchmarks y rendimiento

Evaluación con el scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo de 2048 tokens e intervalos de confianza Wilson al 95 %.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7862 [0,763; 0,807] | 1319 | 0,7908 | -0,45 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DiscOpop nativo | 0,2381 [0,216; 0,262] | 1319 | 0,2350 | +0,30 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros del repositorio no está verificado y el tamaño del repo (3,9 GB) no debe usarse para inferir el tamaño de los pesos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles según los tags; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r7 | No disponible | No disponible | 0,2381 | MIT | Hugging Face (100 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,2350 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría (ajuste de modelos de 2B para javanés).

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Precisión muy baja en javanés (23,81 %), insuficiente para uso en producción como tutor o asistente matemático.
- Regresión en inglés de -0,45 puntos, dentro del intervalo de confianza pero en dirección negativa.
- Entrenado con solo 325 filas (cobertura 0,325), lo que limita la generalización.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia, no detallada aquí, que debe verificarse antes de cualquier despliegue.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse requisitos de memoria a partir del tamaño del repo.
- Idiomas soportados no detallados más allá del javanés como idioma de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-discopop-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
