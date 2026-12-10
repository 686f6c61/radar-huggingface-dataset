# vikinyYE/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo MTP (multi-token prediction). Emplea una arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens.

La relevancia de este modelo radica en su enfoque hacia cargas de trabajo agénticas de largo horizonte: tareas que requieren múltiples pasos, uso sostenido de herramientas y generación de entregables profesionales (frontend, modelado 3D, desarrollo de videojuegos). El modelo incorpora además un mecanismo de embeddings n-gram que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador.

La ficha que sigue describe la versión cuantizada en formato GGUF publicada por el usuario vikinyYE, derivada del modelo base Qwen/Qwen4-35B-A3B y generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs). Esta variante está pensada para inferencia local y autoalojada, e incluye soporte para decodificación especulativa mediante MTP y descarga de los embeddings n-gram (Engram) a SSD para reducir el consumo de RAM/VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con embeddings n-gram y módulo MTP |
| Parametros totales | 35B en el LM (3B activos) + 20B en embeddings n-gram + 2B en MTP; 56.376.690.560 parámetros reales en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1); se menciona explícitamente un GGUF de 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura combina 40 capas organizadas en un patrón de 10 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas ellas intercaladas con capas MoE. La dimensión oculta es de 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de consulta, 1 cabeza de clave compartida, dimensión 128) con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El modelo incluye 10 millones de embeddings n-gram (bigramas y trigramas) en la capa 2, que aportan calidad sin coste adicional de cómputo ni memoria de acelerador, y un módulo MTP de 1 capa entrenado con múltiples pasos que habilita decodificación especulativa opcional. El vocabulario de entrada y salida es de 248.320 tokens (con padding). El proceso de entrenamiento consta de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La model card indica que los resultados de benchmarks están pendientes de finalización.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con modos de esfuerzo (thinking) claramente diferenciados y más concisos que en generaciones anteriores.
- Procesamiento de imagen y texto (pipeline image-text-to-text): incluye codificador de visión.
- Generación de código, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas, uso de herramientas y múltiples rondas de interacción con menor coste por tarea.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más breve en cada nivel de esfuerzo.
- Decodificación especulativa mediante MTP integrada en todas las cuantizaciones.
- Soporte de contexto extremadamente largo (1M tokens) gracias a la atención híbrida y a la reducida caché KV.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistentes de conocimiento de largo horizonte: el modelo puede mantener tareas de producción sostenidas durante muchas interacciones gracias a su ventana de 1M tokens y a la reducción de rondas necesarias, lo que encaja en flujos de trabajo de oficina y consultoría.
- Desarrollo frontend asistido: con capacidades específicas para entregables visuales y creativos, puede generar y refactorizar interfaces completas dentro de un pipeline de desarrollo, manteniendo el contexto de todo el proyecto.
- Modelado 3D y desarrollo de videojuegos: la model card destaca el rendimiento en herramientas profesionales de estas áreas, por lo que puede emplearse para generar scripts, assets descriptivos y lógica de juego.
- Agentes autónomos con tool calling: su entrenamiento orientado a aplicaciones agénticas y su eficiencia de tokens lo hacen adecuado para orquestar llamadas a APIs y ejecutar tareas de múltiples pasos con menor coste.
- Inferencia local en estaciones de trabajo: la variante GGUF de 3 bits puede ejecutarse con 18 GB de RAM descargando los embeddings Engram a SSD, lo que permite desplegar el modelo en equipos sin GPU de gran capacidad.
- Procesamiento de documentos extensos con imagen: al combinar visión y contexto de 1M tokens, puede analizar informes, planos o capturas junto con texto largo en una sola pasada.
- Atención al cliente multi-turno: la ventana de contexto permite conservar historiales completos y documentación de referencia sin truncamientos agresivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B están pendientes de finalización y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM/RAM estimada: la model card indica que un GGUF de 3 bits puede ejecutarse con 18 GB de RAM si se descargan los embeddings Engram a SSD mediante Unsloth Desktop. El repo completo ocupa 744,4 GB, por lo que las cuantizaciones de mayor precisión requieren mucha más memoria.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el dato de 18 GB de RAM sugiere que la cuantización de 3 bits está pensada para equipos de gama alta de consumo o estaciones de trabajo, pero no se especifica el modelo de GPU.
- Opciones de despliegue: llama.cpp y la aplicación Unsloth Desktop; el repo incluye la etiqueta endpoints_compatible. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. La model card afirma que MTP acelera la inferencia y que la arquitectura híbrida reduce la caché KV, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los resultados de benchmarks no están publicados, por lo que no es posible validar el rendimiento real frente a alternativas.
- No se detallan los idiomas soportados; el soporte multilingüe no puede confirmarse.
- No se especifica la composición del dataset de entrenamiento ni si se aplicaron RLHF o DPO, lo que limita la evaluación de sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación.
- El repo GGUF tiene un tamaño de 744,4 GB y la cuantización de 3 bits requiere mecanismos de descarga a SSD (Engram offload) para ser viable en 18 GB de RAM; sin esa configuración el despliegue local puede ser inviable.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que las dependencias de despliegue (Unsloth, llama.cpp) mantengan condiciones compatibles.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria de la cuantización.
- La fecha de creación del repo (2026-12-10) y la referencia a Qwen4-Max sugieren que se trata de una versión muy reciente; la documentación puede estar incompleta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vikinyYE/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de ejecución de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs dinámicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de Engram (mezcla de n-gramas): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de decodificación especulativa MTP: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
