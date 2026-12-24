# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8` es un adaptador LoRA de ajuste fino supervisado (SFT) con *rejection fine-tuning* (RFT) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` en Hugging Face. Forma parte de un estudio de *preference tuning* nativo (`s01c_language_medium`) orientado a evaluar cómo se transfiere el razonamiento aritmético entrenado en inglés hacia idiomas de bajos recursos de Indonesia.

El checkpoint se ha ajustado con 914 filas del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac`) durante 3 épocas con LoRA de rango 16 sobre todos los módulos lineales. La evaluación incluida en la model card cubre ocho condiciones (anclaje en inglés y evaluación *round-trip*) en inglés, indonesio, javanés, sundanés, minangkabau, banjar, banyumasan y buginés, con un total de 1319 ejemplos por condición.

El resultado es relevante para investigación reproducida y no como modelo de producción: el checkpoint es un artefacto de estudio con licencia MIT, diseñado para medir transferencia lingüística de capacidades matemáticas, con mejoras pequeñas pero sistemáticas sobre el modelo base (entre +1,1 y +4,9 puntos de exactitud según la condición).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`) |
| Parametros totales | Modelo base Qwen/Qwen3.5-2B (tamaño exacto de parámetros no disponible en la informacion proporcionada) |
| Parametros activos | No disponible (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (solo safetensors; podría cuantizarse a GGUF/AWQ/INT8, pero no se documenta) |
| Idiomas soportados | Inglés (entrenamiento); evaluación en inglés, indonesio, javanés, sundanés, minangkabau, banjar, banyumasan y buginés |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA sobre el modelo base) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia `qwen3_5_text`. Sobre ese base se ha aplicado un adaptador LoRA de rango 16 y `alpha` 32 sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y los módulos específicos de la atención de Qwen 3.5: `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`). Se ha entrenado con *rejection fine-tuning* sobre respuestas filtradas del dataset `sanggusti/gsm8k-en-rft`, lo que implica un proceso previo de generación y filtrado de trayectorias correctas antes del SFT.

Los hiperparámetros registrados son: `batch_size` 4, `learning_rate` 2e-4, `n_epochs` 3, `warmup_ratio` 0.03, `max_grad_norm` 1.0, `weight_decay` 0.0, `lora_dropout` 0.05 y planificador coseno con `scheduler_num_cycles` 0.5 y `min_lr_ratio` 0.0. `train_on_inputs` está activado. La evaluación se realizó con `temperature=0.0` y `max_tokens=2048`, usando el *scorer* `numeric_match_locale`. No se documenta en la información disponible si hubo RLHF o DPO adicionales sobre el SFT.

## Capacidades

- Generación de texto en inglés orientada a razonamiento aritmético de tipo GSM8K (problemas de matemáticas escolares).
- Transferencia cross-lingüe: el modelo mantiene capacidad de responder en indonesio, javanés, sundanés, minangkabau, banjar, banyumasan y buginés cuando se le plantean problemas en esos idiomas, con exactitudes entre 0,19 y 0,80 según el idioma y condición de evaluación.
- Evaluación *round-trip*, donde se mide la respuesta tras traducir pregunta y respuesta, con tasas más altas que el anclaje directo en todos los idiomas evaluados.
- Conversación multi-turno por herencia del modelo base (etiqueta `conversational`).
- No se documentan capacidades de *tool calling*, uso de agentes, visión, audio ni modo de razonamiento extendido. Tampoco se menciona soporte multilingüe general fuera de los idiomas evaluados.

## Casos de uso

- Estudio empírico de transferencia cross-lingüe: usar el checkpoint como condición de control frente al base Qwen3.5-2B para medir cuánto de la mejora en GSM8K en inglés se traslada a idiomas de bajos recursos de Indonesia. Es el uso principal previsto por el autor.
- Replicación metodológica de RFT-SFT con LoRA: el checkpoint está parametrizado y documentado (semilla 88, hiperparámetros completos, revisión de dataset) para poder reproducir la curva de aprendizaje con otras semillas o series (`s01c_language_medium`).
- Investigación sobre sesgos lingüísticos en razonamiento matemático: los resultados por condición (`en`, `en (pro1)`, `id`, `jv`, `su`, `min`, `ban`, `bjn` y variantes `rt`) permiten analizar cuán dependiente es el modelo del idioma de entrada.
- Evaluación de artefactos LoRA para pipelines de investigación: al ser un adaptador, puede cargarse junto al base para comparar comportamiento con y sin ajuste en los mismos *prompts*.
- Generación de respuestas de referencia en datasets GSM8K traducidos a idiomas de Indonesia: útil como generador de candidatos para construir nuevos conjuntos de entrenamiento en esos idiomas.
- Docencia y formación: ejemplo reproducible de entrenamiento LoRA con RFT sobre un modelo 2B, adecuado para talleres por el bajo coste computacional del base.

