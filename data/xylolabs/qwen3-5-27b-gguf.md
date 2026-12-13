# Xylolabs/Qwen3.5-27B-GGUF

## Resumen

Qwen3.5-27B-GGUF es la colección de cuantizaciones en formato GGUF del modelo base Qwen/Qwen3.5-27B, publicada por Xylolabs para su uso con llama.cpp y otros motores compatibles. El modelo base cuenta con 26.895.998.464 parámetros (aproximadamente 26,9 mil millones) y se distribuye bajo licencia Apache 2.0. Esta versión cuantizada resuelve el problema de ejecutar un modelo de ese tamaño en hardware de consumo y estaciones de trabajo, ofreciendo desde cuantizaciones de 1 bit hasta Q8_0.

La colección destaca por incluir calibración con imatrix y una tabla de precisión medida frente a la referencia BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada). Además, incluye ficheros mmproj para entrada multimodal, lo que indica que el modelo base soporta visión. El repositorio ocupa 248,5 GB en total y acumula 5.558 descargas en el momento de la consulta.

La relevancia actual radica en que permite desplegar un modelo de casi 27B parámetros con contexto declarado de 32K en GPUs de 24 GB (RTX 4090/3090) usando Q4_K_M, o incluso en configuraciones con menos memoria mediante las cuantizaciones IQ por debajo de 4,5 bpw.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; no se detalla en la información proporcionada) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ2_M, IQ3_XXS, IQ2_XXS, IQ1_S, IQ2_S, IQ2_XS, IQ1_M; mmproj en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en la documentación proporcionada; la model card de la cuantización no describe si se trata de un transformer denso, MoE o híbrido. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se confirma es la existencia de un componente multimodal (ficheros mmproj), lo que implica que el modelo base incorpora capacidad de visión.

La innovación técnica principal de esta publicación es el proceso de cuantización: las cuantizaciones están calibradas con imatrix y se acompañan de métricas objetivas de fidelidad respecto al BF16 (divergencia KL media y acuerdo top-1). Las variantes IQ (IQ1_M a IQ4_NL) están marcadas como "pending" y las inferiores a 4,5 bpw se orientan a entornos con memoria limitada. El commit del modelo base referenciado es `81a287ca`.

## Capacidades

- Generación de texto conversacional (tag "conversational").
- Entrada multimodal: los ficheros mmproj permiten procesar imágenes junto con texto mediante `llama-mtmd-cli`.
- Compatible con endpoints (tag "endpoints_compatible").
- Compatible con llama.cpp como motor de inferencia.
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo: con Q4_K_M (16,81 GB) cabe en una RTX 4090/3090 de 24 GB con contexto de 32K, lo que permite ejecutar un modelo de ~27B en hardware de consumo sin depender de la nube.
- Asistente conversacional con contexto largo: los 32K tokens de contexto y el tag "conversational" lo hacen adecuado para diálogos multi-turno con documentos extensos adjuntos.
- Análisis de documentos con imágenes: usando `llama-mtmd-cli` con el fichero mmproj, se pueden procesar capturas, diagramas o páginas escaneadas junto a instrucciones de texto.
- Prototipado e investigación con requisitos de memoria ajustados: las cuantizaciones IQ1_M (7,63 GB) e IQ2_XXS (8,43 GB) permiten probar el modelo en GPUs de 8-12 GB, aceptando la pérdida de fidelidad documentada.
- Integración en pipelines de generación de texto vía llama.cpp: el formato GGUF y la compatibilidad con endpoints facilitan su inclusión en servicios internos de inferencia.
- Evaluación comparativa de cuantizaciones: la tabla de divergencia KL y acuerdo top-1 permite elegir el punto de equilibrio tamaño/calidad para un caso concreto (por ejemplo, Q5_K_M con 97,25% top-1 en WikiText-2 frente a Q4_K_M con 95,31%).
- Servicio con alta fidelidad en GPUs de 48-96 GB: Q8_0 (29,05 GB) sobre RTX 6000 Ada, H100 o RTX PRO 6000 ofrece 98,80% de acuerdo top-1 en WikiText-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 10,86 GB | 0,121507 | 85,60% | 0,167804 | 83,68% |
| Q3_K_M | 13,50 GB | 0,045981 | 90,92% | 0,055551 | 91,36% |
| IQ4_XS | 15,31 GB | 0,018787 | 94,79% | 0,018536 | 94,35% |
| Q4_K_S | 15,83 GB | 0,017846 | 94,71% | 0,016620 | 95,23% |
| Q4_K_M | 16,81 GB | 0,015911 | 95,31% | 0,013811 | 95,47% |
| Q5_K_M | 19,54 GB | 0,007358 | 97,25% | 0,004141 | 97,19% |
| Q6_K | 22,43 GB | 0,006059 | 97,96% | 0,001944 | 98,06% |
| Q8_0 | 29,05 GB | 0,003278 | 98,80% | 0,000659 | 98,72% |

## Requisitos de hardware

- VRAM estimada: desde 7,15 GB (IQ1_S) hasta 29,05 GB (Q8_0), más el fichero mmproj (0,629 GB en Q8_0 o 0,931 GB en BF16) si se usa entrada multimodal.
- Configuraciones recomendadas por el autor:
  - RTX 4090 / 3090 (24 GB): Q4_K_M con contexto de 32K.
  - RTX 5090 (32 GB): Q6_K con contexto de 32K.
  - RTX 6000 Ada (48 GB): Q8_0 con contexto de 32K.
  - H100 (80 GB): Q8_0 con contexto de 32K.
  - RTX PRO 6000 (96 GB): Q8_0 con contexto de 32K.
  - Mac Studio M5 Max (128 GB): Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: sí, desde Q4_K_M en 24 GB; las variantes IQ1/IQ2 permiten intentarlo en GPUs de 8-12 GB con menor fidelidad.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Qwen3.5-27B-GGUF:Q4_K_M`), `llama-mtmd-cli` para multimodal.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de tareas ni referencias a modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bpw (IQ1_M a IQ3_XXS, IQ4_NL) están marcadas como "pending" y destinadas a entornos con memoria limitada; la pérdida de fidelidad es notable (Q2_K baja al 85,60% de acuerdo top-1 en WikiText-2).
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base; deben evaluarse directamente sobre Qwen3.5-27B.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe no está garantizado por la documentación.
- El contexto indicado (32K) aparece en la tabla de hardware; no se confirma si es el máximo del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-27B.
- El repositorio ocupa 248,5 GB; la descarga completa de todas las cuantizaciones requiere espacio de almacenamiento considerable.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
