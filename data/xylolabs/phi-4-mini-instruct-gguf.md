# Xylolabs/Phi-4-mini-instruct-GGUF

## Resumen

Phi-4-mini-instruct-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo microsoft/Phi-4-mini-instruct, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 3.836.021.856 parámetros (aproximadamente 3,8 mil millones), entrenado por Microsoft y distribuido bajo licencia MIT. Esta versión no introduce cambios en la arquitectura ni en los pesos más allá de la cuantización: su valor está en ofrecer una escalera completa de cuantizaciones calibradas con imatrix, desde Q2_K hasta Q8_0, con métricas de divergencia KL frente a la referencia BF16.

La relevancia de esta ficha radica en que permite desplegar un modelo de casi 4 mil millones de parámetros en hardware de consumo con pérdidas de calidad medibles y documentadas. El autor publica la divergencia KL media y la tasa de acuerdo top-1 frente al GGUF BF16 sobre WikiText-2 y prosa reservada, lo que facilita elegir el nivel de cuantización adecuado según la VRAM disponible y la tolerancia a la degradación.

El contexto soportado, según la tabla de hardware del autor, es de 32K tokens. El modelo está pensado para generación de texto conversacional y tareas de instrucción general, y su tamaño compacto lo hace apto para entornos con recursos limitados, incluyendo GPUs de consumo y equipos Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-4-mini-instruct de Microsoft); esta publicación es una cuantización GGUF |
| Parámetros totales | 3.836.021.856 (aproximadamente 3,8 mil millones) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (según la tabla de hardware del autor) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 3,8 mil millones de parámetros desarrollado por Microsoft. Esta publicación de Xylolabs no reentrena ni modifica la arquitectura: aplica cuantización GGUF calibrada con imatrix sobre la revisión `cfbefacb` del modelo original, generando ocho variantes que van de Q2_K (1,73 GB) a Q8_0 (4,08 GB). La calibración imatrix es una innovación relevante en el proceso de cuantización, ya que ajusta los parámetros de cuantización según la importancia de los pesos observada en datos de calibración, lo que habitualmente reduce la degradación frente a cuantizaciones sin calibrar.

El autor documenta la fidelidad de cada variante mediante divergencia KL media y acuerdo top-1 frente al GGUF BF16 de referencia, evaluados sobre WikiText-2 y sobre prosa reservada. Los detalles sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF o DPO) corresponden a la model card de Microsoft y no se incluyen en la información disponible de esta publicación.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredadas del modelo base Phi-4-mini-instruct.
- Razonamiento y resolución de tareas de instrucción general propias de un modelo de casi 4 mil millones de parámetros.
- Ejecución local mediante llama.cpp, con soporte para CLI (`llama-cli`) y servidores compatibles con la API de endpoints.
- Despliegue en hardware de consumo gracias a las cuantizaciones de menor tamaño (desde 1,73 GB en Q2_K).
- Contexto de 32K tokens según la tabla de hardware del autor, adecuado para conversaciones multi-turno y documentos de longitud media.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling, function calling, agentes o modos de razonamiento especiales: no disponible en la información proporcionada para esta publicación.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar diálogos multi-turno con hasta 32K tokens de contexto, ejecutándose en una RTX 4090 con la cuantización Q8_0 según la tabla del autor, sin dependencia de servicios en la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: con Q4_K_M (2,49 GB) o Q5_K_M (2,81 GB) cabe holgadamente en GPUs de 8-12 GB de VRAM, lo que permite prototipado rápido de aplicaciones de texto.
- Procesamiento por lotes de documentos: la ventana de 32K tokens permite resumir o extraer información de documentos de longitud media en un único pase, con la cuantización Q6_K o Q8_0 si la fidelidad es prioritaria.
- Inferencia en Apple Silicon: la tabla del autor incluye Mac Studio M5 Max con 128 GB ejecutando Q8_0 a 32K de contexto, lo que habilita entornos de desarrollo sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: las métricas de KL y top-1 publicadas permiten a un equipo elegir el compromiso tamaño/calidad adecuado para su pipeline antes de desplegar en producción.
- Integración en pipelines de CI/CD o herramientas de desarrollo: al ejecutarse con llama.cpp y exponer una interfaz compatible con endpoints, puede integrarse como servicio de generación de texto en herramientas internas.
- Generación de texto en entornos con restricciones de memoria: Q2_K (1,73 GB) permite ejecutar el modelo en dispositivos con muy poca VRAM, aceptando la degradación documentada (KL 0,57 y top-1 62,98% en WikiText-2).

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente al GGUF BF16) sobre WikiText-2 y prosa reservada:

