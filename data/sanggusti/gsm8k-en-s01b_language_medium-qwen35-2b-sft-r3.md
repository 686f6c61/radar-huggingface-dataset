# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

`sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3` es un checkpoint de ajuste fino (SFT mediante LoRA) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de *native preference tuning* centrado en tareas aritmeticas multilingues de bajo recurso. El modelo se entrena sobre una version refinada del conjunto GSM8K en ingles (`sanggusti/gsm8k-en-rft`, 914 filas) con el objetivo de medir transferencia y degradacion entre idiomas cuando el ajuste se realiza unicamente en ingles.

Se trata de un artefacto de investigacion, no de un modelo generalista de produccion: su interes radica en que permite evaluar como un ajuste ligero sobre un modelo base pequeno afecta al rendimiento en GSM8K en ingles y a su anclaje en indonesio, javanes, minangkabau y sundanés. La licencia es MIT y los pesos se distribuyen en formato safetensors con arquitectura `qwen3_5_text` (transformers).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`qwen3_5_text`, familia Qwen3.5) |
| Parametros totales | No disponible (heredados de `Qwen/Qwen3.5-2B`; el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) segun la model card; evaluado tambien en indonesio (`id`), javanes (`jv`), minangkabau (`min`) y sundanés (`su`) como anclas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino supervisado con LoRA sobre todas las capas lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`). Los hiperparametros registrados son `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `learning_rate=2e-4`, `batch_size=4`, 3 epocas, scheduler coseno con `warmup_ratio=0.03`, `max_grad_norm=1.0` y `train_on_inputs=True`. El conjunto de entrenamiento es `sanggusti/gsm8k-en-rft` (revision `5c8d0bac`), con 914 filas y cobertura 0.914, y semilla 33.

La evaluacion se realiza con el scorer `numeric_match_locale`, decodificacion greedy (`temperature=0.0`) y hasta 2048 tokens generados, con intervalos de confianza Wilson al 95%. El modelo se enmarca en la serie `s01b_language_medium` del estudio, cuya configuracion, pines de datos y ledger de experimentos se referencian en la model card.

## Capacidades

- Generacion de texto conversacional en ingles orientada a resolucion de problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos en ingles (la tarea objetivo del ajuste).
- Capacidad multilingue residual: se evalua en indonesio, javanes, minangkabau y sundanés como anclas de transferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso generico: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre transferencia multilingue: usar el checkpoint para medir como un SFT en ingles sobre GSM8K afecta al rendimiento en indonesio, javanes, minangkabau y sundanés comparando contra `Qwen/Qwen3.5-2B` con los splits `rt` y anclas.
- Estudio de preferencia nativa: reproducir la serie `s01b_language_medium` con la misma configuracion y semillas para analizar efectos del ajuste LoRA en modelos pequenos de 2B.
- Evaluacion de sobreajuste por idioma: comparar la accuracy nativa en ingles (0.7862) frente a la del base (0.7908) para documentar si el ajuste introduce deriva negativa.
- Punto de partida para experimentos LoRA adicionales: el checkpoint sirve como base para aplicar un segundo adaptador sobre otros datasets multilingues de matematicas.
- Analisis de decodificacion determinista: el protocolo greedy con `max_tokens=2048` sirve como referencia reproducible para comparar variantes de prompt o scorers.
- Pruebas de regresion de pipelines de evaluacion: validar el scorer `numeric_match_locale` y los splits versionados (`gsm8k-en@675872dd`, `gsm8k-en-pro1@aea87643`, etc.) en un entorno controlado.

## Benchmarks y rendimiento

Resultados reportados en la model card (scorer `numeric_match_locale`, temperatura 0.0, 2048 tokens, intervalos Wilson 95%, n=1319):

| Evaluacion | Condicion | Accuracy | Base | Delta | Datos |
|---|---|---|---|---|---|
| en | nativa (entrenamiento y evaluacion en ingles) | 0.7862 [0.763, 0.807] | 0.7908 | -0.45 | `sanggusti/gsm8k-en@675872dd` |
| en (pro1) | nativa sobre reinstanciacion pro1 | 0.7475 [0.723, 0.770] | 0.7460 | +0.15 | `sanggusti/gsm8k-en-pro1@aea87643` |
| id | ancla inglesa (entrenado en en) | 0.7036 [0.678, 0.728] | 0.6619 | +4.17 | `sanggusti/gsm8k-id@4123fdb5` |
| id (rt) | split round-trip | 0.7415 [0.717, 0.764] | no disponible | no disponible | `sanggusti/gsm8k-id-rt@8f456925` |
| jv | ancla inglesa | 0.2866 [0.263, 0.312] | 0.2350 | +5.16 | `sanggusti/gsm8k-jv@2b92d78b` |
| jv (rt) | split round-trip | 0.6740 [0.648, 0.699] | no disponible | no disponible | `sanggusti/gsm8k-jv-rt@7412f485` |
| min | ancla inglesa | 0.3063 [0.282, 0.332] | 0.2775 | +2.88 | `sanggusti/gsm8k-min@d468efb6` |
| min (rt) | split round-trip | 0.6649 [0.639, 0.690] | no disponible | no disponible | `sanggusti/gsm8k-min-rt@32a21140` |
| su | ancla inglesa | 0.2851 [0.261, 0.310] | 0.2441 | +4.09 | `sanggusti/gsm8k-su@f1708e79` |
| su (rt) | split round-trip | 0.6854 [0.660, 0.710] | no disponible | no disponible | `sanggusti/gsm8k-su-rt@83cd9ad4` |

El modelo no supera al base en la condicion nativa en ingles pero mejora ligeramente en las anclas de idiomas de bajo recurso, lo que es coherente con el objetivo del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. El repo ocupa 3.9 GB, pero el recuento de parametros no esta verificado y los pesos pueden incluir el adaptador LoRA mas el base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU consumer: no confirmado; dado que el base es un modelo de 2B, es esperable que quepa en GPUs con 8-16 GB en cuantizacion, pero no hay dato oficial.
- Opciones de despliegue: `transformers` (libreria declarada) y `endpoints_compatible`; vLLM, llama.cpp u Ollama no estan confirmados.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3` | no verificado (base 2B) | no disponible | 0.7862 (n=1319) | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | no disponible | no disponible | 0.7908 (n=1319) | no disponible en esta ficha | Hugging Face |
| `sanggusti/gsm8k-en-pro1` (variante pro1 del mismo autor) | no disponible | no disponible | 0.7475 (n=1319) | MIT (segun el repo) | Hugging Face |
| Otros modelos de la serie `s01b_language_medium` | no disponible | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- Es un artefacto de investigacion; la model card remite a los informes del estudio para conocer su alcance real.
- La evaluacion se ha realizado exclusivamente con GSM8K en sus variantes y splits del estudio; no hay evidencia de rendimiento en otras tareas.
- El rendimiento en idiomas de bajo recurso (javanes, minangkabau, sundanés) en el split nativo es bajo (0.28-0.31), por lo que no es adecuado como modelo principal para esas lenguas.
- La delta frente al base en la condicion nativa en ingles es ligeramente negativa (-0.45 puntos), lo que indica que el ajuste no mejora la tarea objetivo en el mismo idioma.
- No hay informacion sobre sesgos, toxicidad, riesgos de alucinacion ni longitud de contexto.
- La licencia es MIT, por lo que el uso comercial no esta restringido por la licencia del modelo, pero debe comprobarse la licencia del modelo base `Qwen/Qwen3.5-2B` antes de reutilizarlo.
- El repo incluye posiblemente el adaptador LoRA; hay que verificar como cargar el modelo (base + adaptador o fusionado) antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft (revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`)
- Splits de evaluacion: `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-en-pro1@aea87643`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-id-rt@8f456925`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-jv-rt@7412f485`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-min-rt@32a21140`, `sanggusti/gsm8k-su@f1708e79`, `sanggusti/gsm8k-su-rt@83cd9ad4`
- Configuracion de la serie: `configs/series/s01b_language_medium.yaml` (referenciado en la model card)
- Ledger del estudio: `docs/experiments.md`, seccion 3 (referenciado en la model card)
