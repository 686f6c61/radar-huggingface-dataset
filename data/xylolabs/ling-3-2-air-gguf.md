# Xylolabs/Ling-3.2-air-GGUF

## Resumen

Ling-3.2-air GGUF es la distribución cuantizada en formato GGUF del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con capacidades de entrada imagen-texto (pipeline image-text-to-text), es decir, admite tanto texto como imágenes como entrada y genera texto como salida.

Con 127.486.405.600 parámetros totales en los pesos completos (según los metadatos del Hub), el modelo está pensado para despliegues de gran escala: no cabe en GPUs de consumo convencionales y requiere configuraciones de memoria unificada o GPUs de centro de datos (H100, H200, B200, B300) según la cuantización elegida. La distribución incluye proyector de visión (mmproj) en Q8_0 y F16, además de un fichero imatrix para cuantización.

Es relevante ahora porque ofrece una vía práctica de ejecutar un MoE multimodal de gran tamaño en llama.cpp con cuantizaciones que van desde Q2_K (45,87 GB) hasta Q8_0 (135,63 GB), con métricas de fidelidad (KL y top-1) publicadas frente a los pesos originales en BF16, lo que permite elegir el compromiso tamaño/precisión con datos objetivos. La licencia declarada es MIT y los idiomas soportados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto |
| Parametros totales | 127.486.405.600 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 32768`) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de visión mmproj en Q8_0 y F16 |
| Idiomas soportados | en, zh |
| Licencia | MIT (según la model card original) |
| Formato de pesos | GGUF (shards múltiples), más `mmproj-*.gguf` e imatrix `.imatrix` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal que acepta imagen y texto como entrada y produce texto. La distribución GGUF mantiene la arquitectura del modelo original y añade un proyector de visión separado (`mmproj-Ling-3.2-air-Q8_0.gguf`, 597,56 MB; `mmproj-Ling-3.2-air-F16.gguf`, 874,64 MB) que se carga junto al modelo de texto mediante `--mmproj` en llama.cpp. Los pesos de texto se reparten en varios shards (de 1 a 4 partes según la cuantización).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el número de parámetros activos por token del MoE. La cuantización se ha evaluado frente a los pesos originales en BF16 con métricas de divergencia KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, lo que permite cuantificar la pérdida de precisión de cada nivel de cuantización.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Entrada multimodal imagen-texto: el modelo procesa imágenes junto con texto mediante el proyector de visión.
- Razonamiento y generación de código: no se documentan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a inglés y chino (en, zh).
- Compatible con endpoints (`endpoints_compatible`) y con llama.cpp mediante `--jinja` para plantillas de chat.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Asistente conversacional multimodal en inglés o chino: el modelo puede gestionar diálogos que combinen texto e imágenes, útil para atención al cliente con capturas o fotos adjuntas, gracias al proyector de visión incluido.
- Análisis de documentos con imágenes: extracción y descripción de contenido de capturas, diagramas o documentos escaneados en flujos de trabajo internos, ejecutando el modelo en llama.cpp sobre hardware de centro de datos.
- Despliegue en memoria unificada (DGX Spark, Mac Studio con 128 GB o más): ejecución de la cuantización Q5_K_M (97,59 GB) o Q8_0 (135,63 GB) en equipos de escritorio de gama alta con memoria unificada, sin necesidad de GPU de centro de datos.
- Servicio de inferencia en una sola GPU H100 (80 GB): con IQ4_XS (71,07 GB) el modelo cabe en una GPU, adecuado para servir peticiones concurrentes con vLLM o llama-server en un entorno de producción controlado.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten a un equipo elegir Q4_K_M (77,56 GB, top-1 92,78% en WikiText-2) frente a Q8_0 (135,63 GB, top-1 95,93%) según las restricciones de memoria y la tolerancia a pérdida de precisión.
- Investigación en modelos MoE multimodales: el modelo sirve como base para experimentos de cuantización, análisis de divergencia KL por nivel de cuantización o estudios de eficiencia en llama.cpp.
- Integración en pipelines de llama.cpp con CUDA, Metal o CPU: al ser GGUF, puede desplegarse en entornos heterogéneos (servidores con GPU NVIDIA, equipos Apple con Metal, servidores solo CPU con suficiente RAM) usando el mismo formato.

## Benchmarks y rendimiento

Métricas de fidelidad de las cuantizaciones frente a los pesos originales en BF16 (publicadas en la model card):

| Cuantizacion | Partes | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4 | 135,63 GB | 0,013439 | 95,93% | 0,019299 | 95,65% | 0,012510 | 94,92% |
| Q6_K | 3 | 111,43 GB | 0,016179 | 95,49% | 0,020734 | 95,33% | 0,014010 | 94,78% |
| Q5_K_M | 3 | 97,59 GB | 0,020138 | 94,85% | 0,025993 | 95,02% | 0,014973 | 94,45% |
| Q4_K_M | 3 | 77,56 GB | 0,039148 | 92,78% | 0,029733 | 94,29% | 0,023111 | 93,28% |
| Q4_K_S | 2 | 75,67 GB | 0,049425 | 91,79% | 0,040147 | 93,10% | 0,031694 | 91,94% |
| IQ4_XS | 2 | 71,07 GB | 0,057970 | 91,07% | 0,045265 | 92,37% | 0,036878 | 91,00% |
| Q3_K_M | 2 | 61,50 GB | 0,127627 | 87,21% | 0,085816 | 89,53% | 0,075933 | 87,98% |
| Q2_K | 1 | 45,87 GB | 0,257141 | 81,54% | 0,134314 | 86,28% | 0,135815 | 83,80% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: desde 45,87 GB (Q2_K) hasta 135,63 GB (Q8_0), sumando los shards de texto; hay que añadir espacio para la caché KV, buffers y el proyector de visión (597,56 MB en Q8_0).
- GPU recomendadas según la model card:
  - 24 GB GPU: Q3_K_M (61,50 GB) con offload parcial y 64 GB de RAM del host.
  - H100 (80 GB): IQ4_XS (71,07 GB) en una sola GPU.
  - NVIDIA H200 (141 GB): Q6_K (111,43 GB) en una sola GPU.
  - B200 (180 GB) o B300 (288 GB): Q8_0 (135,63 GB) en una sola GPU.
- Memoria unificada: 128 GB de RAM (DGX Spark / Mac Studio) para Q5_K_M (97,59 GB); 192 GB o más para Q8_0 (135,63 GB).
- GPU de consumo: no cabe en GPUs de consumo convencionales; la configuración mínima documentada es una GPU de 24 GB con offload parcial y 64 GB de RAM del host para Q3_K_M.
- Opciones de despliegue: llama.cpp (requiere build b11156 o posterior), llama-server con `--mmproj` y `--jinja`, en CUDA, Metal o CPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La distribución es una cuantización GGUF de inclusionAI/Ling-3.2-air, por lo que la comparación natural es con el propio modelo base en BF16 (frente al cual se miden las métricas de fidelidad de la tabla de benchmarks) y con otras cuantizaciones GGUF del mismo modelo base, si existieran; no se han encontrado datos de alternativas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se documenta; como modelo generativo de texto, existe riesgo inherente de alucinación, agravado en cuantizaciones bajas (Q2_K pierde aproximadamente 14 puntos de top-1 en WikiText-2 respecto a Q8_0).
- Limitaciones de idioma: solo inglés y chino (en, zh); no se garantiza un rendimiento adecuado en castellano.
- Limitaciones de contexto: la longitud de contexto no está documentada; el ejemplo de ejecución usa 32.768 tokens, pero no se confirma como máximo.
- Restricciones de licencia: MIT según la model card original; el fichero NOTICE nombra el modelo fuente. Verificar el cumplimiento de la licencia del modelo base inclusionAI/Ling-3.2-air antes de uso comercial.
- Caveats para producción: el tamaño del repositorio es de 678,8 GB, lo que implica un coste de almacenamiento y descarga considerable; la cuantización Q2_K reduce notablemente la fidelidad (top-1 81,54% en WikiText-2) y no se recomienda para tareas sensibles a la precisión; requiere llama.cpp b11156 o posterior; el offload parcial en GPU de 24 GB implica latencia mayor y dependencia de la RAM del host.
- No se dispone de información sobre parámetros activos del MoE, datos de entrenamiento ni benchmarks de tareas, lo que limita la evaluación completa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ling-3.2-air-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: ./BENCHMARKS.md (en el repositorio del modelo)