| Cuantización | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL reservado | Top-1 reservado |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,73 GB | 0,570776 | 62,98% | 0,597561 | 63,81% |
| Q3_K_M | 2,12 GB | 0,115534 | 82,12% | 0,117640 | 81,85% |
| IQ4_XS | 2,22 GB | 0,069512 | 85,77% | 0,061689 | 86,31% |
| Q4_K_S | 2,35 GB | 0,062877 | 86,02% | 0,051198 | 87,52% |
| Q4_K_M | 2,49 GB | 0,078244 | 83,07% | 0,052753 | 87,79% |
| Q5_K_M | 2,81 GB | 0,051758 | 86,00% | 0,028567 | 90,80% |
| Q6_K | 3,16 GB | 0,045901 | 86,35% | 0,021302 | 92,35% |
| Q8_0 | 4,08 GB | 0,003492 | 96,28% | 0,002365 | 97,02% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta publicación ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 1,73 GB (Q2_K) hasta 4,08 GB (Q8_0) solo para los pesos; hay que añadir la memoria para el contexto KV, que crece con la ventana utilizada.
- GPU recomendadas según el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas ellas ejecutando Q8_0 a 32K de contexto.
- Cabe en GPU de consumo: sí; las cuantizaciones Q2_K a Q4_K_M (1,73-2,49 GB) dejan margen suficiente en GPUs de 8 GB o más para contexto moderado.
- Apple Silicon: Mac Studio M5 Max (128 GB) con Q8_0 a 32K de contexto, según la tabla del autor.
- Opciones de despliegue: llama.cpp (`llama-cli -hf Xylolabs/Phi-4-mini-instruct-GGUF:Q4_K_M`), servidores compatibles con la API de endpoints y cualquier runtime que consuma GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/Phi-4-mini-instruct-GGUF (esta ficha) | 3,8B | 32K | MIT | GGUF | Escalera Q2_K-Q8_0 con métricas KL publicadas |
| microsoft/Phi-4-mini-instruct | 3,8B | No disponible en esta información | MIT | Safetensors | Modelo base original; referencia BF16 para las métricas de cuantización |
| Otras cuantizaciones GGUF de Phi-4-mini-instruct | 3,8B | 32K | MIT | GGUF | Alternativas de otros autores; sin datos de KL comparables en la información disponible |

No se dispone en la información proporcionada de datos de benchmarks de tareas que permitan comparar el rendimiento cualitativo con modelos de la misma categoría (por ejemplo, otros modelos de 3-4 mil millones de parámetros). Esa comparación queda como no disponible.

## Limitaciones y advertencias

- Las cuantizaciones bajas degradan la calidad de forma medible: Q2_K presenta una KL de 0,57 y un acuerdo top-1 de solo 62,98% en WikiText-2, lo que la hace inadecuada para tareas que requieran fidelidad.
- La cuantización Q4_K_M muestra un top-1 en WikiText-2 (83,07%) inferior al de Q4_K_S (86,02%) pese a ser de mayor tamaño, según los datos del autor; conviene revisar las métricas antes de asumir que más tamaño implica mejor calidad.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se documentan mitigaciones específicas en esta publicación.
- Sesgos conocidos: no disponible en la información proporcionada; dependen del modelo base y de sus datos de entrenamiento.
- Idiomas soportados: no disponible; no se debe asumir un rendimiento multilingüe sin verificación.
- La licencia MIT del modelo base y de esta publicación permite uso comercial, pero conviene verificar las condiciones del modelo base original de Microsoft antes de desplegar en producción.
- El contexto de 32K indicado proviene de la tabla de hardware del autor; no se detalla en la información disponible si el modelo base soporta exactamente esa longitud o si hay degradación con contextos muy largos.
- El repositorio ocupa 21,0 GB porque incluye todas las variantes; descargar solo el archivo GGUF necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
