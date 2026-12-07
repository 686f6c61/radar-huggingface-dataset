# Xylolabs/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Qwen3-VL-4B-Instruct-GGUF es una colección de cuantizaciones GGUF del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba y redistribuido por Xylolabs para su uso con llama.cpp. El modelo base resuelve tareas de generación de texto y comprensión de visión-lenguaje con un tamaño compacto de 4.022 millones de parámetros, lo que lo sitúa en el rango de modelos que pueden ejecutarse en hardware de consumo.

Esta ficha cubre específicamente la versión cuantizada publicada por Xylolabs, que ofrece una escalera de cuantizaciones calibradas con imatrix desde Q2_K hasta Q8_0, con evaluación de divergencia KL frente a la referencia BF16. La publicación incluye métricas de fidelidad por cuantización, lo que permite elegir el compromiso adecuado entre tamaño en disco y degradación de la salida.

La relevancia actual radica en la posibilidad de desplegar un modelo con capacidades de visión en GPUs de consumo (desde 24 GB) y en equipos Apple Silicon, manteniendo una licencia Apache 2.0 permisiva para uso comercial. El contexto máximo documentado en las tablas de hardware de la model card es de 32K tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-VL; transformer multimodal según nomenclatura, sin detalle en la información proporcionada) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (no es MoE según los datos disponibles) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base Qwen3-VL-4B-Instruct (tipo de atención, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO). El identificador del modelo base es Qwen/Qwen3-VL-4B-Instruct, con revisión `ebb281ec`, y la relación declarada es de cuantización.

La contribución técnica de esta publicación es la cuantización calibrada con imatrix de la escalera completa Q2_K a Q8_0, junto con una evaluación de fidelidad frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y prosa reservada. Los pesos se distribuyen en formato GGUF para su uso con llama.cpp.

## Capacidades

- Generación de texto conversacional (pipeline declarado: text-generation).
- Capacidades de visión-lenguaje heredadas del modelo base Qwen3-VL (el nombre del modelo base indica VL, aunque la model card no detalla las tareas concretas).
- Ejecución local mediante llama.cpp con el comando `llama-cli -hf Xylolabs/Qwen3-VL-4B-Instruct-GGUF:Q4_K_M`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de consumo: con la cuantización Q4_K_M (2,50 GB) el modelo cabe holgadamente en una RTX 4090 o 3090 de 24 GB, permitiendo inferencia privada sin conexión a servicios externos.
- Prototipado de aplicaciones de visión-lenguaje: al derivar de un modelo VL, permite experimentar con tareas de imagen y texto en local antes de escalar a variantes mayores.
- Evaluación comparativa de cuantizaciones: las métricas de divergencia KL y acuerdo top-1 publicadas permiten seleccionar la cuantización adecuada según la tolerancia a degradación (por ejemplo, Q5_K_M con 95,50% de acuerdo top-1 frente a Q8_0 con 98,22%).
- Integración en pipelines de CI/CD para pruebas de modelos: el formato GGUF y el comando de una línea facilitan automatizar pruebas de regresión de calidad de generación.
- Asistentes conversacionales de bajo coste: el tamaño de 4B y las cuantizaciones de 1,67 GB (Q2_K) permiten ejecución en hardware modesto para tareas de chat con contexto de hasta 32K tokens.
- Distribución en equipos Apple Silicon: la model card documenta ejecución en Mac Studio M5 Max con 128 GB usando Q8_0 a 32K de contexto, útil para desarrollo en macOS.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,336552 | 76,05% | 0,353277 | 75,66% |
| Q3_K_M | 2,08 GB | 0,109679 | 86,50% | 0,107540 | 86,75% |
| IQ4_XS | 2,27 GB | 0,040277 | 91,82% | 0,036905 | 91,78% |
| Q4_K_S | 2,38 GB | 0,037197 | 91,94% | 0,037601 | 91,64% |
| Q4_K_M | 2,50 GB | 0,034793 | 92,48% | 0,031710 | 92,32% |
| Q5_K_M | 2,89 GB | 0,014166 | 95,50% | 0,012058 | 95,50% |
| Q6_K | 3,31 GB | 0,005376 | 96,76% | 0,005425 | 96,53% |
| Q8_0 | 4,28 GB | 0,001742 | 98,22% | 0,001975 | 98,19% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 1,67 GB (Q2_K) hasta 4,28 GB (Q8_0) solo para los pesos; el contexto adicional consume memoria extra.
- GPUs recomendadas según la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB), todas con Q8_0 a 32K de contexto.
- Cabe en GPU de consumo: sí; con Q4_K_M (2,50 GB) o Q5_K_M (2,89 GB) en GPUs de 8-12 GB, y Q8_0 en GPUs de 24 GB o más.
- Apple Silicon: documentado en Mac Studio M5 Max (128 GB) con Q8_0 a 32K.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf ...`); otros motores no se detallan en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La información proporcionada solo menciona LFM3-VL-2B-GGUF (LiquidAI, 2B, ~4 GB VRAM en Q4_K_M) como modelo de visión comparable en el listado de Infersec. No se dispone de datos suficientes para una comparativa completa de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-GGUF (Xylolabs) | 4,02B | 32K | Apache 2.0 | GGUF |
| LFM3-VL-2B-GGUF (LiquidAI) | 2B | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente a modelos generativos de 4B; no cuantificado en la información disponible.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) muestran degradación notable: Q2_K baja al 76,05% de acuerdo top-1, lo que puede afectar tareas sensibles a la fidelidad.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-4B-Instruct.
- El contexto documentado en las tablas de hardware es de 32K; no se confirma si el modelo base soporta ventanas mayores.
- No se detallan capacidades de tool calling ni de agentes, por lo que no deben asumirse en producción sin verificación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Listado de modelos recomendados (Infersec): https://infersec.ai/recommended-models
