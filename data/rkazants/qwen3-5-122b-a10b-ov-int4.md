# rkazants/Qwen3.5-122B-A10B-ov-int4

## Resumen

Qwen3.5-122B-A10B-ov-int4 es una conversión a formato OpenVINO con cuantización INT4 del modelo Qwen3.5-122B-A10B, un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba. La conversión la ha publicado el usuario rkazants en Hugging Face y su propósito es permitir la inferencia optimizada de este modelo de gran tamaño sobre hardware Intel (CPU, iGPU y NPU) mediante el runtime OpenVINO, reduciendo el peso del repositorio hasta unos 66 GB.

El modelo original emplea una arquitectura MoE con 122.000 millones de parámetros totales y aproximadamente 10.000 millones de parámetros activos por token, lo que permite obtener la calidad de un modelo denso de gran escala con un coste computacional de inferencia mucho menor. Esta versión INT4 está pensada para despliegues en entornos Intel donde no se dispone de GPUs de altas prestaciones, aprovechando la aceleración que OpenVINO ofrece sobre CPU e iGPU.

La relevancia de esta ficha radica en que se trata de una conversión de formato y cuantización, no de un modelo nuevo: las capacidades, el entrenamiento y los benchmarks corresponden al Qwen3.5-122B-A10B original, mientras que el valor añadido de este repositorio es la disponibilidad de pesos en OpenVINO INT4 para inferencia en hardware Intel. La información publicada en la model card es mínima (solo la licencia), por lo que muchos datos técnicos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (según tag `qwen3_5_moe`) |
| Parámetros totales | 122B (122.000 millones) |
| Parámetros activos | 10B (10.000 millones, según nomenclatura A10B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (OpenVINO) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR con cuantización INT4 (repo de 66 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-122B-A10B es un transformer con arquitectura Mixture of Experts: de los 122.000 millones de parámetros totales, solo unos 10.000 millones se activan por token, lo que reduce el coste de cómputo en inferencia manteniendo una capacidad de representación propia de un modelo de gran escala. La model card del repositorio de conversión no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponderían a la documentación del modelo original de Qwen, que no se incluye en la información proporcionada.

La innovación técnica de este repositorio concreto es la conversión a OpenVINO con cuantización INT4, que comprime los pesos para su ejecución eficiente en CPU, iGPU y NPU de Intel. El tag `qwen3_5_moe` confirma la naturaleza MoE del modelo. No se dispone de información sobre detalles adicionales de la arquitectura (atención, decodificación especulativa u otras optimizaciones) en la documentación publicada.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen3.5-122B-A10B, si bien la model card de esta conversión no las detalla.
- Generación de código y matemáticas: previsiblemente soportadas por el modelo base, sin confirmación explícita en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repositorio está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Inferencia optimizada en hardware Intel: capacidad específica de esta conversión, gracias al runtime OpenVINO y la cuantización INT4.

## Casos de uso

- Despliegue en servidores con CPU Intel: el formato OpenVINO INT4 permite ejecutar un modelo MoE de 122B parámetros en infraestructura sin GPU dedicada, aprovechando las instrucciones vectoriales y AMX de las CPU Xeon modernas.
- Inferencia en estaciones de trabajo con iGPU Intel: la conversión está pensada para repartir la carga entre CPU e iGPU integrada, útil en equipos de desarrollo sin GPU discreta.
- Aceleración en NPU Intel: en plataformas con NPU (por ejemplo, Core Ultra), el runtime OpenVINO puede descargar parte del cómputo en este acelerador para reducir latencia en tareas de generación de texto.
- Prototipado y evaluación de modelos MoE de gran escala: al reducir el peso a 66 GB en INT4, resulta viable probar el modelo en entornos de laboratorio con memoria moderada antes de invertir en despliegues con GPU.
- Procesamiento por lotes en entornos con restricciones energéticas: la ejecución en CPU/NPU Intel puede ofrecer un consumo menor que soluciones con GPU para cargas no críticas en latencia.
- Integración en pipelines de inferencia con OpenVINO: el formato IR permite cargar el modelo directamente con la API de OpenVINO o con herramientas compatibles (por ejemplo, OpenVINO GenAI), facilitando su inclusión en aplicaciones existentes del ecosistema Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 66 GB en INT4; se necesita al menos esa cantidad de memoria disponible (RAM del sistema o memoria unificada) para cargar los pesos, más margen para el estado de activación y el contexto.
- GPU recomendadas: no aplica de forma directa, ya que la conversión está orientada a hardware Intel (CPU, iGPU, NPU). En GPUs Intel Arc podría ejecutarse mediante OpenVINO, aunque no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No es el objetivo de esta conversión; en GPUs NVIDIA de consumo (RTX 4090, 24 GB) no cabría sin offloading adicional, y el formato no es GGUF.
- Opciones de despliegue: runtime OpenVINO (API C++/Python), OpenVINO GenAI; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-ov-int4 (este) | 122B | 10B | no disponible | OpenVINO INT4 | Apache 2.0 |
| Qwen3.5-122B-A10B (original) | 122B | 10B | no disponible | safetensors (previsiblemente) | Apache 2.0 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas; estas advertencias del modelo base no se recogen en este repositorio.
- La cuantización INT4 puede degradar la calidad de las respuestas respecto a los pesos originales en precisión completa; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (7 de diciembre de 2026), por lo que no hay evidencia de validación por parte de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo Qwen3.5 original, ya que esta conversión las hereda.
- El formato OpenVINO limita la portabilidad: no es directamente utilizable con runtimes como vLLM, llama.cpp u Ollama.
- El tamaño de 66 GB exige equipos con memoria abundante; en configuraciones con poca RAM el modelo no podrá cargarse completo.
- Al no indicarse los idiomas soportados, no se puede garantizar un rendimiento adecuado en castellano sin evaluarlo previamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rkazants/Qwen3.5-122B-A10B-ov-int4
- Documentación de OpenVINO: https://docs.openvino.ai
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- Modelo original Qwen3.5-122B-A10B: no disponible en la información proporcionada.
