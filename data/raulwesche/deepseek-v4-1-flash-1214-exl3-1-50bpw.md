# raulwesche/DeepSeek-V4.1-Flash-1214-EXL3-1.50bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-1.50bpw es una cuantización experimental en formato EXL3 (ExLlamaV3) del modelo base DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por Raul Wesche. Se trata de una arquitectura MoE (Mixture of Experts) con 57.968.675.666 parámetros totales según los metadatos del Hub, cuantizada a 1,50 bits por peso (bpw) en los expertos enrutados, lo que reduce el repositorio a 116,1 GB en 15 shards de pesos.

El objetivo de esta publicación es permitir la ejecución del modelo en hardware de consumo de gama alta con 128 GB de memoria unificada: una DGX Spark GB10 con ExLlamaV3 o un Mac Studio M4 Max mediante un repack local para mlx-exl3. No son pesos estándar de Transformers: requieren recetas específicas de despliegue y, además, dos shards adicionales del modelo original (los shards 47 y 48 de la release fijada de DeepSeek, 203,07 GB de datos Engram en FP8) almacenados en SSD.

La relevancia de esta ficha radica en que documenta una vía poco habitual para servir modelos MoE de gran tamaño en equipos de escritorio con memoria unificada, con mediciones reales de rendimiento (80,7/100 TrueScore en Spark-Bench v7.1 y 34,64 tok/s de decodificación mediana en DGX Spark) y advertencias explícitas sobre el modo de razonamiento y la fidelidad respecto al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, según metadatos y model card; detalles internos no disponibles |
| Parametros totales | 57.968.675.666 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuración usada en las mediciones en DGX Spark) |
| Tipos de cuantizacion | EXL3 1,50 bpw en expertos enrutados; 5 bits en atención y expertos compartidos; 6 bits en indexadores/compresores y cabeza de salida; 3 bits en capas de draft. Herramienta: ExLlamaV3 v1.7.4, método `mul1`, 280 secuencias de calibración de 4.096 tokens |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors EXL3 (15 shards, 116,04 GB); requiere además shards 47 y 48 del modelo original (203,07 GB de datos Engram en FP8) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de DeepSeek AI, con arquitectura MoE y aproximadamente 58.000 millones de parámetros totales. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. La cuantización se realizó con ExLlamaV3 v1.7.4 usando el método `mul1` y 280 secuencias de calibración de 4.096 tokens.

La innovación técnica principal de esta publicación es la asignación heterogénea de bits: los expertos enrutados se cuantizan a 1,50 bpw, mientras que la atención y los expertos compartidos mantienen 5 bits, los indexadores, compresores y la cabeza de salida usan 6 bits, y las capas de draft se cuantizan a 3 bits. Esta combinación permite reducir el peso a 116,04 GB manteniendo mayor precisión en las componentes sensibles. El despliegue en Mac incluye un repack local para mlx-exl3 con paginación de expertos en NVMe y pesos auxiliares para drafting (MTP, multi-token prediction). En DGX Spark, ExLlamaV3 lee las tablas FP8 de Engram bajo demanda desde SSD. Los 15 shards EXL3 están verificados con SHA-256.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento en modo thinking: la model card menciona un modo de razonamiento activable, aunque recomienda empezar con thinking off; el benchmark con thinking on fue descartado por el evaluador.
- Generación de código: el dominio de programación obtuvo 88,4/100 en 14 casos en Spark-Bench.
- Razonamiento matemático: se midieron velocidades en muestras de matemáticas (31,27 tok/s en Mac Studio M4 Max), lo que indica capacidad de resolución de problemas numéricos, aunque no se publican puntuaciones de exactitud.
- Redacción de prosa: muestras de prosa medidas a 29,39 tok/s en Mac Studio M4 Max.
- Contexto largo: configuración de 131.072 tokens en las pruebas de DGX Spark, con salidas de 10.000 a 60.000 tokens.
- Decodificación especulativa mediante capas de draft (MTP) en el despliegue en Mac.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de programación local en estación de trabajo: con 131.072 tokens de contexto y 88,4/100 en el dominio de código de Spark-Bench, el modelo puede mantener conversaciones largas sobre repositorios completos y generar parches en una DGX Spark o un Mac Studio M4 Max sin depender de la nube.
- Análisis de documentos extensos en local: la ventana de 131.072 tokens permite procesar informes, contratos o expedientes completos en una sola pasada, con salidas de hasta 60.000 tokens observadas en las pruebas del autor.
- Generación de prosa y contenido editorial: las muestras de prosa medidas a 29,39 tok/s en Mac Studio M4 Max indican un rendimiento utilizable para redacción asistida de textos largos en un equipo de sobremesa.
- Resolución de problemas matemáticos y técnicos: el modelo base es de propósito general con modo de razonamiento; con thinking off y temperatura 0,3 se obtuvieron 80,7/100 TrueScore en 85 escenarios de Spark-Bench v7.1, lo que lo hace adecuado para asistencia técnica en local.
- Prototipado e investigación de cuantización extrema: esta publicación sirve como banco de pruebas para estudiar el impacto de 1,50 bpw en expertos MoE, con métricas reproducibles (TrueScore, tok/s, tasa de errores de transporte nula) y checksums verificados.
- Despliegue air-gapped en entornos con requisitos de privacidad: al ejecutarse íntegramente en hardware local con licencia MIT, es apto para organizaciones que no pueden enviar datos a APIs externas, siempre que se presupueste el almacenamiento SSD adicional de 203,07 GB para los datos Engram.
- Evaluación comparativa de hardware de memoria unificada: las recetas para DGX Spark GB10 y Mac Studio M4 Max permiten medir latencia y throughput de un MoE de ~58.000 millones de parámetros en plataformas de 128 GB, con cifras de referencia publicadas (34,64 tok/s medianos en Spark; 40,16 tok/s en muestra cálida de código en Mac).

