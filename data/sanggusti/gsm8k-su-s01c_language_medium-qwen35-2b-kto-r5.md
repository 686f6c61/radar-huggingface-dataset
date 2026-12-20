# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (`s01c_language_medium`) orientado a lenguas de bajos recursos, en concreto el sundanés (`su`), una lengua austronesia hablada principalmente en Java Occidental (Indonesia).

El modelo se ha entrenado con adaptadores LoRA sobre el conjunto de datos `sanggusti/gsm8k-su-rft-pairs` (345 filas, revisión fijada), con el objetivo de mejorar el razonamiento aritmético en sundanés sin degradar el rendimiento en inglés. Según la evaluación del autor, el checkpoint eleva la precisión en sundanés de 0,2441 a 0,3169 (+7,28 puntos) manteniendo prácticamente intacta la precisión en inglés (0,7953 frente a 0,7908 del base).

Es un artefacto de investigación, no un modelo de producción: su relevancia radica en documentar metodología reproducible de preferencia-tuning para lenguas de bajos recursos y en servir como referencia para estudios comparativos de KTO/DPO/ORPO en modelos pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `Qwen/Qwen3.5-2B`, con módulos lineales híbridos: `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`) |
| Parámetros totales | No disponible (el recuento del Hub no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (la configuración de entrenamiento usa `max_length` = 3072) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo; inglés evaluado como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de ~2B parámetros con módulos de proyección lineal propios de las variantes Qwen3.5 (se observan `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`, compatibles con mecanismos de atención lineal o híbrida). El ajuste se realiza con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones de estado), con `train_on_inputs=True`.

El entrenamiento usa KTO (`loss_type=kto`) con `beta=0.1`, learning rate 5e-6, scheduler coseno con `warmup_ratio=0.03`, 3 épocas, batch efectivo de 4 (`batch_size=4`, `gradient_accumulation_steps=2`, `per_device_batch_size=2`), `max_grad_norm=1.0` y `max_length=3072`. El conjunto de datos tiene 345 filas de pares de preferencia generados sobre GSM8K en sundanés (`sanggusti/gsm8k-su-rft-pairs`, revisión `3dd765e0`). La semilla es 55. No se documenta RLHF adicional, DPO ni datos de instrucción generales.

## Capacidades

- Generación de texto conversacional en sundanés e inglés (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento aritmético de tipo GSM8K (problemas matemáticos de primaria multi-paso) en sundanés, con mejora medida de +7,28 puntos sobre el base.
- Mantenimiento del rendimiento en inglés tras el ajuste (regresión de +0,45 puntos, dentro del intervalo de confianza).
- Ajuste por preferencias con KTO, lo que introduce señal de preferencia sobre respuestas correctas frente a incorrectas en el dominio matemático.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidad multilingüe limitada al par sundanés-inglés según la evaluación publicada.

## Casos de uso

- Investigación en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, configuración `s01c_language_medium`) frente a otros métodos (DPO, ORPO) y otros tamaños de modelo en el mismo estudio.
- Evaluación de regresión multilingüe: permite medir cuánto se degrada el inglés al optimizar preferencias en sundanés, usando el split `gsm8k-en@7b1298ef` como referencia.
- Tutoría matemática en sundanés: el modelo puede resolver problemas aritméticos de primaria en sundanés con una precisión del 31,69 % en GSM8K-su, útil como línea base para sistemas de ayuda educativa en Java Occidental.
- Generación de datos sintéticos de preferencia: al estar entrenado con KTO sobre pares de preferencia, puede emplearse para muestrear respuestas candidatas que alimenten iteraciones posteriores de anotación.
- Estudio de calibración de LoRA en modelos de 2B: la configuración documentada (r=16, alpha=32, todos los módulos lineales) sirve como receta reproducible para ajustar modelos pequeños con recursos limitados.
- Análisis de brecha lingüística: cuantifica la diferencia de rendimiento entre inglés (79,53 %) y sundanés (31,69 %) en el mismo modelo, dato útil para informes sobre equidad lingüística en LLM.
- Prototipado de asistentes conversacionales en sundanés: aunque no es un modelo de producción, permite validar pipelines de inferencia con `transformers` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens=2048` e intervalos de Wilson al 95 %. El delta es la diferencia en puntos de precisión respecto al base fijado evaluado en el mismo split.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7953 [0,773; 0,816] | 1319 | 0,7908 | +0,45 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint KTO nativo | 0,3169 [0,292; 0,343] | 1319 | 0,2441 | +7,28 | `sanggusti/gsm8k-su@f1708e79` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3,9 GB, pero el recuento de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible. Al tratarse de un modelo derivado de `Qwen/Qwen3.5-2B`, es razonable esperar que quepa en GPU de consumo, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada, etiqueta `endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables de la misma categoría (ajuste por preferencias en sundanés sobre modelos de ~2B). El único punto de comparación documentado es el propio modelo base `Qwen/Qwen3.5-2B` en los splits de evaluación:

| Modelo | Precisión GSM8K-en | Precisión GSM8K-su | Licencia |
|---|---|---|---|
| `Qwen/Qwen3.5-2B` (base) | 0,7908 | 0,2441 | No disponible en la ficha |
| Este checkpoint (KTO, r5) | 0,7953 | 0,3169 | MIT |

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como tal y remite a los informes del estudio para el alcance; no está validado para producción.
- Precisión absoluta baja en sundanés: 31,69 % en GSM8K-su implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; en tareas matemáticas fuera de GSM8K el comportamiento no está caracterizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Cobertura lingüística limitada: solo se evalúan sundanés e inglés; no hay datos de otros idiomas ni de variantes dialectales del sundanés.
- Conjunto de entrenamiento pequeño: 345 filas de pares de preferencia, lo que limita la generalización fuera del dominio GSM8K.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de cualquier despliegue comercial.
- Configuración de inferencia sensible: la evaluación usa temperatura 0,0 y `max_tokens=2048`; otros ajustes pueden degradar la precisión reportada.
- Sin datos de cuantización ni de despliegue en entornos de producción (vLLM, TGI, llama.cpp) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-kto-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Repositorio del estudio (referenciado en la model card): `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (sección 3); no se proporciona URL directa en la información disponible.
