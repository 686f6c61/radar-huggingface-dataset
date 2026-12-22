# Xylolabs/Qwen3-1.7B-GGUF

## Resumen

Xylolabs/Qwen3-1.7B-GGUF es un repositorio de cuantizaciones GGUF del modelo Qwen/Qwen3-1.7B, publicado por Xylolabs para su uso con llama.cpp y otros motores compatibles con el formato GGUF. El modelo base es un transformer denso de Qwen (familia Qwen3) con 2.031.739.904 parámetros totales (aproximadamente 2.03 mil millones), orientado a generación de texto conversacional y razonamiento.

El repositorio ofrece un conjunto amplio de cuantizaciones calibradas mediante imatrix, desde IQ1_S (0,53 GB) hasta Q8_0 (2,17 GB), lo que permite desplegar el modelo en hardware muy limitado, incluidas GPU consumer de 4 GB o superior y Apple Silicon, con contextos de hasta 32K según la model card. La licencia Apache 2.0 facilita el uso comercial y la redistribución.

Su relevancia actual radica en que permite ejecutar localmente un modelo de la familia Qwen3 con calidad razonable en equipos modestos, ofreciendo métricas de fidelidad (KL divergence y top-1 agreement frente a la referencia BF16) para elegir el nivel de cuantización según las restricciones de memoria y precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3; detalles de capas y atención no disponibles en la información proporcionada) |
| Parametros totales | 2.031.739.904 (aproximadamente 2,03 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K según la model card (con Q8_0 en hardware de 4 GB+) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, IQ3_M, IQ4_NL, IQ4_XS, Q2_K, Q3_K_M, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3-1.7B, un transformer denso de 2.031.739.904 parámetros desarrollado por Qwen. La model card del repositorio no detalla la arquitectura interna (número de capas, cabezas de atención, mecanismos de atención) ni los datos de entrenamiento del modelo base, por lo que esa información se considera no disponible en la documentación proporcionada.

La aportación específica de este repositorio es la cuantización del modelo base mediante GGUF con calibración imatrix, que ajusta los niveles de cuantización según la importancia de los pesos. La model card reporta métricas de fidelidad frente a la referencia BF16 GGUF en WikiText-2 y en prosa reservada (held-out), incluyendo divergencia KL y acuerdo top-1, lo que permite seleccionar el equilibrio entre tamaño y precisión. No se menciona en la información disponible si el modelo base emplea RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation; etiqueta "conversational").
- Razonamiento y respuesta a instrucciones propias de la familia Qwen3 (el modelo base es Qwen/Qwen3-1.7B; la model card no detalla capacidades específicas adicionales).
- Ejecución local mediante llama.cpp y motores compatibles con GGUF.
- Uso con cuantizaciones desde IQ1_S hasta Q8_0, permitiendo ajustar calidad y memoria.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling, function calling, agentes o capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en equipos modestos: con la cuantización Q4_K_M (1,28 GB) o Q8_0 (2,17 GB), el modelo puede ejecutarse en GPU de 4 GB o Apple Silicon para mantener conversaciones multi-turno con contexto de hasta 32K, sin depender de servicios en la nube.
- Prototipado de aplicaciones de texto en portátiles: usar IQ4_XS (1,18 GB) o Q4_K_S (1,24 GB) permite integrar generación de texto en herramientas de desarrollo local con un equilibrio razonable entre tamaño y fidelidad (acuerdo top-1 de aproximadamente 88% según la model card).
- Despliegue en entornos con memoria muy restringida: las cuantizaciones IQ1_S (0,53 GB) e IQ2_M (0,69 GB) permiten ejecutar el modelo en dispositivos con menos de 1 GB de memoria de pesos, a costa de una fidelidad menor (por ejemplo, IQ1_S reporta 16,60% de acuerdo top-1 en WikiText-2).
- Evaluación y experimentación con cuantizaciones: las métricas de KL y top-1 publicadas permiten comparar niveles de cuantización (por ejemplo, Q5_K_M con 93,45% de acuerdo top-1 frente a Q8_0 con 97,50%) y elegir el punto de operación adecuado para cada aplicación.
- Generación de texto por lotes en CPU: mediante llama.cpp en CPU, con cuantizaciones Q4_K_M o Q5_K_M, para tareas de generación de texto sin requisitos de baja latencia.
- Integración en pipelines de desarrollo con llama-cli: el comando `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M` permite descargar y ejecutar el modelo directamente desde Hugging Face, útil para pruebas rápidas y scripts de automatización.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a la referencia BF16 GGUF (divergencia KL media y acuerdo top-1 en WikiText-2 y en prosa reservada). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 0,53 GB | 5,579801 | 16,60% | 4,565877 | 13,69% |
| IQ1_M | 0,55 GB | 4,290259 | 25,65% | 3,537273 | 22,33% |
| IQ2_XXS | 0,59 GB | 4,221411 | 29,09% | 3,397448 | 25,27% |
| IQ2_M | 0,69 GB | 3,256680 | 35,46% | 2,704821 | 34,19% |
| IQ2_XS | 0,73 GB | 1,211903 | 57,13% | 1,431797 | 50,81% |
| IQ3_XXS | 0,77 GB | 2,494167 | 40,34% | 2,347566 | 37,65% |
| IQ2_S | 0,79 GB | 0,869251 | 62,83% | 0,933962 | 59,81% |
| Q2_K | 0,88 GB | 0,535481 | 71,05% | 0,696087 | 65,39% |
| IQ3_S | 1,00 GB | 0,247392 | 79,45% | 0,278682 | 78,22% |
| IQ3_M | 1,03 GB | 0,186669 | 82,36% | 0,203844 | 80,69% |
| IQ4_NL | 1,05 GB | 0,074549 | 88,40% | 0,078751 | 87,86% |
| Q3_K_M | 1,07 GB | 0,173089 | 83,28% | 0,201476 | 80,96% |
| IQ4_XS | 1,18 GB | 0,077986 | 88,36% | 0,083841 | 87,41% |
| Q4_K_S | 1,24 GB | 0,064579 | 89,28% | 0,065105 | 88,60% |
| Q4_K_M | 1,28 GB | 0,060707 | 89,83% | 0,060003 | 89,14% |
| Q5_K_M | 1,47 GB | 0,023418 | 93,45% | 0,023577 | 92,66% |
| Q6_K | 1,67 GB | 0,010279 | 95,67% | 0,009906 | 95,56% |
| Q8_0 | 2,17 GB | 0,003164 | 97,50% | 0,003146 | 97,47% |

