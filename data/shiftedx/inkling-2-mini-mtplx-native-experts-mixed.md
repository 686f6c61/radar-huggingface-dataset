# Shiftedx/Inkling-2-Mini-MTPLX-Native-Experts-Mixed

## Resumen

Inkling-2-Mini-MTPLX-Native-Experts-Mixed es una cuantización del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines, publicada por el usuario Shiftedx en Hugging Face. El modelo original es un transformer de tipo mixture-of-experts (MoE) con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), y esta versión concreta ha sido reempaquetada para su ejecución en la librería MTPLX, un runtime orientado a Apple Silicon (MLX) que incorpora decodificación especulativa mediante el draft DSpark.

El modelo conserva la arquitectura del original: 24 capas con expertos enrutados cuantizados de forma nativa (NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23), atención y embeddings en 4 bits con cuantización afín de grupo 64, cabeza de salida en 8 bits y cinco proyecciones de salida de atención más las 422 tensores de visión en BF16. El total de parámetros asciende a 26.899.775.016 (aproximadamente 26,9 mil millones), con un tamaño de pesos de 18,19 GB (16,94 GiB).

La relevancia de esta ficha radica en que demuestra una ruta práctica para desplegar un modelo multimodal MoE de casi 27 mil millones de parámetros en hardware de consumo Apple (probado en un M4 Max de 64 GiB), alcanzando 73,2 tok/s en decodificación con DSpark y 64,1 tok/s sin él, con paridad de salida greedy verificada en 9 de 9 peticiones frente a la decodificación solo del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal, con decodificación especulativa DSpark |
| Parametros totales | 26.899.775.016 (aproximadamente 26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens en la configuración de prueba; soporte verificado de recuperación hasta 131.072 tokens de entrada |
| Tipos de cuantizacion | Expertos enrutados NVFP4 (capas 0-19) y MXFP8 (capas 20-23); atención y embeddings 4 bits afín grupo 64; cabeza de salida 8 bits; BF16 en 5 proyecciones de atención y 422 tensores de visión |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 18,2 GB), empaquetado para MTPLX |
| Modelo base | thinkingmachines/Inkling-2-Mini (commit b85c3cf) |
| Libreria / runtime | MTPLX 2.13.2 (MLX, Apple Silicon) |
| Draft especulativo | DSpark original incluido en el bundle |

## Arquitectura y entrenamiento

El modelo es una cuantización del Inkling-2-Mini de Thinking Machines, un transformer MoE multimodal con 24 capas. La innovación principal de este reempaquetado es la mezcla de precisiones nativas en los expertos enrutados: las capas 0-19 usan NVFP4 (formato de punto flotante de 4 bits de NVIDIA) y las capas 20-23 usan MXFP8 (formato de 8 bits de microscaling), lo que reduce el peso total a 18,19 GB manteniendo las capas más sensibles en mayor precisión. Las capas de atención y embeddings se cuantizan a 4 bits con esquema afín de grupo 64, mientras que la cabeza de salida se mantiene en 8 bits y cinco proyecciones de salida de atención junto con todos los tensores de visión permanecen en BF16.

El runtime MTPLX incorpora el draft DSpark original para decodificación especulativa, lo que permite generar varios tokens por paso de verificación. Según la model card, la verificación completa del draft se realizó con KV y activaciones en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO, ya que la model card de esta cuantización no los detalla.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): OCR, interpretación de gráficos, orden espacial y comparación de dos imágenes.
- Razonamiento con modo de razonamiento configurable (la model card menciona "low reasoning" en las pruebas con Splash).
- Tool calling / function calling: 6 de 6 pruebas superadas en la verificación local.
- Generación de código ejecutable: 4 de 4 pruebas superadas.
- Recuperación de información en contextos largos: verificado a 65.536 y 131.072 tokens de entrada.
- Decodificación especulativa con DSpark para acelerar la inferencia.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede gestionar diálogos con imágenes y texto en hardware Apple Silicon de gama alta, adecuado para prototipos y demos sin depender de la nube.
- Análisis de documentos con OCR: la verificación 4/4 en OCR, gráficos y orden espacial lo hace apto para extraer texto y estructura de capturas, facturas o informes escaneados.
- Comparación de imágenes: útil en tareas de control de calidad visual, verificación de cambios entre versiones de un diseño o detección de diferencias entre dos capturas.
- Automatización con tool calling: las 6/6 pruebas superadas permiten integrarlo en flujos donde el modelo invoca funciones externas (APIs, bases de datos) dentro de un agente.
- Generación de código en local: las 4/4 pruebas de código ejecutable lo habilitan para asistencia de programación en entornos de desarrollo sobre Mac, sin enviar código a servicios externos.
- Recuperación sobre contextos largos: con recuperación verificada a 131.072 tokens, puede emplearse en sistemas RAG que ingieran documentos extensos y requieran localizar pasajes concretos.
- Investigación y evaluación de cuantizaciones: sirve como referencia práctica para estudiar el impacto de NVFP4/MXFP8 y la decodificación especulativa en calidad y throughput sobre MLX.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de runtime de la model card, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no están publicados en la información disponible).

