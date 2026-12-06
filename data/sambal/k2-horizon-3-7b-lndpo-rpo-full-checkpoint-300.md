# sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-300

## Resumen

K2-Horizon-3.7B LNDPO-RPO (checkpoint 300) es un ajuste fino completo del modelo base IFM/K2-Horizon-3.7B, desarrollado por el Institute of Foundation Models de la Universidad Mohamed bin Zayed de Inteligencia Artificial y post-entrenado por el usuario sambal sobre datos de preferencia de interpretación de registros de pozo (well logs) en petrofísica. El modelo parte de una arquitectura transformer con soporte de razonamiento explícito mediante etiquetas think, y ha sido afinado con DPO de ratios logarítmicos normalizados por longitud más un término NLL (RPO) sobre las respuestas elegidas. El resultado es un modelo especializado en conversación técnica del dominio petrológico, no un modelo de propósito general.

La relevancia de esta ficha radica en que documenta un caso de post-entrenamiento de dominio muy concreto: preferencias construidas a partir de registros de pozo del Mar del Norte (GEOLINK/MalenoV) y picks estratigráficos de la Norwegian Offshore Directorate, con 8.055 pares de entrenamiento de hasta 65.536 tokens. El checkpoint publicado corresponde al paso 300 de un schedule de 503 pasos, con pesos completos en bf16, sin adaptadores.

