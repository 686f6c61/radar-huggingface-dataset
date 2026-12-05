# sambal/WellLogLLM-3.7B

## Resumen

WellLogLLM-3.7B es un modelo de lenguaje especializado en la interpretación de registros de pozo (well logs) para petrofísica, desarrollado por el autor sambal. Se trata del checkpoint fusionado del paso global 320 del entrenamiento GRPO sobre una cadena de post-entrenamiento que parte del modelo base K2-Horizon-3.7B, desarrollado por el Institute of Foundation Models de la Mohamed bin Zayed University of Artificial Intelligence, y pasa por una fase de DPO con normalización de longitud más RPO. El modelo resuelve el problema de interpretar datos de registros de pozo (identificación de formaciones, correlación entre pozos y preguntas transversales entre formaciones) mediante un modelo conversacional afinado específicamente para ese dominio.

La arquitectura es `K2HorizonForCausalLM`, una implementación personalizada que requiere cargar el modelo con `trust_remote_code=True`. Aunque la denominación comercial es "3.7B", el recuento real de parámetros en los pesos safetensors es de 5.058.255.360, distribuidos en cinco shards en precisión BF16 (10,1 GB de repositorio). El modelo se distribuye como pesos completos, no como adaptador LoRA, e incluye código de modelado, tokenizador y plantilla de chat.

