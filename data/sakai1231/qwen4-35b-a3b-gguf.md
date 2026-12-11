# sakai1231/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para aplicaciones agénticas de largo horizonte y despliegue eficiente. La arquitectura Qwen4 combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) e incorpora incrustaciones de n-gram (Engram) que mejoran la calidad sin incrementar el coste computacional.

El modelo destaca por su ventana de contexto nativa de 1.000.000 de tokens, lograda gracias a la reducción drástica de la huella de caché KV que permite la atención lineal. Incorpora además decodificación especulativa MTP (Multi-Token Prediction) integrada en todos los cuantizados para acelerar la inferencia. El repositorio analizado es una conversión a GGUF realizada por el usuario sakai1231, basada en los cuantizados dinámicos v3.1 de Unsloth.

Este repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 743,7 GB, lo que refleja que contiene múltiples variantes de cuantización de un modelo con un gran número de parámetros totales (56.376.690.560 según los safetensors reales, incluyendo las incrustaciones n-gram y MTP). Es relevante para desarrolladores que quieran ejecutar localmente un modelo multimodal de gama alta con contexto extremadamente largo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con incrustaciones n-gram (Engram) y MTP |
| Parámetros totales | 56.376.690.560 (según safetensors reales); 35B LM + 20B n-gram embedding + 2B MTP según model card |
| Parámetros activos | 3B (8 expertos enrutados de 256) |
| Longitud de contexto | 1.000.000 de tokens (nativo) |
| Tipos de cuantización | GGUF dinámico v3.1 de Unsloth (incluye 3-bit; otras variantes en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantización); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 40 capas con un diseño de bloques repetido: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)). La dimensión oculta es de 2048, con 256 expertos en MoE de los que se activan 8 enrutados por token. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128. Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV con dimensión 256, un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens. Las incrustaciones n-gram (Engram) son de 10.000.000 de bigramas/trigramas en la capa 2, y el vocabulario de tokens es de 248.320 (con padding).

El entrenamiento consta de fases de preentrenamiento y postentrenamiento. La model card menciona mejoras en eficiencia de tokens (menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo) y capacidades agénticas de largo horizonte, pero no detalla el número exacto de tokens de entrenamiento ni la composición del dataset. Tampoco se especifica si se usó RLHF o DPO. La innovación técnica principal es la combinación de atención lineal con atención dispersa para reducir la caché KV y habilitar contexto de 1M de tokens, junto con las incrustaciones Engram que añaden calidad sin coste adicional de cómputo ni memoria de acelerador, y la decodificación especulativa MTP integrada en los cuantizados.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo de razonamiento claramente separados.
- Codificación, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias al codificador de visión.
- Capacidades agénticas de largo horizonte para tareas sostenidas de productividad y trabajo del conocimiento.
- Soporte de contexto extremadamente largo (1M de tokens) para documentos y conversaciones extensas.
- Decodificación especulativa MTP opcional para acelerar la inferencia.
- Incrustaciones n-gram (Engram) intercambiables y con posibilidad de offload a SSD.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir bases de código enteras y responder preguntas sobre arquitectura, dependencias y cambios, algo inviable con ventanas de 128K.
- Asistentes de trabajo del conocimiento de largo horizonte: tareas que requieren múltiples rondas de interacción y entrega sostenida, donde la eficiencia de tokens reduce el coste total por tarea.
- Desarrollo frontend y creativo: generación de interfaces, modelado 3D y prototipos de videojuegos integrando herramientas profesionales, aprovechando las capacidades de codificación visual.
- Procesamiento de documentos multimodales: extracción y razonamiento sobre contratos, informes o manuales con imágenes y texto combinados gracias al codificador de visión.
- Despliegue local en estaciones de trabajo: los cuantizados GGUF dinámicos v3.1 permiten ejecutar variantes de 3 bits con 18 GB de RAM mediante offload de Engram a SSD, adecuado para entornos sin GPU de datacenter.
- Atención al cliente con historial largo: conversaciones multi-turno con contexto de hasta 1M de tokens que permiten mantener el hilo de clientes con historiales extensos sin truncar.
- Pipelines agénticos automatizados: tareas de varias etapas con decodificación especulativa MTP para reducir latencia en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; la model card indica que una variante de 3 bits puede ejecutarse con 18 GB de RAM usando offload de Engram a SSD mediante Unsloth Desktop.
- El tamaño del repo (743,7 GB) sugiere que contiene múltiples cuantizados; el peso real en memoria depende de la variante elegida.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño total (56.376 millones de parámetros) se requieren configuraciones de gama alta o cuantización agresiva para consumer.
- ¿Cabe en GPU consumer? La variante de 3 bits con offload a SSD está pensada para equipos con 18 GB de RAM, lo que sugiere viabilidad en hardware consumer con cuantización baja y offload.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible; la decodificación especulativa MTP está integrada para acelerar la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B LM + 20B n-gram + 2B MTP (56,4B safetensors) | 1.000.000 | apache-2.0 | GGUF en HF |
| Qwen4-Max | no disponible | no disponible | no disponible | blog oficial |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-11; es una conversión de terceros (sakai1231) basada en Unsloth, no una publicación oficial de Qwen.
- La model card incluye un banner publicitario de un servicio de terceros (ablitmodels.com) que no guarda relación con el modelo; no debe interpretarse como aval.
- No se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe.
- No hay datos de benchmarks publicados en la información disponible, por lo que el rendimiento real no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponible.
- La licencia apache-2.0 permite uso comercial, pero al ser una conversión de terceros conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El tamaño del repo (743,7 GB) y los 56,4B de parámetros reales implican requisitos de almacenamiento y memoria considerables; el despliegue en producción requiere planificación de recursos.
- La ventana de 1M de tokens puede degradar la calidad en los extremos; no se documenta el comportamiento en contextos máximos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sakai1231/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog oficial Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
