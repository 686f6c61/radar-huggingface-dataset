# radimitrov/Qwen4-35B-A3B-UD-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba), perteneciente a la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, al que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones adicionales de MTP (multi-token prediction). La ficha que nos ocupa es una copia no modificada de la cuantización dinámica UD-Q4_K_M en formato GGUF publicada por Unsloth, reempaquetada por el usuario radimitrov para simplificar el almacenamiento en caché de servidores de inferencia.

La relevancia del modelo radica en su arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.000.000 de tokens. Incorpora además embeddings n-gram (bigramas y trigramas) que mejoran la calidad sin incrementar el coste computacional, y está orientado a cargas de trabajo agénticas de largo horizonte, generación de código, desarrollo frontend y tareas multimodales imagen-texto.

Esta publicación concreta corresponde a la cuantización Q4_K_M (aproximadamente 4 bits por peso) del modelo base, distribuida en dos ficheros GGUF más un fichero de proyector multimodal `mmproj-BF16.gguf`, con un tamaño total de repositorio de 36,1 GB. Está pensada para inferencia local con llama.cpp o Unsloth Desktop.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parámetros totales | 35B en el LM + 20B en embeddings n-gram + 2B en MTP (56.376.690.560 en safetensors del repo base) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.000.000 de tokens (nativa) |
| Tipos de cuantización | UD-Q4_K_M (esta publicación); el repo de Unsloth ofrece otras variantes dinámicas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards `-00001-of-00002` y `-00002-of-00002` + `mmproj-BF16.gguf`) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas organizadas en 10 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet (atención lineal) seguidas de 1 subcapa de Qwen Sparse Attention. La dimensión oculta es 2048, con 32 cabezas lineales para V y 16 para QK (dimensión de cabeza 128). La atención dispersa usa 16 cabezas de consulta y 2 de clave/valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos, de los que se activan 8 enrutados más 1 compartido.

El vocabulario es de 248.320 tokens (con padding), e incorpora una tabla de embeddings n-gram de 10.000.000 de entradas (bigramas y trigramas) inyectada en la capa 2, que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. El modelo se distribuye en dos etapas (preentrenamiento y postentrenamiento), e incluye un módulo MTP opcional para decodificación especulativa. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modos de "thinking" de esfuerzo variable (las etiquetas think están integradas en el formato conversacional).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`), gracias al codificador de visión y al proyector multimodal incluido.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso: ejecución sostenida de tareas de productividad y flujos de trabajo de conocimiento.
- Soporte de tool calling y function calling (implícito en su orientación agéntica; no se detalla la sintaxis exacta en la información disponible).
- Contexto extremadamente largo (1M tokens) para documentos, repositorios y sesiones agénticas prolongadas.
- Decodificación especulativa mediante MTP opcional, integrada en cada cuantización.
- Capacidades multilingües: no disponibles en detalle.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede mantener sesiones de trabajo de múltiples pasos sobre una ventana de 1M tokens, lo que permite tareas de investigación, planificación y ejecución sostenida sin perder contexto.
- Desarrollo de software en producción: generación y refactorización de código con soporte de tool calling, integrable en pipelines de CI/CD para revisión automática, generación de tests y parcheo de errores.
- Desarrollo frontend y creativo: generación de interfaces, componentes y prototipos visuales combinando entrada de imágenes (mockups, capturas) con salida de código.
- Análisis de documentos extensos y repositorios completos: la ventana de 1M tokens permite procesar libros, contratos, bases de código o expedientes completos en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de invocar herramientas (consultas a bases de datos, gestión de pedidos) mediante function calling.
- Modelado 3D y desarrollo de videojuegos: asistencia en la generación de assets, scripts y lógica de juego con herramientas profesionales, aprovechando las mejoras específicas del modelo en estos dominios.
- Inferencia local en hardware de consumo: la cuantización Q4_K_M (36,1 GB) permite desplegar el modelo en estaciones de trabajo con suficiente RAM/VRAM, con la opción de descargar los embeddings n-gram a SSD para reducir la huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio Q4_K_M ocupa 36,1 GB; se necesita al menos esa cantidad de memoria unificada o combinada (RAM + VRAM) para cargar los pesos, más el espacio de caché KV y el proyector multimodal.
- Los embeddings n-gram (20B parámetros) pueden descargarse a SSD mediante la función Engram de Unsloth, lo que permite ejecutar variantes de 3 bits en tan solo 18 GB de RAM según la documentación de Unsloth.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, se requiere al menos una GPU con 24 GB (RTX 3090/4090) para cuantizaciones agresivas con offload, y 48-80 GB (A6000, A100, H100) para mayor comodidad.
- Cabe en GPU de consumo (RTX 4090, 3090) con cuantizaciones de 3-4 bits y offload parcial a RAM/SSD.
- Opciones de despliegue: llama.cpp (soporte nativo de GGUF), Unsloth Desktop, y presumiblemente otros runners compatibles con GGUF; vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, Q4_K_M) | 35B totales / 3B activos (+20B n-gram +2B MTP) | 1.000.000 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, safetensors) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | safetensors |
| Otras cuantizaciones Unsloth del mismo modelo | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | GGUF (varias) |

No se dispone de información sobre modelos alternativos de otros fabricantes con los que comparar rendimiento, contexto o disponibilidad.

## Limitaciones y advertencias

- Esta publicación es una copia no modificada de ficheros de Unsloth; no aporta mejoras ni verificación independiente de la cuantización.
- Al ser una cuantización Q4_K_M, existe una pérdida de precisión respecto al modelo en BF16, especialmente en tareas de razonamiento matemático y código sensible.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en contextos muy largos donde la atención dispersa puede omitir información relevante.
- Idiomas soportados no documentados; no se garantiza un rendimiento equilibrado fuera del inglés y el chino.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original (Qwen/Qwen4-35B-A3B) y de la cuantización de Unsloth.
- El uso de embeddings n-gram requiere gestión adicional de memoria (offload a SSD) para evitar fallos por falta de RAM/VRAM.
- No se han publicado benchmarks específicos para esta cuantización; el rendimiento real puede variar según el hardware y la configuración de llama.cpp.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/radimitrov/Qwen4-35B-A3B-UD-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Discord de Unsloth: https://discord.gg/unsloth
