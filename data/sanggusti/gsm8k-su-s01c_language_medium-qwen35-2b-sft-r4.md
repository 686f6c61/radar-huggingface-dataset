# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

Checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de ajuste de preferencias nativo (`s01c_language_medium`). El modelo está especializado en razonamiento matemático de nivel escolar en sundanés (`su`), un idioma de bajos recursos, y se ha entrenado con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el conjunto de datos `sanggusti/gsm8k-su-rft` (390 filas).

El problema que aborda es la degradación del rendimiento en idiomas de bajos recursos cuando se ajusta un modelo multilingüe grande: en lugar de entrenar desde cero, se parte de un modelo de 2B parámetros y se aplica un adaptador LoRA de rango 16 sobre todas las capas lineales. La relevancia radica en que demuestra una mejora medible en precisión en sundanés (+3,11 puntos porcentuales sobre la base) con un coste de regresión mínimo en inglés (-1,52 puntos), lo que lo convierte en un artefacto de investigación útil para estudiar el equilibrio entre especialización lingüística y olvido catastrófico.

El repositorio ocupa 3,9 GB e incluye pesos en formato safetensors. La licencia es MIT, lo que permite uso comercial y modificación sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, con módulos de atención lineal y proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` según los módulos objetivo del LoRA) |
| Parametros totales | No disponible (el modelo base Qwen/Qwen3.5-2B tiene aproximadamente 2B parámetros; el adaptador LoRA añade un número reducido no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se especifican variantes GGUF o cuantizadas) |
| Idiomas soportados | Sundanés (`su`) como idioma objetivo de entrenamiento; inglés (`en`) evaluado como referencia de regresión; el modelo base Qwen3.5-2B soporta múltiples idiomas, pero no se detallan en la model card |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con módulos de atención que incluyen proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_b` e `in_proj_a`, lo que sugiere una arquitectura híbrida con atención lineal o mecanismos de estado recurrente además de la atención estándar. El adaptador LoRA tiene rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y se aplica a todos los módulos lineales (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones específicas de la atención lineal.

El entrenamiento se realizó con el método RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre 390 filas del dataset `sanggusti/gsm8k-su-rft` (revisión `aea949aa550a4a515552406caf98c40807848b02`), con cobertura de 0,390. Los hiperparámetros incluyen `batch_size=4`, `learning_rate=0.0002`, `n_epochs=3`, `lr_scheduler_type=cosine` con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `max_grad_norm=1.0`, `weight_decay=0.0` y `train_on_inputs=True`. La semilla utilizada es 44. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset más allá de las 390 filas.

## Capacidades

- Generación de texto y razonamiento matemático de nivel escolar (GSM8K) en sundanés.
- Razonamiento aritmético multi-paso orientado a problemas de palabras.
- Capacidad multilingüe heredada del modelo base Qwen3.5-2B, con inglés como idioma de referencia evaluado.
- Soporte de conversación multi-turno (etiqueta `conversational` en los tags del repositorio).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de investigación sobre ajuste de preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación en estudios que miden la transferencia de capacidades matemáticas a idiomas con pocos datos, gracias a sus métricas de evaluación documentadas con intervalos de Wilson al 95 %.
- Tutoría matemática en sundanés: el modelo puede resolver problemas aritméticos de nivel escolar en sundanés, un caso de uso directo para herramientas educativas dirigidas a hablantes de esa lengua.
- Benchmark de olvido catastrófico: al incluir una evaluación de regresión en inglés (0,7756 de precisión frente a 0,7908 de la base), el modelo permite cuantificar el coste de especializarse en un idioma de bajos recursos.
- Generación de datos sintéticos en sundanés: el modelo puede producir soluciones paso a paso a problemas matemáticos que sirvan para aumentar datasets de entrenamiento en ese idioma.
- Prototipado de pipelines de ajuste LoRA: los hiperparámetros y la configuración de módulos objetivo documentados sirven como receta reproducible para adaptar modelos Qwen3.5-2B a otros idiomas de bajos recursos.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 2B parámetros, puede ejecutarse en GPU de consumo (ver sección de hardware) para aplicaciones de inferencia en local.

## Benchmarks y rendimiento

Los resultados de evaluación publicados en la model card utilizan el scorer `numeric_match_locale` como métrica principal, con temperatura de decodificación 0,0 y máximo de 2048 tokens. Los intervalos son Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; el delta es la diferencia en puntos de precisión.

| Evaluación | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés (control de olvido) | 0,7756 [0,752; 0,797] | 1319 | 0,7908 | -1,52 | `sanggusti/gsm8k-en@675872dd` |
| su | Nativo (idioma de entrenamiento y evaluación coinciden) | 0,2752 [0,252; 0,300] | 1319 | 0,2441 | +3,11 | `sanggusti/gsm8k-su@f1708e79` |
| su (pro1) | Nativo en la reinstanciación pro1 | 0,2472 [0,225; 0,271] | 1319 | 0,2100 | +3,71 | `sanggusti/gsm8k-su-pro1@3dfc5940` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo base Qwen3.5-2B, con pesos en safetensors de aproximadamente 3,9 GB en el repositorio (incluyendo el adaptador), requiere del orden de 4-6 GB en precisión completa (fp16/bf16) y menos si se cuantiza, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (2B), es probable que funcione en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, pero no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño de 2B parámetros sugiere que sí, pero no hay datos oficiales.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints de inferencia (`endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en GSM8K (su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4 | ~2B (base) + LoRA | No disponible | 0,2752 (nativo) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,2441 (nativo) | No disponible en la información | Hugging Face |
| Alternativas de ajuste en idiomas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa más directa es con el modelo base Qwen/Qwen3.5-2B, del que este checkpoint mejora en +3,11 puntos en sundanés a costa de -1,52 puntos en inglés. No se dispone de información sobre otros modelos comparables de la misma categoría (ajuste LoRA para GSM8K en sundanés) en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está validado para producción.
- Precisión baja en sundanés: 0,2752 sobre 1319 ejemplos, lo que significa que aproximadamente 3 de cada 4 problemas se responden incorrectamente. No es adecuado para aplicaciones donde la exactitud matemática sea crítica.
- Olvido en inglés: la regresión de -1,52 puntos en inglés sugiere que el ajuste degrada ligeramente el rendimiento en el idioma original del modelo base.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con 390 filas de un dataset concreto, el modelo puede reflejar la distribución y los sesgos de ese conjunto.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 2B parámetros ajustado con pocos datos, el riesgo de generar pasos de razonamiento plausibles pero incorrectos es relevante.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el entrenamiento se limita a sundanés y la evaluación a sundanés e inglés.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveat para producción: el modelo es un adaptador LoRA sobre Qwen/Qwen3.5-2B; su despliegue requiere cargar ambos (base + adaptador) y no se han publicado pruebas de robustez, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en sundanés (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-su-pro1
