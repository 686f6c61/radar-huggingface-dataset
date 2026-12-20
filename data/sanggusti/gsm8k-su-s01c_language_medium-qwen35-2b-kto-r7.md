# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se trata de un artefacto de investigación orientado a mejorar el rendimiento en tareas aritméticas (GSM8K) en una lengua de bajos recursos identificada con el código ISO `su` (sundanés), mediante un adaptador LoRA entrenado sobre pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs`.

El modelo parte de una arquitectura Qwen3.5 de aproximadamente 2.000 millones de parámetros (según el identificador del modelo base) y aplica LoRA con rango 16 sobre todos los módulos lineales, incluyendo las proyecciones específicas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El entrenamiento se realizó durante 3 épocas con una longitud máxima de secuencia de 3072 tokens, batch size efectivo de 4 y tasa de aprendizaje de 5e-06.

Su relevancia radica en dos aspectos: por un lado, demuestra una mejora medible de +8,49 puntos de precisión en GSM8K en lengua `su` (de 0,2441 a 0,3290) respecto al modelo base; por otro, mantiene el rendimiento en inglés con una ligera mejora de +1,06 puntos (de 0,7908 a 0,8014), lo que sugiere que el ajuste por preferencias no degrada significativamente las capacidades generales del modelo base. Es un ejemplo reproducible de ajuste fino de bajo coste para lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, con proyecciones específicas `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés) como idioma objetivo; inglés evaluado como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de ajuste fino por preferencias sobre Qwen/Qwen3.5-2B. La arquitectura subyacente es un transformer Qwen3.5 con proyecciones específicas en los módulos de atención (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que indica un diseño de atención con componentes diferenciados para query/key/value y parámetros auxiliares. Sobre esta base se aplicó un adaptador LoRA con rango `lora_r=16`, `lora_alpha=32`, dropout de 0,05 y entrenamiento de todos los módulos lineales (`all-linear`), incluyendo `o_proj`, `k_proj`, `q_proj`, `v_proj`, `out_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones específicas de Qwen3.5.

El entrenamiento utilizó el método KTO (`loss_type: kto`) con `beta=0.1` sobre el dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), que contiene 345 filas con una cobertura de 0,345. Los hiperparámetros incluyen 3 épocas, batch size efectivo de 4 (batch 2 por dispositivo con 2 pasos de acumulación de gradiente), tasa de aprendizaje de 5e-06 con scheduler coseno (`scheduler_num_cycles=0.5`), warmup ratio de 0,03, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La semilla utilizada fue 77. El checkpoint pertenece a la serie de configuración `s01c_language_medium` del estudio de ajuste fino por preferencias nativo del autor.

## Capacidades

- Generación de texto en lengua `su` (sundanés) y en inglés.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K (evaluado con el scorer `numeric_match_locale`).
- Ajuste por preferencias mediante KTO, orientado a alinear las respuestas del modelo con pares de preferencia.
- Capacidad de conversación multi-turno (etiqueta `conversational` en los tags del modelo).
- Soporte de inferencia con la librería `transformers` y compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de investigación en lenguas de bajos recursos: el modelo sirve como referencia reproducible para medir el impacto de KTO sobre GSM8K en `su`, comparando el checkpoint (0,3290) frente al base (0,2441) con intervalos de confianza Wilson al 95 %.
- Ajuste fino de bajo coste con LoRA: dado que el adaptador tiene rango 16 y se entrena sobre 345 filas, es un caso práctico para validar pipelines de preferencia-tuning en entornos con recursos limitados antes de escalar a datasets mayores.
- Regresión multilingüe: el modelo permite comprobar que el ajuste en `su` no degrada el rendimiento en inglés (delta de +1,06 puntos en GSM8K-en), útil para estudios de olvido catastrófico en ajuste por preferencias.
- Generación de respuestas matemáticas en sundanés: puede emplearse para producir soluciones paso a paso a problemas aritméticos en `su` con decodificación determinista (temperatura 0,0) y un máximo de 2048 tokens.
- Prototipado de asistentes conversacionales en `su`: la etiqueta `conversational` y el ajuste por preferencias permiten experimentar con respuestas alineadas en un idioma con pocos recursos.
- Reproducción de experimentos: la línea de linaje documentada (configuración de serie, pines de revisión de datasets, exportaciones de evaluación y ledger de experimentos) facilita replicar el entrenamiento y las evaluaciones en un entorno de investigación.
- Integración en pipelines de evaluación automatizada: el scorer `numeric_match_locale` y las métricas con intervalos Wilson permiten incorporar el checkpoint a baterías de evaluación comparativa de modelos pequeños.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,8014 [0,779; 0,822] | 1319 | 0,7908 | +1,06 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint KTO nativo | 0,3290 [0,304; 0,355] | 1319 | 0,2441 | +8,49 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son Wilson al 95 %. La decodificación se realizó con temperatura 0,0 y un máximo de 2048 tokens. La referencia base es el modelo base fijado, evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `transformers` y el modelo es compatible con endpoints; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-su | GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7 | No disponible (base Qwen3.5-2B) | No disponible | 0,3290 | 0,8014 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | No disponible (identificador 2B) | No disponible | 0,2441 | 0,7908 | No disponible en la información | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa documentada es frente al modelo base Qwen/Qwen3.5-2B, con una mejora de +8,49 puntos en `su` y +1,06 en `en`. No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para uso en producción sin validación adicional.
- Riesgo de alucinación: no se documenta evaluación de tasas de alucinación; el modelo se evalúa únicamente con coincidencia numérica (`numeric_match_locale`) en GSM8K.
- Rendimiento limitado en `su`: la precisión de 0,3290 en GSM8K-su es baja en términos absolutos, aunque represente una mejora frente al base.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: el entrenamiento usó `max_length` de 3072 tokens; no se especifica la longitud de contexto nativa del modelo. El ajuste se centra en `su` y en inglés como regresión; otros idiomas no están evaluados.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: el dataset de entrenamiento tiene solo 345 filas (cobertura 0,345), lo que limita la generalización; el checkpoint está entrenado con decodificación determinista en evaluación (temperatura 0,0) y no se documenta comportamiento con muestreo.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del identificador del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
