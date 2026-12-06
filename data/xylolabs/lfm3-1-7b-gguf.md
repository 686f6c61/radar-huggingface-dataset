# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la conversión a formato GGUF del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje de 1.728 millones de parámetros desarrollado originalmente por Liquid AI. Esta versión, publicada por Xylolabs, distribuye el checkpoint en ocho niveles de cuantización (desde BF16 sin pérdida hasta Q2_K) junto con una matriz de importancia para calibración, pensada para su uso con llama.cpp.

El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a inferencia eficiente en dispositivos con recursos limitados. Con 1.7B parámetros, se posiciona en la gama de modelos pequeños que pueden ejecutarse en CPU o en GPUs de consumo, lo que lo hace relevante para despliegues locales, prototipado rápido y aplicaciones donde la privacidad o el coste de inferencia son críticos.

La aportación principal de esta ficha es la cuantización: Xylolabs proporciona métricas de divergencia KL y acuerdo top-1 frente al BF16 de referencia sobre WikiText-2, datos de chat y texto reservado, lo que permite elegir el nivel de compresión adecuado según las restricciones de memoria. La licencia es LFM Open License v1.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 4096) |
| Tipos de cuantización | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q2_K |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LFM3-1.7B en la información proporcionada. El modelo original es de Liquid AI y esta versión es una conversión a GGUF realizada por Xylolabs, que aplicó cuantización con matriz de importancia (imatrix) sobre el checkpoint upstream en la revisión `f382538cba9c99c6706a608e91c567c7b530b751`.

El proceso de cuantización de Xylolabs emplea calibración con matriz de importancia y evalúa cada nivel comparándolo con el BF16 de referencia mediante divergencia KL y acuerdo top-1 sobre tres particiones (WikiText-2, chat y texto reservado). Los niveles de 4.5 bits por peso o superiores retienen todos los ítems correctos del BF16 y superan al Q4_K_M estándar de llama.cpp (KL media 0.055928 frente a 0.118317). No se detalla la composición del dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y se distribuye con formato de chat.
- Inferencia local en CPU y GPU mediante llama.cpp (se requiere la versión b12531 o superior con soporte LFM3).
- Cuantización flexible: ocho niveles que permiten ajustar el equilibrio entre calidad y memoria, desde BF16 (3,47 GB) hasta Q2_K (0,65 GB).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con infraestructura de despliegue estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Prototipado local en portátil: con la cuantización Q4_K_M (1,09 GB) el modelo cabe en cualquier equipo moderno y permite iterar sobre prompts y flujos conversacionales sin depender de APIs externas.
- Aplicaciones de escritorio con privacidad: al ejecutarse íntegramente en local mediante llama.cpp, los datos del usuario no salen del dispositivo, adecuado para asistentes personales o herramientas internas con información sensible.
- Despliegue en dispositivos con memoria limitada: la variante Q2_K (0,65 GB) permite ejecutar el modelo en entornos con menos de 1 GB de RAM para pesos, útil en sistemas embebidos o contenedores pequeños.
- Generación de texto en pipelines por lotes: la versión Q8_0 (1,85 GB) mantiene una KL media de 0.003382 frente a BF16, suficiente para tareas de clasificación, resumen o extracción donde la fidelidad importa.
- Chat de soporte de baja latencia: el tamaño reducido del modelo permite respuestas rápidas en CPU, adecuado para asistentes conversacionales sencillos con contexto moderado (el ejemplo oficial usa 4096 tokens).
- Evaluación comparativa de cuantizaciones: la matriz de importancia y las métricas publicadas permiten a investigadores medir el impacto de la compresión en un modelo pequeño concreto antes de adoptarlo en producción.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización frente al BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Cuantización | Bytes | bpw | KL media | Wiki top-1 | Chat top-1 | Held top-1 | Strict | Key | Ítems BF16 retenidos |
|---|---|---|---|---|---|---|---|---|---|
| BF16 | 3.466.625.568 | 16.0418 | 0.000000 | 100.000% | 99.980% | 100.000% | 3/6 | 4/6 | 4/4 |
| Q8_0 | 1.846.237.920 | 8.5434 | 0.003382 | 97.108% | 97.843% | 95.882% | 3/6 | 4/6 | 4/4 |
| MIX-Q6_K | 1.427.634.912 | 6.6064 | 0.011109 | 94.706% | 96.167% | 93.471% | 3/6 | 4/6 | 4/4 |
| MIX-Q5_K_M | 1.258.660.320 | 5.8244 | 0.024086 | 92.103% | 94.206% | 91.225% | 2/6 | 5/6 | 4/4 |
| MIX-Q4_K_M | 1.092.491.744 | 5.0555 | 0.055928 | 88.951% | 90.225% | 86.206% | 2/6 | 4/6 | 4/4 |
| MIX-IQ4_XS | 999.981.792 | 4.6274 | 0.098494 | 85.230% | 87.882% | 81.471% | 3/6 | 4/6 | 4/4 |
| MIX-Q3_K_M | 872.241.888 | 4.0363 | 0.204621 | 79.775% | 83.157% | 72.863% | 2/6 | 4/6 | 4/4 |
| MIX-Q2_K | 651.650.016 | 3.0155 | 0.491281 | 67.422% | 71.843% | 63.235% | 1/6 | 4/6 | 4/4 |

