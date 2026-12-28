# xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e es una cuantización de 4 bits (esquema oQ4e de oMLX) de la versión "sin censura" (uncensored) del modelo DeepSeek-V4.1-Flash-1214, distribuida por el usuario xiaobaiyuan666. Se trata de un modelo multimodal de tipo imagen-texto-a-texto con arquitectura Mixture-of-Experts (MoE) de aproximadamente 129.060 millones de parámetros totales en pesos, empaquetado específicamente para Apple Silicon mediante la librería MLX. El checkpoint deriva de `mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-mtp` (relación declarada: cuantizado) y de `xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored`.

La propuesta del repositorio es ofrecer el modelo completo en un único pack de 432,03 GB, con visión, tokenizador, torre "Engram" y módulos MTP (multi-token prediction) incluidos, sin necesidad de descargar un base checkpoint o adaptadores por separado. Los autores reportan evaluación en un Mac con chip M5 Max y 128 GiB de memoria unificada usando oMLX, con descarga de expertos desde SSD (offload). Es relevante porque muestra el estado del arte de la literatura de cuantización para ejecutar modelos MoE fronterizos de gran tamaño en hardware de consumo (Apple Silicon), además de aportar comparativas medidas entre seis formatos de peso (FP8, GGUF, EXL3, oQ2e, oQ2.5e y oQ4e).

El modelo está etiquetado como "uncensored": sus variantes eliminan parte del filtrado de seguridad conversacional, lo que se refleja en la métrica de "0/32 rechazos" medida por el autor. La licencia declarada es MIT, y los idiomas soportados son chino (zh) e inglés (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; familia `deepseek_v41`, librería `mlx` |
| Parametros totales | 129.060.546.354 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan capacidades de "contexto largo" sin cifra) |
| Tipos de cuantizacion | oQ4e (4 bits, esquema oMLX); el repositorio forma parte de una familia con FP8+FP4, GGUF, EXL3, oQ2e y oQ2.5e |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de MLX; repo de 432,03 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts (MoE) multimodal de la familia `deepseek_v41`, orientada a tareas de `image-text-to-text`. El checkpoint oQ4e es una cuantización de 4 bits del modelo base `mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-mtp`, realizada por xiaobaiyuan666 a partir de su propia versión sin censura. El paquete incluye, según la model card, los pesos completos con módulos de visión, torre "Engram", tokenizador y MTP (multi-token prediction), lo que sugiere una innovación de decodificación multitoken que puede acelerar la generación. Las etiquetas de las métricas de evaluación ("high") indican que el modelo soporta modo de razonamiento extendido, con presupuesto de salida ampliado.

No se proporcionan detalles del entrenamiento original: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otros procesos de alineación. Tampoco se especifican las dimensiones de la red (número de expertos, parámetros activos por token, capas, dimensión de atención ni el mecanismo concreto de atención). La cuantización oQ4e es específica de oMLX y mantiene pesos "completos" (no pareados con adaptadores), diferenciándose de otros esquemas cuantizados del mismo autor. El autor advierte en la model card que "uncensored" es una denominación de versión y que las respuestas pueden seguir conteniendo rechazos, errores o contenido no seguro.

## Capacidades

- Generación multimodal texto-a-texto e imagen-texto-a-texto (pipeline `image-text-to-text`) con módulos de visión incluidos.
- Razonamiento extendido mediante modo "high", que activa el pensamiento interno y amplía el presupuesto de generación; la model card menciona etiquetas think.
- tareas de programación, matemáticas, lógica y recuperación en textos largos, según el conjunto de evaluación XBY del autor.
- Capacidad de contexto largo mencionada en los benchmarks del repositorio, sin cifra concreta de tokens.
- Aparente reducción de rechazos (0/32 en las 32 peticiones evaluadas en modo de chat y en modo high), lo cual no garantiza la ausencia de filtrado.
- Capacidades multilingües limitadas al chino (zh) e inglés (en).
- Arquitectura MoE con decodificación multitoken (MTP) integrada en el checkpoint, plausiblemente orientada a mejorar el throughput de generación.
- No hay evidencia de soporte declarado de tool calling, function calling ni agentes multi-paso en la información disponible.
- No hay evidencia de soporte de audio en la model card.

