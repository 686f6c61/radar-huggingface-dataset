# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación sobre ajuste por preferencias nativo en idiomas de bajos recursos (`s01c_language_medium`), con el indonesio (`id`) como idioma objetivo y el conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (388 filas) como material de entrenamiento.

El modelo se distribuye como un adaptador LoRA fusionado o checkpoint derivado en formato `safetensors` para `transformers`, con licencia MIT y una ventana de entrenamiento de hasta 3072 tokens. Su relevancia radica en que documenta de forma reproducible el efecto de KTO sobre el razonamiento matemático en indonesio: según la evaluación del autor, mejora la precisión en `gsm8k-id` en +2,27 puntos porcentuales respecto al modelo base (de 0,6619 a 0,6846), con una regresión mínima en inglés (-0,38 puntos).

Se trata, por tanto, de un artefacto de investigación más que de un modelo de producción: su interés está en la metodología (KTO con LoRA sobre un modelo de 2B) y en la evidencia empírica del intercambio entre rendimiento multilingüe y regresión en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`), con adaptador LoRA sobre módulos lineales (incluye `in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b`, `out_proj`, lo que sugiere componentes de atención lineal o híbrida en el base) |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; el modelo base es Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 3072 tokens (longitud máxima de entrenamiento declarada; contexto nativo del base no disponible) |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors`) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo; inglés evaluado como referencia de regresión |
| Licencia | MIT |
| Formato de pesos | `safetensors` (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante ajuste fino con KTO (Kahneman-Tversky Optimization), un método de optimización por preferencias que no requiere pares emparejados de respuestas, sobre el modelo base `Qwen/Qwen3.5-2B`. El ajuste se realiza con LoRA de rango 16 (`lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`) aplicado a todos los módulos lineales (`all-linear`), con `beta=0.1`, tasa de aprendizaje 5e-6, programación coseno con `warmup_ratio=0.03`, 3 épocas, `max_length=3072`, `batch_size=4` y acumulación de gradientes de 2 (`per_device_batch_size=2`). Se entrena sobre las entradas (`train_on_inputs=True`) y con semilla 11.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y una cobertura declarada de 0,388. El conjunto está orientado a razonamiento matemático en indonesio (pares derivados de GSM8K traducido). La evaluación se realiza con el scorer `numeric_match_locale`, decodificación greedy (`temperature=0.0`) y un máximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 % y comparación contra el modelo base fijado en la misma partición.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con especialización en razonamiento matemático de tipo GSM8K.
- Resolución de problemas aritméticos de varios pasos con respuesta numérica verificable.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en indonesio sin degradar el inglés.
- Soporte de conversación multi-turno heredado del modelo base (formato conversacional declarado en los tags).
- Capacidad de tool calling / function calling: no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso general: no disponible más allá del razonamiento matemático evaluado.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de métodos de ajuste por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible (semilla 11, configuración `s01c_language_medium`) para medir el efecto de KTO frente a otros métodos sobre `gsm8k-id`.
- Investigación sobre regresión multilingüe: permite cuantificar el intercambio entre mejora en indonesio (+2,27 pp) y pérdida en inglés (-0,38 pp) al ajustar un modelo de 2B con LoRA.
- Generación de tutores matemáticos en indonesio: el modelo puede resolver problemas aritméticos de varios pasos y explicar el procedimiento en indonesio, aprovechando su especialización en GSM8K traducido.
- Prototipado de pipelines de evaluación numérica: al estar entrenado con respuestas de formato numérico verificable, encaja en flujos con scorer `numeric_match_locale` para validación automática.
- Línea base para experimentos de destilación o RFT: el dataset de pares derivado de RFT y el checkpoint resultante permiten estudiar la interacción entre datos sintéticos y optimización por preferencias.
- Despliegue ligero en entornos con recursos limitados: al derivar de un modelo de 2B con adaptador LoRA, puede ejecutarse en GPU de consumo para pruebas de investigación, aunque no se recomienda para producción sin validación adicional.
- Estudio de técnicas de atención lineal/híbrida: los módulos LoRA incluyen proyecciones específicas (`in_proj_qkv`, `in_proj_a`, `in_proj_z`, `in_proj_b`, `out_proj`) que permiten analizar cómo se adaptan estos componentes bajo KTO.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0,7870 [0,764; 0,808] | 1319 | 0,7908 | -0,38 | `sanggusti/gsm8k-en@7b1298ef` |
| id | KTO nativo | 0,6846 [0,659; 0,709] | 1319 | 0,6619 | +2,27 | `sanggusti/gsm8k-id@4123fdb5` |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` con temperatura 0,0 y máximo de 2048 tokens. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, un modelo de 2B en `safetensors` en fp16 requiere del orden de 4-5 GB de VRAM, y el repositorio ocupa 3,9 GB; estas cifras son estimaciones basadas en el tamaño del modelo base, no en datos verificados del checkpoint.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño del base (2B), cabría esperar ejecución en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, pero no hay confirmación del autor.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base, aunque no está verificado.
- Opciones de despliegue: `transformers` (librería declarada); compatible con endpoints (`endpoints_compatible` en los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1` | Base 2B (adaptador LoRA) | 3072 (entrenamiento) | 0,6846 (n=1319) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,6619 (n=1319) | No disponible en la ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT (presumible) | No disponible en la información |

No se dispone de datos de otros modelos comparables (por ejemplo, variantes de Qwen, Llama o Gemma ajustadas en indonesio) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no está validado para producción.
- Sesgos conocidos: no disponibles; al entrenarse sobre GSM8K traducido al indonesio, puede heredar sesgos de traducción y de la distribución de problemas escolares de GSM8K.
- Riesgo de alucinación: no evaluado en la información proporcionada; en tareas matemáticas fuera de la distribución GSM8K el comportamiento es incierto.
- Limitaciones de contexto: la longitud máxima de entrenamiento es 3072 tokens; no se documenta el contexto nativo del base ni el comportamiento más allá de ese límite.
- Limitaciones de idioma: el ajuste se centra en indonesio; se observa una regresión de -0,38 pp en inglés, y no hay evaluación en otros idiomas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveats para producción: 388 filas de entrenamiento y 3 épocas implican un ajuste muy ligero; las métricas tienen intervalos de confianza amplios (por ejemplo, [0,659; 0,709] en id) y el delta de +2,27 pp debe interpretarse con cautela.
- El recuento de parámetros del repositorio no está verificado y el tamaño del repo (3,9 GB) no debe usarse para inferir VRAM sin comprobar los pesos reales.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
