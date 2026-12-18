# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r8

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r8` es un checkpoint de ajuste fino mediante preferencias (preference tuning) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigación dentro de un estudio denominado `s01c_language_medium`, orientado a mejorar el razonamiento matemático en idioma sundanés (`su`), un recurso lingüístico de baja disponibilidad (low-resource) dentro del conjunto de lenguas indonesias.

El método empleado es DiscOpop, una variante de optimización de preferencias que combina la pérdida DPO con una pérdida SFT adicional sobre la respuesta elegida (`chosen`), ambas con peso 1,0. El ajuste se realiza con LoRA (rango 16, alpha 32, dropout 0,05) sobre todos los módulos lineales, con una tasa de aprendizaje de 5e-06 y 3 épocas sobre un conjunto de 345 pares de preferencia del dataset `sanggusti/gsm8k-su-rft-pairs`.

Su relevancia es acotada pero clara: sirve como evidencia experimental de que el ajuste por preferencias con LoRA sobre un modelo de 2B puede mejorar ligeramente la precisión en matemáticas en un idioma de bajos recursos (+1,29 puntos en `su`), sin degradar el rendimiento en inglés (+0,83 puntos en `en`). No es un modelo listo para producción, sino un artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, módulo `qwen3_5_text`) con adaptadores LoRA fusionados en el checkpoint |
| Parametros totales | No disponible (el modelo base es de 2B; el recuento del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo del ajuste; inglés (`en`) evaluado como referencia de regresión; el modelo base Qwen3.5-2B es multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5. Sobre él se aplica un ajuste LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y `lora_trainable_modules=all-linear`, cubriendo los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos de proyección internos del bloque (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere la presencia de mecanismos de atención lineal o híbridos en el bloque base.

El entrenamiento usa el método DiscOpop, que suma una pérdida DPO (`beta=0.1`, `discopop_tau=0.05`) y una pérdida SFT sobre la respuesta elegida, con pesos `[1.0, 1.0]`. Los hiperparámetros principales son: `learning_rate=5e-06`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `n_epochs=3`, `batch_size=4`, `per_device_batch_size=1`, `gradient_accumulation_steps=4`, `max_grad_norm=1.0`, `weight_decay=0.0`, `max_length=3072`, `truncation_mode=keep_end`, `train_on_inputs=True` y semilla 88. El conjunto de datos es `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e0105497c49c4352713cac1dffc24f576e`), con 345 filas y una cobertura de 0,345.

## Capacidades

- Generación de texto conversacional en sundanés e inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos), objetivo principal del ajuste.
- Capacidad multilingüe del modelo base, aunque el ajuste se centra en `su`.
- No se documentan capacidades de tool calling, function calling, agentes o multi-step reasoning en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información proporcionada.
- El checkpoint está marcado como `conversational` y `endpoints_compatible`, lo que indica compatibilidad con la librería `transformers` y con endpoints de inferencia estándar.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (misma semilla, mismos hiperparámetros) frente a otros métodos de preference tuning aplicados al mismo dataset `gsm8k-su-rft-pairs`.
- Evaluación de regresión multilingüe: permite medir si el ajuste en sundanés degrada el rendimiento en inglés; los datos publicados muestran una mejora de +0,83 puntos en `en`, lo que lo convierte en un caso de estudio de transferencia positiva.
- Generación de soluciones matemáticas en sundanés para conjuntos de evaluación GSM8K traducidos: el modelo puede usarse con `temperature=0.0` y `max_tokens=2048` para producir respuestas evaluables con `numeric_match_locale`.
- Línea base para experimentos de destilación o RFT: al estar entrenado sobre pares de preferencia generados por RFT (`gsm8k-su-rft-pairs`), sirve como referencia en pipelines de refinamiento iterativo.
- Estudio de hiperparámetros de LoRA en modelos de 2B: la configuración completa (rango, alpha, módulos objetivo, scheduler) está documentada y es replicable para comparar variantes.
- Prototipado de asistentes conversacionales en sundanés: aunque la precisión matemática es baja (25,7 %), el modelo puede usarse en entornos de investigación para generar borradores de respuesta en `su` antes de validación humana.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan el scorer `numeric_match_locale` como métrica principal, decodificación con `temperature=0.0` y `max_tokens=2048`, con intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado, evaluado sobre el mismo split; el delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 | `sanggusti/gsm8k-en@7b1298ef` |
| su | DiscOpop nativo, checkpoint | 0,2570 [0,234; 0,281] | 1319 | 0,2441 | +1,29 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parámetros; el tamaño del repositorio es de 3,9 GB, lo que sugiere pesos en precisión de 16 bits o similar. Como orientación general para un modelo de 2B, la inferencia en fp16 requiere aproximadamente 4-5 GB de VRAM, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por el tamaño del modelo base (2B) es plausible que quepa en GPU de consumo con al menos 6-8 GB de VRAM, pero no hay datos verificados.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia estructural, el propio modelo base `Qwen/Qwen3.5-2B` actúa como punto de comparación directo en las evaluaciones (columnas "Base" y "Delta" de la tabla de benchmarks), pero no se ofrecen datos de otros modelos de la misma categoría (por ejemplo, otros ajustes de Qwen3.5-2B o modelos de 2B orientados a lenguas indonesias).

| Modelo | Parámetros | Contexto | Precisión en `su` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop, r8) | Base 2B + LoRA | No disponible | 0,2570 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2441 | No disponible en la información | Hugging Face |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para producción.
- Precisión matemática baja en sundanés: 25,70 % en GSM8K-su, lo que implica que aproximadamente tres de cada cuatro problemas se resuelven de forma incorrecta.
- Riesgo de alucinación: al ser un modelo de 2B ajustado con LoRA sobre un dataset pequeño (345 filas), la probabilidad de generar razonamientos plausibles pero incorrectos es alta, especialmente fuera del dominio GSM8K.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el modelo hereda los sesgos del base Qwen3.5-2B, no analizados en la model card.
- Limitaciones de idioma: el ajuste se centra en `su`; el rendimiento en otras lenguas indonesias no está evaluado. El inglés se mantiene como referencia de regresión.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; sin embargo, el estado de "research artifact" y la falta de evaluación en dominios de producción desaconsejan su uso comercial directo.
- Caveats para producción: no hay cuantizaciones publicadas (GGUF, AWQ, GPTQ), no hay datos de latencia ni throughput, y la longitud de contexto efectiva no está documentada más allá del `max_length=3072` usado en entrenamiento.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
