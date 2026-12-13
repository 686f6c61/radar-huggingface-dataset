# TeyKwe/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por el equipo Qwen de Alibaba, publicado como parte de la serie abierta Qwen4. Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos con 8 enrutados más 1 compartido activos por token. El modelo declara 35.000 millones de parámetros totales con 3.000 millones activos, a los que se suman 20.000 millones de parámetros de embedding n-gram y 2.000 millones de MTP (multi-token prediction), lo que explica que los metadatos del Hub reporten 56.376.690.560 parámetros de pesos completos.

La propuesta central del modelo es la eficiencia en inferencia de secuencias largas: su ventana de contexto nativa alcanza 1.048.576 tokens, y la combinación de atención lineal con atención dispersa reduce drásticamente la huella de caché KV. Además, incorpora embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo ni memoria en acelerador, y una capa MTP opcional integrada en cada cuantización para decodificación especulativa.

El repositorio analizado es una cuantización GGUF publicada por el usuario TeyKwe, derivada de la model card de Unsloth, con licencia Apache 2.0. Está pensada para despliegue local y autoalojado, e incluye la posibilidad de descargar el "Engram" a SSD para reducir el uso de RAM/VRAM. Es relevante ahora porque representa la llegada de la arquitectura Qwen4 a la comunidad open source con herramientas de cuantización dinámica y soporte para ejecución en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y embeddings n-gram |
| Parámetros totales | 35B (más 20B de embedding n-gram y 2B de MTP); 56.376.690.560 según metadatos del Hub |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantización | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente un GGUF de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); el modelo base se distribuye en safetensors |
| Dimensión oculta | 2048 |
| Número de capas | 40 |
| Layout | 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Expertos | 256 en total, 8 enrutados + 1 compartido activos, dimensión intermedia 512 |
| Embedding de tokens | 248.320 (con padding) |
| Embedding n-gram | 10.000.000 (bigramas/trigramas en capa 2) |
| MTP | 1 capa, entrenada con múltiples pasos |
| Tamaño del repo | 744,4 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre un transformer causal con encoder de visión, entrenado en dos fases: preentrenamiento y postentrenamiento. La columna vertebral alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) y bloques de Qwen Sparse Attention (16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones, indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, presupuesto de 512 bloques o 2048 tokens). Cada bloque va seguido de una capa MoE. Esta disposición híbrida permite un coste de atención lineal en la mayor parte de la profundidad y una atención dispersa puntual que recupera capacidad de modelado global.

Dos innovaciones destacan sobre la arquitectura base. Primero, los embeddings n-gram: una tabla de 10 millones de entradas que codifica bigramas y trigramas en la capa 2, mejorando la calidad sin incrementar el cómputo ni la memoria del acelerador. Segundo, la capa MTP (multi-token prediction) de una capa entrenada con múltiples pasos, que habilita decodificación especulativa opcional para acelerar la inferencia y está integrada en todas las cuantizaciones. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de visión integrado.
- Capacidades de agente de largo horizonte: la model card destaca mejoras en tareas sostenidas de entrega a largo plazo y en eficiencia de tokens por tarea.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo de razonamiento con niveles de esfuerzo ("thinking") claramente separados y más concisos que en versiones anteriores.
- Decodificación especulativa mediante MTP opcional.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.

## Casos de uso

- Asistencia de conocimiento de largo horizonte: el modelo puede mantener el hilo de tareas de productividad que se extienden durante muchas interacciones gracias a su ventana nativa de 1.048.576 tokens y a la reducción de la caché KV por la atención lineal.
- Análisis de documentos extensos y bases de código: la ventana de un millón de tokens permite ingerir repositorios completos o expedientes largos sin troceado agresivo, y la atención dispersa mantiene la calidad en las partes relevantes.
- Desarrollo frontend y prototipado visual: al combinar entrada de imagen y texto, puede recibir capturas o maquetas y generar código de interfaz, lo que encaja en flujos de diseño a implementación.
- Modelado 3D y desarrollo de videojuegos: la model card menciona explícitamente estas áreas con herramientas profesionales, por lo que puede emplearse para generar scripts, materiales y lógica de escenas en pipelines creativos.
- Despliegue local y autoalojado en hardware de consumo: la cuantización GGUF de 3 bits y la descarga del Engram a SSD permiten ejecutar el modelo con 18 GB de RAM según Unsloth, útil para prototipos en estaciones de trabajo sin GPU de数据中心.
- Decodificación especulativa en producción: la capa MTP integrada en cada cuantización permite acelerar la generación en servidores con llama.cpp o Unsloth Desktop, reduciendo la latencia por token en cargas interactivas.
- Agentes autónomos de múltiples pasos: la eficiencia de tokens y la reducción de rondas de interacción lo hacen adecuado para orquestaciones de agentes que encadenan llamadas a herramientas y verificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B "se están finalizando y se actualizarán en esta sección".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; la model card menciona que un GGUF de 3 bits puede ejecutarse con 18 GB de RAM usando Unsloth Desktop y descargando el Engram a SSD.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, según la referencia al GGUF de 3 bits con 18 GB de RAM; no se especifican modelos concretos de GPU.
- Opciones de despliegue: llama.cpp y Unsloth Desktop son las herramientas citadas explícitamente; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia del Hub.
- Latencia y throughput: no disponibles; la model card afirma mejoras de eficiencia por la arquitectura híbrida y por MTP, pero sin cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como modelo generativo, es susceptible de alucinación, especialmente en tareas de conocimiento factual sin verificación.
- Limitaciones de contexto o idioma: la ventana es amplia (1.048.576 tokens), pero no se documentan los idiomas soportados ni el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de la cuantización concreta.
- El repositorio es una cuantización de terceros (TeyKwe) derivada de la model card de Unsloth; la calidad de la cuantización y su fidelidad al modelo base no están verificadas por el autor original.
- El repo ocupa 744,4 GB, lo que exige planificación de almacenamiento y ancho de banda considerables.
- Los benchmarks no están publicados, por lo que no hay evidencia cuantitativa del rendimiento real frente a alternativas.
- La decodificación especulativa MTP es opcional; su activación puede cambiar el comportamiento de latencia y requiere configuración específica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TeyKwe/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 (Unsloth): https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos v3.1 de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
