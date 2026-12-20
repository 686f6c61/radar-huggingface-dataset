# OSMIA/OSM-IA-Qwen4-35B-A3B-GGUF

## Resumen

OSM-IA-Qwen4-35B-A3B-GGUF es una re-subida (reupload) comunitaria del repositorio `unsloth/Qwen4-35B-A3B-GGUF`, publicada por el usuario OSMIA. Se trata de cuantizaciones en formato GGUF del modelo base `Qwen/Qwen4-35B-A3B`, un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) desarrollado por el equipo Qwen. La ficha del repositorio no aporta información técnica propia: todo el contenido técnico proviene de la model card de Unsloth y del blog de Qwen referenciados.

El modelo emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. Según la documentación del modelo base, cuenta con 35.000 millones de parámetros con 3.000 millones activos, más 20.000 millones de parámetros de embeddings n-gram y 2.000 millones adicionales de MTP (multi-token prediction). El repositorio declara un total de 56.376.690.560 parámetros en los metadatos del Hub.

Su relevancia radica en que combina una ventana de contexto nativa de 1.000.000 de tokens con un coste de caché reducido y un diseño orientado a cargas agénticas de largo horizonte, además de ofrecer cuantizaciones GGUF dinámicas (Unsloth Dynamic v3.1) que permiten ejecución local en hardware de consumo. El repositorio ocupa 744,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y embeddings n-gram |
| Parametros totales | 35B (lenguaje) + 20B (embeddings n-gram) + 2B (MTP); 56.376.690.560 en metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente una variante de 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); modelo base en safetensors según el Hub |

## Arquitectura y entrenamiento

El modelo es un transformer causal con encoder de visión, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La disposición de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total, dimensión oculta de 2048 y embedding de tokens de 248.320 (con padding). Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE tiene 256 expertos con dimensión intermedia de 512, y se añade un Gated Residual de 4 ramas con rango de cuello de botella 256.

La innovación principal es la combinación de atención lineal y atención dispersa, que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas, habilitando el contexto nativo de 1.000.000 de tokens. Los embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El MTP (multi-token prediction) está integrado en cada cuantización para permitir decodificación especulativa opcional. La model card menciona además el "Engram", un mecanismo que descarga a SSD para reducir el uso de RAM/VRAM, y Unsloth Dynamic v3.1 como esquema de cuantización que, según el autor, mejora la precisión en inferencia local. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta `conversational`).
- Comprensión de imágenes: el pipeline es `image-text-to-text`, con encoder de visión.
- Razonamiento de largo horizonte y tareas agénticas sostenidas, según la documentación del modelo base.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales (según la model card).
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Contexto extenso de hasta 1.000.000 de tokens.
- Decodificación especulativa mediante MTP integrado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener tareas de múltiples pasos con un contexto de 1.000.000 de tokens, lo que permite conservar el estado de trabajo durante sesiones prolongadas sin truncar el historial.
- Análisis de documentos extensos con imágenes: al combinar encoder de visión y contexto largo, puede procesar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Desarrollo frontend y prototipado visual: el modelo genera código a partir de capturas o especificaciones visuales, útil en pipelines de diseño a código.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF dinámicas y el mecanismo Engram permiten ejecutar una variante de 3 bits con 18 GB de RAM, según la documentación de Unsloth.
- Inferencia de bajo coste con decodificación especulativa: el MTP integrado acelera la generación en servidores con llama.cpp o Unsloth Desktop.
- Automatización de flujos de trabajo de conocimiento: la eficiencia de tokens y el menor número de rondas reducen el coste por tarea en asistentes de productividad.
- Procesamiento de secuencias muy largas con caché reducida: la atención lineal y dispersa disminuye la memoria de caché frente a transformers densos, adecuado para streaming de datos o registros extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; la model card indica que una cuantización de 3 bits puede ejecutarse con 18 GB de RAM mediante el offload a SSD del Engram y Unsloth Desktop.
- El repositorio completo ocupa 744,4 GB, por lo que contiene múltiples cuantizaciones de distinto tamaño.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: la documentación menciona ejecución local con 18 GB de RAM en la variante de 3 bits, lo que sugiere compatibilidad con equipos de consumo de gama alta, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp y Unsloth Desktop (mencionados explícitamente); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles; se menciona que el MTP permite decodificación especulativa para acelerar la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B-GGUF | 35B (3B activos) + 20B n-gram + 2B MTP | 1.000.000 tokens | Apache 2.0 | GGUF en Hugging Face (reupload) |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1.000.000 tokens | Apache 2.0 | Modelo base en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (3B activos) | 1.000.000 tokens | Apache 2.0 | GGUF en Hugging Face (fuente original) |

No se dispone de datos de rendimiento comparativo en la información proporcionada. Este repositorio es una réplica del de Unsloth, por lo que sus pesos y cuantizaciones son equivalentes a los del original.

## Limitaciones y advertencias

- Es un reupload comunitario sin descargas ni likes; no hay garantía de mantenimiento ni de integridad a largo plazo frente al repositorio original de Unsloth.
- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- Los idiomas soportados no están especificados, por lo que el rendimiento multilingüe es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las cuantizaciones originales.
- El tamaño del repositorio (744,4 GB) implica un coste de almacenamiento y descarga elevado si se clona completo.
- El contexto de 1.000.000 de tokens es nativo según la documentación del modelo base, pero el rendimiento efectivo en secuencias extremas no está cuantificado en la información disponible.
- El mecanismo Engram con offload a SSD introduce dependencia de almacenamiento y puede afectar a la latencia en comparación con la ejecución íntegra en memoria.
- No se especifican requisitos de GPU ni latencias medidas, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-GGUF
- Repositorio original de cuantizaciones: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4: https://unsloth.ai/docs/models/qwen4
- Guía de GGUF dinámicos: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de OSM IA: https://discord.gg/hKrYsatX9X
