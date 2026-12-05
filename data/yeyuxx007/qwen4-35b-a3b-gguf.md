# yeyuxx007/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de mezcla de expertos (MoE) de gran eficiencia: 35.000 millones de parámetros totales con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros en embeddings de n-gram y 2.000 millones en un módulo MTP (multi-token prediction). La arquitectura híbrida combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention), lo que le permite una ventana de contexto nativa de 1.048.576 tokens con una huella de caché drásticamente reducida.

El modelo está diseñado para aplicaciones agénticas de largo horizonte, con mejoras sustanciales en eficiencia de tokens: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo. También destaca en codificación de entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos con herramientas profesionales). Esta ficha corresponde a la cuantización GGUF publicada por el usuario yeyuxx007, generada con las herramientas de Unsloth (Dynamic v3.1 GGUFs), pensada para inferencia local y autoalojada.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad, tras el lanzamiento del modelo insignia Qwen4-Max, y porque su diseño permite ejecutar un modelo de 35B con requisitos de memoria muy contenidos gracias al offload del Engram a SSD y a las cuantizaciones de 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B (LM) + 20B (n-gram embedding) + 2B (MTP); 56.376.690.560 según safetensors del repo |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF Dynamic v3.1 de Unsloth (incluye variante de 3 bits); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantización); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con 40 capas organizadas en un patrón de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el embedding de tokens es de 248.320 (con padding) y el embedding de n-gram es de 10.000.000 (bigramas/trigramas en la capa 2). El bloque MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento. El módulo MTP consta de 1 capa entrenada con múltiples pasos y está integrado en cada cuantización para decodificación especulativa opcional, lo que acelera la inferencia. El modelo base es Qwen/Qwen4-35B-A3B; esta publicación es una cuantización GGUF realizada con Unsloth. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y niveles de esfuerzo claramente diferenciados.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Codificación de software, con especial énfasis en entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso para tareas de productividad sostenidas en el tiempo.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por ronda.
- Decodificación especulativa mediante el módulo MTP integrado en las cuantizaciones.
- Contexto nativo de hasta 1.048.576 tokens, adecuado para documentos y repositorios extensos.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia agéntica de largo horizonte: el modelo puede ejecutar tareas de productividad que requieren múltiples pasos y sesiones prolongadas, gracias a su contexto de 1M tokens y a su entrenamiento orientado a la entrega sostenida de tareas.
- Desarrollo frontend y prototipado visual: genera y revisa código de interfaces con soporte de visión, lo que permite iterar sobre capturas de pantalla o maquetas y producir entregables creativos.
- Modelado 3D y desarrollo de videojuegos: integrado en flujos con herramientas profesionales, el modelo ayuda a generar scripts, lógica de juego y assets descritos textualmente.
- Análisis de documentos extensos: con 1.048.576 tokens de contexto y caché reducida por la atención lineal, puede procesar libros técnicos, contratos o repositorios completos en una sola pasada.
- Inferencia local y autoalojada: las cuantizaciones GGUF Dynamic v3.1 permiten ejecutar el modelo en estaciones de trabajo, con offload del Engram a SSD para reducir el uso de RAM/VRAM; la variante de 3 bits puede correr con 18 GB de RAM según la guía de Unsloth.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y respuestas concisas, lo que reduce el coste por interacción.
- Automatización de pipelines con razonamiento multi-paso: adecuado para tareas de extracción, verificación y transformación de datos donde el modelo debe mantener estado a lo largo de muchos turnos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los resultados de Qwen4-35B-A3B se están finalizando y se actualizarán en esa sección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; la model card menciona que la variante de 3 bits GGUF puede ejecutarse con 18 GB de RAM gracias al offload del Engram a SSD.
- El tamaño del repo GGUF es de 734,9 GB, lo que refleja el conjunto completo de cuantizaciones; cada archivo individual será mucho menor.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: la guía de Unsloth sugiere que la variante de 3 bits es viable en equipos con 18 GB de RAM; no se detallan modelos concretos de GPU.
- Opciones de despliegue: Unsloth Desktop y llama.cpp según la model card; otras opciones (vLLM, TGI, Ollama) no confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles. Se menciona que el módulo MTP opcional acelera la inferencia mediante decodificación especulativa.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables de la misma categoría.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas no está verificado.
- Los sesgos conocidos no están documentados en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Esta publicación es una cuantización de terceros (yeyuxx007) y no el modelo oficial; la calidad puede variar según la cuantización elegida.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria de su funcionamiento.
- El uso del offload del Engram a SSD requiere herramientas específicas (Unsloth Desktop) y puede afectar a la latencia.
- El soporte de tool calling y de agentes no está confirmado explícitamente en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeyuxx007/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guía de Unsloth para ejecutar Qwen4: https://unsloth.ai/docs/models/qwen4
- Guía de GGUFs Dynamic v3.1: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
