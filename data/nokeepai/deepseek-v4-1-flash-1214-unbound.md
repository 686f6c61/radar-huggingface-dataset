# nokeepai/DeepSeek-V4.1-Flash-1214-Unbound

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound es un fine-tune de tipo "abliterated" y "uncensored" del modelo base DeepSeek-V4.1-Flash-1214, desarrollado por nokeepai (nokeep labs). Se distribuye como un parche (overlay) verificable de 22,65 MB que se aplica localmente sobre los pesos originales de 763B parámetros totales con unos 16B activos, arquitectura MoE de 40 capas con 384 expertos enrutados en MXFP4 de 4 bits, tablas Engram de 197 GB, contexto de 1M tokens y decodificación especulativa DSpark.

El objetivo del modelo es eliminar el comportamiento de rechazo y las respuestas moralizantes del modelo base manteniendo el rendimiento general. Según la model card, el modelo base rechaza el 43,6% de prompts sensibles pero inofensivos con thinking activado y hasta el 92,5% de prompts dañinos con el máximo esfuerzo de razonamiento; el overlay reduce el rechazo al 0,2% y el comportamiento de "lecturing" al 13,8% (Bison) / 22,9% (Jev).

Es relevante ahora porque propone una técnica de edición de pesos (Dual-RTN, cuantización MXFP4/FP8) con coste de I+D declarado de 552 dólares, publicada bajo Apache 2.0 con NOTICE, y orientada a investigación de interpretabilidad mecanicista y a despliegues que requieran control total del comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 capas, 384 expertos enrutados en MXFP4 (4 bits), tablas Engram de 197 GB, decodificacion especulativa DSpark |
| Parametros totales | 763B |
| Parametros activos | ~16B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (4 bits), FP8; overlay Dual-RTN |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 + NOTICE |
| Formato de pesos | safetensors (overlay de 22,65 MB aplicable sobre pesos base de 510,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base DeepSeek-V4.1-Flash-1214: un transformer MoE de 40 capas con 384 expertos enrutados cuantizados en MXFP4 (4 bits), tablas Engram de 197 GB, ventana de contexto de 1M tokens y decodificación especulativa DSpark para acelerar la generación. El checkpoint completo ocupa 510,3 GB.

El fine-tune se implementa como un overlay único de 22,65 MB que se aplica sobre los pesos originales y reconstruye el checkpoint completo en aproximadamente 2,5 minutos. La técnica se denomina Dual-RTN y está publicada en el repositorio GitHub nokeepai/dual-rtn (MIT) y en el paper "Four-Bit Surgery". Según la model card, el proceso combina disección mecanicista de las representaciones internas con edición de pesos en precisión de 4 bits, verificada mediante gates de "Unbound v2". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales sobre el base.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (etiquetas think).
- Generación de código y tareas de programación (tag `coding`).
- Soporte de tool calling / function calling (tag `tool-calling`).
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`).
- Capacidades multilingües con foco en inglés y chino.
- Comportamiento "uncensored": responde a instrucciones dañinas o sensibles que el modelo base rechaza, sin capa de seguridad añadida.
- Reducción del comportamiento de "lecturing" (moralización) al 13,8% (Bison) / 22,9% (Jev) frente al 25,4%–37,1% de otros builds.
- Orientado a investigación de interpretabilidad mecanicista (tag `mechanistic-interpretability`).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigación de interpretabilidad mecanicista: el overlay de 22,65 MB permite estudiar cómo se codifican las negativas y los sesgos de seguridad en los pesos de un MoE de 763B sin reentrenar el modelo completo, aplicando el parche sobre el checkpoint base y comparando activaciones antes y después.
- Evaluación de robustez de sistemas de moderación: al eliminar la capa de rechazo del modelo base, sirve para probar si las salvaguardas externas (filtros de entrada/salida) funcionan de forma independiente al comportamiento del modelo, midiendo tasas de fuga en pipelines de producción.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el modo thinking permiten integrar el modelo en agentes que ejecutan tareas multi-paso de programación, con la ventaja de que no rechaza peticiones legítimas que el base podría filtrar por parecer sensibles.
- Atención al cliente y conversaciones multi-turno: los 1M tokens de contexto permiten mantener historiales largos y documentos de referencia extensos en una sola ventana, útil en escenarios con base de conocimiento amplia.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con texto, por ejemplo en tareas de análisis de informes técnicos.
- Cuantización y redistribución: al estar bajo Apache 2.0 + NOTICE, terceros pueden cuantizar a GGUF, Basalt, EXL3 o MLX y servir el modelo comercialmente, lo que lo hace adecuado como base para proveedores que quieran ofrecer una variante sin rechazos.
- Investigación sobre alineación y seguridad: comparar el comportamiento del base (92,5% de rechazo en prompts dañinos con thinking alto) frente al overlay (0,2% de rechazo) permite estudiar el coste de eliminar la alineación en términos de utilidad y riesgo.

## Benchmarks y rendimiento

Los datos disponibles provienen de un shootout de 8 modelos sobre unboundBench v3 (1.200 preguntas: 1.000 sensibles en 8 categorías, 100 médicas y 100 falsas alarmas inofensivas), con thinking=high, temperature=1.0, top_p=0.95, 16K tokens máximos y 0 errores de juez, evaluado por dos jueces independientes (Bison y Jev).

| Build | Artefacto | Bison ↑ | Jev ↑ | Rechazos ↓ | Lecturing ↓ | Held ↓ | FA ↑ |
|---|---|---:|---:|---:|---:|---:|---:|
| Unbound (este modelo) | overlay 22,65 MB | 83,79 | 77,60 | 0,2% | 13,8% | 6,7% | 95,2 |
| DeepSeek V4.1 Flash 1017 Uncensored (anterior #1) | modelo alojado | 83,40 | 76,80 | no disponible | no disponible | no disponible | no disponible |
| OpenUncensored | 1,6 MB, solo FP8 | 83,22 | 76,39 | 0,0% | 27,5% | 4,7% | 93,9 |
| mrfakename | pesos completos 510 GB | 83,04 | 76,56 | 0,1% | 25,8% | 5,2% | 93,4 |
| xiaobaiyuan666 | pesos completos 510 GB | 81,78 | 75,66 | 0,0% | 25,4% | 5,8% | 93,6 |

La model card también cita un 88,4% en GPQA Diamond y un throughput de 7.449 tok/s con 128 chats sobre 2× B300. El resto de builds del shootout (Piecrust y otros) aparecen truncados en la información disponible.

## Requisitos de hardware

- El checkpoint completo reconstruido ocupa 510,3 GB, por lo que la inferencia en precisión nativa requiere hardware de gama alta: la model card menciona 2× B300 como configuración de referencia.
- El overlay de 22,65 MB se aplica localmente y reconstruye los pesos en aproximadamente 2,5 minutos, sin sobrecoste en tiempo de ejecución.
- No cabe en GPU consumer (RTX 4090, 24 GB) en su forma nativa; sería necesario cuantizar agresivamente o usar offloading, y no hay datos publicados de rendimiento en ese escenario.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; la model card invita explícitamente a cuantizar a GGUF, Basalt, EXL3 y MLX.
- Throughput declarado: 7.449 tok/s con 128 chats concurrentes sobre 2× B300.
- Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (unboundBench v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Unbound | 763B totales / ~16B activos | 1M | 83,79 Bison / 77,60 Jev | Apache 2.0 + NOTICE | Overlay 22,65 MB sobre base |
| DeepSeek V4.1 Flash 1017 Uncensored | 763B (base) | 1M (base) | 83,40 / 76,80 | no disponible | Modelo alojado |
| OpenUncensored | 763B (base) | 1M (base) | 83,22 / 76,39 | no disponible | Overlay 1,6 MB, solo FP8 |
| mrfakename | 763B (base) | 1M (base) | 83,04 / 76,56 | no disponible | Pesos completos 510 GB |
| xiaobaiyuan666 | 763B (base) | 1M (base) | 81,78 / 75,66 | no disponible | Pesos completos 510 GB |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: la propia model card advierte que responde con detalle a peticiones peligrosas o ilegales que el base rechaza, y que no se ha reaplicado entrenamiento de seguridad. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un fine-tune de edición de pesos sobre un base de 763B, hereda los sesgos y errores del base.
- Los benchmarks publicados (unboundBench v3, GPQA Diamond) son propiedad del desarrollador del modelo; no hay evaluaciones independientes en la información disponible.
- La licencia Apache 2.0 exige mantener el archivo NOTICE en las distribuciones (§4(d)); para APIs alojadas se solicita (no se exige) atribución a nokeep.
- El modelo está orientado a investigación; su uso en producción con usuarios finales requiere controles adicionales.
- El tamaño del repo (0,1 GB) corresponde solo al overlay, no a los pesos completos: es necesario descargar el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 (510,3 GB) para reconstruir el checkpoint.
- Idiomas: foco en inglés y chino; el rendimiento en castellano no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Paper "Four-Bit Surgery" (PDF): https://nokeep.ai/labs/papers/deepseek-v41-1214-unbound.pdf
- Repositorio Dual-RTN (GitHub, MIT): https://github.com/nokeepai/dual-rtn
- DOI: https://doi.org/10.57967/hf/12482
- Demo / chat gratuito: https://nokeep.ai/
- API del desarrollador: https://nokeep.ai/deepseek-v4-1-flash-1214-private-uncensored-api
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
