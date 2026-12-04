# sambal/k2-horizon-3.7b-grpo-checkpoint-320

## Resumen

WellLogLLM-3.7B es un modelo de lenguaje especializado en la interpretación de registros de pozo (well logs) para petrofísica, desarrollado por el autor sambal a partir de K2-Horizon-3.7B del Institute of Foundation Models (MBZUAI). El modelo que nos ocupa es el checkpoint del paso global 320 de un entrenamiento GRPO, construido sobre una cadena de post-entrenamiento que parte del modelo base y pasa por DPO con normalización de longitud más RPO. Su propósito es responder preguntas técnicas sobre interpretación de formaciones geológicas a partir de datos de pozo, una tarea de dominio muy específico donde los modelos generalistas rinden mal.

La relevancia del modelo radica en su enfoque de alineamiento por recompensa con juez LLM sobre un corpus curado de 2.815 prompts de petrofísica, lo que eleva la puntuación ponderada del benchmark propio de 54,1 (base) a 63,9 (este checkpoint). Aunque la nomenclatura del repositorio indica "3.7b", los pesos en safetensors suman 5.058.255.360 parámetros reales, un dato a tener en cuenta para el dimensionamiento de hardware.

La arquitectura es un transformer causal con código de modelado propio (`K2HorizonForCausalLM`) que requiere `trust_remote_code=True`, pesos en BF16 distribuidos en cinco shards de safetensors y una ventana de contexto que el autor ejemplifica con `--max-model-len 65536` en vLLM. La licencia de los pesos post-entrenados es CC BY 4.0, mientras que el código, tokenizer y plantilla de chat heredan Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, clase `K2HorizonForCausalLM` (código propio, requiere `trust_remote_code=True`) |
| Parametros totales | 5.058.255.360 (según safetensors; el nombre comercial indica 3.7b) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en `sambal/WellLogLLM-3.7B-GGUF` (niveles no especificados) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el dominio es técnico en inglés) |
| Licencia | CC BY 4.0 para los pesos post-entrenados; Apache 2.0 para código, tokenizer y plantilla de chat |
| Formato de pesos | safetensors (5 shards, BF16), más GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un transformer causal con implementación propia incluida en el repositorio (`modeling_k2_horizon.py`, `configuration_k2_horizon.py`), heredada sin modificar de K2-Horizon-3.7B de IFM/MBZUAI. Los pesos se publican en BF16, convertidos desde el checkpoint fusionado con pesos maestros en FP32, repartidos en cinco shards de safetensors. No es un adaptador LoRA: son pesos completos con configuración, tokenizer y plantilla de chat incluidos.

La cadena de post-entrenamiento es explícita: K2-Horizon-3.7B → DPO con normalización de longitud más RPO (checkpoint 400) → GRPO (este checkpoint, paso 320). El entrenamiento GRPO usó pesos maestros en FP32, 16 prompts por paso con 8 rollouts cada uno (temperatura 1,0, top-p 1,0, respuesta máxima de 10.240 tokens), tasa de aprendizaje 2,4e-6 y una recompensa basada en un juez LLM que puntúa cada rollout contra una respuesta de referencia. El corpus consta de 2.815 prompts de interpretación de registros de pozo (preguntas de formación única, multi-pozo y entre formaciones), con un calendario de 2 épocas (350 pasos); este checkpoint se seleccionó en el paso 320 mediante evaluación en un conjunto reservado.

## Capacidades

- Generación de texto conversacional orientada a interpretación de registros de pozo y petrofísica.
- Razonamiento técnico sobre datos de pozo: preguntas de formación única, comparaciones multi-pozo y correlaciones entre formaciones.
- Modo de razonamiento con etiquetas think, soportado por el parser `--reasoning-parser k2_horizon` de vLLM.
- Integración con PetroHarness, el arnés agéntico para el que fue entrenado el modelo (interfaz UI y conexión del modelo).
- Soporte de tool calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible; el dominio y los datos son en inglés técnico.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Interpretación de formaciones individuales: dado un conjunto de curvas (gamma ray, resistividad, densidad, porosidad), el modelo responde preguntas sobre litología y límites de formación, tarea para la que fue entrenado con 347 preguntas de este tipo en su benchmark.
- Correlación multi-pozo: con contexto de hasta 65.536 tokens puede recibir datos de varios pozos y responder preguntas comparativas; el benchmark reporta W=66,0 en esta categoría.
- Correlación entre formaciones: análisis estratigráfico cruzando horizontes de distintos pozos, con W=63,7 en la evaluación del autor.
- Asistente dentro de PetroHarness: despliegue como agente conversacional en el arnés `petroharness --launch-ui`, donde el modelo fue entrenado para operar y puede encadenar consultas sobre datos cargados.
- Documentación técnica asistida: generación de informes de interpretación con estilo consistente (la métrica Style es la más baja, 55,6, por lo que requiere revisión humana).
- Despliegue en local sin GPU: mediante el GGUF en Ollama o llama.cpp, útil para geocientíficos en portátiles o Mac con Metal.
- Servicio de inferencia en producción: con vLLM 0.30 o superior en Linux con GPU NVIDIA, usando `--max-model-len 65536` y el parser de razonamiento k2_horizon.

