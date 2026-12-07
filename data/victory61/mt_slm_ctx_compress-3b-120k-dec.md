# Victory61/mt_slm_ctx_compress-3b-120k-dec

## Resumen

El modelo `mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino especializado del modelo base `ibm-granite/granite-4.0-h-micro` de IBM, publicado por el usuario Victory61 en Hugging Face. Su propósito concreto es la compactación de sesiones de agentes de programación: lee una sesión completa de un agente de código y genera un resumen estructurado con nueve encabezados y listas numeradas, de forma que el agente pueda detener su ejecución de manera limpia. Está diseñado para operar con ventanas de hasta 120.000 tokens, lo que lo sitúa en el rango de contexto largo.

El modelo forma parte de un entorno de evaluación denominado Microtensor, concretamente el arena `ctx_compress-3b-120k-dec`, y se distribuye bajo una licencia personalizada (`microtensor-submission`) vinculada a los términos de Microtensor Cloud. Con 3.191.396.096 parámetros totales y un tamaño de repositorio de 19,1 GB, es un modelo de escala media orientado a una tarea muy específica de post-procesado y síntesis de contexto.

Su relevancia radica en que aborda un problema práctico de los agentes autónomos: la gestión y reducción del estado de una sesión larga antes de continuar o cerrar el ciclo. Al estar basado en Granite 4.0-h-micro, hereda una arquitectura híbrida (atención más capas Mamba) que resulta eficiente para contextos extensos. No obstante, la información pública disponible es muy limitada: no se han publicado benchmarks, idiomas soportados ni detalles completos de entrenamiento más allá de la receta LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba (granitemoehybrid, según tags) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (según el nombre del arena y la model card) |
| Tipos de cuantizacion | no disponible (pesos en bf16 tras el merge) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), con enlace a términos de Microtensor Cloud |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.0-h-micro`, un modelo híbrido que combina capas de atención con capas Mamba (state space model), lo que permite manejar contextos largos con un coste computacional más contenido que un transformer puro. Sobre esta base se aplicó un ajuste fino mediante LoRA con rango 64 y alpha 128, aplicado a las capas de atención, a la proyección de entrada de Mamba (`mamba in_proj`) y a la MLP compartida. Posteriormente, los adaptadores se fusionaron en precisión bf16, dando como resultado un modelo denso listo para cargar con `AutoModelForCausalLM`.

Los datos de entrenamiento provienen del split público del arena `microtensor-io/ctx-compress-3b-120k`, y los objetivos (targets) se construyeron de forma determinista a partir de la sesión y sus etiquetas. La receta completa se documenta en `training/recipe.json` dentro del repositorio. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La innovación principal no está en la arquitectura, sino en la especialización: el modelo aprende a producir un formato de compactación con nueve encabezados y listas numeradas contadas, lo que facilita que el agente finalice su tarea de forma controlada.

## Capacidades

- Generación de resúmenes estructurados de sesiones de agentes de programación, con nueve encabezados fijos y listas numeradas con conteo explícito.
- Compactación de contexto de hasta 120.000 tokens, pensada para reducir el estado de una sesión antes de continuar o cerrar.
- Capacidad de detenerse limpiamente tras producir el resumen, gracias al formato de listas contadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado específicamente a la fase de compactación dentro de un bucle de agente.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Compactación de sesiones de agentes de código: el modelo lee el historial completo de una sesión de programación (hasta 120k tokens) y genera un resumen con nueve encabezados, lo que permite al agente cerrar el ciclo sin perder información clave. Es adecuado porque su entrenamiento se centró exactamente en esta tarea.
- Reducción de estado antes de un cambio de contexto: en pipelines de agentes que superan la ventana del modelo principal, este modelo puede comprimir la sesión previa en un resumen manejable y numerado, liberando espacio para nuevas interacciones.
- Post-procesado de trazas de agente para auditoría: el resumen estructurado y contado facilita la revisión humana y el registro de decisiones tomadas durante una sesión larga.
- Integración en sistemas de memoria de agentes: el resumen generado puede almacenarse como memoria episódica comprimida, reduciendo el coste de recuperación en interacciones futuras.
- Cierre controlado de sesiones en entornos de producción: la capacidad de detenerse limpiamente tras emitir el resumen evita bucles infinitos o salidas truncadas en agentes autónomos.
- Evaluación de calidad de compactación: al formar parte de un arena de Microtensor, puede usarse como referencia para comparar estrategias de compresión de contexto en agentes de programación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.191.396.096 parámetros en bf16, se requieren aproximadamente 6,4 GB solo para los pesos; sumando caché KV para 120k tokens, la VRAM puede superar los 20-30 GB según la implementación.
- GPU recomendadas: A100 (40/80 GB) o H100 para contexto completo de 120k; RTX 4090 (24 GB) puede ser suficiente para contextos más cortos o con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización (por ejemplo, GGUF de 4-8 bits) y contextos reducidos; para 120k tokens completos se recomienda GPU profesional.
- Opciones de despliegue: `AutoModelForCausalLM` de Transformers, vLLM (si soporta la arquitectura híbrida), llama.cpp/Ollama (previa conversión a GGUF), TGI (sujeto a compatibilidad con Granite híbrido).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19B | 120k | microtensor-submission | Hugging Face | Especializado en compactación de sesiones |
| ibm-granite/granite-4.0-h-micro | ~3B | no disponible | Apache 2.0 | Hugging Face | Modelo base, uso general |
| Modelos de compactación de contexto de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas directas documentadas |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de Granite 4.0-h-micro, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente en la generación de resúmenes; el formato numerado y contado mitiga parcialmente la omisión de elementos, pero no garantiza fidelidad total.
- Limitaciones de contexto o idioma: el contexto máximo es de 120k tokens; no se especifican idiomas soportados, por lo que el rendimiento fuera del inglés es incierto.
- Restricciones de licencia: la licencia `microtensor-submission` remite a los términos de Microtensor Cloud; es necesario revisar las condiciones para uso comercial y redistribución.
- Caveats para producción: el modelo está especializado en una única tarea (compactación de sesiones de agentes de código); su uso fuera de ese dominio puede degradarse. No se han publicado evaluaciones independientes ni benchmarks, y el repositorio tiene cero descargas y cero likes, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Victory61/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia: https://www.microtensor.cloud/terms
- Dataset de entrenamiento (referenciado): `microtensor-io/ctx-compress-3b-120k` (no se proporciona URL directa)
- Receta de entrenamiento: `training/recipe.json` dentro del repositorio
