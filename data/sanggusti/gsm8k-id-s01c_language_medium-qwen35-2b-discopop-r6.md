# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r6

## Resumen

Checkpoint de ajuste fino supervisado con preferencias (DiscOpop, combinación de DPO y pérdida SFT sobre la respuesta elegida) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de "native preference tuning" en el que se evalúa el ajuste en el idioma indonesio (`id`). El modelo está orientado a investigación: su propósito es medir cómo se comporta el ajuste por preferencias con datos de razonamiento aritmético en un idioma de bajos recursos (GSM8K traducido al indonesio, dataset `sanggusti/gsm8k-id-rft-pairs`).

Se trata de un adaptador LoRA fusionado o checkpoint derivado con rango 16 sobre módulos lineales, entrenado durante 3 épocas con una longitud máxima de 3072 tokens y una tasa de aprendizaje de 5e-6. El resultado, según la propia evaluación del autor, no mejora al modelo base: la precisión en indonesio cae 1,36 puntos (0,6482 frente a 0,6619 del base) y en inglés cae 0,08 puntos (0,7900 frente a 0,7908), lo que sugiere que el ajuste no aportó ganancias medibles en esta configuración concreta.

Es relevante ahora porque documenta de forma reproducible un experimento negativo en ajuste por preferencias para idiomas de bajos recursos, con hiperparámetros, revisiones de dataset y evaluaciones con intervalos de Wilson publicados, lo que sirve como referencia metodológica más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de 3,9 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como spec del modelo; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; el base Qwen3.5-2B soporta multilingüe, pero no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con módulos de atención y proyecciones lineales estándar (los `target_modules` del LoRA incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*`, lo que sugiere componentes de atención lineal o híbrida en el base, aunque no se detalla). Sobre ese base se aplica un ajuste LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales entrenables.

El método de ajuste es DiscOpop, una variante de DPO con una pérdida SFT adicional sobre la respuesta elegida (pesos `[1.0, 1.0]`), con beta 0,1 y tau 0,05. Se entrenó durante 3 épocas con batch efectivo de 16 (batch 4 × acumulación 4, batch por dispositivo 1), learning rate 5e-6 con scheduler coseno, warmup 0,03, weight decay 0 y truncado `keep_end`. Los datos provienen de `sanggusti/gsm8k-id-rft-pairs` (revisión `8452b953...`), con 388 filas y cobertura 0,388. La evaluación se realizó con el scorer `numeric_match_locale`, temperatura 0,0 y máximo 2048 tokens.

## Capacidades

- Generación de texto conversacional en indonesio, orientada a respuestas de razonamiento aritmético (GSM8K).
- Razonamiento matemático de nivel escolar (problemas de varios pasos tipo GSM8K), aunque el rendimiento medido es inferior al del base.
- Capacidad multilingüe heredada del base Qwen3.5-2B (el estudio evalúa también regresión en inglés), sin lista detallada de idiomas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.
- Formato conversacional (`conversational`) según los tags del repo.

## Casos de uso

- Investigación en ajuste por preferencias para idiomas de bajos recursos: sirve como punto de comparación reproducible (mismos datos, mismo base, distintos métodos o semillas) para estudiar si DPO/DiscOpop mejora o degrada el razonamiento aritmético en indonesio.
- Análisis de regresión multilingüe: el par de evaluaciones en inglés e indonesio permite medir el "olvido" del idioma original tras el ajuste, útil para diseñar estrategias de mitigación.
- Reproducción de experimentos: los hiperparámetros, revisiones de dataset y scripts de evaluación publicados permiten replicar el entrenamiento y verificar los resultados negativos reportados.
- Estudio de métodos de alineación (DPO + SFT sobre elegido): comparar DiscOpop frente a DPO puro o SFT puro en un modelo pequeño de 2B.
- Evaluación de técnicas de cuantización y despliegue en modelos pequeños ajustados: el checkpoint en safetensors puede convertirse a GGUF para probar inferencia local, aunque no se publican variantes.
- Docencia y formación: ejemplo práctico de un pipeline completo de ajuste LoRA con evaluación estadística (intervalos de Wilson) y trazabilidad de datos.
- No se recomienda su uso en producción para atención al cliente, generación de código ni tareas generales, dado que el autor lo etiqueta explícitamente como "research artifact" y los resultados no superan al base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (scorer `numeric_match_locale`, temperatura 0,0, máx. 2048 tokens, intervalos de Wilson al 95%):

| Evaluación | Condición | Precisión | n | Base | Delta (pp) | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0,7900 [0,767, 0,811] | 1319 | 0,7908 | -0,08 | `sanggusti/gsm8k-en@675872dd` |
| id | Checkpoint DiscOpop nativo | 0,6482 [0,622, 0,674] | 1319 | 0,6619 | -1,36 | `sanggusti/gsm8k-id@4123fdb5` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 3,9 GB en safetensors (probablemente pesos en precisión alta más artefactos de entrenamiento), pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de los pesos a partir de ese dato.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base (2B) cabría esperar ejecución en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; no hay datos de VRAM ni de cuantizaciones publicadas.
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles según los tags; no se publican instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (GSM8K id) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r6) | No disponible (base 2B) | No disponible (entrenamiento 3072) | 0,6482 | MIT | Hugging Face, 139 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | No disponible | 0,6619 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del mismo estudio (otras semillas/métodos) | No disponible | No disponible | No disponible | MIT (previsible) | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (otros modelos ajustados para GSM8K en indonesio).

## Limitaciones y advertencias

- Artefacto de investigación: el propio autor lo declara "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Degradación medida: el checkpoint rinde peor que el base tanto en indonesio (-1,36 pp) como en inglés (-0,08 pp), por lo que no aporta mejoras demostradas.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-2B hereda los sesgos del base, no evaluados aquí.
- Riesgo de alucinación: no evaluado; en tareas aritméticas el scorer es de coincidencia numérica, sin análisis de razonamiento.
- Limitaciones de contexto e idioma: el entrenamiento usa `max_length` 3072 y truncado `keep_end`; el idioma de entrenamiento es solo indonesio y la evaluación en inglés muestra que no hay ganancia en el idioma original.
- Restricciones de licencia: MIT, permite uso comercial, pero al ser un artefacto de investigación sin garantías de calidad no se recomienda su despliegue comercial.
- Caveat de datos: el dataset de entrenamiento tiene solo 388 filas con cobertura 0,388, lo que limita la generalización.
- No se publican cuantizaciones ni instrucciones de despliegue optimizado (vLLM, llama.cpp), lo que dificulta la integración en pipelines de producción.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-discopop-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