## Benchmarks y rendimiento

Benchmark propio de interpretación de registros de pozo (1.075 preguntas: 347 de formación única, 424 multi-pozo, 304 entre formaciones), puntuado por juez LLM contra respuestas de referencia expertas (escala 0-100; W = 0,4·RA + 0,2·Trust + 0,2·Style + 0,2·RQ):

| Modelo | RA | Trust | Style | RQ | W |
|---|---|---|---|---|---|
| K2-Horizon-3.7B (base) | 49,1 | 58,8 | 52,4 | 61,1 | 54,1 |
| + DPO (checkpoint 400) | 52,4 | 59,8 | 62,9 | 67,1 | 58,9 |
| + GRPO (este modelo, checkpoint 320) | 63,8 | 65,0 | 55,6 | 71,3 | 63,9 |

Desglose por tipo de pregunta (W): formación única 61,6; multi-pozo 66,0; entre formaciones 63,7. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,1 GB solo para pesos (tamaño del repo), más overhead de activaciones y caché KV; con contexto de 65.536 tokens el consumo crece de forma significativa.
- GPU recomendadas para BF16 con contexto largo: A100 40/80 GB, H100, L40S; para contexto corto, RTX 4090 (24 GB) es suficiente para los pesos.
- GPU de consumo: sí cabe en RTX 3090/4090 (24 GB) en BF16 con contexto moderado; en GPUs de 8-16 GB conviene usar el GGUF cuantizado.
- Despliegue: vLLM 0.30 o superior (Linux, NVIDIA) con `--trust-remote-code`, `--reasoning-parser k2_horizon` y `--chat-template-content-format string`; GGUF para Ollama y llama.cpp, incluido Metal en Mac; transformers con `trust_remote_code=True` y `torch_dtype="bfloat16"`.
- Arnés específico: PetroHarness (`pip install petroharness`, `petroharness --launch-ui`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark de dominio (W) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WellLogLLM-3.7B (GRPO ckpt 320) | 5,06 B | 65.536 | 63,9 | CC BY 4.0 (pesos) | Hugging Face + GGUF |
| K2-Horizon-3.7B (base) | no disponible | no disponible | 54,1 | Apache 2.0 | Hugging Face (IFM) |
| K2-Horizon-3.7B + DPO (ckpt 400) | no disponible | no disponible | 58,9 | CC BY 4.0 | Hugging Face (sambal) |

No se dispone de comparación con otros modelos especializados en petrofísica en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está post-entrenado exclusivamente para interpretación de registros de pozo; su rendimiento en tareas generales puede degradarse respecto al base.
- Riesgo de alucinación en interpretaciones geológicas: la métrica Trust es 65,0 sobre 100, lo que indica margen de error relevante en producción.
- La métrica Style (55,6) es la más baja y empeoró respecto al checkpoint DPO (62,9); los textos generados pueden requerir edición.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de modelado del repositorio; auditar antes de desplegar en entornos sensibles.
- Idiomas soportados no declarados; el entrenamiento y los datos son en inglés técnico.
- Licencia CC BY 4.0 en los pesos: permite uso comercial con atribución; el código, tokenizer y plantilla de chat quedan bajo Apache 2.0 con aviso de copyright de K2-Horizon.
- Los datos de entrenamiento derivan de registros del Mar del Norte bajo NLOD 2.0 y del benchmark de Gama et al. (CC BY 4.0); GEOLINK y la Norwegian Offshore Directorate no respaldan el modelo ni sus interpretaciones.
- El nombre "3.7b" no coincide con los 5,06 mil millones de parámetros reales; dimensionar hardware según el dato de safetensors.
- No hay datos publicados de benchmarks estándar ni de latencia/throughput.
- La búsqueda web devolvió únicamente resultados sobre la salsa sambal, sin relación con el modelo; no se han podido verificar enlaces externos adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sambal/k2-horizon-3.7b-grpo-checkpoint-320
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Checkpoint DPO intermedio: https://huggingface.co/sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-400
- GGUF: https://huggingface.co/sambal/WellLogLLM-3.7B-GGUF
- PetroHarness: https://welllogbench.com/petroharness/
- Documentación de instalación de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Petrophys: https://welllogbench.com/petrophys/
- Dataset WellLogBench: https://huggingface.co/datasets/sambal/WellLogBench
- GEOLINK: https://www.geolink-s2.com/
- Repositorio MalenoV: https://github.com/bolgebrygg/MalenoV
- Licencia NLOD 2.0: https://data.norge.no/nlod/en/2.0
- Benchmark de imputación de Gama et al. (paper): https://doi.org/10.1016/j.cageo.2024.105789
- Datasets procesados (Zenodo): https://doi.org/10.5281/zenodo.10987946
- FactPages (Norwegian Offshore Directorate): https://factpages.sodir.no/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
