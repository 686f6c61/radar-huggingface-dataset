# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la colección de cuantizaciones GGUF del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs para su uso con llama.cpp y herramientas compatibles. El modelo base tiene 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y está orientado a generación de texto conversacional. Esta ficha se centra en el repositorio cuantizado, que ofrece desde Q2_K (1,79 GB) hasta Q8_0 (4,38 GB), además de una escalera propia de cuantizaciones IQ de Xylolabs con precisiones por debajo de 4,5 bits por peso.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 4B en hardware de consumo, incluyendo tarjetas con 8-12 GB de VRAM en cuantizaciones bajas y tarjetas de 24 GB en Q8_0 con contexto de 32K. El autor proporciona métricas de fidelidad (divergencia KL y acuerdo top-1 frente a la referencia BF16) para cada nivel de cuantización, lo que facilita elegir el compromiso entre tamaño y calidad. La licencia es Apache 2.0.

La información disponible no incluye detalles sobre la arquitectura interna del modelo base, los datos de entrenamiento ni los idiomas soportados; estos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base XHToken/Spark-X2.6-4B; no se especifica en la información proporcionada) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,1B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; además IQ4_NL, IQ1_S, IQ2_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_M, IQ3_M, IQ3_S, IQ3_XXS (marcadas como pending) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura del modelo base XHToken/Spark-X2.6-4B (tipo de transformer, atención, capas, etc.), ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. Todo ello figura como no disponible.

Lo que sí se documenta es el proceso de cuantización: las cuantizaciones GGUF están calibradas con imatrix (importance matrix) y evaluadas frente a una referencia BF16 en GPU completa, midiendo divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out). Según la actualización del 9 de diciembre de 2026, la escalera de cuantizaciones es estrictamente monotónica en calidad. Las cuantizaciones IQ de Xylolabs por debajo de 4,5 bits por peso están pensadas para entornos con memoria limitada y aparecen marcadas como "pending" en la model card.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Ejecución local mediante llama.cpp y formatos GGUF compatibles con el ecosistema de inferencia local.
- Contexto de hasta 32K tokens según la tabla de hardware del autor.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en estación de trabajo: con Q8_0 (4,38 GB) y 32K de contexto, el modelo puede gestionar conversaciones multi-turno en una RTX 4090 o 3090 (24 GB) sin depender de servicios en la nube.
- Despliegue en portátiles y equipos con poca VRAM: las cuantizaciones Q2_K (1,79 GB) o IQ3_S (1,98 GB) permiten ejecutar el modelo en GPUs de 4-6 GB o en CPU, a costa de una menor fidelidad (KL de 1,28 en WikiText-2 para Q2_K frente a 0,005 en Q8_0).
- Prototipado de aplicaciones de texto en local: usar Q4_K_M (2,60 GB) como opción equilibrada (87,63% de acuerdo top-1 en held-out) para iterar rápidamente en pipelines de generación de texto con llama.cpp.
- Integración en entornos con restricciones de licencia: al ser Apache 2.0, el modelo puede incorporarse en productos comerciales sin obligaciones de copyleft, siempre que se cumplan las condiciones de atribución de la licencia.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y top-1 por nivel, útil para investigar el impacto de la cuantización en modelos de 4B y calibrar políticas de despliegue.
- Inferencia en Apple Silicon: la model card indica compatibilidad con Mac Studio M5 Max (128 GB) usando Q8_0 con contexto de 32K, adecuado para desarrollo local en macOS.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,79 GB | 1,283776 | 54,22% | 0,666529 | 61,65% |
| Q3_K_M | 2,17 GB | 0,351744 | 74,03% | 0,166171 | 80,69% |
| IQ4_XS | 2,38 GB | 0,155348 | 82,22% | 0,081670 | 86,33% |
| Q4_K_S | 2,43 GB | 0,160067 | 82,23% | 0,073105 | 87,01% |
| Q4_K_M | 2,60 GB | 0,167080 | 81,93% | 0,065449 | 87,63% |
| Q5_K_M | 2,98 GB | 0,055326 | 89,72% | 0,022816 | 92,47% |
| Q6_K | 3,38 GB | 0,021935 | 93,67% | 0,008554 | 95,48% |
| Q8_0 | 4,38 GB | 0,005312 | 97,08% | 0,001999 | 97,79% |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,22 GB (IQ1_S) y 4,38 GB (Q8_0) solo para pesos; hay que añadir la memoria de la caché KV según el contexto (hasta 32K).
- GPU recomendadas según la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí; en tarjetas de 24 GB con Q8_0 y en tarjetas de 4-8 GB con cuantizaciones Q2_K a Q4_K_M.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf Xylolabs/Spark-X2.6-4B-GGUF:Q4_K_M`), y por extensión cualquier runtime compatible con GGUF (Ollama, servidores basados en llama.cpp). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas (benchmarks) del modelo base ni de sus cuantizaciones, por lo que no es posible una comparativa cuantitativa fiable con alternativas de la misma categoría (modelos de aproximadamente 4B parámetros en GGUF). Comparativa: no disponible.

## Limitaciones y advertencias

- No hay información sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B, cabe esperar limitaciones propias del tamaño, aunque no hay datos que lo confirmen.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S, IQ2_*, IQ3_*, Q2_K) degradan notablemente la fidelidad: Q2_K baja al 54,22% de acuerdo top-1 en WikiText-2; deben usarse solo en entornos con memoria muy limitada.
- Varias cuantizaciones IQ de Xylolabs están marcadas como "pending" en la model card, lo que sugiere que pueden no estar finalizadas o verificadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin copyleft; no se indican restricciones adicionales.
- La arquitectura, el contexto máximo real y los datos de entrenamiento del modelo base no están documentados en esta ficha; conviene consultar la model card del modelo base XHToken/Spark-X2.6-4B antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio de assets de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
