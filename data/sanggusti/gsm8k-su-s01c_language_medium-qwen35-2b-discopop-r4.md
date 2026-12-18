# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen

`sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4` es un adaptador LoRA de ajuste fino por preferencias sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste fino con preferencias nativas en idiomas de bajos recursos. El checkpoint está entrenado especificamente para tareas de razonamiento matemático en idioma sundanés (`su`), utilizando el conjunto de datos `sanggusti/gsm8k-su-rft-pairs` derivado de GSM8K.

El método de entrenamiento es DiscOpop, una variante de DPO que combina la pérdida de preferencias con una pérdida SFT sobre la respuesta elegida (`loss_types: ['discopop', 'sft']`, pesos `[1.0, 1.0]`), con un parámetro `discopop_tau` de 0.05 y `beta` de 0.1. El adaptador se entrena con LoRA de rango 16 sobre todos los módulos lineales del transformer, con una longitud máxima de secuencia de 3072 tokens.

Es relevante como artefacto de investigación reproducible: documenta pines de revisión de dataset, hiperparámetros completos, y una evaluación con intervalos de confianza de Wilson al 95% tanto en inglés (regresión) como en sundanés (rendimiento nativo), lo que permite evaluar el compromiso entre capacidad multilingüe y especialización en un idioma de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text), adaptador LoRA sobre `Qwen/Qwen3.5-2B` |
| Parametros totales | No disponible (pesos base ~2B según nombre del modelo; el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3072 tokens (longitud máxima de entrenamiento; contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanés) entrenado; inglés evaluado como regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r=16, alpha=32, dropout=0.05) aplicado sobre todos los módulos lineales del transformer base `Qwen/Qwen3.5-2B`, incluyendo proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). El entrenamiento emplea el método DiscOpop, que combina DPO (`beta=0.1`, `discopop_tau=0.05`) con una pérdida SFT sobre la respuesta elegida, ambas con peso 1.0.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-su-rft-pairs` (revisión `3dd765e...`), con 345 filas y cobertura 0.345. Se entrenó durante 3 épocas con learning rate 5e-6, scheduler coseno con `min_lr_ratio=0.0`, warmup ratio 0.03, batch efectivo 4 (per_device 1 × gradient_accumulation 4), `max_length=3072`, `truncation_mode=keep_end` y `train_on_inputs=True`. Semilla 44.

## Capacidades

- Generación de texto y razonamiento matemático en sundanés (`su`), orientado a problemas tipo GSM8K.
- Razonamiento numérico evaluado con el scorer `numeric_match_locale`.
- Ajuste por preferencias para alinear respuestas en el idioma objetivo.
- Capacidad multilingüe residual en inglés (evaluada como regresión).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación sobre ajuste fino por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de comparación reproducible dentro del estudio DiscOpop, con hiperparámetros y pines de dataset documentados.
- Evaluación de regresión multilingüe: permite medir cuánto se degrada el rendimiento en inglés (delta de -0.30 puntos) al especializar el modelo en sundanés, útil para diseñar estrategias de ajuste que preserven capacidades previas.
- Educación matemática en sundanés: generación de soluciones paso a paso a problemas aritméticos de nivel escolar, aprovechando el entrenamiento sobre pares derivados de GSM8K.
- Prototipado de asistentes conversacionales en sundanés: el modelo base y el adaptador pueden integrarse en pipelines de `transformers` para generar respuestas en ese idioma.
- Benchmarking de métodos de preferencia: comparar DiscOpop frente a DPO estándar o SFT puro usando las métricas publicadas (accuracy en `su` e `en` con intervalos de Wilson).
- Base para experimentos de destilación o fusión de adaptadores: al ser un LoRA de rango 16 sobre módulos lineales, se puede combinar o extrapolar con otros adaptadores del mismo estudio.
- Validación de pipelines de evaluación numérica localizada: el scorer `numeric_match_locale` y los exports de evaluación documentados sirven como referencia para construir evaluaciones reproducibles.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0.0, máximo 2048 tokens. Intervalos de confianza de Wilson al 95%. Delta en puntos de accuracy respecto al modelo base evaluado en el mismo split.

| Eval | Condición | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint DiscOpop | 0.7877 [0.765, 0.809] | 1319 | 0.7908 | -0.30 | `sanggusti/gsm8k-en@7b1298ef` |
| su | Checkpoint nativo DiscOpop | 0.2661 [0.243, 0.291] | 1319 | 0.2441 | +2.20 | `sanggusti/gsm8k-su@f1708e79` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 3.9 GB, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` (librería declarada); el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4` | No disponible (base ~2B sin verificar) | 3072 (entrenamiento) | su: 0.2661; en: 0.7877 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible | No disponible | su: 0.2441; en: 0.7908 | No disponible | Hugging Face |
| Otros checkpoints del mismo estudio (p. ej. variantes de método/seed) | No disponible | No disponible | No disponible | MIT (según este repo) | No disponible |

No se dispone de información sobre modelos comparables externos al estudio en la documentación proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope", por lo que no está pensado para producción sin validación adicional.
- Rendimiento absoluto bajo en sundanés: accuracy de 0.2661 sobre GSM8K-su, muy inferior al 0.7877 en inglés, lo que limita su uso directo en aplicaciones reales.
- Regresión en inglés: el ajuste degrada ligeramente el rendimiento en inglés (-0.30 puntos), un compromiso a tener en cuenta si se necesita un modelo multilingüe equilibrado.
- Cobertura de datos limitada: solo 345 filas de entrenamiento con cobertura 0.345, lo que restringe la generalización.
- Riesgo de alucinación en razonamiento matemático: no se documentan mecanismos de verificación ni modo de razonamiento extendido.
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener sus propios términos que deben verificarse por separado.
- Idiomas soportados no disponibles en los metadatos de Hugging Face (la model card declara `language: [su]`).
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluación (su): https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.
