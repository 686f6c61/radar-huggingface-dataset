# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino (LoRA) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" sobre razonamiento matemático en indonesio. El modelo se entrena sobre el conjunto de datos `sanggusti/gsm8k-id-rft` (807 filas) con el método RFT-SFT (rejection sampling fine-tuning con LoRA) y semilla 55, dentro de la configuración de serie `s01c_language_medium`.

El objetivo del checkpoint es mejorar la precisión en problemas aritméticos de tipo GSM8K en indonesio (`id`) y medir la transferencia a otros idiomas del archipiélago (`bjn`, `jv`, `min`, `su`) mediante pivote indonesio, además de comprobar la regresión en inglés. Es un artefacto de investigación de bajo recurso, no un modelo de propósito general listo para producción.

El repositorio ocupa 3.9 GB y se publica con librería `transformers` y pesos en `safetensors`. La model card declara licencia MIT y el pipeline `text-generation`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluación en `bjn`, `jv`, `min`, `su` y `en` |
| Licencia | MIT (según la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5. Sobre él se aplica un ajuste LoRA con rango `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y módulos lineales completos (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` e `in_proj_*`). El entrenamiento usa `batch_size=4`, `learning_rate=0.0002`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, 3 épocas y `train_on_inputs=True`.

Los datos provienen de `sanggusti/gsm8k-id-rft` (revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`), 807 filas, con cobertura 0.807. El método es RFT-SFT (rejection sampling fine-tuning seguido de supervisión fina) en LoRA, dentro del estudio de preferencias nativas `s01c_language_medium`. No se documentan en la tarjeta innovaciones arquitectónicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento aritmético de varios pasos (tipo GSM8K) en indonesio.
- Resolución de problemas matemáticos en inglés con precisión alta (0.8014 en la evaluación de regresión).
- Transferencia cross-lingual a idiomas indonesios de bajo recurso (`bjn`, `jv`, `min`, `su`) mediante pivote indonesio.
- Evaluación de olvido catastrófico mediante la comprobación de regresión en inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües limitadas al conjunto evaluado; no hay información sobre otros idiomas.

## Casos de uso

- Investigación en ajuste fino de bajo recurso: el checkpoint sirve como referencia para estudiar cómo el SFT con LoRA sobre un dataset pequeño (807 filas) mejora el razonamiento aritmético en indonesio sin degradar el inglés.
- Evaluación de transferencia cross-lingual: se puede usar para medir la mejora en `bjn`, `jv`, `min` y `su` cuando el entrenamiento solo usa `id`, comparando deltas frente al modelo base.
- Línea base en estudios de preferencias nativas: reproduce el punto de partida `s01c_language_medium` con semilla 55 para comparar contra otras configuraciones de la serie.
- Generación de soluciones matemáticas en indonesio: el modelo puede producir cadenas de razonamiento aritmético en `id` con una precisión del 69,83 % en GSM8K-id.
- Análisis de olvido catastrófico: útil para validar que el ajuste en indonesio no compromete la competencia en inglés (delta +1,06 puntos en la evaluación de regresión).
- Prototipado educativo: como ejemplo reproducible de pipeline RFT-SFT con LoRA sobre Qwen3.5-2B para cursos o talleres de fine-tuning.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens e intervalos de confianza Wilson al 95 %. `n=1319` en todos los casos.

| Eval | Condición | Precisión | Base | Delta (pp) |
|---|---|---|---|---|
| bjn | Pivote indonesio (entrenado en id) | 0.3920 [0.366, 0.419] | 0.3450 | +4.70 |
| en | Regresión en inglés (olvido) | 0.8014 [0.779, 0.822] | 0.7908 | +1.06 |
| id | Nativo (entrenamiento y evaluación en id) | 0.6983 [0.673, 0.722] | 0.6619 | +3.64 |
| id (pro1) | Nativo sobre reinstanciación pro1 | 0.6581 [0.632, 0.683] | 0.6096 | +4.85 |
| jv | Pivote indonesio (entrenado en id) | 0.3033 [0.279, 0.329] | 0.2350 | +6.82 |
| min | Pivote indonesio (entrenado en id) | 0.3063 [0.282, 0.332] | 0.2775 | +2.88 |
| su | Pivote indonesio (entrenado en id) | 0.3169 [0.292, 0.343] | 0.2441 | +7.28 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repo (3.9 GB) corresponde a pesos en safetensors y no debe usarse para inferir el tamaño del modelo.
- GPU recomendadas: no disponibles; el modelo base es Qwen3.5-2B, lo que sugiere que puede ejecutarse en GPUs de consumo, pero no hay datos verificados.
- Cabe en GPU de consumo: no confirmado.
- Opciones de despliegue: `transformers` (librería declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia interna, el propio modelo base Qwen/Qwen3.5-2B aparece en la tabla de evaluación con los valores "Base" ya mostrados; no hay comparación con otros modelos de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5 | No disponible | No disponible | MIT | Hugging Face (50 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact" y remite a los informes del estudio para el alcance.
- Riesgo de alucinación: no se documenta; al ser un modelo de 2B ajustado con 807 filas, la fiabilidad fuera del dominio GSM8K es incierta.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el entrenamiento se limita al indonesio y la evaluación a un conjunto reducido de idiomas indonesios e inglés.
- Restricciones de licencia: la model card declara MIT, pero la información de Hugging Face indica "Licencia: no disponible"; conviene verificar antes de uso comercial.
- La precisión en idiomas de pivote (`bjn`, `jv`, `min`, `su`) es baja en términos absolutos (30-39 %), por lo que no es adecuado para producción en esos idiomas.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio.
- No hay información sobre cuantizaciones, despliegue en producción ni latencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación `id`: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación `id (pro1)`: https://huggingface.co/datasets/sanggusti/gsm8k-id-pro1
- Dataset de evaluación `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación `bjn`: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación `jv`: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluación `su`: https://huggingface.co/datasets/sanggusti/gsm8k-su