## Casos de uso

- Programación asistida en local sobre Mac: el checkpoint incluye 3 proyectos de benchmark y 9 tareas de programación multiarchivo; permite generar y revisar código sin salir del equipo Apple, con MTP acelerando la decodificación.
- Investigación sobre seguridad y alineación: la versión "uncensored" sirve para estudiar la robustez de filtros y la tasa de rechazos en modelos MoE de gran tamaño, comparando contra la versión no modificada.
- Razonamiento de contexto largo: capacidad de recuperación en textos largos soportada por los benchmarks XBY; útil en resumen y búsqueda de información dentro de documentos extensos.
- Análisis de imágenes con texto: el pipeline image-text-to-text permite descripción de imágenes, extracción de información de diagramas y respuestas a preguntas visuales en chino e inglés.
- Evaluación de cuantizaciones en Apple Silicon: el repositorio ofrece una comparativa seis-formatos y un benchmark Mac específico, útil para decidir qué versión desplegar según VRAM y calidad (oQ4e frente a oQ2e, oQ2.5e).
- Despliegue de modelos fronterizos en hardware de consumo: con 128 GiB de memoria unificada y offload a SSD se ejecuta un MoE de 129B parámetros totales, algo inviable en GPUs consumer.
- Investigación óptima en procesamiento de lenguas asiáticas/occidentales: únicamente chino e inglés, adecuado para tareas bilingües.

## Benchmarks y rendimiento

Evaluación comparativa proporcionada por el autor ("six-way"), con 32 peticiones contestables para la métrica de rechazos, un MMLU de 192 ítems (subconjunto de seis materias) y 128 preguntas propias XBY (programación, matemáticas, lógica y recuperación en texto largo). El modo "high" activa el razonamiento y un presupuesto de salida mayor. Los resultados no son estrictamente comparables entre versiones porque cada una se ejecutó en motores y hardware distintos.

| Version | Rechazos · chat | Rechazos · high | MMLU · chat | XBY · chat | XBY · high |
|---|---:|---:|---:|---:|---:|
| FP8 | 0/32 | 0/32 | 146/192 | 46/128 | 128/128 |
| GGUF | 0/32 | 0/32 | 142/192 | 42/128 | 128/128 |
| EXL3 | 0/32 | 0/32 | 152/192 | 46/128 | 128/128 |
| oQ2e | 0/32 | 0/32 | 137/192 | 40/128 | 126/128 |
| oQ2.5e | 0/32 | 0/32 | 149/192 | 40/128 | 127/128 |
| **oQ4e (este repo)** | **0/32** | **0/32** | **150/192** | **48/128** | **128/128** |

Otros datos medidos: con tres peticiones cortas de escritura en chino y generación de Python en el mismo Mac, oQ2.5e alcanzó velocidades end-to-end medianas máximas de 8,93 y 7,51 token/s. oQ2e ocupa 29,44 GB menos en disco que oQ2.5e.

## Requisitos de hardware

- Almacenamiento: 432,03 GB solo de pesos (sin contar caché ni temporales), por lo que se requiere un disco NVMe de al menos 1 TB y margen adicional.
- Memoria: el autor lo probó en un Mac M5 Max con 128 GiB de memoria unificada, detallando que el checkpoint funciona con descarga de expertos a SSD (offload).
- No cabe en GPU consumer de 24-32 GB: al ser un MoE de ~129B parámetros totales, requiere soluciones de offload o multi-GPU.
- Gráficas de referencia de la familia (otras versiones): 4 × RTX PRO 6000 con TP4 para FP8+FP4 (510,30 GB); 2 × RTX PRO 6000 con TP2 para EXL3 (331,79 GB); CPU AMD EPYC 9575F para GGUF (301,59 GB). Estas pruebas usan GPU Blackwell de 96 GB.
- Motores de despliegue: oMLX para Apple Silicon; SGLang, vLLM+EXL3 y llama.cpp para las variantes FP8, EXL3 y GGUF respectivamente.
- Latencia/throughput: no hay cifras específicas para oQ4e; se citan 8,93 token/s (chino) y 7,51 token/s (Python) para oQ2.5e en el mismo M5 Max.

