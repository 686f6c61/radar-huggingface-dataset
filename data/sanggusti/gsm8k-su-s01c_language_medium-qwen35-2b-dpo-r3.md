# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

El modelo `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo desarrolla el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo denominado `s01c_language_medium`, orientado a lenguas de bajos recursos, en concreto el idioma `su` (sundanés). El objetivo declarado es mejorar el rendimiento en tareas de razonamiento matemático (GSM8K) en ese idioma sin degradar significativamente el rendimiento en inglés.

El checkpoint se entrenó con LoRA (r=16, alpha=32, módulos lineales) sobre un conjunto de 345 pares de preferencias y se evaluó con el scorer `numeric_match_locale` a temperatura 0.0. En la evaluación publicada, el modelo obtiene una precisión de 0.2942 en sundanés (frente a 0.2441 del base, +5.00 puntos) y de 0.8120 en inglés (frente a 0.7908 del base, +2.12 puntos). Es un artefacto de investigación con 66 descargas y 0 likes en el momento de la consulta.

La relevancia de este modelo es acotada: se trata de un experimento reproducible de ajuste por preferencias en un idioma de bajos recursos, no de un modelo de propósito general. Su interés principal reside en la metodología (DPO sigmoide con LoRA sobre un modelo de 2B) y en los datos de evaluación publicados, que muestran una mejora medible pero modesta en sundanés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de texto; arquitectura exacta no disponible) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length` 3072, pero no se confirma la ventana de contexto del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | `su` (sundanés) según la model card; evaluación también en inglés (`en`) |
| Licencia | MIT (según la model card; el campo de licencia de Hugging Face figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`). El método es DPO con pérdida sigmoide (`loss_types: ['sigmoid']`), con `beta` 0.1, `lora_r` 16, `lora_alpha` 32, `lora_dropout` 0.05, learning rate 5e-06, scheduler coseno con `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0, 3 épocas, `batch_size` 4 con `gradient_accumulation_steps` 4 (`per_device_batch_size` 1), `max_length` 3072, `truncation_mode` `keep_end` y `train_on_inputs` True. La semilla es 33.

Los datos de entrenamiento proceden del dataset `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y cobertura 0.345. No se detalla la composición del dataset ni si hubo otras fases de entrenamiento (SFT, RLHF) más allá del DPO. La evaluación se realizó con decodificación greedy (temperatura 0.0) y un máximo de 2048 tokens, usando intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto y razonamiento matemático en formato GSM8K (problemas aritméticos de varios pasos), evaluado con `numeric_match_locale`.
- Ajuste por preferencias orientado a mejorar la precisión en sundanés (`su`) manteniendo el rendimiento en inglés.
- Capacidad multilingüe limitada: la model card solo declara `su` como idioma, aunque la evaluación incluye inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta soporte de etiquetas think ni de decodificación especulativa.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar cómo el DPO con LoRA afecta al rendimiento en sundanés frente al inglés, con datos de evaluación y semilla documentados.
- Evaluación comparativa de métodos de alineación: al publicar métricas con intervalos de Wilson y delta frente al base, permite comparar DPO sigmoide con otras variantes (IPO, KTO, etc.) en el mismo banco GSM8K.
- Generación de respuestas matemáticas en sundanés en entornos de investigación: el modelo puede resolver problemas aritméticos simples en `su` con una precisión del 29,42 % en el split evaluado, adecuado para prototipos y análisis de errores, no para producción.
- Análisis de regresión multilingüe: la evaluación en inglés (81,20 %) permite medir el olvido catastrófico al ajustar en un idioma de bajos recursos y calibrar estrategias de mezcla de datos.
- Reproducción de experimentos: la model card incluye la configuración de la serie (`s01c_language_medium.yaml`), las revisiones de datos y las rutas de exportación de evaluación, lo que facilita replicar el entrenamiento.
- Estudio de calibración de decodificación: al fijar temperatura 0.0 y `max_tokens` 2048, el checkpoint es útil para analizar la sensibilidad de la precisión numérica a la longitud de generación en tareas GSM8K.
- Base para ajustes posteriores: al ser un checkpoint LoRA sobre Qwen3.5-2B, puede servir como inicialización para experimentos adicionales de DPO o SFT en otros idiomas de la misma familia.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DPO | 0.8120 [0.790, 0.832] | 1319 | 0.7908 | +2.12 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DPO-sigmoide nativo | 0.2942 [0.270, 0.319] | 1319 | 0.2441 | +5.00 | `sanggusti/gsm8k-su@f1708e79` |

Los intervalos son de Wilson al 95 %. El delta se expresa en puntos de precisión (checkpoint menos base). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 3,9 GB, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo usa la librería `transformers` y pesos en `safetensors`; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3` | no disponible (base Qwen3.5-2B) | no disponible | 0.2942 en `su`; 0.8120 en `en` | MIT (model card) | Hugging Face, 66 descargas |
| `Qwen/Qwen3.5-2B` (base) | no disponible en la información | no disponible | 0.2441 en `su`; 0.7908 en `en` | no disponible | Hugging Face |
| Alternativas de ajuste DPO en lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada, más allá de la referencia al modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para producción.
- Precisión baja en sundanés (29,42 %), insuficiente para aplicaciones reales de resolución de problemas matemáticos.
- El conjunto de entrenamiento es pequeño (345 pares de preferencias), lo que limita la generalización.
- Sesgos conocidos: no se documentan, pero al entrenar sobre un dataset específico de GSM8K en `su` es probable que el modelo herede sesgos del corpus y del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas numéricas, la precisión del 29 % en `su` implica un 71 % de respuestas incorrectas.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Limitaciones de contexto e idioma: solo se declara `su` como idioma; el contexto máximo no está confirmado (el entrenamiento usó 3072 tokens).
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
