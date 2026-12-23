# sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1

## Resumen

`gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de *native preference tuning* denominado `s01c_language_medium`, en el que se aplica el metodo DiscOpop (una combinacion de DPO con perdida SFT sobre la respuesta elegida) para adaptar el modelo a razonamiento matematico en sundanes (`su`), un idioma de bajos recursos.

El modelo se entrena con el dataset `sanggusti/gsm8k-su-rft-pairs` (345 filas, revision fijada) y utiliza LoRA con rango 16 sobre todos los modulos lineales. Su relevancia es fundamentalmente de investigacion: sirve como artefacto reproducible para estudiar si el ajuste por preferencias nativo mejora el rendimiento en un idioma de bajos recursos sin degradar el ingles.

Los resultados publicados muestran que el checkpoint no supera al modelo base en ninguna de las dos evaluaciones (delta de -0,08 puntos en ingles y en sundanes), lo que sugiere que el ajuste tuvo un efecto practicamente nulo en la precision medida con `numeric_match_locale`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sundanes (`su`); el modelo base soporta multilingue, pero no se detalla |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con arquitectura de texto (`qwen3_5_text`). El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo que incluyen todas las proyecciones lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`).

El metodo de entrenamiento es DiscOpop, que combina una perdida DPO (beta 0,1) con una perdida SFT sobre la respuesta elegida, ambas con peso 1,0. Se entrena durante 3 epocas con learning rate 5e-6, scheduler coseno, warmup ratio 0,03, batch efectivo de 16 (batch 4 x acumulacion 4) y `max_length` de 3072 con truncacion `keep_end`. El dataset de entrenamiento es `sanggusti/gsm8k-su-rft-pairs`, con 345 filas y cobertura 0,345. La semilla es 11.

## Capacidades

- Generacion de texto conversacional en sundanes y, por herencia del modelo base, en otros idiomas.
- Razonamiento matematico orientado a problemas tipo GSM8K (el dataset de entrenamiento proviene de esa tarea).
- Ajuste por preferencias para alinear respuestas con pares elegidos/rechazados.
- Capacidad multilingue heredada de Qwen3.5-2B (no verificada en la model card).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre preference tuning en idiomas de bajos recursos: el checkpoint permite reproducir el estudio `s01c_language_medium` y comparar DiscOpop frente a DPO puro o SFT en sundanes.
- Evaluacion de regresion multilingue: al incluir evaluacion en ingles (`gsm8k-en`) y sundanes (`gsm8k-su`), sirve para medir si el ajuste en un idioma de bajos recursos degrada el rendimiento en ingles.
- Baseline para experimentos de LoRA: la configuracion concreta (r=16, alpha=32, todos los modulos lineales) es reutilizable como punto de partida en estudios similares.
- Analisis de metodos de alineacion: el checkpoint permite inspeccionar el efecto de la combinacion DPO + SFT sobre la distribucion de respuestas en tareas aritmeticas.
- Docencia y formacion: ejemplo practico de pipeline completo (dataset de pares, entrenamiento con TRL/transformers, evaluacion con scorer `numeric_match_locale`).
- Validacion de infraestructura de evaluacion: util para probar harness de evaluacion con intervalos de Wilson y comparacion contra modelo base fijado.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7900 [0,767; 0,811] | 1319 | 0,7908 | -0,08 |
| su | Sundanes nativo, checkpoint DiscOpop | 0,2434 [0,221; 0,267] | 1319 | 0,2441 | -0,08 |

Scorer: `numeric_match_locale`, temperatura 0,0, max tokens 2048. Intervalos de confianza Wilson al 95 %. El delta se expresa en puntos de precision respecto al modelo base fijado evaluado en el mismo split.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repo es de 3,9 GB, pero el recuento de parametros no esta verificado y no debe inferirse de ese dato.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y `endpoints_compatible` segun los tags; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (su) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1` | No disponible | No disponible | 0,2434 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | No disponible | No disponible | 0,2441 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al modelo base, con un delta de -0,08 puntos en ambas evaluaciones.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para el alcance.
- El checkpoint no mejora al modelo base en ninguna evaluacion publicada (delta de -0,08 puntos en `en` y `su`).
- Precision baja en sundanes (0,2434), lo que limita su uso en produccion para esa tarea.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto mas alla de `max_length` de entrenamiento (3072).
- Licencia MIT: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse.
- No hay informacion sobre cuantizaciones, formatos GGUF ni despliegue en entornos de produccion.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir del tamano del repo.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-su-s01c_language_medium-qwen35-2b-discopop-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-su-rft-pairs
- Dataset de evaluacion en sundanes: https://huggingface.co/datasets/sanggusti/gsm8k-su
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
