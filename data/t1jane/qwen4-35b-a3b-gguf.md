# T1Jane/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE), diseñado para inferencia eficiente en secuencias largas. El modelo activa aproximadamente 3.000 millones de parámetros de un total de 35.000 millones, lo que lo sitúa en la categoría de modelos dispersos de gran eficiencia.

La innovación principal reside en su ventana de contexto nativa de 1.048.576 tokens, combinada con un diseño de caché reducido gracias a la atención lineal y a un mecanismo de atención dispersa con presupuesto fijo de 2.048 tokens. Además, incorpora 20.000 millones de parámetros en embeddings de n-gramas (bigramas y trigramas en la capa 2) y 2.000 millones en un módulo MTP (Multi-Token Prediction) para decodificación especulativa, lo que mejora la calidad sin incrementar el coste computacional por token.

Esta ficha corresponde a la cuantización GGUF publicada por el usuario T1Jane, basada en el modelo original Qwen/Qwen4-35B-A3B y generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). El repositorio tiene un tamaño de 744,4 GB y está pensado para inferencia local y autoalojada mediante llama.cpp o Unsloth Desktop. Es relevante ahora porque permite ejecutar un modelo de 35B con contexto de un millón de tokens en hardware de consumo, algo impensable hace unos meses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention, con MoE |
| Parametros totales | 35B (más 20B de embeddings n-grama y 2B de MTP; 56.376.690.560 según safetensors del modelo base) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura se organiza en 40 capas con un patrón repetido 10 veces: tres bloques de Gated DeltaNet seguidos de un bloque de Qwen Sparse Attention, cada uno con su capa MoE asociada. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, con dimensión de cabeza 256 y un indexador MQA de 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques o 2.048 tokens. La dimensión oculta es 2048 y el vocabulario tiene 248.320 entradas (con padding).

El modelo incorpora 256 expertos en la capa MoE, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de 512. Los embeddings de n-gramas (10 millones de bigramas y trigramas en la capa 2) aportan calidad adicional sin coste de cómputo ni memoria de acelerador. El módulo MTP de una capa, entrenado con múltiples pasos, habilita decodificación especulativa opcional. El entrenamiento incluye fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens ni la composición del dataset. La información disponible no especifica si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general con modo de pensamiento (thinking) y niveles de esfuerzo configurables.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas multi-paso y uso de herramientas.
- Soporte de tool calling y function calling (etiquetas de compatibilidad con endpoints).
- Razonamiento matemático y resolución de problemas estructurados.
- Eficiencia mejorada de tokens: menos rondas de interacción y pensamiento más conciso por nivel de esfuerzo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de conocimiento de largo horizonte: el modelo puede mantener un hilo de trabajo durante horas o días sobre documentación extensa gracias a su contexto de 1.048.576 tokens, sin perder coherencia entre sesiones.
- Análisis de repositorios completos: con un millón de tokens de contexto, es posible cargar un repositorio mediano entero y solicitar refactorizaciones, auditorías de seguridad o generación de pruebas sin trocear el código.
- Desarrollo frontend y creativo: la combinación de visión y generación de código permite iterar sobre maquetas o capturas de interfaz y producir componentes funcionales, con soporte para herramientas de diseño.
- Agentes autónomos de automatización: el soporte de tool calling y el razonamiento multi-paso lo hacen adecuado para orquestar flujos de trabajo con APIs, navegación web y ejecución de comandos.
- Atención al cliente con historial largo: la ventana de contexto permite conservar todo el historial de un cliente y documentación de producto en una sola pasada, reduciendo la pérdida de información en conversaciones multi-turno.
- Inferencia local en estaciones de trabajo: la cuantización GGUF de 3 bits y el offload del Engram a SSD permiten ejecutarlo con 18 GB de RAM, lo que habilita prototipado y despliegue en equipos sin GPU de datacenter.
- Procesamiento de documentos legales o científicos: análisis de contratos, patentes o artículos extensos con visión para tablas y figuras, manteniendo el contexto completo del documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B se están finalizando y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; la model card menciona que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload del Engram a SSD.
- El repositorio GGUF completo ocupa 744,4 GB, por lo que conviene descargar solo la cuantización deseada.
- GPU recomendadas: no especificadas; por el tamaño del modelo base (35B totales, 3B activos), las cuantizaciones bajas podrían caber en GPU de consumo con 24 GB (RTX 4090) o 16 GB, aunque no hay confirmación oficial.
- Cabe en GPU de consumo: probable en cuantizaciones de 3-4 bits con offload, según la documentación de Unsloth; no confirmado para todas las configuraciones.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); vLLM y TGI no se citan en la información disponible.
- Latencia y throughput: no disponibles; el módulo MTP opcional está pensado para acelerar la inferencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B (+20B n-grama, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | GGUF en HF; base en Qwen |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog de Qwen |
| Otros modelos de la serie Qwen4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos, pero no hay confirmación oficial.
- Riesgo de alucinación: no cuantificado; la model card no reporta tasas de alucinación ni evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; el contexto nativo es de 1.048.576 tokens, pero el rendimiento real en los extremos de la ventana no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B y de las herramientas de cuantización (Unsloth).
- Caveats para producción: el repositorio tiene 744,4 GB, lo que exige seleccionar cuidadosamente la cuantización; la cuantización de 3 bits puede degradar la calidad; el offload del Engram a SSD introduce dependencia de almacenamiento rápido; los benchmarks no están publicados, por lo que no hay evidencia cuantitativa de rendimiento en producción.
- El modelo es una cuantización de terceros (T1Jane) y no una publicación oficial de Qwen; la fidelidad respecto al modelo base no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/T1Jane/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.0: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
