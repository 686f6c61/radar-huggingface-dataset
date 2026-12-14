# Xylolabs/Aion-1.0-Instruct-2.3B-GGUF

## Resumen

Aion 1.0 Instruct 2.3B GGUF es la versión cuantizada en formato GGUF del modelo Aion 1.0 Instruct 2.3B desarrollado por Microsoft, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje de 2.288 millones de parámetros orientado a generación de texto conversacional, con soporte para ocho idiomas (inglés, alemán, español, portugués, italiano, francés, chino y japonés) y una ventana de contexto de 32.768 tokens según los ejemplos de ejecución de la model card.

La relevancia de esta ficha radica en que el modelo base emplea una arquitectura denominada `aion` que no está soportada por llama.cpp estándar, por lo que Xylolabs distribuye un parche (`aion-llama.cpp.patch`) que debe aplicarse sobre un commit concreto del repositorio para poder ejecutar los pesos. Esto convierte a esta publicación en la vía práctica para desplegar el modelo en entornos locales y de borde con llama.cpp.

El repositorio incluye un conjunto amplio de cuantizaciones que van desde F16 (4,59 GB) hasta IQ1_S (0,683 GB), junto con una matriz de importancia y métricas de divergencia KL frente a una referencia en transformers f32 sobre pesos BF16, lo que permite elegir el compromiso entre tamaño y fidelidad de forma informada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | aion (transformer; requiere parche en llama.cpp) |
| Parámetros totales | 2.288.831.488 (2,3B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (según ejemplos de ejecución con `-c 32768`) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es `microsoft/Aion-1.0-Instruct-2.3B` y que su arquitectura se identifica como `aion`, una arquitectura que llama.cpp estándar no reconoce y para la que se distribuye un parche específico. No se detallan en la model card proporcionada los pormenores internos de la arquitectura (número de capas, dimensiones ocultas, mecanismo de atención, posible uso de atención lineal o híbrida, etc.), por lo que esos datos deben considerarse no disponibles en esta ficha.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. La model card de esta publicación se centra en el proceso de cuantización, no en el entrenamiento del modelo base. La innovación técnica destacable de esta ficha es el propio pipeline de cuantización de Xylolabs, que incluye una matriz de importancia (`Aion-1.0-Instruct-2.3B.imatrix.gguf`) y cuantizaciones por debajo de 4,5 bits por peso pensadas para entornos con memoria limitada.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat aplicada mediante `--jinja`.
- Soporte multilingüe en ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés.
- Razonamiento y generación de texto general orientada a instrucciones (modelo Instruct).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Ejecución local con llama.cpp (llama-server y llama-cli) mediante parche de arquitectura.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente conversacional local en español: el modelo puede gestionar diálogos multi-turno gracias a su ventana de 32K tokens y a su soporte nativo del español, adecuado para despliegues en escritorio o en servidores pequeños sin dependencia de la nube.
- Chatbot de atención al cliente en entornos con recursos limitados: con cuantizaciones IQ4_XS (1,28 GB) o Q4_K_M (1,57 GB) puede ejecutarse en GPUs de consumo, manteniendo una fidelidad de top-1 del 92-95 % frente a la referencia.
- Generación de texto y resúmenes multilingües: útil para procesar documentación en inglés, alemán, francés, italiano, portugués, chino o japonés en un mismo pipeline, aprovechando el soporte de ocho idiomas.
- Prototipado e investigación en NLP: al ser un modelo pequeño con licencia MIT, es adecuado para experimentos académicos, ablaciones y evaluación de técnicas de cuantización sin restricciones de uso comercial.
- Despliegue en dispositivos de borde o sistemas embebidos con memoria reducida: las cuantizaciones IQ2 e IQ1 (desde 0,683 GB) permiten ejecución en hardware con muy poca VRAM, a costa de una caída notable de fidelidad (top-1 del 77-83 % en Q2_K).
- Integración en pipelines de generación aumentada por recuperación (RAG): la ventana de 32K tokens permite insertar contextos documentales extensos en la consulta, y el formato GGUF facilita el despliegue con llama-server como backend compatible con endpoints.
- Evaluación comparativa de cuantizaciones: la matriz de importancia y las métricas KL/top-1 publicadas permiten seleccionar el punto óptimo entre tamaño y calidad para una aplicación concreta.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a una referencia en transformers f32 sobre pesos BF16:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| F16 | 4,59 GB | 0,00027 | 98,92 % | 0,00019 | 99,25 % | 0,00025 | 98,96 % |
| Q8_0 | 2,44 GB | 0,00212 | 97,61 % | 0,00180 | 98,12 % | 0,00238 | 97,25 % |
| Q6_K | 2,03 GB | 0,00272 | 97,17 % | 0,00292 | 97,65 % | 0,00320 | 96,97 % |
| Q5_K_M | 1,77 GB | 0,00404 | 96,34 % | 0,00388 | 97,30 % | 0,00454 | 96,43 % |
| Q4_K_M | 1,57 GB | 0,00716 | 95,24 % | 0,00656 | 96,46 % | 0,00787 | 95,31 % |
| Q4_K_S | 1,40 GB | 0,01446 | 93,84 % | 0,01298 | 95,16 % | 0,01687 | 93,16 % |
| IQ4_XS | 1,28 GB | 0,02268 | 92,24 % | 0,02136 | 93,87 % | 0,02575 | 91,43 % |
| IQ3_M | 1,18 GB | 0,04580 | 89,40 % | 0,04892 | 90,67 % | 0,05419 | 87,92 % |
| Q2_K | 1,01 GB | 0,17564 | 79,48 % | 0,17004 | 83,64 % | 0,20950 | 77,38 % |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 0,7 GB (IQ1_S) hasta 4,6 GB (F16), más el espacio para el contexto KV; con 32K de contexto el consumo adicional puede ser significativo y depende de la implementación.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada) y GPUs de centro de datos con 141-192 GB.
- Cabe en GPU de consumo: sí; con cuantizaciones Q4_K_M o inferiores puede ejecutarse en GPUs con 4-8 GB de VRAM, y en F16 en GPUs de 24 GB o más.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con el parche `aion-llama.cpp.patch` aplicado sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`; se requiere `--jinja`. No se documenta soporte en vLLM, TGI, Ollama u otros motores en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparativas publicadas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable con alternativas de la misma categoría. A modo orientativo, modelos de tamaño similar (entorno a 2-3B parámetros) con licencia permisiva y soporte GGUF incluyen Qwen2.5-3B-Instruct, Llama-3.2-3B-Instruct y Gemma-2-2B-it, pero no se han publicado en esta ficha métricas comparables de Aion 1.0 frente a ellos.

| Modelo | Parámetros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Aion 1.0 Instruct 2.3B | 2,3B | 32K | MIT | Sí (con parche) |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Sí |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | Sí |
| Gemma-2-2B-it | 2,6B | 8K | Gemma Terms | Sí |

Los datos de contexto y licencia de los modelos comparados se ofrecen a título orientativo; no se dispone de métricas de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- La arquitectura `aion` no está soportada por llama.cpp estándar: es imprescindible aplicar el parche `aion-llama.cpp.patch` sobre el commit indicado, lo que añade fricción operativa y riesgo de incompatibilidad con futuras versiones.
- El flag `--jinja` es obligatorio para el correcto funcionamiento de la plantilla de chat.
- Riesgo de alucinación inherente a modelos de 2,3B parámetros; no se han publicado evaluaciones de factualidad en la información disponible.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3, IQ2, IQ1) están pensadas para entornos con memoria limitada y presentan degradación notable: Q2_K cae a un top-1 del 77-83 % frente a la referencia.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- El soporte multilingüe está declarado para ocho idiomas, pero no se han publicado métricas por idioma; el rendimiento en español, chino o japonés puede ser inferior al del inglés.
- La licencia MIT del repositorio GGUF permite uso comercial, pero conviene verificar la licencia del modelo base `microsoft/Aion-1.0-Instruct-2.3B` antes de desplegarlo en producción.
- Algunas cuantizaciones de Xylolabs figuran como "pending" en la model card, por lo que su disponibilidad y validación pueden no estar completas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Parche de llama.cpp: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/aion-llama.cpp.patch
- Matriz de importancia: https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-GGUF/resolve/main/Aion-1.0-Instruct-2.3B.imatrix.gguf
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
