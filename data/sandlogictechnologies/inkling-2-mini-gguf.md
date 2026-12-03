# SandLogicTechnologies/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo de lenguaje multimodal de propósito general desarrollado por Thinking Machines Lab, Inc. Acepta entradas de texto e imagen y genera texto, lo que lo hace adecuado para conversación, comprensión de documentos, asistencia a la programación y otras tareas lingüísticas y visuales. El modelo cuenta con 26.070.385.152 parámetros totales y emplea una arquitectura Transformer con bucle autorregresivo y capas de alimentación directa de mezcla de expertos (MoE) dispersa.

Su rasgo técnico más distintivo es el bucle de pesos compartidos: las 12 capas centrales (6 a 17) se ejecutan tres veces reutilizando los mismos pesos, lo que resulta en 48 aplicaciones de capa por token. Cada capa MoE dispone de 128 expertos enrutados, de los cuales se seleccionan 8 por token. Con 5,4 mil millones de parámetros activos efectivos por token, atención híbrida local y global, y una ventana de contexto de hasta 1 millón de tokens, está diseñado para cargas de trabajo de contexto largo y multimodales.

Este repositorio en concreto, publicado por SandLogicTechnologies, ofrece versiones cuantizadas en formato GGUF del modelo original en BF16, convertidas mediante llama.cpp para inferencia local. La licencia es Apache 2.0 y el modelo solo declara soporte para inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo multimodal con bucle y MoE dispersa |
| Parámetros totales | 26.070.385.152 (26,4 B) |
| Parámetros activos | 5,4 B efectivos por token (incluida la ejecución en bucle) |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantización | IQ3_M, IQ4_NL, IQ4_XS, Q6_K (GGUF); BF16 como referencia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo se construye sobre un Transformer decoder-only de 24 capas con capas MoE dispersas en la alimentación directa. Las 12 capas centrales (6 a 17) se ejecutan tres veces con pesos compartidos, dando lugar a 48 aplicaciones de capa por token. La primera pasada por las capas en bucle utiliza 3,4 B de parámetros activos por token, y cada pasada posterior añade aproximadamente 1 B de parámetros activos efectivos, hasta alcanzar los 5,4 B. Cada capa MoE contiene 128 expertos enrutados con 8 expertos seleccionados por token.

La atención es híbrida: combina atención local de ventana deslizante con atención global en un patrón repetido de cinco capas locales seguidas de una capa de atención completa. La atención local usa una ventana causal de 1.024 tokens. Emplea 24 cabezas de consulta y 8 cabezas de clave/valor. Para la modalidad visual incorpora un codificador Vision Transformer dedicado que proyecta las representaciones de imagen y texto a un espacio oculto compartido, procesado conjuntamente por el decoder.

Los datos de entrenamiento del modelo original incluyen contenido público, datos de terceros, datos generados internamente y ejemplos sintéticos o aumentados. La model card no especifica el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Comprensión multimodal de texto e imagen con generación de texto.
- Procesamiento de contexto largo de hasta 1 millón de tokens.
- Conversación multi-turno e instrucciones (instruction-following).
- Uso de herramientas (tool-use) según las etiquetas del repositorio.
- Asistencia a la programación (coding).
- Razonamiento y comprensión de documentos.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto extenso gracias a su ventana de hasta 1 millón de tokens, manteniendo el hilo de la conversación sin truncar historiales largos.
- Comprensión de documentos: al aceptar imágenes junto con texto, puede procesar páginas escaneadas, facturas o formularios y extraer información estructurada en inglés.
- Asistencia a la programación: las etiquetas de coding y tool-use permiten integrarlo en editores o pipelines de CI/CD para revisión de código, generación de parches y consultas a herramientas externas.
- Análisis de imágenes en flujos de trabajo: con el codificador Vision Transformer, puede describir, clasificar o responder preguntas sobre imágenes en aplicaciones de accesibilidad o moderación de contenido.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (13,75 GB) e IQ4_NL (14,25 GB) permiten ejecutar el modelo en equipos con GPU de consumo de gama alta mediante llama.cpp.
- Procesamiento de corpus largos: la combinación de atención local de ventana de 1.024 tokens y capas globales facilita tareas de resumen o búsqueda sobre documentos extensos en inglés.
- Prototipado de agentes con herramientas: el soporte de tool-use y razonamiento multi-paso permite construir agentes que consulten APIs o bases de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ3_M ≈ 12,01 GB; IQ4_XS ≈ 13,75 GB; IQ4_NL ≈ 14,25 GB; Q6_K ≈ 21,88 GB; BF16 de referencia ≈ 48,64 GB.
- GPU recomendadas: para las cuantizaciones de 4 bits, GPU de consumo con 16 GB o más (por ejemplo, RTX 4080/4090); para Q6_K, GPU con 24 GB o más; para BF16, A100 80 GB o H100.
- Cabe en GPU de consumo: sí, con las variantes IQ3_M, IQ4_XS e IQ4_NL en tarjetas de 16 GB o superiores.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF (Ollama, LM Studio); el repositorio está marcado como compatible con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling 2 Mini | 26,4 B (5,4 B activos) | 1 M tokens | Apache 2.0 | GGUF, BF16 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- Las cuantizaciones de 3 y 4 bits introducen pérdida de precisión que puede afectar al razonamiento y a la comprensión multimodal, según advierte la propia model card.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas de error.
- No se especifican sesgos conocidos ni la composición detallada del dataset de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Thinking Machines Lab.
- El repositorio es una conversión de terceros (SandLogicTechnologies); la calidad de la cuantización no está avalada por el desarrollador original.
- El contexto de 1 millón de tokens puede requerir memoria adicional considerable en la práctica, no cuantificada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SandLogicTechnologies/Inkling-2-Mini-GGUF
- Modelo base: thinkingmachines/Inkling-2-Mini (referenciado en la model card)
- Desarrollador: Thinking Machines Lab, Inc.