## Benchmarks y rendimiento

Evaluación con `numeric_match_locale`, temperatura 0.0, `max_tokens` 2048, n=1319 por condición, intervalos de Wilson al 95 %. *Delta* en puntos de exactitud respecto al base evaluado en el mismo *split*.

| Idioma / condicion | Accuracy | Base | Delta |
|---|---|---|---|
| Ingles (nativo) | 0,8036 [0,781; 0,824] | 0,7908 | +1,29 |
| Ingles pro1 (re-instantiation) | 0,7574 [0,734; 0,780] | 0,7460 | +1,14 |
| Indonesio (ancla en ingles) | 0,6801 [0,654; 0,705] | 0,6619 | +1,82 |
| Indonesio (round-trip) | 0,7354 [0,711; 0,759] | — | — |
| Javanes (ancla en ingles) | 0,2835 [0,260; 0,308] | 0,2350 | +4,85 |
| Javanes (round-trip) | 0,6785 [0,653; 0,703] | — | — |
| Sundanes (ancla en ingles) | 0,2737 [0,250; 0,298] | 0,2441 | +2,96 |
| Sundanes (round-trip) | 0,6785 [0,653; 0,703] | — | — |
| Minangkabau (ancla en ingles) | 0,2987 [0,275; 0,324] | 0,2775 | +2,12 |
| Minangkabau (round-trip) | 0,6391 [0,613; 0,665] | — | — |
| Banjar (ancla en ingles) | 0,1948 [0,174; 0,217] | 0,1827 | +1,21 |
| Banjar (round-trip) | 0,5625 [0,536; 0,589] | — | — |
| Banyumasan (ancla en ingles) | 0,3692 [0,344; 0,396] | 0,3450 | +2,43 |
| Banyumasan (round-trip) | 0,6467 [0,621; 0,672] | — | — |

No se publican resultados de MMLU, HumanEval ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Al tratarse de un LoRA sobre Qwen 3.5-2B, la inferencia requiere cargar el modelo base (unos ~4 GB en pesos BF16 para 2B parámetros) más el adaptador; el repo completo ocupa 3,9 GB, consistente con pesos en BF16 del base embebidos y, posiblemente, el adaptador incluido.
- GPU recomendadas: al no publicarse mediciones, cualquier GPU con ≥8 GB permitiría inferencia en BF16; GPU de 16-24 GB (RTX 4080/4090, L4, A10) sobran en BF16 y permiten lotes mayores. A100/H100 solo tienen sentido para entrenamiento o evaluación masiva.
- Cabe en GPU de consumo: sí, el checkpoint se ha entrenado con `batch_size` 4 y LoRA, lo que sugiere que un adaptador de esta familia puede manejarse en GPUs de 16 GB o menos; no se documenta de forma explícita.
- Opciones de despliegue: al ser un LoRA con librería `transformers`, puede servirse con `transformers` + PEFT y, previsiblemente, con vLLM o TGI tras fusionar el adaptador con el base. `llama.cpp`/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8 (este) | Base 2B (LoRA r=16) | No disponible | 0,8036 (n=1319) | MIT | Hugging Face, 79 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,7908 (mismo split) | No disponible | Hugging Face |
| Otras variantes del estudio (otras semillas / series `s01c_*`) | Base 2B (LoRA) | No disponible | No reportado en esta ficha | MIT (previsiblemente) | Hugging Face, no verificado |

No se han identificado en la información proporcionada otros modelos comparables fuera del propio base y la familia de checkpoints del estudio.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope". No está pensado para uso en producción.
- Exactitud muy baja en idiomas minoritarios en condiciones de anclaje en inglés (ban 0,19; jv 0,28; su 0,27; min 0,30), lo que indica que el modelo no es fiable en esos idiomas en la mayoría de los casos.
- Riesgo de alucinación en cadenas de razonamiento aritmético: al ser un modelo de 2B ajustado por RFT, puede producir pasos plausibles pero incorrectos sin marcadores de incertidumbre.
- Sesgos: no documentados en la información disponible; probablemente heredados del base Qwen3.5-2B y del corpus GSM8K (problemas escolares estadounidenses).
- Cobertura idiomática limitada: no se documenta soporte para otros idiomas fuera de inglés y los idiomas indonesios evaluados.
- Licencia MIT en el adaptador, pero su uso debe respetar también la licencia del modelo base `Qwen/Qwen3.5-2B`, no disponible en la información proporcionada.
- En el repositorio figuran las etiquetas `low-resource`, `indonesian-languages` y `preference-tuning`, pero la model card describe el método como RFT-SFT; conviene revisar los informes del estudio antes de clasificarlo como método de preferencias puro.
- El recuento de parámetros publicado en el Hub está marcado como "sin verificar"; no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluación en javanés: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluación en sundanés: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-ban
- Dataset de evaluación en banyumasan: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
