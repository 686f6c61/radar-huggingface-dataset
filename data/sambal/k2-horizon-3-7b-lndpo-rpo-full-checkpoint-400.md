# sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-400

## Resumen

K2-Horizon-3.7B-LNDPO-RPO (checkpoint 400) es un ajuste fino completo del modelo base IFM/K2-Horizon-3.7B, desarrollado por el Instituto de Modelos Fundacionales de la Universidad Mohamed bin Zayed de Inteligencia Artificial. El autor del ajuste es el usuario sambal, que lo ha especializado en interpretación de registros de pozo (well logs) mediante DPO con normalización por longitud y un término RPO de verosimilitud sobre las respuestas elegidas. El resultado es un modelo conversacional de dominio petrofísico, no un modelo de propósito general.

El interés de esta ficha radica en que documenta una receta de post-entrenamiento poco habitual: DPO con log-ratios normalizados por token (para evitar que la señal de preferencia se sature por longitud, dado que las respuestas elegidas son unas tres veces más largas que las rechazadas) combinado con un término NLL sobre las respuestas elegidas que impide que su probabilidad caiga mientras se empujan hacia abajo las rechazadas. El entrenamiento se hizo sobre 8.055 pares de preferencia derivados de registros de pozos del Mar del Norte.

El checkpoint publicado corresponde al paso 400 de un schedule de 503 pasos (aproximadamente 1,6 épocas, 12.800 pares). Los pesos son bf16 completos, sin adaptadores, y el modelo conserva sin modificar el código remoto, el tokenizador y la plantilla de chat del modelo base. No se han publicado resultados en benchmarks de tarea; solo métricas de preferencia sobre el conjunto de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2-Horizon (transformer decoder-only, código remoto `modeling_k2_horizon.py`); detalles internos no disponibles |
| Parametros totales | 5.058.255.360 (según safetensors); el nombre comercial indica 3.7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 para los pesos post-entrenados; Apache 2.0 para código, tokenizador y plantilla de chat (heredados del base) |
| Formato de pesos | safetensors (bf16), transformers con `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-3.7B (revisión `ea9a45d0`), un transformer decoder-only con código propio distribuido vía `trust_remote_code`. El ajuste fino es completo (no LoRA), en bf16, ejecutado con Megatron a través de ms-swift sobre 32 GPU A100-80GB con paralelismo tensorial 4 y paralelismo de datos 8. El objetivo combina DPO con pérdida sigmoide y beta 5, usando log-ratios normalizados por token, más un término RPO de NLL sobre las respuestas elegidas con peso 1.0.

Los datos provienen del dataset `sambal/welllog-dpo-pairs` (configuración `k2_horizon`): 8.055 pares de entrenamiento y 81 de validación, con secuencias de hasta 65.536 tokens. Los prompts se generaron con Petrophys a partir de pozos del Mar del Norte de la release GeoLink que no forman parte de WellLogBench. El schedule emplea lr 5e-7 con decaimiento coseno hasta 5e-8, 5% de warmup, batch global 32, Adam (0.9, 0.95) y weight decay 0.1. El entrenamiento se detuvo cerca del paso 425 de un schedule de 503 pasos (2 épocas); este checkpoint es el paso 400.

La innovación técnica destacable es la normalización por longitud de los log-ratios en DPO, que evita que el modelo aprenda a preferir respuestas simplemente por ser más largas, junto con el término RPO que mantiene la verosimilitud de las respuestas elegidas. En validación held-out (81 pares, log-probabilidad por token), las respuestas elegidas alcanzan -0,575 (base -0,759) y las rechazadas -3,525 (base -0,721), con una precisión de preferencia del 100%.

## Capacidades

- Generación de texto conversacional especializada en interpretación de registros de pozo y petrofísica.
- Razonamiento en modo "high": la plantilla de chat usa por defecto etiquetas think antes de la respuesta, con formato `reasoning_effort="high"`.
- Interpretación de litología y formaciones a partir de datos de well logs, según el dominio del dataset de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo de razonamiento con etiquetas think sugiere capacidad de cadena de pensamiento, pero no se detalla.
- Capacidades multilingües: no disponibles (el campo de idiomas no está relleno y la model card no las menciona).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Interpretación asistida de registros de pozo: el modelo puede recibir descripciones o series de medidas de well logs y generar interpretaciones litológicas y de tops de formación, aprovechando su ajuste sobre datos del Mar del Norte.
- Revisión de informes petrofísicos: dado su entrenamiento en pares de preferencia del dominio, es adecuado para reescribir o mejorar respuestas técnicas existentes en formato conversacional.
- Asistente de documentación técnica en geociencias: puede generar explicaciones de conceptos de petrofísica y estratigrafía en un contexto de chat multi-turno.
- Prototipado de pipelines de razonamiento con etiquetas think: sirve para experimentar con decodificación de razonamiento estructurado en dominios científicos, ya que el parser `k2_horizon` está integrado en vLLM.
- Generación de pares de preguntas y respuestas para aumento de datos: puede producir respuestas candidatas que luego se filtren con criterios de preferencia, dado que el modelo fue entrenado con ese objetivo.
- Evaluación comparativa de recetas de post-entrenamiento: al publicarse checkpoints en pasos 300 y 400, es útil como caso de estudio de DPO con normalización por longitud frente a DPO estándar.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia CC BY 4.0 de los pesos permite uso comercial con atribución, lo que facilita su integración en productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la información disponible. La model card indica explícitamente que este checkpoint no ha sido evaluado en un benchmark de tarea y que las cifras mostradas reflejan preferencia sobre pares held-out, no calidad de respuesta.

| Metrica (validacion, 81 pares) | Checkpoint 400 | Modelo base |
|---|---|---|
| Log-probabilidad por token, respuestas elegidas | -0,575 | -0,759 |
| Log-probabilidad por token, respuestas rechazadas | -3,525 | -0,721 |
| Precisión de preferencia | 100% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10,1 GB solo para pesos (5.058 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 12 y 16 GB para contextos moderados.
- Para contextos largos (hasta 65.536 tokens) la caché KV crece de forma significativa y puede requerir GPUs de 40-80 GB según configuración.
- GPU recomendadas: A100-80GB o H100 para servicio con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contextos moderados.
- Cabe en GPU de consumo con 24 GB; en GPUs de 16 GB puede requerir cuantización, aunque no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: vLLM con `--trust-remote-code --dtype bfloat16 --reasoning-parser k2_horizon` (comando documentado por el autor); transformers >= 5.13. No se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-400 | 5.058 M (safetensors) | hasta 65.536 en entrenamiento | Petrofísica / well logs | CC BY 4.0 (pesos) | Hugging Face, 119 descargas |
| sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-300 | no disponible | hasta 65.536 en entrenamiento | Petrofísica / well logs | CC BY 4.0 (pesos) | Hugging Face |
| sambal/k2-horizon-7b-lndpo-rpo-full-checkpoint-300 | no disponible | no disponible | Petrofísica / well logs | no disponible | Hugging Face |
| IFM/K2-Horizon-3.7B (base) | no disponible | no disponible | Propósito general | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tarea que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- No se han publicado evaluaciones en benchmarks de tarea; las métricas de preferencia no garantizan calidad de respuesta ni corrección técnica.
- Riesgo de alucinación en interpretaciones geológicas: el modelo puede generar tops de formación o litologías plausibles pero incorrectas, especialmente fuera del dominio del Mar del Norte.
- El ajuste se realizó sobre un dataset pequeño (8.055 pares) y de un dominio muy específico; el rendimiento fuera de la petrofísica puede degradarse respecto al modelo base.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe correcto.
- El modelo requiere `trust_remote_code` y código propio de K2-Horizon; esto implica ejecutar código no auditado por el usuario y complica el despliegue en entornos restringidos.
- La licencia CC BY 4.0 de los pesos exige atribución; el código, tokenizador y plantilla de chat permanecen bajo Apache 2.0 y deben cumplir esa licencia por separado.
- Los datos de entrenamiento derivan de fuentes con licencia NLOD 2.0 (GEOLINK y Dirección Noruega de Petróleo); el autor declara que ninguna de estas entidades respalda el modelo ni sus interpretaciones.
- El entrenamiento se detuvo antes de completar el schedule (paso 400 de 503), por lo que el checkpoint no representa el punto final de convergencia previsto.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-400
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Checkpoint 300 del mismo run: https://huggingface.co/sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-300
- Receta equivalente en 7B: https://huggingface.co/sambal/k2-horizon-7b-lndpo-rpo-full-checkpoint-300
- Dataset de preferencias: https://huggingface.co/datasets/sambal/welllog-dpo-pairs
- Benchmark WellLogBench: https://huggingface.co/datasets/sambal/WellLogBench
- Petrophys: https://welllogbench.com/petrophys/
- GEOLINK: https://www.geolink-s2.com/
- Repositorio MalenoV: https://github.com/bolgebrygg/MalenoV
- Licencia NLOD 2.0: https://data.norge.no/nlod/en/2.0
- Paper de imputación en well logs (Gama et al., 2025): https://doi.org/10.1016/j.cageo.2024.105789
- Datasets procesados (Zenodo): https://doi.org/10.5281/zenodo.10987946
- FactPages (Dirección Noruega de Petróleo): https://factpages.sodir.no/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
