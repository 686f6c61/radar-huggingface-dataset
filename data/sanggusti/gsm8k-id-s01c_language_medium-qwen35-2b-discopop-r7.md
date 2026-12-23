# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r7

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r7` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Se enmarca en un estudio de "native-preference-tuning" (serie `s01c_language_medium`) orientado a mejorar el rendimiento en indonesio (código de idioma `id`) sobre un conjunto de datos derivado de GSM8K traducido y adaptado a ese idioma. El método empleado es DiscOpop, una variante que combina pérdida DPO con una pérdida SFT sobre la respuesta elegida.

El modelo resuelve un problema concreto de investigación: evaluar si el ajuste fino por preferencias con datos de bajo recurso (388 pares de preferencia en indonesio) mejora la precisión aritmética en ese idioma sin degradar significativamente el rendimiento en inglés. Los resultados reportados muestran una mejora de +1,59 puntos en indonesio y +0,83 puntos en inglés respecto al modelo base, lo que indica que el ajuste no produce un olvido catastrófico apreciable en la tarea evaluada.

Es relevante ahora porque documenta de forma reproducible (semilla 77, hiperparámetros completos, revisiones fijadas de datasets) una receta de preferencia para modelos de 2B parámetros en un idioma de bajos recursos, un escenario poco cubierto en la literatura y útil para quienes trabajan con modelos pequeños desplegables en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); se desconoce el detalle interno |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length` 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (`id`) declarado en la model card; el modelo base Qwen3.5-2B tiene cobertura multilingüe más amplia, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado o checkpoint de ajuste fino sobre Qwen/Qwen3.5-2B. El entrenamiento emplea DiscOpop con dos componentes de pérdida: DPO (con `beta` 0.1 y `discopop_tau` 0.05) y SFT sobre la respuesta elegida, ambas con peso 1.0. Se usó LoRA con rango 16, alpha 32, dropout 0.05 y módulos lineales completos (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, in_proj_qkv, in_proj_z, in_proj_a, in_proj_b, out_proj). El entrenamiento duró 3 épocas con batch efectivo de 16 (batch 4 × acumulación 4, per_device 1), learning rate 5e-6 con scheduler coseno, warmup 3 %, weight decay 0, `max_grad_norm` 1.0 y `max_length` 3072 con truncado `keep_end`.

Los datos de entrenamiento provienen del dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953...`), con 388 filas y cobertura 0.388. El nombre del checkpoint indica una configuración de "language medium" y semilla 77. No se documenta composición adicional del dataset, ni si hubo etapas de RLHF o DPO adicionales fuera de DiscOpop. La innovación técnica principal es el uso de DiscOpop como método de preferencia nativo sobre un modelo pequeño, con evaluación separada en indonesio e inglés para medir regresión.

## Capacidades

- Generación de texto en indonesio y, presumiblemente, en inglés y otros idiomas del modelo base.
- Razonamiento aritmético y resolución de problemas matemáticos de tipo GSM8K, evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a respuestas conversacionales (etiqueta `conversational`).
- Capacidad multilingüe limitada al modelo base; no se documentan capacidades específicas adicionales.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta decodificación especulativa ni optimizaciones de inferencia particulares.

## Casos de uso

- Evaluación de investigación en preferencias para bajo recurso: usar el checkpoint como referencia reproducible para comparar métodos de preferencia (DPO, DiscOpop, SFT) sobre modelos de 2B en indonesio, aprovechando que los hiperparámetros y revisiones están fijados.
- Resolución de problemas matemáticos escolares en indonesio: el modelo puede responder preguntas de aritmética de varios pasos del estilo GSM8K, con una precisión reportada del 67,78 % en el conjunto de evaluación nativo.
- Generación de datos sintéticos de razonamiento en indonesio: puede producir cadenas de razonamiento para aumentar datasets de entrenamiento en ese idioma, dado su ajuste específico a pares de preferencia en indonesio.
- Tutoría básica de matemáticas en indonesio: integrable en un asistente conversacional que explique paso a paso problemas aritméticos, con la cautela de que el modelo es de 2B y puede fallar en problemas complejos.
- Punto de partida para ajustes posteriores: al ser un checkpoint LoRA sobre Qwen3.5-2B con licencia MIT, sirve como base para nuevos experimentos de preferencia o instrucción en otros idiomas de bajos recursos.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 2B, es candidato para inferencia en GPU de consumo o CPU con cuantización, aunque no se documentan cuantizaciones publicadas.
- Benchmarking de regresión multilingüe: usar las métricas en inglés e indonesio como referencia para medir olvido catastrófico al ajustar modelos pequeños en un solo idioma.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %. La referencia base es el modelo base evaluado en el mismo split; delta en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7991 [0.777, 0.820] | 1319 | 0.7908 | +0.83 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DiscOpop nativo | 0.6778 [0.652, 0.702] | 1319 | 0.6619 | +1.59 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parámetros no está verificado y no se infiere del tamaño del repo (3,9 GB). Al tratarse de un modelo de la familia Qwen3.5-2B, el orden de magnitud esperado es de unos pocos GB en cuantización de 4-8 bits, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma verificada.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-2B es el punto de comparación directo (mismo tamaño y licencia del base no documentada aquí), y los resultados de la tabla de benchmarks muestran el delta frente a ese base. No se documentan comparaciones con otros modelos de 2B ajustados en indonesio.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Riesgo de alucinación: al ser un modelo de 2B ajustado con 388 pares de preferencia, la precisión en matemáticas es del 67,78 % en indonesio, lo que implica un tercio de respuestas incorrectas en el conjunto evaluado.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto o idioma: el entrenamiento usó `max_length` 3072; no se documenta la longitud de contexto efectiva del modelo base. El ajuste se centra en indonesio y puede degradar capacidades en otros idiomas no evaluados.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: sin cuantizaciones publicadas, sin soporte documentado de tool calling ni agentes, y con métricas limitadas a dos conjuntos de evaluación (inglés e indonesio).

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
