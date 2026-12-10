# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la colección de cuantizaciones GGUF publicada por Xylolabs del modelo base ornith-ai/Ornith-1.5-9B, un transformer denso de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) orientado a generación de texto conversacional. El repositorio incluye ocho niveles de cuantización, desde Q2_K hasta Q8_0, calibrados con matrices de importancia (imatrix) y evaluados frente a una referencia BF16 en GPU completa. Su relevancia práctica radica en que permite ejecutar un modelo de 9B en hardware de consumo con pérdidas de calidad medibles y documentadas.

La aportación principal de este repositorio no es el modelo en sí, sino la trazabilidad de la degradación por cuantización: cada variante publica su divergencia KL media y su acuerdo top-1 frente a la referencia BF16, lo que permite elegir el compromiso entre tamaño en disco y fidelidad de salida con datos objetivos en lugar de estimaciones. El salto cualitativo más marcado se produce entre Q3_K_M y IQ4_XS, donde el acuerdo top-1 pasa del 84,95% al 91,04%.

El modelo se distribuye bajo licencia MIT, lo que facilita su integración comercial, y está pensado para su uso con llama.cpp y ecosistemas compatibles. La información disponible no detalla la arquitectura interna del modelo base, su ventana de contexto nativa ni los idiomas soportados más allá de lo que se deduce de la tabla de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalle interno del modelo base no disponible) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,2B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | 32K (segun la tabla de hardware del repositorio) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye presumiblemente en safetensors, no confirmado |
| Tamano del repositorio | 49,2 GB (conjunto completo de cuantizaciones) |
| Modelo base | ornith-ai/Ornith-1.5-9B (commit 489cb979) |
| Calibracion | imatrix |
| Descargas | 3061 |

## Arquitectura y entrenamiento

La información disponible describe únicamente el proceso de cuantización, no la arquitectura ni el entrenamiento del modelo base. Se sabe que Ornith-1.5-9B es un transformer denso de 9,2B parámetros, y que las cuantizaciones se generaron con calibración mediante matrices de importancia (imatrix) para llama.cpp, empleando una referencia BF16 en GPU completa con autodivergencia KL de 0,000000. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovación técnica documentada reside en la metodología de evaluación: cada nivel de cuantización se compara contra la referencia BF16 midiendo divergencia KL media y acuerdo top-1 sobre WikiText-2 y sobre prosa reservada (held-out). La reevaluación del 9 de diciembre de 2026 confirmó una escalera estrictamente monótona, es decir, que la fidelidad crece de forma consistente con el tamaño del archivo, sin anomalías entre niveles adyacentes.

## Capacidades

