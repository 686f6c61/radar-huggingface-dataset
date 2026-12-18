# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7` es un checkpoint de ajuste fino por preferencias (DPO con función de pérdida sigmoide) publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste de preferencias nativo (serie `s01c_language_medium`) orientado a lenguas de bajos recursos de Indonesia, en concreto el banjar (`bjn`), con el objetivo de mejorar el razonamiento aritmético en esa lengua sin degradar el rendimiento en inglés.

El modelo se entrenó con LoRA (r=16, alpha=32, todos los módulos lineales) sobre un conjunto de 422 pares de preferencia derivados de GSM8K traducidos al banjar (`sanggusti/gsm8k-bjn-rft-pairs`), durante 3 épocas con una longitud máxima de 3072 tokens. La evaluación reportada muestra una mejora de +3,18 puntos de precisión en banjar (0,3768 frente a 0,3450 del base) con una regresión mínima en inglés (-0,30 puntos, 0,7877 frente a 0,7908).

Es relevante porque documenta de forma reproducible un caso de ajuste de preferencias para una lengua de bajos recursos, con evaluación dual (lengua objetivo y regresión en inglés) e intervalos de confianza de Wilson, algo poco habitual en checkpoints de investigación de este tipo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parámetros totales | No disponible (el recuento del Hub no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Banjar (`bjn`) como lengua objetivo de entrenamiento; inglés evaluado para regresión; multilingüe heredado del base Qwen3.5-2B |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con módulos de proyección adicionales (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que indica componentes de atención con proyecciones separadas de query/key/value y compuertas. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y todos los módulos lineales como objetivo (`all-linear`), incluyendo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El entrenamiento usa DPO con pérdida sigmoide (`beta=0.1`), sobre 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revisión `ef600368`), con cobertura del 0,422 del conjunto. Hiperparámetros: batch size 4, acumulación de gradientes 4, learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, `max_length` 3072, truncación `keep_end`, `train_on_inputs=True`, semilla 77. La evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y máximo 2048 tokens.

## Capacidades

- Generación de texto conversacional en banjar e inglés, heredada del base Qwen3.5-2B.
- Razonamiento aritmético de tipo GSM8K (problemas verbales de matemáticas de primaria) en banjar, con mejora medida de +3,18 puntos sobre el base.
- Capacidad multilingüe del base Qwen3.5-2B (no se detalla la lista completa de idiomas en la model card).
- Formato conversacional (`conversational` en los tags) y compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en ajuste de preferencias para lenguas de bajos recursos: sirve como checkpoint de referencia reproducible para comparar DPO sigmoide frente a otras variantes (IPO, KTO, ORPO) sobre el mismo base y dataset, gracias a los hiperparámetros y revisiones de datos documentados.
- Evaluación de regresión multilingüe: el par de métricas (banjar + inglés) permite medir el compromiso entre mejora en la lengua objetivo y olvido catastrófico en inglés en pipelines de evaluación propios.
- Generación de respuestas matemáticas en banjar para aplicaciones educativas locales: el modelo puede resolver problemas verbales de aritmética elemental en banjar, útil para tutores o bancos de ejercicios en esa lengua.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, se puede fusionar con el base o combinar con otros adaptadores para experimentos de composición de LoRA.
- Benchmarking de tokenizadores y cobertura lingüística: el checkpoint permite analizar cómo el tokenizador de Qwen3.5-2B maneja el banjar y dónde se producen fallos de tokenización en problemas numéricos.
- Docencia y divulgación: ejemplo práctico y documentado de un pipeline completo de DPO (dataset de pares, hiperparámetros, evaluación con intervalos de Wilson) para cursos de ajuste fino.

## Benchmarks y rendimiento

Evaluación reportada por el autor con el scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoide | 0,3768 [0,351; 0,403] | 1319 | 0,3450 | +3,18 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresión en inglés | 0,7877 [0,765; 0,809] | 1319 | 0,7908 | -0,30 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el modelo base es Qwen3.5-2B y el repo ocupa 3,9 GB en safetensors (incluye adaptador y posiblemente pesos del base). Como referencia orientativa para un modelo de ~2B en fp16 se necesitan del orden de 5-6 GB de VRAM, y en cuantización de 4 bits del orden de 2-3 GB, pero estos valores no están confirmados en la model card.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño del base, cabría esperar ejecución en GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPU de datacenter (A100, H100) para lotes grandes, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado; el tamaño del modelo base (2B) sugiere que sí en GPU con 8 GB o más en cuantización, pero no hay verificación.
- Opciones de despliegue: `transformers` (librería declarada), endpoints del Hub (`endpoints_compatible`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K (bjn) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7 (este) | Base 2B + LoRA r=16 | No disponible (entrenamiento 3072) | 0,3768 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,3450 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | Base 2B + LoRA | No disponible | No disponible | MIT (presumible por la serie) | No disponible |
| Alternativas de ajuste DPO para lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La lengua de entrenamiento `bjn` es provisional: la model card indica que la identificación de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos de banjar no está garantizada.
- Precisión absoluta baja en banjar (0,3768), muy por debajo del inglés (0,7877); no es adecuado para producción en tareas matemáticas en banjar sin validación adicional.
- Riesgo de alucinación inherente a modelos de 2B en razonamiento aritmético; la evaluación con `numeric_match_locale` solo mide coincidencia numérica, no la corrección del razonamiento intermedio.
- El checkpoint es un adaptador LoRA: requiere cargar el modelo base `Qwen/Qwen3.5-2B` para su uso, lo que añade dependencia y tamaño efectivo.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- Dataset de entrenamiento pequeño (422 filas, cobertura 0,422), lo que limita la generalización.
- No hay información sobre sesgos, idiomas soportados distintos de bjn/en ni comportamiento fuera de dominio.
- El recuento de parámetros del Hub no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluación (banjar): https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación (inglés): https://huggingface.co/datasets/sanggusti/gsm8k-en