## Requisitos de hardware

- VRAM estimada para inferencia: según la cuantización elegida, desde aproximadamente 0,53 GB (IQ1_S) hasta 2,17 GB (Q8_0) solo para los pesos; hay que añadir la memoria de la caché KV para el contexto.
- La model card indica que el modelo cabe en GPU de 4 GB o superior y en Apple Silicon Macs con hasta 32K de contexto usando Qwen3-1.7B-Q8_0.gguf (2,2 GB).
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la información proporcionada; el requisito indicado es una GPU con 4 GB o más de memoria.
- Cabe en GPU consumer: sí, según la model card, en GPU de 4 GB o más.
- Opciones de despliegue: llama.cpp (con `llama-cli -hf Xylolabs/Qwen3-1.7B-GGUF:Q4_K_M`), y motores compatibles con GGUF; la compatibilidad con vLLM, Ollama o TGI no se detalla en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks estándar ni de modelos comparables en la información proporcionada. La comparación se limita a las características conocidas:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-GGUF | 2,03 B | Hasta 32K (según model card) | Apache 2.0 | GGUF | Cuantizaciones imatrix de Qwen3-1.7B, de IQ1_S a Q8_0 |
| Qwen/Qwen3-1.7B | 2,03 B (modelo base) | No disponible en la información proporcionada | Apache 2.0 (según el repositorio) | No disponible | Modelo base sin cuantizar |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos de otros modelos comparables |

## Limitaciones y advertencias

- Las cuantizaciones agresivas (IQ1_S, IQ1_M, IQ2_XXS) presentan una fidelidad muy baja frente a la referencia BF16: IQ1_S solo alcanza un 16,60% de acuerdo top-1 en WikiText-2 y un 13,69% en held-out, con divergencias KL superiores a 4,5. No son adecuadas para tareas que requieran precisión.
- El modelo base tiene 2,03 B de parámetros, por lo que su capacidad de razonamiento y conocimiento es limitada en comparación con modelos de mayor tamaño; existe riesgo de alucinación, aunque no se han publicado tasas específicas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se cumplan las condiciones de la licencia (incluir aviso de copyright y licencia).
- Caveat para producción: las métricas publicadas son de fidelidad frente a la referencia BF16 en WikiText-2 y prosa reservada, no de rendimiento en tareas downstream; conviene validar la cuantización elegida en el caso de uso concreto.
- El repositorio ocupa 18,7 GB en total por incluir todas las cuantizaciones; en despliegues solo se necesita descargar el archivo de la cuantización seleccionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-1.7b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
