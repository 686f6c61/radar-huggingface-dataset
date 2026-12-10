# OpenFlowLM/Qwen3.5-4B-NPU2

## Resumen

Qwen3.5-4B-NPU2 es un ajuste fino (finetune) del modelo Qwen3.5-4B publicado por el usuario OpenFlowLM en Hugging Face bajo licencia Apache 2.0. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo causal multimodal con codificador de visión, entrenado con fusión temprana de tokens multimodales, que integra una arquitectura híbrida de Gated Delta Networks (atención lineal) combinada con atención con compuertas, y un entrenamiento de post-entrenamiento con RL a gran escala.

El modelo base Qwen3.5-4B cuenta con 4.000 millones de parámetros, dimensión oculta de 2560, 32 capas, ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000) y soporte declarado de 201 idiomas y dialectos. Su pipeline es image-text-to-text, lo que indica capacidades de comprensión de imágenes además de generación de texto. Este repositorio concreto (NPU2) es una variante afinada por OpenFlowLM, con solo 8 descargas y sin documentación adicional sobre el proceso de ajuste.

La relevancia de esta ficha radica en que el modelo base representa la generación Qwen3.5 en el segmento de 4B, con arquitectura híbrida eficiente y contexto muy largo, mientras que la variante NPU2 sugiere un ajuste orientado a despliegue en unidades de procesamiento neuronal (NPU). No obstante, la información específica sobre el ajuste NPU2 no está documentada en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention; MoE disperso (según model card) |
| Parametros totales | 4B |
| Parametros activos | no disponible (la model card menciona MoE disperso pero no desglosa activos para la variante 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, KTransformers) |

Otros datos técnicos del modelo base: dimensión oculta 2560; token embedding 248.320 (con padding); 32 capas; layout oculto 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); Gated DeltaNet con 32 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 16 cabezas para Q y 4 para KV, dimensión de cabeza 256, dimensión RoPE 64; FFN con dimensión intermedia 9216; salida LM de 248.320 ligada al embedding; MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuertas en un patrón repetido: por cada bloque de cuatro subcapas, tres usan Gated DeltaNet y una usa Gated Attention. Esta combinación busca alto throughput de inferencia con baja latencia y coste reducido, manteniendo la calidad de atención completa en puntos estratégicos de la red. La model card menciona además un componente de Mezcla de Expertos (MoE) disperso, aunque no detalla el número de expertos ni los parámetros activos para la variante de 4B.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales (texto e imagen) que, según el autor, alcanza paridad con Qwen3 y supera a Qwen3-VL en razonamiento, código, agentes y comprensión visual. Se aplicó aprendizaje por refuerzo (RL) escalado en entornos de millones de agentes con distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento reporta cerca del 100% de eficiencia en entrenamiento multimodal respecto a texto solo, y frameworks de RL asíncronos para orquestación de agentes a gran escala. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

La variante NPU2 de OpenFlowLM no documenta cambios arquitectónicos ni de entrenamiento respecto al modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline image-text-to-text indica que acepta imágenes y texto como entrada y genera texto.
- Razonamiento, código y matemáticas: la model card del modelo base reporta paridad con Qwen3 y superioridad sobre Qwen3-VL en benchmarks de razonamiento, coding, agentes y comprensión visual.
- Comprensión visual: codificador de visión integrado con fusión temprana de tokens multimodales.
- Soporte multilingüe: 201 idiomas y dialectos declarados.
- Capacidades de agente y razonamiento multi-paso: el entrenamiento con RL en entornos de agentes sugiere soporte para tareas multi-paso.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo thinking: la model card no detalla etiquetas think para esta variante, aunque la comparativa incluye modelos con sufijo Thinking.
- Decodificación multi-token (MTP): entrenado con multi-steps, lo que puede habilitar decodificación especulativa.

## Casos de uso

