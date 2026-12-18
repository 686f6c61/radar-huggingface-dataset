# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino con preferencias nativas (serie `s01c_language_medium`) orientado a mejorar el rendimiento en tareas de razonamiento matemático en sundanés (`su`), un idioma de bajos recursos. El método empleado es DiscOpop, una variante de DPO que combina la pérdida de preferencias con una pérdida de SFT sobre la respuesta elegida, aplicada mediante LoRA.

El modelo se entrenó con el conjunto de datos `sanggusti/gsm8k-su-rft-pairs` (345 filas, revisión fijada) y una semilla concreta (55). Su relevancia es fundamentalmente de investigación: explora si el ajuste fino por preferencias sobre un modelo base pequeño (2B) puede mejorar el razonamiento matemático en un idioma de bajos recursos sin degradar el rendimiento en inglés. Los resultados publicados muestran una mejora marginal en inglés (+0,45 puntos) y un ligero retroceso en sundanés (-0,76 puntos) respecto al modelo base, lo que lo convierte en un artefacto de estudio más que en un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B, familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo de entrenamiento; inglés evaluado como regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de 2B parámetros de la familia Qwen3.5. El ajuste se realizó mediante LoRA (r=16, alpha=32, dropout=0,05) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere que el modelo base incorpora mecanismos de atención lineal o híbrida con proyecciones adicionales típicas de arquitecturas tipo Mamba/SSM combinadas con atención.

El entrenamiento empleó el método DiscOpop (DPO con pérdida SFT adicional sobre la respuesta elegida), con beta=0,1 y tau=0,05, pesos de pérdida `[1.0, 1.0]`, learning rate de 5e-6 con scheduler coseno (0,5 ciclos), warmup del 3 %, 3 épocas, batch efectivo de 16 (batch_size 4 × gradient_accumulation_steps 4), max_length 3072, truncation_mode `keep_end` y `train_on_inputs=True`. Los datos provienen de `sanggusti/gsm8k-su-rft-pairs` (345 filas, cobertura 0,345), un conjunto de pares de preferencia derivado de GSM8K traducido al sundanés.

## Capacidades

- Generación de texto conversacional en sundanés e inglés.
- Razonamiento matemático de nivel escolar (GSM8K) en sundanés e inglés.
- Ajuste por preferencias orientado a respuestas elegidas en tareas de matemáticas.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explícitamente).
- Capacidades multilingües: limitadas al par sundanés-inglés según la evaluación publicada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en ajuste fino por preferencias para idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 55, hiperparámetros documentados) para estudiar el efecto de DiscOpop frente a DPO estándar o SFT puro en modelos de 2B.
- Evaluación de regresión multilingüe: permite medir si el ajuste en sundanés degrada el rendimiento en inglés (los datos publicados muestran +0,45 puntos en inglés y -0,76 en sundanés), útil para diseñar estrategias de mitigación de olvido catastrófico.
- Generación de respuestas matemáticas en sundanés para prototipos educativos: aunque la precisión es baja (23,65 %), el modelo puede emplearse en demos de tutores matemáticos en sundanés con supervisión humana.
- Estudio de métodos de alineación con LoRA: los módulos objetivo y la configuración de LoRA permiten replicar el experimento en otros idiomas o dominios con coste computacional reducido.
- Base para experimentos de destilación o currículos de datos: el checkpoint puede servir como inicialización para ajustes posteriores con más datos en sundanés.
- Análisis de sesgos y comportamiento de modelos pequeños en idiomas de bajos recursos: útil para caracterizar fallos de razonamiento matemático en contextos multilingües.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precisión.

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7953 [0,773, 0,816] | 1319 | 0,7908 | +0,45 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint DiscOpop nativo | 0,2365 [0,214, 0,260] | 1319 | 0,2441 | -0,76 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo es de 3,9 GB, lo que sugiere pesos en precisión de 16 bits o similar, pero no se confirma el tamaño real de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5 | Base 2B (no verificado) | No disponible (entrenamiento 3072) | su: 23,65 %; en: 79,53 % | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | su: 24,41 %; en: 79,08 % | No disponible en la ficha | Hugging Face |
| Alternativas de ajuste DPO/RLHF en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de la misma categoría (ajustes por preferencias en sundanés sobre modelos de 2B). La única comparación directa disponible es con el modelo base, cuyos resultados se incluyen en la tabla de benchmarks.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Precisión baja en sundanés (23,65 %), inferior al modelo base (-0,76 puntos): no es adecuado para uso en producción sin mejoras adicionales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos de 2B; no se documenta evaluación específica.
- Limitaciones de contexto e idioma: el entrenamiento usó max_length 3072; el soporte multilingüe se limita a sundanés e inglés según la evaluación.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener su propia licencia que debe verificarse por separado.
- Caveats para producción: el checkpoint se entrenó con 345 filas de datos y una única semilla (55); la varianza entre semillas no se documenta. Los módulos LoRA (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) indican una arquitectura base con componentes híbridos o SSM que conviene verificar antes de integrar en pipelines estándar de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
