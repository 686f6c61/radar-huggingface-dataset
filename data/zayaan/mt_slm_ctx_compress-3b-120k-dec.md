# Zayaan/mt_slm_ctx_compress-3b-120k-dec

## Resumen

El modelo `mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino (fine-tune) de `ibm-granite/granite-4.0-h-micro` desarrollado por el usuario Zayaan para el arena de compresión de contexto `ctx_compress-3b-120k-dec` de la plataforma Microtensor. Su propósito es muy específico: leer sesiones de agentes de programación de hasta 120.000 tokens y emitir un resumen de compactación determinista con nueve secciones fijas, priorizando archivos editados o creados, archivos leídos, tipos de excepción y símbolos relevantes. No es un modelo de propósito general, sino un especialista de compactación de sesiones ("agent session compaction specialist v2").

El modelo parte de la arquitectura Granite 4.0 H Micro de IBM, un transformer híbrido con mezcla de expertos (MoE) según la etiqueta `granitemoehybrid` del repositorio. Cuenta con 3.191.396.096 parámetros totales según los pesos en safetensors, y el nombre del arena indica un contexto de trabajo de 120.000 tokens. El repositorio ocupa 12,8 GB y se distribuye en formato safetensors.

Su relevancia es acotada pero clara para quien opera agentes de código de larga duración: la compactación de sesiones es un cuello de botella habitual cuando el historial crece y se acerca al límite de la ventana de contexto. Este fine-tune propone una salida estructurada y determinista (greedy decoding, parada en la etiqueta de fin de texto) para ese paso de compactación, entrenado sobre un dataset específico de sesiones de programación. El modelo es muy reciente (creado en diciembre de 2026) y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos (etiqueta `granitemoehybrid`), base Granite 4.0 H Micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (según el nombre del arena y la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (términos en microtensor.cloud/terms); el modelo base es Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `ibm-granite/granite-4.0-h-micro` (revisión `d5f01a3ea75f088947be3aae039f4ad52837dfde`), que la etiqueta del repositorio clasifica como `granitemoehybrid`, es decir, un transformer híbrido con mezcla de expertos. Los pesos publicados suman 3.191.396.096 parámetros totales; el número de parámetros activos por token no se detalla en la información disponible.

El ajuste fino se realizó sobre el dataset `microtensor-io/ctx-compress-3b-120k` (revisión `2d574cba39a1ca4ac0c5c29174dde94e047bbd24`), complementado con sesiones de programación sintéticas generadas por el generador abierto `microtensor-arenas`; los detalles de entrenamiento se remiten al directorio `training/` del repositorio, cuyo contenido no se ha proporcionado. La inferencia prevista usa la plantilla de prompt propia del arena, decodificación greedy y parada en la etiqueta de fin de texto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Compactación de sesiones de agentes de programación: lee historiales de hasta 120.000 tokens y genera un resumen con nueve secciones fijas.
- Priorización de información en el resumen: archivos editados o creados, archivos leídos, tipos de excepción y símbolos.
- Salida determinista: pensado para decodificación greedy con parada en la etiqueta de fin de texto, lo que favorece la reproducibilidad.
- Comprensión de contexto de código: entrenado sobre sesiones de programación reales y sintéticas.
- No se documentan capacidades de tool calling, razonamiento multi-paso como agente autónomo, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Compactación de historiales de agentes de código: cuando la sesión de un agente de programación se acerca al límite de contexto, el modelo resume las partes antiguas en un formato de nueve secciones, preservando los archivos tocados y los errores encontrados. Es su función principal y para la que fue entrenado.
- Memoria de trabajo entre turnos: integrar el resumen generado como contexto condensado al inicio de cada nueva ventana, de modo que el agente conserve la traza de archivos editados y símbolos sin arrastrar los 120.000 tokens originales.
- Registro de auditoría de sesiones: la estructura fija de nueve secciones facilita almacenar y comparar resúmenes de sesiones de desarrollo para revisión posterior o trazabilidad de cambios.
- Triaje de excepciones en pipelines de CI: al priorizar tipos de excepción y símbolos, el resumen puede alimentar un paso automático que clasifique fallos recurrentes en sesiones de depuración asistida por agente.
- Handoff entre agentes especializados: un agente de exploración puede generar una sesión larga y este modelo la compacta para que un segundo agente (por ejemplo, de refactorización) reciba solo lo esencial.
- Generación de documentación de cambios: el resumen estructurado de archivos creados y editados sirve como borrador de notas de versión o de descripción de pull request en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 3.191 millones de parámetros en safetensors ocupan aproximadamente 6,4 GB en precisión de 16 bits; en cuantizaciones de 8 bits o 4 bits el peso se reduce aproximadamente a la mitad y a un cuarto, respectivamente, aunque no se han publicado cuantizaciones para este modelo.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, un modelo de ~3,2 mil millones de parámetros encaja en GPUs de consumo con suficiente memoria, pero no hay validación publicada para este fine-tune concreto.
- ¿Cabe en GPU de consumo? Probablemente sí en modelos de 16 GB o más en precisión de 16 bits, y en GPUs de 8-12 GB con cuantización, pero es una estimación y no un dato verificado.
- Opciones de despliegue: no se documentan; al estar en safetensors, sería compatible con servidores de inferencia habituales (vLLM, TGI, transformers) si la arquitectura híbrida del modelo base está soportada por ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Zayaan/mt_slm_ctx_compress-3b-120k-dec` | 3.191.396.096 | 120.000 tokens (según arena) | microtensor-submission | Hugging Face, 0 descargas |
| `ibm-granite/granite-4.0-h-micro` (modelo base) | no disponible en la información proporcionada | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunes de compactación de contexto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado exclusivamente para compactar sesiones de agentes de programación con un formato de nueve secciones; su uso como modelo general de chat o de generación de código no está validado.
- Licencia restrictiva: la licencia `microtensor-submission` remite a los términos de Microtensor, que no se han detallado en la información disponible; conviene revisarlos antes de cualquier uso comercial. El modelo base es Apache 2.0, pero el fine-tune no hereda necesariamente esa permisividad.
- Riesgo de alucinación: como todo modelo generativo, puede inventar nombres de archivos, símbolos o excepciones al resumir; la salida determinista reduce la variabilidad, no el riesgo de error factual.
- Dependencia del prompt del arena: el rendimiento esperado asume la plantilla de prompt propia del arena y decodificación greedy; otros formatos pueden degradar la calidad del resumen.
- Idiomas: no se documenta qué idiomas maneja; las sesiones de programación suelen mezclar inglés y código, pero no hay garantía para otros idiomas.
- Sin validación externa: cero descargas y cero interacciones en Hugging Face, sin benchmarks publicados ni evaluaciones independientes.
- Arquitectura híbrida MoE: el soporte en herramientas de inferencia puede ser limitado si no reconocen la variante `granitemoehybrid` del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zayaan/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
