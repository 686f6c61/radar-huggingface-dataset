# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3` es un checkpoint de ajuste fino por preferencias (KTO, *Kahneman-Tversky Optimisation*) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio denominado *native-preference-tuning* (configuración de serie `s01c_language_medium`) cuyo objetivo es mejorar el razonamiento aritmético en un idioma de bajos recursos, el sundanés (`su`), evaluado sobre el conjunto GSM8K traducido a ese idioma.

El entrenamiento se realizó con LoRA sobre el modelo base, empleando el conjunto `sanggusti/gsm8k-su-rft-pairs` (345 filas, cobertura 0,345) y un presupuesto de 3 épocas con longitud máxima de 3072 tokens. El autor reporta una mejora de +7,66 puntos de exactitud en sundanés (de 0,2441 a 0,3207) y de +2,12 puntos en inglés (de 0,7908 a 0,8120) respecto al base, lo que sugiere que el ajuste no degrada el rendimiento en inglés.

Es relevante ahora porque documenta de forma reproducible (semilla 33, hiperparámetros completos, revisiones de dataset fijadas) cómo aplicar KTO con LoRA a modelos pequeños de 2B para lenguas infrarrepresentadas, un área donde escasean resultados cuantitativos. Se trata de un artefacto de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformador de texto, modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | sundanés (`su`) como idioma objetivo; inglés evaluado como regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un modelo de texto de la familia Qwen 3.5 con arquitectura `qwen3_5_text`. El ajuste se aplica mediante LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones de un mecanismo de estado lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que indica que el base incorpora capas híbridas con atención lineal o SSM además de atención estándar.

El método de alineación es KTO (`loss_type: kto`) con `beta=0.1`, sobre el dataset `sanggusti/gsm8k-su-rft-pairs` en su revisión `3dd765e0105497c49c4352713cac1dffc24f576e` (345 filas, cobertura 0,345). Hiperparámetros: `learning_rate=5e-06`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `batch_size=4` con `gradient_accumulation_steps=2` (`per_device_batch_size=2`), 3 épocas, `train_on_inputs=True` y semilla 33. No se documenta número total de tokens de entrenamiento ni composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional en sundanés e inglés, orientada a resolución de problemas aritméticos de estilo GSM8K.
- Razonamiento matemático de varios pasos con respuesta numérica final (evaluado con el scorer `numeric_match_locale`).
- Ajuste por preferencias KTO para alinear respuestas con pares de preferencia del dataset RFT.
- Capacidad multilingüe limitada: el idioma objetivo declarado es `su`; el inglés se mantiene como referencia de regresión.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento explícito ni etiquetas think en la model card.

## Casos de uso

- Investigación en alineación de lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla, hiperparámetros y revisiones fijadas) para medir el efecto de KTO con LoRA sobre un modelo de 2B en sundanés.
- Evaluación de regresión multilingüe: permite comprobar si el ajuste en `su` degrada el rendimiento en inglés, con datos reportados de +2,12 puntos en `gsm8k-en`.
- Generación de soluciones aritméticas en sundanés para conjuntos de evaluación: útil para construir líneas base en benchmarks traducidos tipo GSM8K-SU.
- Estudio de métodos de preferencia alternativos: al compartir configuración de serie (`s01c_language_medium`), se puede contrastar KTO frente a otros métodos del mismo estudio sobre el mismo base y dataset.
- Prototipado de tutores matemáticos en sundanés: con exactitud de 0,3207 en GSM8K-SU, es adecuado para experimentos de investigación y demostraciones, no para uso educativo en producción sin validación adicional.
- Análisis de transferencia entre idiomas: comparar la curva de aprendizaje en `su` frente a `en` para estudiar cuánto conocimiento aritmético del base se conserva tras el ajuste LoRA.
- Reproducción de experimentos: el repositorio incluye referencias a configuración de serie, pines de datos y exportaciones de evaluación, lo que facilita replicar el pipeline completo.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %. La referencia base es el modelo fijado evaluado sobre el mismo split; delta en puntos de exactitud.

| Eval | Condición | Exactitud | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint KTO nativo | 0,3207 [0,296; 0,346] | 1319 | 0,2441 | +7,66 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio es de 3,9 GB, lo que da una referencia del orden de magnitud de los pesos en safetensors; no se infiere VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; el tamaño de repo (3,9 GB) sugiere que cabría en GPUs de consumo con 8 GB o más en precisión reducida, pero es una estimación no verificada.
- Opciones de despliegue: `transformers` (librería declarada, tag `endpoints_compatible`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-SU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + LoRA KTO) | no disponible | no disponible | 0,3207 (n=1319) | MIT | Hugging Face, 104 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0,2441 (n=1319) | no disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo etiqueta como `research` y remite a los informes del estudio para acotar su alcance; no está pensado para producción.
- Exactitud baja en el idioma objetivo: 0,3207 en GSM8K-SU implica que aproximadamente dos de cada tres problemas se resuelven de forma incorrecta.
- Riesgo de alucinación no cuantificado: no se reportan métricas de fidelidad ni de calibración más allá de la coincidencia numérica.
- Sesgos conocidos: no documentados en la model card.
- Cobertura de idiomas limitada: solo se declara `su` (sundanés) y la evaluación en inglés; el resto de idiomas no está evaluado.
- Licencia MIT: permite uso comercial, pero al derivar de `Qwen/Qwen3.5-2B` conviene verificar las condiciones del modelo base antes de redistribuir.
- Dataset de entrenamiento pequeño (345 filas, cobertura 0,345), lo que limita la generalización fuera de la distribución de GSM8K-SU.
- No se documentan cuantizaciones ni recetas de despliegue optimizadas, lo que complica su integración en infraestructura de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
