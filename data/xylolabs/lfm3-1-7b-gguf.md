# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es una colección de cuantizaciones en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por Xylolabs para su uso con llama.cpp. El modelo base lo desarrolla Liquid AI dentro de su familia LFM3 (Liquid Foundation Models, tercera generación) y cuenta con 1.728.801.600 parámetros. Esta ficha se centra en la distribución GGUF, que incluye 18 variantes cuantizadas calibradas con matriz de importancia (imatrix) y evaluadas frente a una referencia BF16.

La relevancia de esta publicación es práctica: ofrece un rango completo de cuantizaciones desde Q8_0 (1,846 GB) hasta IQ1_S (0,487 GB), con métricas de divergencia KL y acuerdo top-1 medidas de forma homogénea, lo que permite elegir el compromiso precisión/memoria con datos objetivos. El repositorio acumula 26.959 descargas, lo que indica adopción real en despliegues locales.

El modelo base está orientado a conversación y se distribuye bajo la licencia LFM Open License v1.0, que impone condiciones específicas para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantización | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, Q4_K_S, IQ4_NL, MIX-IQ4_XS, MIX-Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, MIX-Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF (con imatrix) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base LiquidAI/LFM3-1.7B: no se especifica si es un transformer denso, un modelo híbrido con capas de espacio de estados o una variante MoE. Tampoco se publican en la model card el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización realizado por Xylolabs: la conversión del checkpoint original (commit `f382538cba9c`) a GGUF y la cuantización de los pesos mediante una matriz de importancia (imatrix). Las variantes con prefijo MIX emplean una mezcla de tipos de cuantización por capa en lugar de un tipo uniforme, lo que mejora la relación precisión/tamaño. La evaluación se realizó calculando la divergencia KL y el acuerdo top-1 de cada fichero frente a una referencia BF16 GGUF sobre WikiText-2 (80 fragmentos), datos de chat (40 fragmentos) y texto reservado (40 fragmentos).

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Razonamiento y respuesta a instrucciones: no hay documentación específica en la información disponible.
- Generación de código y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.

## Casos de uso

- Inferencia local en CPU: las variantes de menor tamaño (IQ1_S con 0,487 GB, IQ2_XXS con 0,572 GB) permiten ejecutar el modelo en equipos sin GPU mediante llama.cpp, a costa de una precisión muy reducida (acuerdo top-1 del 23,23 % en IQ1_S).
- Despliegue en GPU de consumo con cuantización Q4: MIX-Q4_K_M ocupa 1,092 GB con un acuerdo top-1 del 91,05 % y una KL media de 0,031656, lo que lo hace adecuado para portátiles y tarjetas con 4-8 GB de VRAM en tareas conversacionales.
- Aplicaciones de chat en tiempo real: el tamaño reducido del modelo y su orientación conversacional permiten respuestas de baja latencia en entornos de escritorio o embebidos.
- Prototipado y evaluación de pipelines: el rango de 18 cuantizaciones con métricas de precisión publicadas permite seleccionar la variante adecuada para cada presupuesto de memoria antes de pasar a producción.
- Integración en herramientas de desarrollo local: al ser GGUF compatible con llama.cpp (build b12531 o superior), puede integrarse en asistentes de código locales o interfaces de chat sin depender de servicios en la nube.
- Experimentación académica con modelos pequeños: útil como baseline de 1,7B parámetros para comparar técnicas de cuantización (Q frente a IQ, uniforme frente a MIX) con datos de KL y top-1 ya medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL media | Top-1 | Uso |
|---|---:|---:|---:|---|
| Q8_0 | 1,846 GB | 0,003359 | 96,94 % | - |
| MIX-Q6_K | 1,427 GB | 0,006900 | 95,78 % | - |
| MIX-Q5_K_M | 1,259 GB | 0,016603 | 93,54 % | - |
| MIX-Q4_K_M | 1,092 GB | 0,031656 | 91,05 % | - |
| Q4_K_S | 1,053 GB | 0,098428 | 84,74 % | - |
| IQ4_NL | 1,050 GB | 0,132349 | 82,73 % | - |
| MIX-IQ4_XS | 1,000 GB | 0,073172 | 86,93 % | - |
| MIX-Q3_K_M | 0,872 GB | 0,144616 | 82,00 % | memoria limitada |
| IQ3_M | 0,869 GB | 0,263641 | 75,62 % | memoria limitada |
| IQ3_S | 0,855 GB | 0,308602 | 73,76 % | memoria limitada |
| IQ3_XXS | 0,750 GB | 0,459513 | 68,45 % | memoria limitada |
| MIX-Q2_K | 0,651 GB | 0,399973 | 70,23 % | memoria limitada |
| IQ2_M | 0,650 GB | 0,576009 | 65,23 % | memoria limitada |
| IQ2_S | 0,629 GB | 0,907635 | 57,20 % | memoria limitada |
| IQ2_XS | 0,616 GB | 1,079483 | 53,55 % | memoria limitada |
| IQ2_XXS | 0,572 GB | 1,666535 | 43,83 % | memoria limitada |
| IQ1_M | 0,519 GB | 2,390391 | 33,88 % | memoria limitada |
| IQ1_S | 0,487 GB | 3,211992 | 23,23 % | memoria limitada |