- Generación de texto conversacional en formato chat, según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que permite su despliegue mediante infraestructura de inferencia estándar.
- Ejecución mediante llama.cpp, con soporte para `llama-cli`, servidor compatible con OpenAI y bindings derivados.
- Ocho niveles de cuantización que cubren desde despliegues con 4 GB de VRAM hasta configuraciones de alta fidelidad de 10 GB.
- Capacidad de contexto de 32K según la tabla de hardware del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q4_K_M (5,78 GB) el modelo cabe en una RTX 4090 o 3090 y ofrece un 92,09% de acuerdo top-1 con la referencia BF16, suficiente para chat multi-turno con 32K de contexto sin depender de servicios externos.
- Despliegue en portátil con GPU de gama media: Q2_K (3,91 GB) o Q3_K_M (4,74 GB) permiten ejecutar el modelo en GPUs de 6-8 GB, aceptando una fidelidad del 76,89% o 84,95% respectivamente, adecuado para tareas de resumen y clasificación donde la variación léxica es tolerable.
- Generación de documentación técnica y borradores: Q5_K_M (6,64 GB, 95,40% top-1) ofrece un equilibrio cercano a la referencia para redacción asistida donde importa la coherencia terminológica.
- Evaluación comparativa de pipelines de cuantización: el repositorio publica métricas KL y top-1 por nivel, lo que lo convierte en un banco de pruebas para validar herramientas de cuantización propia contra una referencia conocida.
- Servicio de inferencia en servidor con múltiples réplicas: Q8_0 (9,79 GB, 97,90% top-1) cabe en una H100 de 80 GB o RTX 6000 Ada de 48 GB con contexto completo de 32K, permitiendo varios workers por GPU mediante llama.cpp server.
- Prototipado en Apple Silicon: la tabla de hardware indica compatibilidad con Mac Studio M5 Max de 128 GB usando Q8_0 a 32K de contexto, útil para desarrollo sin GPU dedicada.
- Filtrado y moderación de contenido en local: la licencia MIT y el tamaño reducido permiten integrar el modelo en flujos internos sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El repositorio sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,91 GB | 0,312257 | 76,89% | 0,303031 | 77,53% |
| Q3_K_M | 4,74 GB | 0,138756 | 84,95% | 0,128388 | 85,04% |
| IQ4_XS | 5,33 GB | 0,056063 | 91,04% | 0,046336 | 90,92% |
| Q4_K_S | 5,49 GB | 0,046676 | 91,50% | 0,038525 | 91,46% |
| Q4_K_M | 5,78 GB | 0,042200 | 92,09% | 0,033990 | 92,08% |
| Q5_K_M | 6,64 GB | 0,015203 | 95,40% | 0,010532 | 95,75% |
| Q6_K | 7,56 GB | 0,012215 | 96,14% | 0,005495 | 96,75% |
| Q8_0 | 9,79 GB | 0,005353 | 97,90% | 0,002106 | 98,13% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4 GB (Q2_K) y 10 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV para el contexto, que con 32K tokens incrementa sustancialmente el consumo.
- GPU recomendadas según el repositorio: RTX 4090 o 3090 (24 GB) con Q8_0 a 32K; RTX 5090 (32 GB) con Q8_0 a 32K; RTX 6000 Ada (48 GB) con Q8_0 a 32K; H100 (80 GB) con Q8_0 a 32K; RTX PRO 6000 (96 GB) con Q8_0 a 32K; Mac Studio M5 Max (128 GB) con Q8_0 a 32K.
- Cabe en GPU de consumo: sí, con Q4_K_M (5,78 GB) o inferiores en tarjetas de 8 GB o más; Q8_0 requiere 12 GB o más de VRAM efectiva.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato, cualquier frontend que consuma GGUF (Ollama, LM Studio, text-generation-webui). No se documenta soporte nativo en vLLM o TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus competidores en la información proporcionada, por lo que la comparativa se limita a parámetros estructurales conocidos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Ornith-1.5-9B (este repositorio) | 9,2B | 32K | MIT | GGUF | Ocho niveles de cuantización con métricas KL publicadas |
| Modelo base ornith-ai/Ornith-1.5-9B | 9,2B | no disponible | MIT (heredada) | no confirmado | Referencia BF16 para las métricas |
| Alternativas de 7-9B de código abierto | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- La pérdida de fidelidad es notable en las cuantizaciones bajas: Q2_K solo reproduce el 76,89% de los tokens top-1 de la referencia, lo que puede degradar tareas sensibles a la precisión léxica como extracción de datos o generación de código.
- La información sobre el modelo base es escasa: no se documentan sesgos, composición del dataset de entrenamiento ni idiomas soportados, lo que impide evaluar riesgos de sesgo o cobertura lingüística.
- Riesgo de alucinación: no cuantificado en la información disponible; debe asumirse el comportamiento típico de un modelo de 9B sin datos de evaluación específicos.
- La ventana de contexto de 32K aparece en la tabla de hardware, pero no se confirma como límite nativo del modelo base; conviene verificarla antes de diseñar flujos con contexto largo.
- Aunque la licencia es MIT, la responsabilidad sobre las condiciones del modelo base recae en ornith-ai; conviene revisar la licencia original por si impone restricciones adicionales no reflejadas en este repositorio.
- El repositorio tiene 0 likes y 3061 descargas, con creación el 3 de diciembre de 2026, por lo que la validación por parte de la comunidad es limitada.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad en producción sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp
