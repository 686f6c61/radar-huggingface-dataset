# Xylolabs/Phi-4-reasoning-GGUF

## Resumen

Phi-4-reasoning-GGUF es la colección de cuantizaciones GGUF, calibradas con imatrix, del modelo microsoft/Phi-4-reasoning, publicada por Xylolabs para su uso con llama.cpp. El modelo subyacente es un transformer denso de 14.659.507.200 parámetros (aproximadamente 14,7 mil millones) desarrollado por Microsoft, especializado en razonamiento multi-paso mediante cadenas de pensamiento extensas antes de emitir la respuesta final. Esta versión GGUF no modifica el modelo original: solo lo comprime en ocho niveles de cuantización que van desde Q2_K (5,92 GB) hasta Q8_0 (15,58 GB).

La relevancia de esta publicación radica en que permite ejecutar un modelo de razonamiento de casi 15 mil millones de parámetros en hardware de consumo. Con el fichero Q4_K_M (9,06 GB) el modelo cabe en GPUs de 12-16 GB de VRAM, y con Q8_0 (15,58 GB) se puede desplegar en una RTX 4090 o RTX 3090 manteniendo 32K tokens de contexto. La calibración imatrix y la evaluación KL frente a la referencia BF16 documentada por el autor permiten elegir el nivel de cuantización con criterio cuantitativo en lugar de a ciegas.

El repo tiene 3.947 descargas y se distribuye bajo licencia MIT, la misma del modelo base. La ficha se centra en la versión GGUF; los datos de arquitectura, entrenamiento y benchmarks del modelo original se indican como no disponibles cuando no aparecen en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/Phi-4-reasoning); detalles internos no disponibles |
| Parámetros totales | 14.659.507.200 (14,7 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según la tabla de hardware del autor) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo base es microsoft/Phi-4-reasoning, un transformer denso de 14,7 mil millones de parámetros orientado a razonamiento. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones de atención o decodificación del modelo original. Lo que sí está documentado es que el modelo está diseñado para generar cadenas de razonamiento extensas antes de la respuesta, lo que se refleja en el uso de etiquetas think en las plantillas de conversación del modelo base.

La aportación técnica de esta publicación es el proceso de cuantización: Xylolabs aplica calibración imatrix sobre el checkpoint `1de18ec9` del modelo base y evalúa cada nivel con divergencia KL y acuerdo top-1 frente a una referencia BF16 ejecutada íntegramente en GPU. Según las notas del autor, el 9 de diciembre de 2026 se reevaluaron todos los niveles con referencias BF16 exactas y se reconstruyó Q4_K_S con calibración imatrix limpia para obtener una escalera estrictamente monótona en calidad.

## Capacidades

- Generación de texto y razonamiento multi-paso: el modelo base está entrenado para producir cadenas de pensamiento antes de la respuesta final.
- Razonamiento matemático y resolución de problemas, según el propósito declarado del modelo base Phi-4-reasoning.
- Generación de código: capacidad esperable en la familia Phi-4, aunque no se detalla en la información disponible.
- Conversación multi-turno: el repo incluye la etiqueta `conversational` y es compatible con endpoints.
- Compatibilidad con llama.cpp y ecosistema GGUF (Ollama, LM Studio y derivados).
- Capacidades multilingües: no disponible.
- Tool calling, function calling y modo agente: no disponible en la información proporcionada.
- Visión y audio: no disponible; el modelo base es de texto.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas paso a paso generando la cadena de razonamiento completa; la versión Q8_0 conserva el 99,12% de acuerdo top-1 con la referencia BF16, lo que la hace adecuada cuando la fidelidad del razonamiento es crítica.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q4_K_M (9,06 GB) el modelo cabe en GPUs de 12-16 GB, permitiendo razonamiento de 14,7 B de parámetros en equipos no servidor.
- Asistente de código local: integrable en editores mediante llama.cpp u Ollama, sin enviar código a servicios externos, con contexto de 32K tokens para ficheros y repositorios medianos.
- Análisis de documentos largos: la ventana de 32K tokens permite procesar informes, contratos o artículos completos en una sola pasada con Q8_0 en una RTX 4090.
- Prototipado e investigación: la escalera de ocho cuantizaciones con métricas KL documentadas permite estudiar el impacto de la compresión en la calidad del razonamiento de forma controlada.
- Pipelines de CI/CD para generación de pruebas: el modelo puede generar tests y explicaciones de fallos en un runner con GPU, usando Q4_K_S (8,79 GB) para equilibrar tamaño y calidad (95,16% top-1 en WikiText-2).
- Evaluación comparativa de cuantizaciones: los ficheros y las métricas publicadas sirven como referencia para validar metodologías de cuantización en otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 5,92 GB | 0,127348 | 84,08% | 0,116694 | 84,89% |
| Q3_K_M | 7,37 GB | 0,033685 | 91,42% | 0,029780 | 91,83% |
| IQ4_XS | 8,19 GB | 0,013552 | 94,40% | 0,011275 | 94,85% |
| Q4_K_S | 8,79 GB | 0,011046 | 95,16% | 0,009437 | 95,42% |
| Q4_K_M | 9,06 GB | 0,011019 | 95,03% | 0,009420 | 95,58% |
| Q5_K_M | 10,50 GB | 0,003511 | 97,16% | 0,002673 | 97,53% |
| Q6_K | 12,03 GB | 0,001400 | 98,18% | 0,001043 | 98,42% |
| Q8_0 | 15,58 GB | 0,000349 | 99,12% | 0,000234 | 99,16% |

## Requisitos de hardware

- VRAM estimada: entre 6 GB (Q2_K) y 16 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV para el contexto, que crece con la longitud de la ventana hasta 32K tokens.
- GPU recomendadas por el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100 y RTX PRO 6000, todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí; Q4_K_M (9,06 GB) en GPUs de 12 GB o más, Q8_0 (15,58 GB) en GPUs de 24 GB.
- Apple Silicon: el autor documenta Mac Studio M5 Max con 128 GB ejecutando Q8_0 a 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier frontend compatible con GGUF; el repo está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Phi-4-reasoning-GGUF (Xylolabs) | 14,7 B | 32K | GGUF (8 cuantizaciones) | MIT | Métricas KL y top-1 publicadas por cuantización |
| microsoft/Phi-4-reasoning (original) | 14,7 B | No disponible | Safetensors (BF16) | MIT | Referencia de calidad; requiere más VRAM |
| Otras cuantizaciones GGUF de Phi-4-reasoning | 14,7 B | No disponible | GGUF | MIT | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento funcional con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: Q2_K baja al 84,08% de acuerdo top-1 en WikiText-2, lo que puede degradar el razonamiento en tareas sensibles a la precisión.
- El modelo base es de razonamiento con cadenas de pensamiento largas; esto incrementa los tokens generados y, por tanto, la latencia y el coste de inferencia.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Microsoft por si añaden restricciones adicionales.
- El repo tiene 0 likes y 3.947 descargas; es una publicación reciente (diciembre de 2026) sin validación comunitaria extensa.
- Las métricas publicadas son de fidelidad de cuantización, no de calidad en tareas; no deben interpretarse como rendimiento en MMLU o GSM8K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: no disponible en la información proporcionada