- Asistencia multimodal en atención al cliente: el modelo puede procesar capturas de pantalla, fotos de productos o documentos escaneados junto con texto gracias a su pipeline image-text-to-text y contexto de 262.144 tokens, permitiendo conversaciones multi-turno con historial extenso.
- Análisis de documentos largos con imágenes: con contexto extensible hasta 1.010.000 tokens, puede ingerir informes, contratos o manuales técnicos que incluyan figuras y tablas, y responder preguntas sobre ellos.
- Generación de código en pipelines de desarrollo: el modelo base reporta rendimiento en benchmarks de coding; puede integrarse en asistentes de IDE o revisión de código, aunque el soporte de tool calling no está confirmado en la documentación.
- Razonamiento sobre gráficos y diagramas: adecuado para tareas de extracción de datos de gráficas, interpretación de diagramas de arquitectura o análisis de capturas de interfaces.
- Despliegue en entornos con NPU: la variante NPU2 sugiere un ajuste orientado a hardware con unidades de procesamiento neuronal, útil para inferencia en dispositivos edge o servidores con aceleradores NPU.
- Traducción y localización multilingüe: con 201 idiomas declarados, puede emplearse en pipelines de traducción automática o generación de contenido localizado.
- Prototipado de agentes autónomos: el entrenamiento con RL en entornos de agentes del modelo base lo hace candidato para experimentación en flujos multi-paso, aunque la variante NPU2 no documenta capacidades específicas de agente.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3.5-4B según la model card (categoría Language, Knowledge & STEM):

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible | no disponible |

La model card original incluye más filas de benchmarks en una tabla más extensa, pero la información proporcionada se trunca tras MMLU-Redux. No se han publicado resultados de benchmarks específicos para la variante NPU2 de OpenFlowLM en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,0 GB, lo que sugiere pesos en precisión de 16 bits (4B × 2 bytes ≈ 8 GB teóricos, con posibles optimizaciones). En cuantización de 8 bits se estiman ~4-5 GB; en 4 bits, ~2,5-3 GB. Estas cifras son estimaciones, no datos confirmados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, una GPU con 8-12 GB de VRAM podría alojar el modelo en 16 bits; para contexto largo se requiere más memoria.
- Cabe en GPU de consumo: probablemente sí en RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 24 GB en cuantizaciones de 8 o 4 bits, aunque no está confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang, KTransformers (según la model card del modelo base). La variante NPU2 sugiere despliegue en NPU, pero no se detalla el runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | 4B | 262.144 (ext. 1.010.000) | 79.1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | 82.5 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74.8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80.9 | no disponible | no disponible |

La variante NPU2 de OpenFlowLM no aporta benchmarks propios, por lo que la comparativa se basa en el modelo base. Frente a alternativas de mayor tamaño, Qwen3.5-4B ofrece un equilibrio entre parámetros y rendimiento en MMLU-Pro, con la ventaja de contexto muy largo y multimodalidad.

## Limitaciones y advertencias

- La variante NPU2 no documenta el proceso de ajuste, los datos utilizados ni los cambios respecto al modelo base; se desconoce si el finetune degrada capacidades del original.
- Sesgos conocidos: no documentados en la información disponible; los modelos entrenados con datos web suelen heredar sesgos de género, raza y cultura.
- Riesgo de alucinación: inherente a los modelos generativos; no se reportan tasas específicas.
- Limitaciones de contexto o idioma: aunque se declaran 201 idiomas, el rendimiento por idioma no está desglosado; el contexto extensible a 1.010.000 tokens puede degradar la calidad en los extremos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base en el enlace indicado por el autor.
- Caveat para producción: con solo 8 descargas y sin likes, la variante NPU2 carece de validación comunitaria; se recomienda evaluar el modelo base antes de desplegar el finetune.
- El pipeline image-text-to-text requiere gestionar entradas de imagen; no se detalla la resolución soportada ni el preprocesamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/OpenFlowLM/Qwen3.5-4B-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
