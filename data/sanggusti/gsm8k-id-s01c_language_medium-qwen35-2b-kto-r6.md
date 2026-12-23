# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r6

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-kto-r6` es un checkpoint de ajuste fino por preferencias (KTO) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de preference tuning nativo en idiomas de bajos recursos. El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico en indonesio (`id`) usando el conjunto de pares `sanggusti/gsm8k-id-rft-pairs`, manteniendo a la vez el rendimiento en ingles como control de regresion.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, todas las capas lineales) fusionado o acompanado del base, con licencia MIT y pesos en safetensors. La evaluacion publicada muestra una ganancia de +2,05 puntos de exactitud en indonesio (0,6823 frente a 0,6619 del base) y +1,74 en ingles (0,8082 frente a 0,7908), sobre 1319 ejemplos por condicion.

Es relevante ahora porque documenta de forma reproducible un pipeline de alineacion por preferencias para un idioma de bajos recursos, con hiperparametros, revisiones de dataset fijadas y evaluacion con intervalos de Wilson, algo poco habitual en checkpoints de investigacion de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el base incluye proyecciones `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` compatibles con capas de atencion lineal/hibridas |
| Parametros totales | No disponible (el recuento del hub no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible como contexto nativo; `max_length` de entrenamiento = 3072 tokens |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; ingles evaluado como control |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B` y se ajusta mediante KTO (Kahneman-Tversky Optimization), una variante de optimizacion por preferencias que no requiere pares emparejados. El ajuste se aplica con LoRA de rango 16, alpha 32, dropout 0,05 y modulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). El dataset de entrenamiento es `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953798faa5f9a3fcbc00afdb335d270a1b3`), con 388 filas y cobertura 0,388.

Hiperparametros relevantes: `beta` 0,1, learning rate 5e-6, cosine scheduler con 0,5 ciclos, warmup ratio 0,03, 3 epocas, batch efectivo de 8 (batch 4 con acumulacion 2, o per-device 2), `max_grad_norm` 1,0, `weight_decay` 0,0, `max_length` 3072 y `train_on_inputs=True`. La semilla es 66. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y hasta 2048 tokens generados, con intervalos de confianza de Wilson al 95%. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal a nivel de entrenamiento.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de estilo GSM8K en indonesio.
- Razonamiento matematico de varios pasos con respuesta final numerica evaluable.
- Conversacion multi-turno (tag `conversational` en el modelo).
- Capacidad multilingue limitada: entrenado en `id`, con el ingles mantenido como control de regresion.
- Ajuste por preferencias orientado a alinear respuestas con criterios de calidad del dataset de pares.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de metodos de alineacion: el checkpoint sirve como punto de referencia reproducible (semilla 66, revisiones fijadas) para comparar KTO frente a DPO u otras variantes sobre el mismo base.
- Investigacion en razonamiento aritmetico en indonesio: permite medir mejoras en exactitud numerica con el scorer `numeric_match_locale` antes de desplegar variantes mas grandes.
- Generacion de respuestas a problemas de matematicas escolares en indonesio: el modelo produce soluciones paso a paso con respuesta numerica final, util como base para tutoria automatica.
- Control de regresion en ingles: al mantener un delta positivo en ingles (+1,74), puede usarse para verificar que el ajuste en `id` no degrada capacidades previas.
- Prototipado de asistentes de estudio en contextos de bajos recursos: con 2B parametros y licencia MIT, es viable ejecutarlo en hardware modesto para generar explicaciones en indonesio.
- Generacion de datos sinteticos de razonamiento para ampliar el dataset `gsm8k-id-rft-pairs` en iteraciones posteriores del estudio.
- Analisis de sesgo y calidad en preferencias: al ser un artefacto de investigacion con evaluacion acotada, sirve para estudiar como KTO afecta a la calibracion de respuestas numericas.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint KTO | 0,8082 [0,786; 0,829] | 1319 | 0,7908 | +1,74 |
| id | Checkpoint KTO nativo | 0,6823 [0,657; 0,707] | 1319 | 0,6619 | +2,05 |

Datos tomados de la model card; el scorer es `numeric_match_locale` con temperatura 0,0 y `max_tokens` 2048. Las referencias base se evaluaron en el mismo split. No hay resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el recuento de parametros del hub no esta confirmado y no se infiere del tamano del repo (3,9 GB). Para un base de 2B en precision completa se situaria en el rango de 8-16 GB segun cuantizacion, pero es una estimacion no confirmada por la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; depende del formato de pesos final y de la cuantizacion, no documentados.
- Opciones de despliegue: `transformers` (libreria declarada), con `endpoints_compatible` como tag del hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + KTO) | No disponible (base 2B) | Entrenamiento 3072 tokens | GSM8K-id 0,6823; GSM8K-en 0,8082 | MIT | Hugging Face, 97 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | GSM8K-id 0,6619; GSM8K-en 0,7908 | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion con datos es frente al propio base, que es el referente natural del estudio. No se dispone de cifras de otros modelos de 2B para comparar en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta pensado como modelo de produccion.
- Dataset de entrenamiento muy pequeno (388 filas, cobertura 0,388), lo que limita la generalizacion fuera de la distribucion de GSM8K en indonesio.
- Riesgo de alucinacion en razonamiento aritmetico fuera de dominio; la evaluacion se restringe a `numeric_match_locale` sobre GSM8K.
- Cobertura idiomatica limitada: entrenado en `id`, con el ingles solo como control; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Contexto de entrenamiento de 3072 tokens; no se documenta la longitud de contexto nativa del base.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del base `Qwen/Qwen3.5-2B` antes de un despliegue comercial.
- No se documentan sesgos especificos, pero el ajuste por preferencias sobre un dataset reducido puede amplificar sesgos del base.
- Los intervalos de Wilson al 95% son amplios (por ejemplo, 0,657-0,707 en `id`), de modo que las diferencias frente al base son modestas y deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
