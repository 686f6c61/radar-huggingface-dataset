# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen

MedGemma 2 26B-A4B-it-GGUF es la versión cuantizada en formato GGUF del modelo multimodal google/medgemma-2-26B-A4B-it, publicado por Xylolabs para su uso con llama.cpp. El modelo base es un Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales con aproximadamente 4.000 millones de parámetros activos por token, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales y ajustado para comprensión de texto e imagen de dominio médico. Soporta una ventana de contexto de hasta 256K tokens y está orientado a despliegues en servidores hospitalarios on-premise y nube privada.

La relevancia de esta ficha radica en que ofrece cuantizaciones de precisión reducida (desde IQ2_XXS de 9,92 GB hasta Q8_K_XL de 27,47 GB) que permiten ejecutar un modelo médico de 26B en hardware mucho más modesto que el requerido por los pesos BF16 originales. Xylolabs aplica cuantización OBS/GPTQ con matrices de importancia (imatrix) y publica métricas de divergencia KL frente a BF16, lo que permite elegir el compromiso entre tamaño y fidelidad de forma informada. El repositorio incluye además los proyectores multimodales mmproj en BF16 y Q8_0, necesarios para el procesamiento de imagen.

El modelo se distribuye bajo la licencia Health AI Developer Foundations (HAI-DEF) de Google, con restricciones específicas para uso clínico, y está pensado para desarrolladores que construyen aplicaciones sanitarias que requieren razonamiento clínico, interpretación de imagen médica y flujos de trabajo multi-paso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Mixture-of-Experts (Gemma 4 26B A4B) |
| Parámetros totales | 25.233.142.046 |
| Parámetros activos | Aproximadamente 4B por token (MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF), etiquetada como "other" |
| Formato de pesos | GGUF (incluye mmproj-BF16.gguf y mmproj-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Gemma 4 26B Mixture-of-Experts (A4B), un transformer decoder-only con mezcla de expertos en el que se activan aproximadamente 4.000 millones de parámetros por token sobre un total de 25.233.142.046. La model card indica explícitamente que no hay modificaciones sobre la arquitectura base de Gemma 4; el ajuste se realiza mediante instruction tuning sobre datos médicos de texto e imagen. La variante 26B está diseñada para despliegues en servidores hospitalarios y nube privada, con una ventana de contexto de hasta 256K tokens.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas del modelo base más allá de la propia arquitectura MoE de Gemma 4. La cuantización de esta ficha emplea OBS/GPTQ con matrices de importancia (imatrix) para preservar la fidelidad respecto a BF16, medida mediante divergencia KL en WikiText-2, conversación y texto reservado.

## Capacidades

- Generación de texto y razonamiento clínico en dominio médico.
- Comprensión de imagen médica (pipeline image-text-to-text), con proyectores mmproj en BF16 y Q8_0.
- Razonamiento multi-paso orientado a flujos de trabajo clínicos reales, según la model card del modelo base.
- Soporte conversacional (etiqueta conversational en metadatos).
- Capacidad multimodal texto-imagen; no se documentan capacidades de audio.
- Compatibilidad con endpoints (endpoints_compatible en metadatos).
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistencia a la interpretación de imagen médica: el modelo procesa pares imagen-texto mediante los proyectores mmproj incluidos, permitiendo generar descripciones y respuestas sobre estudios de imagen en un entorno local con llama.cpp.
- Razonamiento clínico multi-paso en servidores on-premise: con 256K tokens de contexto y arquitectura MoE de ~4B activos, puede gestionar historiales clínicos extensos y cadenas de razonamiento en infraestructura hospitalaria privada sin salida a la nube.
- Despliegue en hardware con VRAM limitada: las cuantizaciones IQ2_XXS (9,92 GB) e IQ3 (11-12 GB) permiten ejecutar el modelo en GPUs de consumo o estaciones de trabajo modestas, manteniendo una fidelidad medida de 65-75% de top-1 en WikiText-2.
- Documentación clínica asistida: generación y resumen de notas clínicas aprovechando la ventana de contexto larga para incluir antecedentes completos del paciente.
- Integración en pipelines de desarrollo sanitario: el formato GGUF y la compatibilidad con llama-server facilitan la integración en aplicaciones de desarrolladores que construyen herramientas de salud sobre HAI-DEF.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas por Xylolabs permiten seleccionar la cuantización óptima según el presupuesto de memoria y los requisitos de precisión del caso de uso.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de cuantización medidas en NVIDIA H200 con llama.cpp (-ngl 99) frente a BF16:

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs IQ2_XXS | 9,92 GB | 1,010404 | 65,46% | 0,380163 | 0,587043 | 77,18% | 7/7 |
| Xylolabs IQ2_M | 10,01 GB | 0,991370 | 65,79% | 0,371791 | 0,578754 | 77,58% | 7/7 |
| Xylolabs Q2_K_XL | 10,55 GB | 0,875959 | 67,98% | 0,346711 | 0,495832 | 79,08% | 7/7 |
| Xylolabs IQ3_XXS | 11,29 GB | 0,738836 | 71,42% | 0,240049 | 0,387317 | 82,12% | 7/7 |
| Xylolabs IQ3_S | 11,42 GB | 0,716924 | 71,72% | 0,240192 | 0,388511 | 81,94% | 7/7 |
| Xylolabs Q3_K_M | 12,73 GB | 0,583902 | 75,48% | 0,160717 | 0,299577 | 84,78% | 7/7 |
| Xylolabs Q3_K_XL | 12,91 GB | 0,583988 | 75,12% | 0,161485 | 0,291064 | 84,56% | 7/7 |
| Xylolabs Q4_K_XL | 17,01 GB | 0,333959 | 82,21% | 0,085929 | 0,150341 | 89,96% | 7/7 |
| Xylolabs Q5_K_XL | 21,22 GB | 0,268752 | 84,53% | 0,056443 | 0,119820 | 91,43% | 7/7 |
| Xylolabs Q6_K_XL | 23,30 GB | 0,246846 | 84,90% | 0,047523 | 0,108044 | 92,41% | 7/7 |
| Q8_K_XL | 27,47 GB | 0,169647 | 88,87% | 0,028431 | 0,062713 | 94,01% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores miden únicamente la fidelidad de la cuantización respecto a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~10 GB (IQ2_XXS) y ~28 GB (Q8_K_XL) solo para los pesos del modelo, más el proyector mmproj y el espacio de contexto (que crece con la ventana de 256K tokens).
- GPU recomendadas: el modelo base está orientado a servidores hospitalarios y nube privada; Xylolabs midió con NVIDIA H200. Las cuantizaciones Q4_K_XL (17 GB) y Q5_K_XL (21 GB) encajan en GPUs de 24 GB como RTX 4090 o A5000; las cuantizaciones IQ2/IQ3 (10-12 GB) caben en GPUs de 12-16 GB.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS e IQ3_S (10-12 GB) en tarjetas de 12-16 GB; Q4_K_XL en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de mmproj para multimodalidad; el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp. La model card muestra el comando: `llama-server -hf Xylolabs/medgemma-2-26B-A4B-it-GGUF:Q4_K_XL --mmproj mmproj-Q8_0.gguf --jinja`.
- Latencia y throughput estimados: no disponible en la información proporcionada (solo se indica la medición en H200 con -ngl 99).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (GGUF, Xylolabs) | 25,2B totales / ~4B activos (MoE) | 256K | HAI-DEF (other) | Hugging Face, GGUF |
| MedGemma 2 4B (E4B) | 4B efectivos (denso) | 128K | HAI-DEF | Hugging Face |
| MedGemma 1.5 / MedGemma 1 | No disponible | No disponible | HAI-DEF | Hugging Face |

La comparativa se limita a las variantes de la propia familia MedGemma documentadas en la model card; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: uso sujeto a los términos de Health AI Developer Foundations de Google, con restricciones específicas para aplicaciones clínicas; revisar antes de uso comercial o en producción sanitaria.
- Riesgo de alucinación: como todo modelo de lenguaje médico, puede generar contenido clínicamente incorrecto; no debe usarse como sustituto de juicio profesional sin supervisión.
- Idiomas soportados no documentados en la información disponible.
- Las cuantizaciones agresivas (IQ2, IQ3) degradan notablemente la fidelidad: IQ2_XXS baja a 65,46% de top-1 en WikiText-2 frente a 88,87% de Q8_K_XL.
- El contexto de 256K implica un consumo de memoria adicional significativo en la KV cache, no incluido en los tamaños de fichero de la tabla.
- Sesgos conocidos: no disponible en la información proporcionada.
- El repositorio ocupa 169,8 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub: https://github.com/google-health/medgemma
- Launch Blog: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4: https://gemma.ai/models/gemma-4/
- Benchmarks completos: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF/blob/main/BENCHMARKS.md