| Metrica | Valor |
|---|---|
| Decodificacion solo objetivo (target-only) | 64,1 tok/s |
| Decodificacion end-to-end solo objetivo | 58,7 tok/s |
| Decodificacion con DSpark | 73,2 tok/s |
| Decodificacion end-to-end con DSpark | 64,5 tok/s |
| Paridad de salida greedy (API) | 9/9 frente a target-only |
| Calidad (Splash 1.7.3, low reasoning, 64K) | 9/10 |
| Tool calling (Splash 1.7.3) | 6/6 |
| Codigo ejecutable (Splash 1.7.3) | 4/4 |
| Vision con MTPLX + DSpark (OCR, grafico, orden espacial, comparacion) | 4/4 |
| Vision con Splash 1.7.3 + Inco DFlash2 | 4/4 |
| Recuperacion a 65.536 tokens (cache fria) | 1/1 |
| Recuperacion a 131.072 tokens (cache fria) | 1/1 |

Entorno de prueba: MTPLX 2.13.2, M4 Max de 64 GiB, decodificación greedy, ventana de 4K y nueve peticiones cortas.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 18,2 GB; se recomienda al menos 24-32 GB de memoria unificada para margen de KV cache y activaciones.
- Hardware probado: Apple M4 Max con 64 GiB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el runtime MTPLX está orientado a MLX/Apple Silicon, por lo que no se documenta soporte para CUDA.
- Cabe en GPU de consumo Apple: sí, en chips de la familia M con memoria unificada suficiente (M4 Max 64 GiB verificado).
- Opciones de despliegue: MTPLX 2.13.2 con `mtplx serve`; también se menciona Splash 1.7.3 con el draft Inco DFlash2 como runtime alternativo.
- Throughput: 73,2 tok/s en decodificación con DSpark y 64,5 tok/s end-to-end en el hardware probado.
- Contexto de ejecución: ventana de 4K en las pruebas; recuperación verificada hasta 131.072 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-MTPLX-Native-Experts-Mixed (esta ficha) | 26,9 mil millones | 4K en prueba; recuperacion hasta 131K | apache-2.0 | Hugging Face, runtime MTPLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Otras cuantizaciones del mismo base (p. ej. variantes Splash) | mismas del base | no disponible | apache-2.0 segun esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado métricas de fidelidad factual.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingüe uniforme.
- El contexto de ejecución probado es de 4K tokens; aunque la recuperación se verificó hasta 131K, el rendimiento en generación larga a esa ventana no está documentado.
- Las pruebas de calidad, tool calling y código se realizaron con Splash 1.7.3 y BF16 en KV/activaciones, no directamente con MTPLX, por lo que la paridad de calidad en MTPLX no está completamente caracterizada.
- La cuantización mixta NVFP4/MXFP8 puede introducir degradación frente al modelo base en tareas sensibles; no se han publicado comparativas de calidad frente al BF16 original.
- El runtime MTPLX está orientado a Apple Silicon; no se documenta soporte para CUDA, ROCm ni otras plataformas.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini, no detallada en esta información.
- Solo 171 descargas y 0 likes en el momento de la consulta: ecosistema de validación limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/Inkling-2-Mini-MTPLX-Native-Experts-Mixed
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Commit del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/b85c3cfa615fc413cc9af3379f491b963f3b586a
- Papers, blogs, repos o demos adicionales: no disponible en la información proporcionada.