Control Q4_K_M estándar de llama.cpp: KL media 0.118317; strict 2/6; key 4/6; ítems BF16 retenidos 4/4. El MIX-Q4_K_M de Xylolabs mejora la KL media más de un 50% respecto al control. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 3,47 GB (BF16), 1,85 GB (Q8_0), 1,43 GB (Q6_K), 1,26 GB (Q5_K_M), 1,09 GB (Q4_K_M), 1,00 GB (IQ4_XS), 0,87 GB (Q3_K_M), 0,65 GB (Q2_K). Hay que sumar memoria para runtime y caché KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; para BF16 se recomienda 4 GB o más. No se especifican modelos concretos.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs de consumo con 4 GB o más (GTX 1650, RTX 3050, etc.). La Q4_K_M cabe incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (versión b12531 o superior con soporte LFM3), en modo CLI o servidor; también es compatible con Ollama y otros frontends basados en llama.cpp. No se confirma soporte en vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas estándar para comparar con alternativas de la misma categoría. La única comparación publicada es frente al Q4_K_M estándar de llama.cpp para el mismo modelo base:

| Modelo | Parámetros | Contexto | KL media (Q4_K_M) | Licencia |
|---|---|---|---|---|
| Xylolabs LFM3-1.7B-GGUF (MIX-Q4_K_M) | 1,73B | no disponible | 0,055928 | LFM Open 1.0 |
| llama.cpp Q4_K_M estándar (mismo LFM3) | 1,73B | no disponible | 0,118317 | LFM Open 1.0 |

Comparativa con modelos de otros autores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M y Q2_K) degradan notablemente la fidelidad: la KL media sube a 0,20 y 0,49 respectivamente, y el acuerdo top-1 en texto reservado cae al 72,9% y 63,2%. El propio autor las marca como "para uso con memoria limitada".
- El modelo base tiene 1,7B parámetros, por lo que su capacidad de razonamiento complejo, matemáticas y código es limitada en comparación con modelos mayores. No se han publicado benchmarks que lo confirmen.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de este tamaño.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés sin evaluación previa.
- La licencia LFM Open License v1.0 impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache 2.0 o MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que la cuantización es muy reciente y no ha sido validada por la comunidad.
- La fecha de creación (2026-12-06) y la referencia al paper arXiv:2612.00514 deben tratarse con cautela: no se ha verificado su contenido en la información disponible.
- El contexto máximo no está documentado; el ejemplo oficial usa 4096 tokens, pero no se confirma que sea el límite.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revisión upstream empleada: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (no verificado): arXiv:2612.00514
- Licencia: LICENSE (incluida en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
- Benchmarks detallados: BENCHMARKS.md (incluido en el repositorio)
- CSV de precisión por tamaño: accuracy-by-size.csv (incluido en el repositorio)
