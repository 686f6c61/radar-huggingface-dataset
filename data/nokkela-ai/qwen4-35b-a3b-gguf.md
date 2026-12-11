# nokkela-ai/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, construido sobre la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema MoE. El modelo activa aproximadamente 3.000 millones de parámetros de un total de 35.000 millones, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones de MTP (multi-token prediction). Su ventana de contexto nativa alcanza los 1.000.000 de tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo con coste de inferencia contenido.

La ficha que nos ocupa, `nokkela-ai/Qwen4-35B-A3B-GGUF`, es un fork independiente de la versión cuantizada publicada por Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`). Se distribuye en formato GGUF con cuantizaciones dinámicas v3.1 de Unsloth, pensadas para inferencia local en llama.cpp y Unsloth Desktop. El repositorio ocupa 744,4 GB, lo que refleja la inclusión de múltiples niveles de cuantización y de los componentes adicionales (embeddings n-gram y MTP).

El modelo resulta relevante porque traslada a un tamaño de 35B (3B activos) capacidades propias de modelos frontera en tareas agénticas de largo horizonte, con un contexto de un millón de tokens y un coste de caché drásticamente reducido gracias a la atención lineal. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP); el dato de safetensors del repo indica 56.376.690.560 |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.000.000 de tokens (nativo) |
| Tipos de cuantizacion | GGUF dinámicas v3.1 de Unsloth (incluye 3-bit); otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); el modelo base en safetensors |
| Dimension oculta | 2048 |
| Capas | 40, con layout 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Cabezas de atencion lineal | 32 para V y 16 para QK, dimensión 128 |
| Cabezas de atencion dispersa | 16 para Q, 2 para KV, dimensión 256 |
| Embedding de tokens | 248.320 (padded) |
| Embedding n-gram | 10.000.000 (bigramas/trigramas en la capa 2) |
| Presupuesto del indexer | 512 bloques o 2048 tokens |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido poco habitual: diez bloques compuestos por tres capas de Gated DeltaNet (atención lineal con estado recurrente) seguidas de una capa de Qwen Sparse Attention, cada una acompañada de su correspondiente capa MoE. Esta combinación reduce el coste computacional y el tamaño de la caché KV en secuencias largas, lo que hace viable el contexto de un millón de tokens sin el crecimiento cuadrático típico de la atención completa. La atención dispersa usa un indexer con estructura MQA (4 cabezas de query y 1 cabeza de clave compartida) y un presupuesto de 512 bloques o 2048 tokens, seleccionando dinámicamente qué posiciones atender.

Sobre la arquitectura base se añaden dos componentes: un banco de embeddings n-gram de 10 millones de entradas (bigramas y trigramas aplicados en la capa 2), que mejora la calidad sin incrementar el cómputo ni la memoria del acelerador, y un módulo MTP (multi-token prediction) de 2.000 millones de parámetros que habilita decodificación especulativa opcional para acelerar la inferencia. El modelo se ha sometido a preentrenamiento y postentrenamiento, e incluye un codificador de visión que lo convierte en un modelo image-text-to-text. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, con niveles de esfuerzo de razonamiento diferenciados (thinking mode con etiquetas think).
- Comprensión de imágenes y respuestas multimodal (pipeline image-text-to-text), incluyendo documentos, capturas y gráficos.
- Generación de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multipaso y entrega de resultados a lo largo de sesiones prolongadas.
- Soporte de tool calling y function calling, implícito en su orientación a agentes y en la compatibilidad con endpoints.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda en todos los niveles de esfuerzo.
- Contexto ultralargo de hasta 1.000.000 de tokens, adecuado para corpus completos, bases de código o historiales extensos.
- Capacidades multilingües: no disponibles en detalle en la información proporcionada.

## Casos de uso

- Asistencia agéntica de conocimiento: el modelo puede mantener una tarea de investigación o redacción durante horas, encadenando búsquedas, lecturas y ediciones gracias a su contexto de un millón de tokens y a su entrenamiento orientado a largo horizonte.
- Análisis de bases de código completas: con contexto nativo de 1M tokens y atención lineal de bajo coste de caché, es viable cargar un repositorio entero y responder preguntas de arquitectura o proponer refactorizaciones sin fragmentar el contexto.
- Desarrollo frontend y de videojuegos: el modelo declara mejoras específicas en entregables visuales y creativos, por lo que encaja en flujos de generación de componentes UI, shaders o lógica de juego asistida por herramientas.
- Procesamiento de documentos extensos con visión: al ser image-text-to-text, puede extraer información de contratos escaneados, informes con gráficos o planos, combinando OCR implícito con razonamiento sobre el contenido.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF de Unsloth, con offload del Engram a SSD, permiten ejecutar la variante de 3 bits en tan solo 18 GB de RAM, lo que habilita uso en portátiles y equipos sin GPU de datacenter.
- Automatización de soporte técnico multi-turno: la ventana de 1M tokens permite conservar todo el historial de un cliente y su documentación asociada, reduciendo pérdidas de contexto en conversaciones largas.
- Pipelines de CI/CD con tool calling: integrado vía llama.cpp o endpoints compatibles, el modelo puede invocar herramientas de build, tests o despliegue dentro de agentes de automatización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: la cuantización de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload del Engram (embeddings n-gram) a SSD mediante Unsloth Desktop; las cuantizaciones de mayor precisión requieren bastante más memoria, proporcional al tamaño del repo (744,4 GB en total para todas las variantes).
- GPU recomendadas: no se especifican en la información disponible; por el perfil de 3B parámetros activos, una GPU consumer de gama alta (RTX 4090, 24 GB) debería manejar las cuantizaciones bajas, mientras que las variantes de 8 bits o superiores requerirían A100/H100 o múltiples GPU.
- Cabe en GPU consumer: sí, al menos la variante de 3 bits con offload; el resto depende de la cuantización elegida.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (recomendados por el autor del fork); también se menciona compatibilidad con endpoints. vLLM, TGI u Ollama no se confirman en la información disponible.
- Latencia y throughput: no disponibles; el módulo MTP permite decodificación especulativa opcional que acelera la inferencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B (+20B n-gram, +2B MTP) | 3B | 1.000.000 | Apache 2.0 | GGUF / safetensors |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo menciona Qwen4-Max (modelo insignia ultradisperso para aplicaciones agénticas) y Qwen3.8-Flash-Next (predecesor de la arquitectura Qwen4), sin datos de parámetros, contexto ni benchmarks que permitan una comparación cuantitativa. No se dispone de alternativas de otros fabricantes en la información consultada.

## Limitaciones y advertencias

- El repositorio es un fork independiente de nokkela-ai; no es una publicación oficial de Qwen y puede divergir de la versión de Unsloth en el futuro.
- No se han publicado datos de benchmarks, por lo que el rendimiento real frente a la versión original en safetensors no está verificado de forma independiente.
- Los idiomas soportados no están documentados; no se puede garantizar calidad uniforme fuera del inglés y el chino.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de recuperación de hechos sin verificación externa.
- El contexto de 1M tokens es nativo, pero la calidad efectiva en posiciones muy lejanas puede degradarse; conviene validar con pruebas propias.
- El tamaño del repo (744,4 GB) implica una descarga muy costosa; conviene seleccionar únicamente la cuantización necesaria.
- La licencia Apache 2.0 permite uso comercial, pero el fork no ofrece garantías adicionales sobre el modelo base.
- El offload del Engram a SSD introduce dependencia de la velocidad de disco y puede aumentar la latencia en equipos con almacenamiento lento.

## Enlaces

- Repositorio del fork: https://huggingface.co/nokkela-ai/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones originales de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guía de ejecución de Qwen4-35B-A3B: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