El modelo es relevante porque aplica un pipeline de alineación en tres etapas (DPO+RPO y después GRPO con recompensa de juez LLM) sobre un dominio técnico muy específico, con un benchmark propio de 1.075 preguntas evaluadas por juez LLM. Se distribuye bajo licencia CC BY 4.0 para los pesos post-entrenados, mientras que el código y el tokenizador heredados de K2-Horizon permanecen bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (transformer causal, código de modelado personalizado) |
| Parámetros totales | 5.058.255.360 (según safetensors; la denominación comercial es "3.7B") |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el ejemplo de despliegue con `--max-model-len 65536`) |
| Tipos de cuantización | BF16 en el repositorio; GGUF disponible en `sambal/WellLogLLM-3.7B-GGUF` para Ollama y llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 para los pesos; Apache 2.0 para código, tokenizador y plantilla de chat heredados de K2-Horizon |
| Formato de pesos | safetensors (5 shards, BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `K2HorizonForCausalLM`, con código de modelado y configuración incluidos en el repositorio (`modeling_k2_horizon.py`, `configuration_k2_horizon.py`) sin modificar respecto al modelo base K2-Horizon-3.7B. Los pesos se distribuyen en BF16, convertidos desde el checkpoint maestro en FP32. El linaje de entrenamiento es: K2-Horizon-3.7B (base) → DPO con normalización de longitud más RPO (checkpoint 400) → GRPO (este modelo, checkpoint 320).

La fase GRPO se ejecutó con pesos maestros en FP32, 16 prompts por paso con 8 rollouts cada uno, temperatura 1.0, top-p 1.0 y un máximo de 10.240 tokens por respuesta. La tasa de aprendizaje fue de 2,4e-6 y la recompensa provino de un juez LLM que puntuaba cada rollout contra una respuesta de referencia. El conjunto de datos consistió en 2.815 prompts de interpretación de registros de pozo (preguntas de formación única, multi-pozo y transversales entre formaciones), con un calendario de 2 épocas (350 pasos); este checkpoint corresponde al paso 320, seleccionado sobre una evaluación de validación. Los prompts se construyeron con Petrophys a partir de pozos del Mar del Norte de la release GeoLink que no están en WellLogBench, con datos bajo licencia NLOD 2.0 y formación tops del Norwegian Offshore Directorate.

## Capacidades

- Generación de texto conversacional especializada en interpretación de registros de pozo y petrofísica.
- Razonamiento sobre preguntas de formación única, correlación multi-pozo y preguntas transversales entre formaciones.
- Interpretación de datos de registros de pozo en el contexto del harness agéntico PetroHarness, para el que fue entrenado.
- Soporte de modo de razonamiento, con un parser de razonamiento dedicado (`k2_horizon`) en vLLM y etiquetas think en la plantilla de chat.
- Capacidad de respuesta a preguntas técnicas con referencias a respuestas expertas, evaluada por juez LLM en las dimensiones de relevancia, confianza, estilo y calidad de razonamiento.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Interpretación de registros de pozo en exploración petrolífera: el modelo responde preguntas sobre formaciones individuales a partir de descripciones de registros, apoyándose en su entrenamiento específico sobre datos del Mar del Norte y en su ventana de contexto de 65.536 tokens para incluir múltiples intervalos de registro.
- Correlación multi-pozo: permite plantear preguntas que abarcan varios pozos simultáneamente, aprovechando el entrenamiento sobre 424 preguntas de este tipo en el benchmark, para apoyar la correlación estratigráfica entre sondeos.
- Preguntas transversales entre formaciones: adecuado para consultas que comparan o relacionan formaciones geológicas distintas, un caso cubierto por 304 preguntas del benchmark con una puntuación W de 63,7.
- Asistencia en flujos agénticos con PetroHarness: el modelo fue entrenado para operar dentro de este harness (`pip install petroharness`, `petroharness --launch-ui`), por lo que puede integrarse en flujos de trabajo de interpretación asistida por agente.
- Despliegue en estaciones de trabajo sin GPU: la versión GGUF permite ejecutar el modelo en Ollama o llama.cpp en ordenadores sin GPU o con GPU Metal en Mac, útil para geólogos en campo o entornos con hardware limitado.
- Servicio de inferencia en producción con vLLM: con vLLM 0.30 o superior en Linux y GPU NVIDIA, el modelo puede servirse como endpoint de generación de texto con parser de razonamiento y contexto de 65.536 tokens para aplicaciones de consulta técnica.
- Generación de borradores de informes petrofísicos: el modelo puede redactar respuestas estructuradas sobre interpretación de registros que sirvan como base para revisión por expertos, dado su entrenamiento con recompensa de juez LLM orientada a calidad de razonamiento.

## Benchmarks y rendimiento

El benchmark de interpretación de registros de pozo consta de 1.075 preguntas (347 de formación única, 424 multi-pozo y 304 transversales entre formaciones), puntuadas por un juez LLM contra respuestas de referencia expertas en escala 0-100, con la métrica W = 0,4·RA + 0,2·Trust + 0,2·Style + 0,2·RQ.

| Modelo | RA | Trust | Style | RQ | W |
|---|---|---|---|---|---|
| K2-Horizon-3.7B (base) | 49,1 | 58,8 | 52,4 | 61,1 | 54,1 |
| + DPO (checkpoint 400) | 52,4 | 59,8 | 62,9 | 67,1 | 58,9 |
| + GRPO (este modelo, checkpoint 320) | 63,8 | 65,0 | 55,6 | 71,3 | 63,9 |

Desglose por tipo de pregunta (W) para este modelo: formación única 61,6; multi-pozo 66,0; transversal entre formaciones 63,7.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 10,1 GB solo para pesos, más overhead de activaciones y caché KV para contexto de 65.536 tokens; se recomienda al menos 16-24 GB de VRAM para contexto largo.
- GPU recomendadas: A100 o H100 para servicio en producción con vLLM y contexto completo; RTX 4090 (24 GB) para inferencia en BF16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16; en GPUs con menos VRAM es necesario recurrir a la versión GGUF cuantizada.
- Opciones de despliegue: vLLM 0.30 o superior (Linux, GPU NVIDIA) con `--trust-remote-code`, `--reasoning-parser k2_horizon` y `--chat-template-content-format string`; transformers con `trust_remote_code=True`; GGUF para Ollama y llama.cpp, incluyendo Mac con GPU Metal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark de dominio (W) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WellLogLLM-3.7B | 5.058.255.360 (denominado 3.7B) | 65.536 | 63,9 | CC BY 4.0 (pesos) / Apache 2.0 (código) | Hugging Face, GGUF |
| K2-Horizon-3.7B (base) | no disponible | no disponible | 54,1 | Apache 2.0 | Hugging Face (IFM) |
| K2-Horizon-3.7B + DPO (checkpoint 400) | no disponible | no disponible | 58,9 | CC BY 4.0 (pesos) | Hugging Face (sambal) |

No se dispone de información sobre otros modelos especializados en interpretación de registros de pozo comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está post-entrenado exclusivamente para interpretación de registros de pozo y petrofísica; su rendimiento en tareas generales no está documentado y probablemente sea inferior al de modelos de propósito general.
- Riesgo de alucinación: como modelo generativo evaluado por juez LLM, puede producir interpretaciones plausibles pero incorrectas; la puntuación de confianza (Trust) de 65,0 sobre 100 indica margen de mejora.
- Idiomas soportados no documentados: no se especifica qué lenguas maneja, lo que dificulta evaluar su uso fuera del inglés técnico.
- Licencia: los pesos están bajo CC BY 4.0, que permite uso comercial con atribución; sin embargo, el código, tokenizador y plantilla de chat heredados de K2-Horizon permanecen bajo Apache 2.0, por lo que deben respetarse ambas licencias.
- Dependencia de `trust_remote_code=True`: la arquitectura personalizada obliga a ejecutar código del repositorio, lo que implica un riesgo de seguridad en entornos de producción.
- Datos de entrenamiento con licencia NLOD 2.0: los datos del Mar del Norte proceden de GEOLINK y del Norwegian Offshore Directorate, que no respaldan el modelo ni sus interpretaciones; conviene verificar las obligaciones de atribución en usos derivados.
- Selección del checkpoint sobre validación: el paso 320 se eligió por evaluación en un conjunto de validación, lo que puede introducir un sesgo de selección en las métricas reportadas.
- Sin datos de benchmarks generales: no hay resultados de MMLU, HumanEval u otras pruebas estándar que permitan comparar su calidad fuera del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sambal/WellLogLLM-3.7B
- Versión GGUF: https://huggingface.co/sambal/WellLogLLM-3.7B-GGUF
- Modelo base K2-Horizon-3.7B: https://huggingface.co/IFM/K2-Horizon-3.7B
- Checkpoint DPO+RPO: https://huggingface.co/sambal/k2-horizon-3.7b-lndpo-rpo-full-checkpoint-400
- PetroHarness: https://welllogbench.com/petroharness/
- Documentación de instalación de PetroHarness: https://welllogbench.com/petroharness/docs/install.html
- Petrophys: https://welllogbench.com/petroharness/
- Dataset WellLogBench: https://huggingface.co/datasets/sambal/WellLogBench
- GEOLINK: https://www.geolink-s2.com/
- Repositorio MalenoV: https://github.com/bolgebrygg/MalenoV
- Licencia NLOD 2.0: https://data.norge.no/nlod/en/2.0
- Benchmark de imputación de Gama et al., doi:10.1016/j.cageo.2024.105789: https://doi.org/10.1016/j.cageo.2024.105789
- Datasets procesados, doi:10.5281/zenodo.10987946: https://doi.org/10.5281/zenodo.10987946
- FactPages del Norwegian Offshore Directorate: https://factpages.sodir.no/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
