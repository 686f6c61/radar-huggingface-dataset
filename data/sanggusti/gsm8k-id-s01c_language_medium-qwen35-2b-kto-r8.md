# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo en lenguas de bajos recursos, en concreto indonesio (`id`). El adaptador se entrenó con LoRA sobre módulos lineales y se publica como artefacto de investigación con licencia MIT.

El objetivo del experimento es medir si el ajuste por preferencias con datos de cadena de razonamiento en indonesio (dataset `sanggusti/gsm8k-id-rft-pairs`, 388 filas) mejora el razonamiento aritmético en ese idioma sin degradar el rendimiento en inglés. Los resultados publicados muestran un efecto prácticamente nulo: +0,83 puntos en inglés y -0,15 puntos en indonesio frente al base, ambos dentro del intervalo de confianza.

Es relevante como ejemplo reproducible de metodología de evaluación bilingüe con intervalos de Wilson y como referencia para quien investigue ajuste de preferencias en modelos pequeños (2B) y contextos de bajos recursos. No está pensado como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptador LoRA sobre el base |
| Parámetros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó `max_length` de 3072 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; inglés evaluado como regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_*`/`out_proj` del bloque de atención). El ajuste se realiza con KTO (`loss_type: kto`, beta 0,1) sobre 388 pares de preferencia del dataset `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953...`), con 3 épocas, batch efectivo de 4 (batch 2 × acumulación 2), learning rate 5e-6 con scheduler coseno, warmup del 3 %, `max_grad_norm` 1,0 y `max_length` 3072. La semilla es 88 y la configuración de serie es `s01c_language_medium`.

El entrenamiento incluye los tokens de entrada (`train_on_inputs: True`), lo que condiciona el formato de las secuencias de preferencia. La evaluación se realizó con el scorer `numeric_match_locale`, decodificación greedy (temperatura 0,0) y 2048 tokens máximos, comparando contra el base fijado en el mismo split con intervalos de Wilson al 95 %.

## Capacidades

- Generación de texto conversacional en indonesio e inglés (heredadas del base Qwen3.5-2B).
- Razonamiento aritmético de tipo GSM8K, objetivo declarado del ajuste.
- Ajuste por preferencias para alinear respuestas en indonesio.
- Capacidades del base no verificadas en esta ficha (tool calling, agentes, visión, modo de razonamiento con etiquetas think): no disponibles en la información proporcionada.
- Soporte multilingüe más allá de `id`/`en`: no disponible.

## Casos de uso

- Investigación en ajuste de preferencias: replicar el pipeline KTO + LoRA sobre un base de 2B con datos de GSM8K en indonesio para estudiar el efecto de la temperatura de idioma y el tamaño del dataset.
- Evaluación bilingüe reproducible: usar el checkpoint como punto de comparación en estudios que midan regresión en inglés frente a mejora en indonesio, aprovechando los intervalos de Wilson publicados.
- Generación de datos sintéticos en indonesio: producir cadenas de razonamiento aritmético para aumentar datasets de bajos recursos, dado que el modelo está ajustado con pares RFT.
- Educación matemática en indonesio: prototipar un asistente de resolución de problemas de primaria/secundaria con explicaciones paso a paso, siempre con verificación humana.
- Baseline para experimentos de destilación: servir como referencia de un modelo de 2B con adaptador LoRA antes de escalar a modelos mayores.
- Análisis de alineación: comparar respuestas del base y del checkpoint KTO para estudiar cambios de estilo y sesgos introducidos por preferencias.

## Benchmarks y rendimiento

| Evaluación | Condición | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7991 [0,777, 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@7b1298ef` |
| id | KTO nativo en indonesio | 0,6603 [0,634, 0,685] | 1319 | 0,6619 | -0,15 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son Wilson al 95 %. El delta en indonesio (-0,15) está dentro del ruido estadístico; el delta en inglés (+0,83) también es compatible con variación de muestreo.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el repo ocupa 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere el tamaño de pesos a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8`) | No disponible (base 2B) | No disponible (entrenamiento a 3072) | MIT | Adaptador LoRA KTO sobre Qwen3.5-2B, foco en indonesio |
| `Qwen/Qwen3.5-2B` (base) | 2B (según nombre del base) | No disponible | No disponible en esta ficha | Referencia de evaluación: 0,7908 en y 0,6619 en id |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | MIT (según la serie) | Variantes por método, semilla o idioma; no detalladas |

No se dispone de datos de benchmarks de terceros para comparar con modelos de la misma categoría fuera de la serie del autor.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- Mejora no demostrada: el delta en indonesio es -0,15 puntos y el de inglés +0,83, ambos dentro de los intervalos de confianza; no hay evidencia de mejora real.
- Sesgos: no documentados; hereda los del base Qwen3.5-2B.
- Riesgo de alucinación: no evaluado en la ficha; en tareas aritméticas de GSM8K el accuracy es 0,66 en indonesio, por lo que un tercio de las respuestas son incorrectas.
- Cobertura lingüística: solo indonesio e inglés evaluados; otros idiomas no están soportados de forma verificada.
- Licencia MIT: permite uso comercial, pero el base Qwen3.5-2B puede tener condiciones propias que deben revisarse antes de producción.
- Contexto: no se documenta la ventana efectiva del modelo; el entrenamiento usó `max_length` 3072, lo que no garantiza ese contexto en inferencia.
- Evaluación con decodificación greedy y `numeric_match_locale`: puede no reflejar el rendimiento en uso conversacional real.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