Conviene subrayar que el autor declara explícitamente que las métricas publicadas miden preferencia sobre pares retenidos, no calidad de respuesta, y que el checkpoint no ha sido evaluado todavía en un benchmark de tarea. Aunque la etiqueta del repositorio indica "3.7b", el recuento real de parámetros en safetensors es de 5.058.255.360.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (K2-Horizon, código remoto `modeling_k2_horizon.py`) |
| Parametros totales | 5.058.255.360 (según safetensors); etiquetado comercial como 3.7B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en entrenamiento; contexto máximo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 para los pesos post-entrenados; Apache 2.0 para código, tokenizer y plantilla de chat |
| Formato de pesos | safetensors (bf16, modelo completo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only que hereda íntegramente la arquitectura, el tokenizer y la plantilla de chat de K2-Horizon-3.7B; el autor no modifica el código (`modeling_k2_horizon.py`, `configuration_k2_horizon.py`), que permanece bajo Apache 2.0. El post-entrenamiento se realizó con fine-tuning completo en bf16 mediante Megatron a través de ms-swift, sobre 32 GPU A100-80GB con tensor parallel 4 y data parallel 8. El objetivo combina DPO con ratios logarítmicos normalizados por token (media por token), pérdida sigmoide y beta 5, más un término RPO de NLL sobre las respuestas elegidas con peso 1.0.

Los datos provienen del dataset `sambal/welllog-dpo-pairs`, configuración `k2_horizon`: 8.055 pares de entrenamiento y 81 de validación, con secuencias de hasta 65.536 tokens. Los prompts se construyeron con Petrophys a partir de pozos del Mar del Norte de la release GeoLink no incluidos en WellLogBench. El schedule emplea lr 5e-7 con coseno hasta 5e-8, 5% de warmup, batch global 32, Adam (0.9, 0.95) y weight decay 0.1, sobre 503 pasos planificados y detenido cerca del paso 425. Este checkpoint corresponde al paso 300 (9.600 pares, ~1,2 épocas). La normalización por longitud evita que la señal de preferencia se sature por longitud (las respuestas elegidas son ~3 veces más largas que las rechazadas) y el término RPO impide que caiga la verosimilitud de las respuestas elegidas mientras se empujan hacia abajo las rechazadas. El formato de entrenamiento usa `reasoning_effort="high"` con etiquetas think antes de la respuesta, que es el valor por defecto de la plantilla.

## Capacidades

- Generación de texto conversacional orientada a interpretación de registros de pozo y petrofísica.
- Razonamiento explícito en modo "high" mediante etiquetas think previas a la respuesta (parser `k2_horizon` en vLLM).
- Conversación multi-turno con contexto largo (hasta 65.536 tokens en entrenamiento).
- Capacidad de seguir la plantilla de chat y el tokenizer originales de K2-Horizon sin cambios.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente; el modo de razonamiento think es el único indicio.
- Capacidades multilingües: no disponibles; el autor no documenta idiomas.
- Vision o audio: no disponible.

## Casos de uso

- Interpretación asistida de registros de pozo: el modelo puede recibir series de medidas (gamma ray, resistividad, densidad, porosidad) en formato textual y proponer interpretaciones litológicas o de tops, aprovechando que fue afinado sobre pares de preferencia construidos con Petrophys a partir de pozos del Mar del Norte.
- Asistente de petrofísica en conversación: útil para resolver dudas técnicas multi-turno sobre nomenclatura de curvas, unidades y criterios de interpretación, con la ventaja de un contexto de hasta 65.536 tokens que permite arrastrar varios intervalos de pozo en la misma sesión.
- Generación de informes técnicos de pozo: el modelo puede redactar descripciones de intervalos y justificar picks estratigráficos a partir de los datos de entrada, con razonamiento previo en etiquetas think que hace auditable el proceso.
- Pre-etiquetado para revisión experta: en un flujo humano-en-el-bucle, el modelo propone tops o litologías que un geólogo valida, reduciendo el tiempo de interpretación manual en conjuntos grandes de pozos.
- Formación y docencia: como tutor conversacional que explica la lógica de interpretación de registros, apoyándose en el modo de razonamiento para desglosar el razonamiento paso a paso.
- Base para experimentos de alineamiento de dominio: el checkpoint sirve como punto de partida reproducible (receta LNDPO+RPO documentada) para investigadores que quieran replicar el post-entrenamiento sobre otros dominios científicos con datos de preferencia.
- Integración en pipelines de datos de subsuelo: desplegado con vLLM y `--trust-remote-code`, puede exponerse como servicio interno para consultas sobre registros dentro de una plataforma de datos de exploración.

## Benchmarks y rendimiento

El autor solo publica métricas de preferencia sobre el conjunto de validación retenido (81 pares, log-probabilidad por token), no resultados de benchmarks de tarea:

| Metrica (validacion, 81 pares) | Checkpoint 300 | Modelo base |
|---|---|---|
| Log-prob por token, respuestas elegidas | -0.582 | -0.759 |
| Log-prob por token, respuestas rechazadas | -3.450 | -0.721 |
| Precision de preferencia | 100% | no disponible |

El propio autor advierte que estas cifras muestran preferencia sobre pares retenidos, no calidad de respuesta, y que el checkpoint no ha sido evaluado en un benchmark de tarea. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 10-11 GB solo para pesos (5.058 M parámetros × 2 bytes), más KV cache y activaciones; con contexto de 65.536 tokens el KV cache puede ser el factor dominante.
- GPU recomendadas: A100-80GB o H100 para contexto largo y serving concurrente; el entrenamiento usó 32×A100-80GB con TP=4 y DP=8.
- GPU de consumo: los pesos en bf16 caben en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen para contexto moderado; para contexto completo conviene cuantización o GPUs de 48 GB o más.
- Opciones de despliegue: vLLM con `--trust-remote-code --dtype bfloat16 --reasoning-parser k2_horizon` (comando documentado por el autor); transformers >= 5.13. No se documentan GGUF, llama.cpp ni Ollama, por lo que su viabilidad no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-300 | 5.058 M (etiquetado 3.7B) | 65.536 (entrenamiento) | Petrofísica / well logs | CC BY 4.0 (pesos) | Hugging Face |
| sambal/k2-horizon-7b-lndpo-rpo-full-checkpoint-300 | no disponible (etiquetado 7B) | no disponible | Petrofísica / well logs | no disponible | Hugging Face |
| IFM/K2-Horizon-3.7B (base) | no disponible (etiquetado 3.7B) | no disponible | Propósito general con razonamiento | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y especialización.

## Limitaciones y advertencias

- El autor declara que el checkpoint no ha sido evaluado en un benchmark de tarea; las métricas publicadas miden preferencia, no calidad de respuesta.
- Riesgo de alucinación en interpretaciones geológicas: el modelo puede generar tops, litologías o valores plausibles pero incorrectos; requiere validación experta antes de cualquier uso operativo.
- Sesgo de dominio: entrenado exclusivamente con pozos del Mar del Norte (GEOLINK/MalenoV) y picks de la Norwegian Offshore Directorate; su comportamiento en otras cuencas o sistemas de nomenclatura no está validado.
- Sesgo de longitud: las respuestas elegidas son ~3 veces más largas que las rechazadas; aunque la normalización por longitud mitiga la saturación, puede favorecer respuestas extensas.
- Idiomas no documentados: no se especifica qué lenguas soporta; no debe asumirse un rendimiento multilingüe.
- Licencia: los pesos post-entrenados son CC BY 4.0 (permite uso comercial con atribución), pero el código, tokenizer y plantilla de chat heredados de K2-Horizon permanecen bajo Apache 2.0; hay que cumplir ambas.
- Los datos de entrenamiento derivan de fuentes bajo NLOD 2.0 (GEOLINK y Norwegian Offshore Directorate), que no avalan el modelo ni sus interpretaciones; conviene revisar las obligaciones de atribución.
- Requiere `--trust-remote-code` en vLLM y transformers >= 5.13; el código remoto debe auditarse antes de desplegarlo en producción.
- El checkpoint corresponde al paso 300 de un schedule detenido cerca del 425; no es el punto final del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-300
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Checkpoint hermano (paso 400): https://huggingface.co/sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-400
- Receta equivalente en 7B: https://huggingface.co/sambal/k2-horizon-7b-lndpo-rpo-full-checkpoint-300
- Dataset de preferencias: https://huggingface.co/datasets/sambal/welllog-dpo-pairs
- Benchmark WellLogBench: https://huggingface.co/datasets/sambal/WellLogBench
- Petrophys: https://welllogbench.com/petrophys/
- GEOLINK: https://www.geolink-s2.com/
- Repositorio MalenoV: https://github.com/bolgebrygg/MalenoV
- Licencia NLOD 2.0: https://data.norge.no/nlod/en/2.0
- Paper de imputación de well logs (Gama et al., 2025): https://doi.org/10.1016/j.cageo.2024.105789
- Datasets procesados (Zenodo): https://doi.org/10.5281/zenodo.10987946
- FactPages (Norwegian Offshore Directorate): https://factpages.sodir.no/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
