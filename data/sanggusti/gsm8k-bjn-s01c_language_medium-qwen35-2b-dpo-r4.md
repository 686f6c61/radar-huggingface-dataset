# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino con DPO (preferencia directa, variante sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste por preferencias nativo para lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en razonamiento aritmetico de nivel escolar (GSM8K) en banjar (`bjn`), una lengua regional de Indonesia, sin degradar de forma apreciable el rendimiento en ingles.

El checkpoint se entrena con LoRA (r=16, alpha=32, todos los modulos lineales) sobre 422 pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs`, con 3 epocas, longitud maxima de 3072 tokens y tasa de aprendizaje de 5e-6. La evaluacion reportada muestra una mejora de +3,87 puntos porcentuales en banjar (0,3836 frente a 0,3450 del base) y +1,14 puntos en ingles (0,8021 frente a 0,7908), con intervalos de Wilson al 95 %.

Su relevancia es metodologica mas que de producto: documenta de forma reproducible (pines de revision, hiperparametros, semilla, ledger de experimentos) como aplicar DPO a un modelo de 2B para una lengua de bajos recursos, y publica tanto la mejora como la regresion en ingles. No es un modelo listo para produccion general, sino un artefacto de investigacion con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`); ajuste fino con adaptadores LoRA fusionados en el checkpoint |
| Parametros totales | Modelo base `Qwen/Qwen3.5-2B` (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado como control de regresion; el resto, no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`, pipeline `text-generation`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante DPO con funcion de perdida sigmoide (`loss_types: ['sigmoid']`, `beta: 0.1`). El ajuste se realiza con LoRA de rango 16 (`lora_r: 16`, `lora_alpha: 32`, `lora_dropout: 0.05`) sobre todos los modulos lineales, con una lista explicita de modulos objetivo que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z`.

El entrenamiento usa `batch_size` efectivo de 16 (batch 4 x acumulacion de gradiente 4, `per_device_batch_size` 1), 3 epocas, learning rate 5e-6 con scheduler coseno (`scheduler_num_cycles: 0.5`), `warmup_ratio` 0.03, `weight_decay` 0.0, `max_grad_norm` 1.0 y `truncation_mode: keep_end`. Se entrena sobre las entradas (`train_on_inputs: True`). Los datos provienen de `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368cdfda4fadea303c982d21a5baa44e185`), con 422 filas y una cobertura de 0.422. La semilla es 44 y la configuracion de serie es `s01c_language_medium`.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, RLHF multietapa) en la informacion disponible; el metodo es DPO estandar con LoRA sobre un modelo base ya preentrenado.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) y en ingles, con etiquetas de chat (`conversational` en los tags).
- Razonamiento aritmetico de nivel escolar (GSM8K) en banjar, con una exactitud de 0,3836 en el split evaluado.
- Razonamiento aritmetico en ingles con exactitud de 0,8021, ligeramente superior al base.
- Capacidad de seguir el formato de respuesta esperado por el scorer `numeric_match_locale` (respuesta numerica final).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidades multilingues: solo banjar e ingles estan documentados; el resto de idiomas del modelo base no se evalua en esta ficha.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, pines de revision, hiperparametros completos) para medir el efecto de DPO sigmoide sobre un modelo de 2B en banjar.
- Evaluacion de regresion multilingue: al reportar simultaneamente la exactitud en banjar y en ingles, el modelo permite cuantificar el compromiso entre mejora en la lengua objetivo y degradacion en la lengua de control en experimentos de ajuste.
- Generacion de respuestas aritmeticas en banjar para prototipos educativos: con 0,3836 de exactitud en GSM8K-bjn, es util como linea base para sistemas de tutoria de matematicas en banjar antes de invertir en modelos mayores.
- Fine-tuning posterior con RLHF o DPO adicional: el checkpoint es un punto de partida ya alineado por preferencias que puede seguir ajustandose con LoRA sobre nuevos pares de preferencia sin partir del base.
- Estudio de tecnicas de cuantizacion y despliegue en hardware modesto: al ser un modelo de 2B en safetensors, permite medir el impacto de cuantizaciones en la exactitud aritmetica en banjar frente a ingles.
- Analisis de sesgos y calidad linguistica en banjar: el modelo permite auditar como un ajuste DPO sobre 422 pares afecta al registro, la cobertura lexica y la consistencia ortografica en una lengua de bajos recursos.
- Base para experimentos de truncacion y longitud de contexto: con `max_length` 3072 y `truncation_mode: keep_end`, sirve para estudiar como la longitud de las secuencias de entrenamiento afecta al razonamiento en problemas largos.

## Benchmarks y rendimiento

Los datos proceden de la evaluacion del autor con el scorer `numeric_match_locale` (metrica primaria), decodificacion con temperatura 0.0 y maximo de 2048 tokens. Los intervalos son de Wilson al 95 %; el delta es la diferencia en puntos de exactitud frente al modelo base evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoide nativo | 0,3836 [0,358; 0,410] | 1319 | 0,3450 | +3,87 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0,8021 [0,780; 0,823] | 1319 | 0,7908 | +1,14 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 3,9 GB, pero el recuento de parametros no esta verificado y no se infiere VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se publican variantes cuantizadas (GGUF, AWQ, GPTQ) que permitan estimar requisitos en GPUs de consumo.
- Opciones de despliegue: el modelo se publica en `transformers` (safetensors) con pipeline `text-generation` y tag `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa con alternativas de la misma categoria. El unico punto de referencia documentado es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora +3,87 puntos en banjar y +1,14 en ingles. Cualquier comparacion con otros modelos de 2B ajustados para lenguas de bajos recursos requeriria datos no disponibles.

| Modelo | Parametros | Contexto | Banjar (GSM8K) | Ingles (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4` | Base 2B (no verificado) | No disponible | 0,3836 | 0,8021 | MIT | Hugging Face (87 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | 0,3450 | 0,7908 | No disponible | Hugging Face |
| Otras alternativas de 2B para lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y un valor de LID (deteccion de idioma) por debajo del umbral de 0,90. La calidad linguistica en banjar puede ser irregular.
- Exactitud aritmetica en banjar limitada: 0,3836 sobre 1319 ejemplos, es decir, mas de la mitad de los problemas se responden incorrectamente. No es adecuado para uso en produccion sin verificacion humana.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni de tasas de alucinacion; al ser un modelo de 2B ajustado con preferencias, el riesgo es relevante en respuestas abiertas.
- Cobertura de datos reducida: solo 422 pares de preferencia y cobertura de 0.422 sobre el dataset de origen, lo que limita la generalizacion fuera de la distribucion de GSM8K-bjn.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion proporcionada.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat para produccion: es un artefacto de investigacion con 0 likes y 87 descargas; no hay garantias de soporte, mantenimiento ni evaluaciones independientes.
- Longitud de contexto: no se documenta la ventana nativa del modelo base; el entrenamiento se trunco a 3072 tokens, por lo que el rendimiento mas alla de esa longitud no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
