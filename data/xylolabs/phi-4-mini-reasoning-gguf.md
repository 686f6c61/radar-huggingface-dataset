# Xylolabs/Phi-4-mini-reasoning-GGUF

## Resumen

Phi-4-mini-reasoning-GGUF es una colección de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-reasoning, preparadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de aproximadamente 3.836 millones de parámetros (3,84 B) especializado en tareas de razonamiento, y esta versión GGUF lo hace desplegable en hardware de consumo mediante cuantización de 2 a 8 bits.

El repositorio incluye ocho niveles de cuantización (Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K y Q8_0) calibrados con imatrix, con tamaños que van desde 1,73 GB hasta 4,08 GB. La model card proporciona métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, lo que permite elegir el nivel de cuantización en función del equilibrio deseado entre calidad y memoria.

Es relevante para desarrolladores que necesitan ejecutar un modelo de razonamiento en local o en GPUs de gama media sin renunciar a una ventana de contexto de 32K. La licencia MIT del modelo base facilita su integración en productos comerciales, y la compatibilidad con llama.cpp y endpoints permite desplegarlo tanto en estaciones de trabajo como en servidores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-reasoning) |
| Parámetros totales | 3.836.021.856 (3,84 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 3,84 B de parámetros orientado a razonamiento. La model card de esta versión GGUF no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esa información corresponde a la model card del modelo original de Microsoft, no incluida en la información disponible.

La innovación técnica de esta ficha es el proceso de cuantización: Xylolabs aplica calibración con imatrix y evalúa cada nivel de cuantización mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. Los pesos se generan a partir del commit `0e3b1e2d` del modelo base y se empaquetan en GGUF para su uso con llama.cpp.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think) heredado del modelo base.
- Resolución de problemas matemáticos y lógicos de varios pasos.
- Generación y comprensión de código, según las capacidades del modelo base Phi-4-mini-reasoning.
- Conversación multi-turno (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución local mediante llama.cpp con ventana de contexto de hasta 32K.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Razonamiento matemático local: desplegar la cuantización Q5_K_M o Q6_K en una RTX 4090 para resolver problemas de varios pasos sin depender de la nube, manteniendo una calidad cercana a la referencia BF16 (75-80% de acuerdo top-1).
- Asistente de código en estación de trabajo: usar Q4_K_M (2,49 GB) en una GPU de 8-12 GB para autocompletado y explicación de código con contexto de 32K, suficiente para incluir varios ficheros de un proyecto.
- Prototipado de agentes de razonamiento: integrar el modelo en pipelines de llama.cpp para experimentar con cadenas de razonamiento y validar flujos antes de migrar a modelos mayores.
- Despliegue en portátiles y equipos sin GPU dedicada: la cuantización Q2_K (1,73 GB) permite ejecución en CPU con memoria RAM limitada, aceptando la pérdida de calidad documentada (44% de acuerdo top-1).
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten a un equipo de investigación seleccionar el nivel de cuantización óptimo para su presupuesto de memoria sin reentrenar ni recalibrar.
- Servicio de razonamiento de bajo coste: servir Q8_0 (4,08 GB) en una H100 o RTX 6000 Ada con contexto de 32K para tareas de clasificación razonada o extracción de datos estructurados con alta fidelidad (91,53% de acuerdo top-1 en WikiText-2).
- Educación y demos offline: distribuir el modelo en entornos sin conectividad para demostraciones de razonamiento automático gracias a su tamaño reducido y licencia MIT.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 2,738845 | 44,01% | 2,275584 | 43,05% |
| Q3_K_M | 2,12 GB | 1,678286 | 55,69% | 1,173046 | 56,46% |
| IQ4_XS | 2,22 GB | 1,144482 | 63,07% | 0,820378 | 62,93% |
| Q4_K_S | 2,35 GB | 1,034189 | 64,60% | 0,714718 | 65,05% |
| Q4_K_M | 2,49 GB | 0,913769 | 65,80% | 0,679654 | 65,40% |
| Q5_K_M | 2,81 GB | 0,448501 | 75,09% | 0,394259 | 73,35% |
| Q6_K | 3,16 GB | 0,272090 | 79,91% | 0,246015 | 78,28% |
| Q8_0 | 4,08 GB | 0,042652 | 91,53% | 0,049414 | 89,51% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,73 GB (Q2_K) y 4,08 GB (Q8_0) solo para los pesos; hay que sumar la memoria para la caché KV, que crece con el contexto hasta 32K.
- GPUs recomendadas según la model card: RTX 4090 / 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB); Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: sí. Las cuantizaciones Q2_K a Q4_K_M caben en GPUs de 6-8 GB; Q8_0 requiere aproximadamente 5-6 GB con contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión cualquier frontend compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con servicios de endpoints. No se mencionan vLLM ni TGI, que no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Phi-4-mini-reasoning-GGUF (Xylolabs) | 3,84 B | 32K | GGUF | MIT | Cuantizaciones Q2_K-Q8_0 con métricas KL publicadas |
| microsoft/Phi-4-mini-reasoning | 3,84 B | 32K | safetensors | MIT | Modelo base original en BF16 |
| Otros modelos de razonamiento pequeños | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos de razonamiento de 3-4 B de otros proveedores) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: Q2_K retiene solo el 44% de acuerdo top-1 frente a BF16, por lo que no es adecuada para tareas sensibles a la precisión.
- Q4_K_M, pese a ser el punto medio habitual, solo alcanza un 65,80% de acuerdo top-1 en WikiText-2; para razonamiento estricto conviene Q5_K_M o superior.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; no se han publicado evaluaciones específicas de sesgo o factualidad en la información disponible.
- Idiomas soportados no documentados en esta ficha; el rendimiento en castellano no está verificado.
- La licencia MIT del modelo base permite uso comercial, pero conviene verificar los términos del modelo original de Microsoft antes de desplegarlo en producción.
- El contexto máximo de 32K requiere memoria adicional para la caché KV; en GPUs con poca VRAM habrá que reducirlo.
- No se confirma soporte de tool calling ni de visión en la información disponible.
- El repositorio tiene 0 likes y unas 3.846 descargas en la fecha de consulta; es una cuantización de terceros, no oficial de Microsoft.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
