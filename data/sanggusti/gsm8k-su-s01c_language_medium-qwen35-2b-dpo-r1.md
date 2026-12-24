# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino por preferencias en lenguas de bajos recursos, en concreto para el idioma `su` (sundanes), y se centra en tareas de razonamiento aritmetico del conjunto GSM8K traducido y adaptado a ese idioma.

El modelo se entrenó con LoRA sobre el modelo base, usando el dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas, revision fijada) y una configuracion de DPO con `beta=0.1`, `lora_r=16`, `lora_alpha=32` y `max_length=3072`. Su relevancia es fundamentalmente de investigacion: documenta el efecto de aplicar DPO especificamente en el idioma objetivo sobre un modelo de ~2 mil millones de parametros, mostrando una mejora de +5,61 puntos de exactitud en `su` respecto al modelo base, sin degradar el rendimiento en ingles (de hecho, +2,81 puntos en la evaluacion de regresion en ingles).

Es un artefacto de investigacion con licencia MIT, orientado a reproducir experimentos de alineacion multilingue en contextos de bajos recursos, no a un despliegue de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el checkpoint es un adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base es `Qwen/Qwen3.5-2B`, ~2B; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible como contexto nativo del modelo; la longitud maxima de entrenamiento fue 3072 tokens (`max_length`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `su` (sundanes) como idioma objetivo; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de tipo texto (`qwen3_5_text`), y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` (modulos lineales de atencion y de las proyecciones internas del bloque). El ajuste se realiza con DPO y funcion de perdida `sigmoid`, con `beta=0.1`, `learning_rate=5e-06`, `batch_size=4`, `gradient_accumulation_steps=4`, `per_device_batch_size=1`, `n_epochs=3`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `truncation_mode=keep_end` y `train_on_inputs=True`. La semilla es 11 y la configuracion de la serie es `s01c_language_medium`.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-su-rft-pairs` en la revision `3dd765e0105497c49c4352713cac1dffc24f576e`, con 345 filas y una cobertura de 0,345. La evaluacion se realiza con el scorer `numeric_match_locale` (metrica primaria), decodificacion con temperatura 0,0 y un maximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 %. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en el idioma `su` (sundanes) y en ingles.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K, con respuesta numerica evaluada mediante `numeric_match_locale`.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en el idioma objetivo frente al modelo base.
- Capacidad de regresion en ingles: el checkpoint mantiene y mejora ligeramente el rendimiento en ingles respecto al base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base Qwen3.5 puede tener capacidades adicionales, pero no se documentan para este checkpoint.
- Capacidades multilingues: limitadas al par `su`/`en` segun la evaluacion publicada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el modelo es de texto (`qwen3_5_text`).

## Casos de uso

- Investigacion en alineacion multilingue de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para estudiar el efecto de DPO con perdida sigmoid sobre un modelo de ~2B en sundanes, con hiperparametros y revisiones de dataset documentados.
- Evaluacion de razonamiento aritmetico en sundanes: permite medir la exactitud numerica del modelo en GSM8K-su con el scorer `numeric_match_locale` y comparar frente al modelo base (0,3002 frente a 0,2441 en exactitud).
- Estudio de regresion entre idiomas: util para analizar si el ajuste en `su` degrada el rendimiento en ingles; los datos publicados muestran una mejora de +2,81 puntos en `en`, lo que lo hace adecuado para experimentos de transferencia y olvido catastrofico.
- Generacion de respuestas conversacionales en sundanes: el modelo puede usarse para producir respuestas en `su` en entornos de investigacion, con la cautela de que la exactitud en tareas aritmeticas es del 30 %.
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre `Qwen/Qwen3.5-2B` con licencia MIT, puede servir como base para experimentos adicionales de DPO, SFT o RLHF en lenguas indonesias.
- Analisis de hiperparametros de DPO: la configuracion completa (beta, LoRA, scheduler, truncation_mode) permite reproducir y variar condiciones en estudios comparativos de alineacion.
- Validacion de pipelines de evaluacion: el checkpoint y sus exports de evaluacion (`logs/<series>/<benchmark>/<lang>/<condition>/`) son utiles para probar infraestructura de evaluacion multilingual con intervalos de Wilson.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8188 [0,797; 0,839] | 1319 | 0,7908 | +2,81 | `sanggusti/gsm8k-en@675872dd` |
| su | Checkpoint DPO-sigmoid nativo | 0,3002 [0,276; 0,326] | 1319 | 0,2441 | +5,61 | `sanggusti/gsm8k-su@f1708e79` |

Scorer `numeric_match_locale`, temperatura 0,0, maximo 2048 tokens, intervalos de Wilson al 95 %. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es `Qwen/Qwen3.5-2B` (~2B parametros) y el repositorio ocupa 3,9 GB; el checkpoint es un adaptador LoRA, por lo que en inferencia se carga el modelo base mas el adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por tamano del modelo base (~2B) es plausible en GPU de consumo con cuantizacion, pero no hay datos publicados en la ficha.
- Opciones de despliegue: `transformers` (libreria declarada) y `endpoints_compatible` (tag del repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1` | Base ~2B (Qwen3.5-2B) + LoRA | No disponible (entrenamiento hasta 3072) | GSM8K-su: 0,3002; GSM8K-en: 0,8188 | MIT | Hugging Face, 125 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | ~2B | No disponible | GSM8K-su: 0,2441; GSM8K-en: 0,7908 | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base ~2B + LoRA | No disponible | No disponible | MIT (segun la serie) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- Exactitud baja en el idioma objetivo: 0,3002 en GSM8K-su, lo que implica que aproximadamente el 70 % de las respuestas aritmeticas evaluadas no coinciden numericamente con la referencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de ~2B ajustado con DPO sobre 345 filas, el riesgo en dominios fuera de GSM8K no esta caracterizado.
- Limitaciones de contexto e idioma: el entrenamiento uso `max_length=3072`; el soporte multilingue documentado se limita a `su` y `en`.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y conservacion del aviso de copyright; no obstante, el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el dataset de entrenamiento tiene solo 345 filas (cobertura 0,345) y una unica semilla (seed 11); no hay datos de latencia, throughput ni cuantizacion publicados; no se recomienda su uso en produccion sin evaluacion adicional.
- El recuento de parametros del checkpoint no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: `sanggusti/gsm8k-su-rft-pairs` (revision `3dd765e0105497c49c4352713cac1dffc24f576e`)
- Datos de evaluacion en ingles: `sanggusti/gsm8k-en@675872dd`
- Datos de evaluacion en sundanes: `sanggusti/gsm8k-su@f1708e79`
- Configuracion de la serie: `configs/series/s01c_language_medium.yaml`
- Pins de revisiones de datos: `data/dataset_revisions.json`
- Exports de evaluacion: `logs/<series>/<benchmark>/<lang>/<condition>/`
- Registro del estudio: `docs/experiments.md`, seccion 3
