# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino con LoRA publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 66) orientado a mejorar el razonamiento matemático en indonesio y, por transferencia, en otras lenguas indonesias de bajos recursos.

El ajuste se realizó con el método RFT-SFT (rejection fine-tuning seguido de supervisión) sobre el conjunto `sanggusti/gsm8k-id-rft` (807 filas), con adaptadores LoRA de rango 16 sobre todos los módulos lineales del transformer. El resultado es un modelo conversacional de 2B parámetros pensado como artefacto de investigación para evaluar transferencia cross-lingüe en tareas GSM8K.

Su relevancia radica en que documenta mejoras medibles sobre el base en indonesio (+2,43 puntos), javanés (+5,46), sundanés (+3,94), minangkabau (+3,11) y banjar (+3,79), sin degradar el inglés (+2,96). Es, por tanto, un caso de estudio útil sobre cómo el ajuste en un idioma de recursos medios puede transferir a lenguas relacionadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 2B (según nombre del modelo base Qwen/Qwen3.5-2B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluación en bjn, jv, min, su y en |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste LoRA del base Qwen/Qwen3.5-2B, un transformer decoder-only de 2B parámetros. El adaptador LoRA emplea rango 16, alpha 32, dropout 0,05 y se aplica sobre todos los módulos lineales del bloque, incluyendo las proyecciones específicas de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, además de `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Esto sugiere que el base incorpora componentes de estado lineal o híbridos junto con atención estándar, aunque la model card no detalla la arquitectura interna.

El entrenamiento se realizó durante 3 épocas con batch size 4, learning rate 2e-4, scheduler coseno con `min_lr_ratio` 0,0 y `scheduler_num_cycles` 0,5, warmup ratio 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y `train_on_inputs=True`. Los datos provienen de `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), con 807 filas y cobertura 0,807. No se especifica el número total de tokens de entrenamiento ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en indonesio y otras lenguas indonesias (javanés, sundanés, minangkabau, banjar).
- Razonamiento matemático de tipo GSM8K (problemas verbales de aritmética multi-paso) con evaluación mediante `numeric_match_locale`.
- Evaluación de regresión en inglés, con rendimiento superior al base en la prueba de olvido.
- Capacidad de transferencia cross-lingüe: el ajuste solo en `id` mejora el rendimiento en lenguas relacionadas.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- No se documenta capacidad multilingüe fuera del bloque indonesio e inglés evaluado.

## Casos de uso

- Investigación sobre transferencia cross-lingüe: usar el checkpoint como referencia experimental para medir cuánto transfiere un ajuste en indonesio a javanés, sundanés, minangkabau y banjar en tareas GSM8K, comparando contra el base Qwen/Qwen3.5-2B.
- Evaluación de métodos de preferencia y RFT: reproducir la configuración `s01c_language_medium` (semilla 66) y comparar con otras variantes del estudio para aislar el efecto del RFT-SFT frente a SFT puro.
- Tutoría matemática en indonesio: desplegar el modelo en un asistente que resuelva problemas aritméticos verbales en indonesio con respuestas numéricas verificables, aprovechando el scorer `numeric_match_locale`.
- Benchmarking de modelos pequeños en lenguas de bajos recursos: usar el checkpoint como baseline de 2B parámetros en pruebas GSM8K para lenguas indonesias, junto con los splits públicos referenciados en la model card.
- Estudio de olvido catastrófico: emplear la métrica de inglés (`en`, 0,8203 frente a 0,7908 del base) como control para analizar si el ajuste monolingüe degrada capacidades generales.
- Prototipado de pipelines de evaluación: integrar el modelo en scripts de evaluación con temperatura 0,0 y `max_tokens` 2048, replicando las condiciones del autor para comparar checkpoints de la misma serie.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, `max_tokens` 2048, intervalos de Wilson al 95 %, n = 1319 en todos los conjuntos. Delta en puntos de precisión respecto al base fijado.

| Eval | Condición | Accuracy | Base | Delta |
|---|---|---|---|---|
| bjn | Pivote indonesio (entrenado en id) | 0,3829 [0,357; 0,409] | 0,3450 | +3,79 |
| en | Regresión en inglés (control de olvido) | 0,8203 [0,799; 0,840] | 0,7908 | +2,96 |
| id | Nativo (entrenamiento y evaluación en id) | 0,6861 [0,661; 0,711] | 0,6619 | +2,43 |
| id (pro1) | Nativo sobre reinstanciación pro1 | 0,6437 [0,617; 0,669] | 0,6096 | +3,41 |
| jv | Pivote indonesio | 0,2896 [0,266; 0,315] | 0,2350 | +5,46 |
| min | Pivote indonesio | 0,3086 [0,284; 0,334] | 0,2775 | +3,11 |
| su | Pivote indonesio | 0,2835 [0,260; 0,308] | 0,2441 | +3,94 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un transformer de 2B parámetros, cabría esperar rangos de 4-6 GB en fp16/bf16 y 1,5-3 GB en cuantizaciones de 4-8 bits, pero el autor no publica cifras ni pesos cuantizados.
- GPU recomendadas: no disponible. El tamaño del repo (3,9 GB) sugiere pesos en precisión completa o bf16, compatibles con GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores), aunque no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí en GPUs con 8-12 GB en bf16 y en GPUs con 4-6 GB con cuantización, pero no está verificado.
- Opciones de despliegue: transformers (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | 2B | No disponible | 0,6861 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,6619 | No disponible en la ficha | Hugging Face |
| Alternativas de 2B afinadas en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (2B afinados para GSM8K en lenguas indonesias). La única comparación directa disponible es frente al base Qwen/Qwen3.5-2B, con las deltas recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope". No está validado para producción.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; el modelo está orientado a tareas aritméticas con respuesta numérica verificable.
- Rendimiento bajo en lenguas indonesias distintas del indonesio: las precisiones en jv (0,2896), su (0,2835), min (0,3086) y bjn (0,3829) son bajas en términos absolutos, aunque superiores al base.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas ni de problemas GSM8K con enunciados extensos.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los del base Qwen/Qwen3.5-2B, no caracterizados en la ficha.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener condiciones propias que deben verificarse antes de uso comercial.
- Idiomas soportados: la model card declara `language: [id]`; el soporte multilingüe más allá del bloque indonesio e inglés no está garantizado.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.
- No se publican pesos cuantizados ni guías de despliegue en servidores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Conjuntos de evaluación referenciados en la model card: `sanggusti/gsm8k-bjn`, `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-pro1`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (repositorios de dataset en Hugging Face).