## Benchmarks y rendimiento

| Benchmark / Medición | Resultado | Condiciones |
|---|---:|---|
| Spark-Bench v7.1 (TrueScore) | 80,7/100 | 1× DGX Spark GB10, 85 escenarios, thinking off, temperatura 0,3, sin límite de tokens de salida |
| Spark-Bench, dominio de código | 88,4/100 | 14 casos, DGX Spark GB10 |
| Decodificación mediana | 34,64 tok/s | DGX Spark GB10, 28 salidas detenidas normalmente de 10k–60k tokens, configuración de 131.072 tokens |
| Tiempo mediano por turno | 4,97 s | DGX Spark GB10, suite completa, cero errores de transporte |
| Muestra cálida de código | 40,16 tok/s | Mac Studio M4 Max, ejecución greedy de 128 tokens, MTP activado |
| Muestra cálida de matemáticas | 31,27 tok/s | Mac Studio M4 Max |
| Muestra cálida de prosa | 29,39 tok/s | Mac Studio M4 Max |
| Prompts en frío o cambio de dominio | 15,6–18,8 tok/s | Mac Studio M4 Max |
| Thinking on | Sin puntuación validada | El evaluador descartó el benchmark de thinking on |

El autor advierte que las cargas de trabajo difieren entre máquinas y que estas cifras no constituyen una comparación de velocidad entre Spark y Mac. Además, las puntuaciones de tareas no equivalen a la concordancia con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada: los shards EXL3 ocupan 116,04 GB; el despliegue está pensado para equipos con 128 GB de memoria unificada (DGX Spark GB10 o Mac Studio M4 Max).
- Almacenamiento SSD adicional obligatorio: 203,07 GB de datos Engram originales en FP8 (shards 47 y 48 de la release fijada de DeepSeek). En Mac hay que presupuestar espacio extra para los ficheros convertidos y el almacén Q4 local.
- GPU recomendadas: 1× DGX Spark GB10 (ExLlamaV3) o Mac Studio M4 Max de 128 GB (mlx-exl3 con repack local). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB, etc.) por el tamaño de 116 GB más los datos Engram; requiere plataformas de memoria unificada de 128 GB.
- Opciones de despliegue: ExLlamaV3 v1.7.4 en DGX Spark; mlx-exl3 con repack local en Apple Silicon. No son pesos estándar de Transformers, por lo que vLLM, TGI, llama.cpp u Ollama no están soportados según la información disponible.
- Latencia y throughput: 34,64 tok/s medianos en DGX Spark; 40,16 tok/s en muestra cálida de código en Mac Studio M4 Max; caída a 15,6–18,8 tok/s en frío o cambio de dominio en Mac; 4,97 s de tiempo mediano por turno en Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-1.50bpw (esta ficha) | 57.968.675.666 totales (activos no disponibles) | 131.072 tokens (configuración de pruebas) | 80,7/100 TrueScore en Spark-Bench v7.1; 34,64 tok/s en DGX Spark | MIT | Hugging Face, formato EXL3, requiere shards Engram adicionales |
| DeepSeek-V4.1-Flash-1214 (base) | 57.968.675.666 totales (metadatos del Hub) | no disponible | no disponible en la información proporcionada | MIT | Hugging Face, pesos originales en FP8 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva esta cuantización.

## Limitaciones y advertencias

- Cuantización experimental: el propio autor la etiqueta como experimental y advierte de que las puntuaciones de tareas no equivalen a la concordancia con el modelo sin cuantizar.
- Modo thinking inestable: las ejecuciones largas de razonamiento pueden repetir, alcanzar el límite de longitud o agotar el tiempo; el benchmark con thinking on fue descartado por el evaluador y no hay puntuación validada. Se recomienda empezar con thinking off.
- Dependencia de ficheros externos: sin los shards 47 y 48 de la release fijada de DeepSeek (203,07 GB en FP8) el modelo no funciona. No se deben mezclar ficheros de la release 1017.
- Formato no estándar: no son pesos de Transformers; no se pueden cargar con las herramientas habituales (vLLM, TGI, llama.cpp, Ollama) según la información disponible.
- Rendimiento variable en Mac: la velocidad cae a 15,6–18,8 tok/s en prompts en frío o cambios de dominio; hay que probar con las cargas de trabajo propias antes de confiar en este build.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplica el riesgo general de los modelos de lenguaje y se agrava potencialmente por la cuantización a 1,50 bpw en expertos.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia MIT: permisiva para uso comercial, pero el modelo base es de DeepSeek AI y la cuantización es de Raul Wesche; conviene verificar los términos de la release original antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de este build.

## Enlaces

- Hugging Face: https://huggingface.co/raulwesche/DeepSeek-V4.1-Flash-1214-EXL3-1.50bpw
- Repositorio de setup, launchers y resultados (Mac y DGX Spark): https://github.com/Weschera/DeepSeek-V4.1-Flash-1214-EXL3-1.50bpw-Mac-and-DGX-Spark
- Repack mlx-exl3: https://github.com/Weschera/mlx-exl3
- Release original de DeepSeek (commit fijado): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/8108c1f477ea07125394e8be834696f6f9b13cfe
- Checksums SHA-256: SHA256SUMS.txt (referenciado en la model card del repositorio)
- Asignación de bits (YAML): https://github.com/Weschera/DeepSeek-V4.1-Flash-1214-EXL3-1.50bpw-Mac-and-DGX-Spark/blob/main/spark/ds1214_1.50bpw_spark_mac.yaml