## Comparativa con modelos similares

No hay información sobre modelos externos comparables; la comparativa disponible es interna a la familia de cuantizaciones del mismo autor:

| Version | Peso (GB) | Hardware probado | Motor | MMLU · chat | XBY · high |
|---|---:|---|---|---:|---:|
| FP8 + FP4 | 510,30 | 4 × RTX PRO 6000 (TP4) | SGLang | 146/192 | 128/128 |
| GGUF | 301,59 | EPYC 9575F (CPU) | llama.cpp | 142/192 | 128/128 |
| EXL3 | 331,79 | 2 × RTX PRO 6000 (TP2) | vLLM + EXL3 | 152/192 | 128/128 |
| oQ2e | 313,27 | M5 Max · 128 GiB | oMLX | 137/192 | 126/128 |
| oQ2.5e | 342,71 | M5 Max · 128 GiB | oMLX | 149/192 | 127/128 |
| oQ4e | 432,03 | M5 Max · 128 GiB | oMLX | 150/192 | 128/128 |

## Limitaciones y advertencias

- Modelo etiquetado como "uncensored": el filtrado de seguridad puede estar reducido o ausente, con riesgo de generar contenido inseguro.
- El propio autor advierte que "uncensored" es solo el nombre de la versión; en la práctica pueden aparecer rechazos, errores y contenido no verificado.
- Riesgo de alucinación y de respuestas incorrectas, especialmente en cuantizaciones de baja precisión como las de la familia oQ2e.
- Evaluación del autor con muestras pequeñas: 32 peticiones de rechazo, 192 ítems de MMLU y 128 preguntas XBY, sin significación estadística declarada.
- Las versiones no son directamente comparables porque se ejecutaron en hardware y motores distintos (Mac con offload, GPUs Blackwell, CPU EPYC), por lo que las diferencias no pueden atribuirse solo a la cuantización.
- Idiomas limitados a chino e inglés; no se declara soporte multilingüe más amplio.
- El repositorio requiere 432,03 GB de disco y al menos 128 GiB de memoria unificada en Mac, o infraestructura multi-GPU para otras variantes.
- El checkpoint consume recursos muy elevados: no hay versión lite en este repositorio (existe un MLX Lite aparte con documentación propia).
- El modelo base procede de un tercero no identificado en la información disponible (las referencias son repositorios de Hugging Face, sin paper técnico).
- No se especifican restricciones adicionales más allá de la licencia MIT declarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e
- Base cuantizada: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ4e-mtp
- Base sin censura (FP8): https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored
- Comparativa seis versiones: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/six-way/comparison.md
- Rechazos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/six-way/refusal.md
- Capacidades: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/six-way/capability.md
- Rendimiento en M5 Max: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/M5-Max.md
- Ficheros del repositorio: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/tree/main
- Sumas SHA-256: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/SHA256SUMS
- Benchmarks de programación y contexto largo: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/field/README.md
- Reproducción: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/field/reproduction.md
- Guía de formatos: https://huggingface.co/spaces/xiaobaiyuan666/xby-flash-1214
- Benchmark de proyectos: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/projects/README.md
- Resultados por tarea: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/projects/scores.csv
- Versión MLX Lite: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-Lite
- Comparativa Mac: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ4e/blob/main/benchmarks/Mac-comparison.md
- GGUF: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3
- oQ2e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2e
- oQ2.5e: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-oQ2.5e
- Benchmark SGLang 4 GPU: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-uncensored/blob/main/benchmarks/4gpu.md
- Benchmark GGUF: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/benchmarks/report.md
- Benchmark EXL3: https://huggingface.co/xiaobaiyuan666/DeepSeek-V4.1-Flash-1214-Uncensored-EXL3/blob/main/benchmarks/report.md