Las variantes por debajo de 4,5 bits por peso están marcadas por el autor como destinadas a entornos con memoria restringida.

## Requisitos de hardware

- VRAM para inferencia: los pesos van de 0,487 GB (IQ1_S) a 1,846 GB (Q8_0); hay que sumar memoria para el runtime y la caché KV, no cuantificada en los datos publicados.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: el modelo cabe con holgura en cualquier GPU de consumo actual; con MIX-Q4_K_M (1,092 GB) o Q8_0 (1,846 GB) más caché KV, incluso tarjetas con 4-8 GB de VRAM son suficientes.
- Opciones de despliegue: llama.cpp (build b12531 o superior con soporte LFM3), tanto con inferencia en CPU como con offload a GPU. El repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible.
- Ejemplo de ejecución de la model card: `llama-cli -m LFM3-1.7B-MIX-Q4_K_M.gguf -c 4096 -p "Explain how a heat pump works." -n 128`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base frente a alternativas, por lo que la comparativa se limita a características estructurales:

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| LFM3-1.7B (esta ficha) | 1,73B | no disponible | LFM Open License v1.0 | Sí (18 cuantizaciones) |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible |

El autor menciona en la model card la existencia de "rivals" evaluados con la misma referencia BF16, pero los resultados no están incluidos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; es un modelo de 1,7B parámetros, por lo que la fiabilidad factual debe validarse en el caso de uso concreto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; el ejemplo de la model card usa 4096 tokens de contexto.
- Restricciones de licencia: la LFM Open License v1.0 ("other") impone condiciones específicas para uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en producción.
- Cuantizaciones de baja precisión: por debajo de 4,5 bits por peso (MIX-Q3_K_M hacia abajo), el acuerdo top-1 cae por debajo del 83 % y la divergencia KL crece de forma marcada; IQ1_S alcanza solo el 23,23 % de acuerdo top-1, lo que lo hace inadecuado para tareas que requieran fidelidad.
- Dependencia de versión: requiere llama.cpp b12531 o superior con soporte LFM3; versiones anteriores no cargarán el modelo correctamente.
- Arquitectura y entrenamiento sin documentar: la ausencia de detalles sobre la arquitectura del modelo base dificulta evaluar sus capacidades más allá de la generación conversacional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Commit del checkpoint base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/lfm3-1.7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Blog de Liquid AI sobre LFM3: https://www.liquid.ai/blog/lfm3
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Consola de Liquid AI: https://console.liquid.ai/dashboard
- Paper referenciado (arXiv): 2612.00514
