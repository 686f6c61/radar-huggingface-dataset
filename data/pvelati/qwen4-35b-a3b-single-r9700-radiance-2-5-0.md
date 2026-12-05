# pvelati/Qwen4-35B-A3B-Single-R9700-Radiance-2.5.0

## Resumen

Qwen4-35B-A3B-Single-R9700-Radiance-2.5.0 es un contenedor de pesos en formato Radiance 2.5.0 publicado por el usuario pvelati, que empaqueta el modelo Qwen4-35B-A3B de Alibaba Cloud (Qwen) para su ejecución en una única tarjeta Radeon AI PRO R9700 de 32 GB con tensor parallelism 1. No se trata de un modelo nuevo ni de un fine-tune con datos propios: es una conversión del checkpoint base oficial a un formato propietario de inferencia (RAD2) pensada para hardware AMD de consumo profesional.

El modelo subyacente es un transformer híbrido de atención lineal y atención dispersa con arquitectura Mixture-of-Experts: 40 capas, dimensión oculta 2048, head_dim 256, 256 expertos enrutados con 8 activos más 1 compartido, y una ventana de contexto nativa de 1.000.000 de tokens. Incorpora además una torre de visión de 27 capas y una cabeza MTP (multi-token prediction) de una capa, lo que habilita decodificación especulativa opcional.

La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal de gran contexto y arquitectura MoE eficiente en activaciones; por otro, ilustra el estado del ecosistema de inferencia sobre GPUs AMD, donde el formato Radiance y las cuantizaciones IQ8R/IQR-V4 todavía presentan fallos de compatibilidad de kernels que obligan a recurrir a bf16 como opción estable en una sola tarjeta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención dispersa), MoE, con torre de visión y cabeza MTP; arquitectura interna `qwen4exp` (formato RAD2) |
| Parámetros totales | 35B (según denominación del modelo base) |
| Parámetros activos | 3B (8 expertos enrutados activos + 1 compartido de 256) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantización | bf16 (único formato validado en esta conversión); referencias IQ8R RTN e IQR-V4 fallan al declarar en este entorno |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | RAD2 little-endian (contenedor Radiance 2.5.0); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El tronco de texto es un modelo MoE de 40 capas con atención híbrida: combina capas de atención lineal con capas de atención dispersa, una estrategia habitual para reducir el coste computacional y de memoria en contextos muy largos. La dimensión oculta es 2048 y head_dim 256. El componente MoE cuenta con 256 expertos enrutados, de los que se activan 8 por token más 1 experto compartido, con `moe_intermediate_size` y `shared_expert_intermediate_size` de 512. El modelo incluye una tabla PLE de n-gramas (`ngram_size` 3, `ngram_vocab_size_base` 10.000.000), un mecanismo de embedding por n-gramas orientado a mejorar la eficiencia en la predicción de tokens.

La torre de visión tiene 27 capas, hidden 1152, 16 cabezas y head_dim 72, con `out_hidden_size` 2048 para proyectar al espacio del tronco de texto. La cabeza MTP de una capa (atención completa híbrida) permite decodificación especulativa opcional, aunque este checkpoint no fija ningún drafter. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO aplicadas por el autor original; la model card de esta conversión no las detalla.

El contenedor ocupa aproximadamente 106 GiB en bf16 (105,85 GiB según `rad-info`), con 22.148 pesos y 355 tensores que suman 40,81 GiB de modelo, plantilla de chat de 11.895 bytes y vocabulario de 248.077 tokens (248.320 en el vocabulario fuente). El SHA-256 del artefacto es `434f1b73f29e3b1aad1169813346a8af3d339d70bcdcde9b31694b7f6e46d30d` y se construyó con la imagen `docker.io/stilldeadcode/radiance:2.5.0`.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1.000.000 de tokens.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión de 27 capas permite entrada multimodal.
- Razonamiento de varios pasos y soporte de agentes, según declara la model card.
- Tool calling / function calling: soportado si el despliegue lo solicita explícitamente.
- Decodificación especulativa opcional mediante la cabeza MTP (sin drafter fijado en este checkpoint).
- Capacidades multilingües limitadas al inglés según el campo `language` del repositorio.
- No se documentan capacidades de audio ni modos de pensamiento explícitos más allá de las etiquetas think del modelo base.

## Casos de uso

