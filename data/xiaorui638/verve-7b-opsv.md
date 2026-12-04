# xiaorui638/VERVE-7B-opsv

## Resumen

VERVE-7B-opsv es un ajuste fino del modelo multimodal Qwen2.5-VL-7B-Instruct desarrollado por el autor xiaorui638 (proyecto VERVE, vinculado al repositorio ExplainableML). El modelo resuelve un problema concreto de los sistemas de búsqueda visual: la tendencia a asumir que el objeto buscado existe en la imagen aunque no esté presente, lo que produce falsos positivos y alucinaciones. La variante OPSV (on-policy self-verification) entrena al modelo para verificar de forma explícita si el objetivo de la consulta aparece realmente en la imagen antes de responder.

Técnicamente conserva la arquitectura, el tokenizador, el procesador y la plantilla de chat del modelo base Qwen2.5-VL-7B-Instruct, con 8.292.166.656 parámetros reales según los pesos en safetensors (el nombre comercial indica 7B). El ajuste se realiza mediante GRPO (Group Relative Policy Optimization) orientado a autoverificación, según indica la model card. El repositorio ocupa 16,6 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que aborda una de las fuentes principales de error en pipelines de visión-lenguaje en producción: la confirmación errónea de presencia de objetos. Al mantener el rendimiento en benchmarks de percepción mientras reduce la alucinación en búsqueda visual, resulta útil para sistemas de inspección, verificación documental o agentes visuales donde un falso positivo tiene coste real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen2.5-VL (visión-lenguaje) |
| Parámetros totales | 8.292.166.656 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; el modelo base admite cuantización GGUF/AWQ, pero no se confirma para este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un transformer multimodal con codificador visual y modelo de lenguaje, procesador de imagen-texto y plantilla de chat idénticos al base. No se introducen cambios estructurales; el ajuste afecta únicamente a los pesos.

El entrenamiento se basa en GRPO, un método de optimización por refuerzo con grupos de respuestas, aplicado a la tarea de autoverificación en política (on-policy self-verification, OPSV). El objetivo es que el modelo compruebe si el objetivo de la consulta existe en la imagen en lugar de asumirlo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO. La innovación principal es precisamente este esquema de verificación entrenado por refuerzo, orientado a reducir falsos positivos en búsqueda visual.

## Capacidades

- Generación de texto e imagen-texto a texto (pipeline image-text-to-text).
- Búsqueda visual con verificación de presencia del objetivo: el modelo comprueba si el objeto consultado está en la imagen antes de responder.
- Reducción de alucinaciones en tareas de localización y confirmación de objetos.
- Razonamiento multimodal sobre imágenes y consultas en lenguaje natural.
- Conversación multi-turno con plantilla de chat compatible con el modelo base.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del repositorio.
- Capacidades de código, matemáticas, tool calling o agentes: no confirmadas específicamente para este checkpoint en la información disponible (el modelo base las soporta, pero no se documenta su conservación tras el ajuste).

## Casos de uso

- Inspección visual automatizada en entornos industriales: el modelo verifica si un componente concreto aparece en la imagen capturada antes de emitir una alerta, lo que reduce falsos positivos en líneas de control de calidad.
- Verificación documental: comprobar si un sello, firma o campo concreto está presente en un escaneo, usando la autoverificación para evitar confirmaciones erróneas.
- Moderación de contenido visual: determinar si un elemento prohibido aparece realmente en una imagen antes de escalar el caso a revisión humana.
- Asistentes de accesibilidad: responder preguntas del tipo "¿está el perro en la foto?" con verificación explícita, útil para descripción de imágenes fiable.
- Búsqueda en catálogos de producto: dado un texto de consulta, confirmar si el artículo aparece en la imagen del inventario, con menor tasa de falsos positivos que un VLM convencional.
- Agentes visuales multi-paso: integrar el modelo como módulo de verificación dentro de un pipeline mayor donde cada paso comprueba la presencia de objetos antes de actuar.
- Análisis de imágenes médicas o de laboratorio asistido: como capa de verificación de presencia de estructuras o marcadores, siempre con supervisión humana dada la criticidad del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el modelo se mantiene competitivo en benchmarks de percepción y reduce la alucinación en búsqueda visual, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para uso cómodo.
- En cuantización de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB (estimaciones orientativas, no confirmadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) viable en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 y potencialmente en RTX 3090 (24 GB); en tarjetas de 16 GB requeriría cuantización.
- Opciones de despliegue: transformers, text-generation-inference (tag TGI), endpoints compatibles; vLLM y llama.cpp no confirmados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VERVE-7B-opsv | 8,29 B | no disponible | Apache 2.0 | Ajuste GRPO con autoverificación sobre Qwen2.5-VL-7B |
| Qwen2.5-VL-7B-Instruct | ~8,3 B | no disponible en esta ficha | Apache 2.0 | Modelo base; sin entrenamiento específico de verificación |
| Otros VLM de 7B (p. ej. variantes de la familia Qwen2.5-VL) | ~7-8 B | variable | variable | Sin datos de comparación directa disponibles |

No hay datos públicos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al heredar el modelo base, es probable que arrastre sesgos de Qwen2.5-VL, pero no se confirma.
- Riesgo de alucinación: el ajuste busca reducirlo en búsqueda visual, pero no lo elimina; en dominios críticos se requiere validación humana.
- Idiomas: no se especifican los idiomas soportados; conviene validar el comportamiento multilingüe antes de desplegar.
- Contexto: la longitud de contexto no se documenta para este checkpoint.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución correspondiente.
- Madurez: el repositorio tiene 29 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- Compatibilidad: aunque los tags indican TGI y endpoints compatibles, no se detallan configuraciones de despliegue probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaorui638/VERVE-7B-opsv
- Paper VERVE: https://huggingface.co/papers/2612.00589
- Página del proyecto: https://sean-xr.github.io/verve_project/
- Código: https://github.com/ExplainableML/verve
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
