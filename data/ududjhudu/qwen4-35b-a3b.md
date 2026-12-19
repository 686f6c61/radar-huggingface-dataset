# Ududjhudu/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el Hub bajo el identificador `Ududjhudu/Qwen4-35B-A3B` y etiquetado como `qwen4_moe` con licencia Apache 2.0. Según la model card, pertenece a la serie abierta Qwen4 y emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con una mezcla de expertos de 256 expertos y 8 enrutados más 1 compartido. El modelo declara 35B parámetros con 3B activados, a los que se suman 20B de embeddings n-gram y 2B del módulo de predicción multi-token (MTP).

Su rasgo más destacable es la ventana de contexto nativa de 1.048.576 tokens, posible gracias al diseño híbrido que reduce la huella de caché KV. La model card orienta el modelo a cargas agénticas de largo horizonte y a tareas de código con entregables visuales (desarrollo frontend, modelado 3D, desarrollo de videojuegos). El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parámetros totales en los pesos, cifra que incluye los componentes auxiliares y no solo los 35B del modelo principal.

Conviene señalar que el repositorio aparece con 0 descargas y 0 likes, creado y actualizado el 19 de diciembre de 2026, y que el autor del espacio (`Ududjhudu`) no coincide con el perfil oficial de Qwen. La ficha recoge los datos tal como los publica la model card, sin verificación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y MTP |
| Parametros totales | 35B en el modelo de lenguaje (3B activos), más 20B de embeddings n-gram y 2B de MTP; metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

Datos adicionales de arquitectura: dimensión oculta 2048, 40 capas, layout `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`, vocabulario de 248.320 tokens (con padding), 256 expertos con dimensión intermedia 512, presupuesto de atención dispersa de 512 bloques o 2048 tokens, y residual con puerta de 4 ramas y rango de cuello de botella 256.

## Arquitectura y entrenamiento

El modelo combina dos mecanismos de atención en un patrón repetido diez veces: tres bloques de Gated DeltaNet seguidos de un bloque de Qwen Sparse Attention, cada uno con su capa MoE. Gated DeltaNet usa 32 cabezas lineales para V y 16 para QK, con dimensión de cabeza 128. La atención dispersa emplea 16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128). La mezcla de expertos tiene 256 expertos, de los que se activan 8 enrutados más 1 compartido.

La model card indica que el entrenamiento pasó por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO. Sí menciona mejoras de eficiencia en tokens (razonamiento más conciso por ronda y niveles de esfuerzo mejor separados) y la actualización del 7 de diciembre de 2026 del módulo MTP para acelerar la generación sin cambiar los pesos principales. Los embeddings n-gram (bigramas y trigramas en la capa 2, con 10 millones de entradas) se presentan como una mejora de calidad sin coste adicional de cómputo ni memoria.

## Capacidades

- Generación de texto y razonamiento en modo conversacional, con niveles de esfuerzo de razonamiento diferenciados según la model card.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con codificador de visión integrado.
- Capacidades agénticas de largo horizonte: la model card destaca el rendimiento en tareas que exigen entrega sostenida de trabajo.
- Generación de código, incluido código para entregables visuales y creativos (frontend, 3D, videojuegos).
- Contexto extenso de hasta 1.048.576 tokens, adecuado para documentos y repositorios completos.
- Decodificación especulativa mediante el módulo MTP de 1 capa entrenado con múltiples pasos.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no se detalla explícitamente en la información disponible; la model card menciona herramientas integradas solo para el servicio Qwen Cloud.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener historiales de conversación muy largos y consultar documentación de producto sin truncar, reduciendo la necesidad de resúmenes intermedios.
- Análisis de repositorios completos: la ventana de contexto permite cargar un código base entero y hacer preguntas de arquitectura o refactorización sin trocear el contexto.
- Desarrollo frontend asistido: la combinación de visión y generación de código permite pasar capturas de diseño a componentes de interfaz y revisar el resultado renderizado.
- Agentes de automatización de flujos de trabajo: el diseño orientado a tareas de largo horizonte y la eficiencia de tokens encajan con pipelines multi-paso donde el coste por ronda importa.
- Procesamiento de documentos extensos con imágenes: informes, contratos o manuales técnicos con tablas y figuras, aprovechando el pipeline image-text-to-text.
- Despliegue local en hardware moderado: con solo 3B parámetros activos, la inferencia es viable en GPUs de consumo si se dispone de cuantización adecuada, aunque el repositorio completo pesa 113,7 GB.
- Generación de activos 3D y de videojuegos: la model card cita explícitamente estas áreas como objetivo del modelo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 35B con 3B activos requiere cargar los pesos completos (más de 70 GB en fp16 y en torno a 20-25 GB en cuantización de 4 bits), por lo que no cabe en GPUs de consumo sin cuantización agresiva.
- GPU recomendadas para servicio en producción: A100 80 GB, H100 80 GB o configuraciones multi-GPU, según los frameworks citados (SGLang, vLLM, TokenSpeed).
- GPU de consumo: posible con cuantización (por ejemplo, 4 bits) en GPUs de 24 GB o superiores, aunque la model card no confirma configuraciones concretas.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed; también existe servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput: no disponibles en la información proporcionada. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, 2B MTP) | 1.048.576 | Apache 2.0 | Hub de Hugging Face y Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | Citado en el blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Citado en la model card |

No se dispone de datos de benchmarks en texto para comparar el rendimiento frente a alternativas de la misma categoría. La model card menciona Qwen4-Max como el modelo insignia de la serie y Qwen3.8-Flash-Next como la generación anterior, pero no aporta cifras comparativas en el texto disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de seguridad; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no declarados: no se puede confirmar el rendimiento multilingüe más allá del inglés de la model card.
- El repositorio tiene 0 descargas y 0 likes y el autor del espacio no coincide con el perfil oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- Los metadatos del Hub (56.823.261.843 parámetros, 113,7 GB) superan ampliamente los 35B declarados en la model card, lo que refleja los componentes auxiliares (embeddings n-gram y MTP) y condiciona los requisitos de memoria.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales de uso aceptable en la información proporcionada.
- El contexto nativo de 1.048.576 tokens es una cifra declarada por el autor; no hay verificación independiente en la información disponible.
- Los benchmarks solo aparecen como imagen, sin valores numéricos verificables en el texto.

## Enlaces

- Hugging Face: https://huggingface.co/Ududjhudu/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis (fuente de varios benchmarks citados): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