- Análisis de documentos extensos: con 1.000.000 de tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación ni recuperación externa.
- Procesamiento de documentación técnica con imágenes: la torre de visión permite extraer información de diagramas, capturas y tablas escaneadas junto al texto circundante en un único pase.
- Asistentes de código en pipelines: el soporte de tool calling y el contexto largo facilitan integrar el modelo en flujos de revisión de repositorios completos o generación de parches con acceso a múltiples ficheros.
- Agentes autónomos de varios pasos: la combinación de razonamiento multi-paso y function calling permite orquestar tareas que requieren consultar herramientas, leer resultados y decidir la siguiente acción.
- Despliegue en estaciones de trabajo con GPU AMD: al estar empaquetado para una Radeon AI PRO R9700 de 32 GB con `tp: 1`, es adecuado para entornos de desarrollo y prototipado sin clúster multi-GPU.
- Investigación en eficiencia MoE: con 35B totales y 3B activos, sirve para estudiar el equilibrio entre calidad y coste de inferencia en arquitecturas de expertos con atención híbrida.
- Evaluación comparativa de formatos de inferencia: útil para medir el rendimiento de bf16 frente a cuantizaciones IQ8R/IQR-V4 en hardware AMD y documentar sus limitaciones de kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el contenedor bf16 ocupa 105,85 GiB en disco y está diseñado para ejecutarse en una tarjeta de 32 GB; el autor indica explícitamente que funciona en una Radeon AI PRO R9700 con `tp: 1`, lo que implica que el runtime realiza una gestión de memoria fuera del espacio de pesos (streaming o descarga parcial) no detallada en la model card.
- GPU recomendadas: Radeon AI PRO R9700 (32 GB) como objetivo validado. No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no se confirma que quepa en GPUs de consumo convencionales; el único hardware validado es la R9700 profesional.
- Opciones de despliegue: runtime Radiance 2.5.0 (imagen Docker `stilldeadcode/radiance:2.5.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato RAD2 no es compatible con ellos de forma directa.
- Latencia y throughput: no disponibles. La decodificación especulativa vía MTP es opcional y no hay drafter fijado, por lo que no puede estimarse la ganancia.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este contenedor) | 35B | 3B | 1.000.000 | Apache 2.0 | RAD2, una R9700 |
| Qwen/Qwen4-35B-A3B (base oficial) | 35B | 3B | 1.000.000 | Apache 2.0 | Pesos originales en Hugging Face |
| StillDeadcode/qwen4-35b-a3b-iq8r-rtn | 35B | 3B | 1.000.000 | Apache 2.0 | IQ8R RTN, referencia a dos tarjetas |
| StillDeadcode/qwen3.8-27b-iqr-v4 | 27B (no confirmado) | no disponible | no disponible | no disponible | IQR-V4, referencia a una tarjeta |

No se dispone de datos de rendimiento comparativo entre estas variantes; la comparación se limita a parámetros, contexto, licencia y formato de despliegue.

## Limitaciones y advertencias

- El repositorio solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad ni tasas de error.
- Las cuantizaciones IQ8R e IQR-V4 fallan en este entorno: IQR-V4 con `4 op form(s) no kernel in loaded libraries` y IQ8R-rtn con conflicto de formas almacenadas en `mtp.draft_head.weight` y 116 bandas de dispositivo más 254 de host sin resolver. bf16 es la única opción validada.
- El formato RAD2 y la librería Radiance son propietarios y no interoperan con el ecosistema estándar (safetensors, GGUF, vLLM, llama.cpp); la portabilidad del artefacto es muy baja.
- El contenedor pesa 105,85 GiB para una tarjeta de 32 GB, lo que implica mecanismos de gestión de memoria no documentados que pueden afectar a la latencia y a la estabilidad en producción.
- No hay drafter fijado, por lo que la decodificación especulativa MTP no está disponible de serie.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base de Alibaba Cloud; conviene revisar los términos del repositorio original.
- El autor del contenedor es un tercero no afiliado a Qwen; no hay garantías de mantenimiento ni de reproducibilidad más allá del SHA-256 publicado.

## Enlaces

- Repositorio del contenedor: https://huggingface.co/pvelati/Qwen4-35B-A3B-Single-R9700-Radiance-2.5.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Referencia a dos tarjetas (IQ8R RTN): https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Referencia a una tarjeta (IQR-V4): https://huggingface.co/StillDeadcode/qwen3.8-27b-iqr-v4
- Imagen de construcción: docker.io/stilldeadcode/radiance:2.5.0 (digest `sha256:25cdef937223b303d6c8657c902da018179a4af2bc97e3ad2c20450027cb82d1`)
