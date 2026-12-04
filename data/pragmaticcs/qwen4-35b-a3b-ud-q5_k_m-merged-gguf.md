# pragmaticcs/Qwen4-35B-A3B-UD-Q5_K_M-Merged-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba). La variante aquí descrita, `pragmaticcs/Qwen4-35B-A3B-UD-Q5_K_M-Merged-GGUF`, es una reempaquetación comunitaria del cuantizado oficial de Unsloth: fusiona en un único fichero GGUF las dos partes en que se distribuye originalmente el cuantizado `UD-Q5_K_M`, facilitando su descarga y uso directo con llama.cpp.

El modelo base combina 56.376.690.560 parámetros totales con aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B), lo que permite una inferencia mucho más económica que un modelo denso de tamaño equivalente. La licencia es Apache 2.0, lo que lo hace apto para uso comercial sin restricciones adicionales.

Esta ficha se centra en el artefacto GGUF publicado por `pragmaticcs`, que conserva las capacidades del modelo original (incluida la modalidad image-text-to-text según el pipeline declarado) pero no aporta datos propios de entrenamiento ni benchmarks. Toda la información técnica relevante proviene del modelo base Qwen/Qwen4-35B-A3B y del cuantizado de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; incluye tabla de embeddings n-gram por capa (Engram) y soporte MTP |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `UD-Q5_K_M` (Unsloth Dynamic v3.1); otras cuantizaciones disponibles en el repo de Unsloth |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único fusionado; originalmente dividido en 2 partes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE) dispersas, con 56.376 millones de parámetros totales y unos 3.000 millones activos por token. El cuantizado incluye una tabla de embeddings n-gram por capa (denominada Engram en la model card de Unsloth) que residía en la segunda parte del split original y que el proceso de fusión ha integrado en el fichero único. También se mencionan notas sobre MTP (multi-token prediction) en la documentación de origen.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales, y la model card de Unsloth referencia ficheros `mmproj` opcionales para el proyector de visión, pero no se detallan los datos de entrenamiento multimodal.

## Capacidades

- Generación de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Razonamiento y resolución de problemas gracias a la arquitectura MoE con activación dispersa.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con proyector de visión opcional (`mmproj`) según la documentación de Unsloth.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue en infraestructura de inferencia.
- Ejecución en llama.cpp, lo que habilita despliegue local y en CPU/GPU mixtas.
- Soporte de predicción multi-token (MTP) según las notas del repo de origen.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ser un GGUF de 42,4 GB con solo ~3.000 millones de parámetros activos, puede ejecutarse en equipos con 48 GB de RAM/VRAM unificada o en configuraciones de GPU consumer de gama alta con offloading parcial, ofreciendo un equilibrio entre calidad y coste computacional.
- Asistentes conversacionales autoalojados: el formato GGUF y la compatibilidad con llama.cpp permiten integrar el modelo en aplicaciones de chat privadas sin depender de APIs externas, manteniendo los datos en la infraestructura propia.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text y el proyector de visión opcional permiten tareas de descripción de imágenes, extracción de información de capturas o análisis de documentos escaneados.
- Prototipado e investigación: la licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF facilitan experimentos académicos y pruebas de concepto sin restricciones legales.
- Inferencia en entornos con recursos limitados: la activación dispersa (~3B activos) reduce el coste por token frente a modelos densos de tamaño comparable, adecuado para servicios con presupuesto de cómputo ajustado.
- Integración en pipelines de CI/CD y herramientas de desarrollo: la compatibilidad con endpoints y llama.cpp permite incorporar el modelo en flujos de generación de código o revisión automatizada, siempre que se validen sus capacidades de tool calling en pruebas propias.
- Evaluación comparativa de cuantizaciones: este fichero fusionado sirve como referencia para medir la degradación de calidad de `UD-Q5_K_M` frente a pesos completos en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero `UD-Q5_K_M` ocupa 42,4 GB; para inferencia completa se necesitan al menos ~44-46 GB de memoria (VRAM o RAM unificada) con overhead de contexto.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con offloading). Una única RTX 4090 (24 GB) no cabe entera y requeriría offloading a RAM del sistema.
- Consumer GPU: posible en RTX 4090/5090 solo con offloading parcial a RAM; el rendimiento dependerá del ancho de banda de la memoria del sistema.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (previa importación del GGUF), y servidores compatibles con endpoints. vLLM y TGI no consumen GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles; dependerán del hardware, del tamaño de contexto y del grado de offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 56,4 B | ~3 B | no disponible | Apache 2.0 | GGUF Q5_K_M |
| Qwen/Qwen4-35B-A3B (original) | 56,4 B | ~3 B | no disponible | Apache 2.0 | safetensors |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4 B | ~3 B | no disponible | Apache 2.0 | GGUF (multiples cuantizaciones, 2 partes) |

No se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos de sesgos, alucinación ni evaluación de seguridad en la información disponible; se recomienda validación propia antes de producción.
- La longitud de contexto no está documentada en esta ficha; verificar en la model card del modelo base antes de diseñar aplicaciones que dependan de ventanas largas.
- Los idiomas soportados no están especificados; el rendimiento en castellano no está garantizado sin pruebas.
- El cuantizado Q5_K_M introduce pérdida de precisión respecto a los pesos originales; tareas sensibles (matemáticas, código) pueden degradarse.
- El fichero fusionado es un artefacto comunitario: no ha sido validado por el equipo Qwen ni por Unsloth, y la fusión con `llama-gguf-merge` debe verificarse (integridad del split y de la tabla Engram) antes de confiar en él.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y de los pesos de Unsloth para uso comercial.
- El soporte de visión requiere descargar ficheros `mmproj` adicionales del repo de Unsloth; este GGUF fusionado no los incluye necesariamente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-UD-Q5_K_M-Merged-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Carpeta del cuantizado UD-Q5_K_M: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/UD-Q5_K_M
