# y0mes/Noahs-Ark-9B-GGUF

## Resumen

Noah's Ark 9B es un ajuste fino de 9B parámetros derivado de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, que a su vez proviene de Qwen/Qwen3.5-9B. Lo desarrolla el usuario y0mes y está pensado como asistente local híbrido para programación y tareas agénticas, empaquetado directamente en formato GGUF para su uso con llama.cpp. Su propuesta principal es ofrecer un modelo de tamaño medio que quepa con holgura en GPU de consumo (RTX 4070 Ti de 12 GB o RTX 2080 Ti de 11 GB) manteniendo una ventana de contexto de 32.768 tokens con caché KV en Q8_0.

El modelo se construye mediante una ablación por proyección ortogonal capa a capa (abliteration) para eliminar la dirección de rechazo, seguida de una alineación ORPO con LoRA sobre un conjunto reducido de pares sin fuga entre entrenamiento y validación. Se distribuye con calibración imatrix personalizada en dos cuantizaciones (Q6_K e IQ4_XS) más un proyector visual F16 opcional que conserva el torre visual del modelo base bit a bit.

Es relevante por su enfoque en el despliegue local: incluye métricas internas de 36 tareas (programación, uso de herramientas, RAG, resistencia a bucles y comprobación de rechazos) y una configuración de muestreo recomendada con el sampler DRY para reducir bucles. La licencia es MIT, lo que facilita su uso comercial, aunque la ablación elimina los rechazos integrados y traslada la responsabilidad del filtrado al desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B vía MiMo-V2.6-Distill) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configuración recomendada; 24.576 con visión) |
| Tipos de cuantizacion | imatrix Q6_K, imatrix IQ4_XS; proyector visual F16 |
| Idiomas soportados | ja, en |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de la línea Qwen/Qwen3.5-9B, pasa por XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (licencia MIT) y se somete a una ablación por proyección ortogonal capa a capa para eliminar la dirección de rechazo. Después se aplica una alineación ORPO mediante LoRA con rango 16 y alpha 32, sobre 153 pares de entrenamiento y 19 de validación sin fuga (zero-leak), con learning rate 3e-5, lambda 0,1 y 2 épocas, sin valores NaN ni Inf. La fusión final se realiza en CPU en BF16, con 200 de 200 tensores objetivo fusionados y 333 de 333 tensores de visión preservados bit a bit.

La cuantización emplea una matriz de importancia (imatrix) personalizada para calibrar los pesos GGUF. El paquete incluye un proyector multimodal F16 opcional (~875,6 MB) que mantiene intacto el torre visual del modelo base. No se detalla en la información disponible el volumen de tokens de preentrenamiento ni la composición del dataset original de Qwen3.5-9B o MiMo-V2.6.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Programación y asistencia de código, incluyendo estabilidad en formato largo con el sampler DRY.
- Uso de herramientas y function calling (etiqueta agentic en la model card).
- Razonamiento multi-paso y flujos agénticos.
- Recuperación aumentada (RAG) según la evaluación interna de 36 tareas.
- Visión multimodal opcional mediante el proyector mmproj F16.
- Resistencia a bucles mejorada con DRY (dry_multiplier=0.8).
- Sin rechazos integrados por la abliteration aplicada.

## Casos de uso

- Asistente de programación local: con Q6_K (~7 GB) cabe en una RTX 4070 Ti de 12 GB a 32K de contexto, lo que permite autocompletado, revisión de código y generación de parches sin depender de la nube.
- Agente de terminal o IDE: el soporte de tool calling y la evaluación interna en tareas agénticas lo hacen adecuado para pipelines que encadenan llamadas a herramientas en local.
- RAG sobre documentación técnica: la ventana de 32.768 tokens permite incluir varios fragmentos recuperados y el historial de conversación en una sola pasada.
- Despliegue en GPU de 8 GB: la variante IQ4_XS (~5 GB) deja margen para contexto largo o para cargar el proyector visual en equipos con menos VRAM.
- Análisis de capturas o diagramas: con el mmproj F16 se puede describir imágenes, extraer texto de pantallazos o interpretar diagramas de arquitectura.
- Servicio de inferencia ligero con llama-server: el flag --jinja y la compatibilidad con endpoints permiten exponerlo como API local compatible con clientes OpenAI.
- Investigación sobre sobre-rechazo: el checkpoint sirve como base para estudiar mitigación de rechazos y alineación de asistentes locales, según declara el autor.

## Benchmarks y rendimiento

Evaluación interna del autor sobre 36 tareas (programación, uso de herramientas, RAG, resistencia a bucles y comprobación de rechazos). No son benchmarks públicos estandarizados.

| Metrica | Resultado |
|---|---|
| Tasa de aprobado global (36 tareas) | 83,3% (30/36) |
| Profesor de referencia 35B | 80,6% |
| Throughput mediano | 54,7 tok/s (RTX 4070 Ti 12 GB / RTX 2080 Ti 11 GB) |
| Test de rebote de rechazo duro (16 prompts) | 0/16 (0,0%) |
| DRY (dry_multiplier=0,8): tasa de bucles | 8,3% |
| DRY: tasa de aprobado / throughput | 83,3% / 54,1 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~8,8 GiB en total con Q6_K a 32K de contexto y caché KV en Q8_0; IQ4_XS reduce la huella para GPU de 8 GB.
- GPU recomendadas: RTX 4070 Ti 12 GB y RTX 2080 Ti 11 GB como objetivo declarado; IQ4_XS para GPU de 8 GB.
- Cabe en GPU de consumo: sí, en las mencionadas; no se documentan requisitos para A100/H100.
- Despliegue: llama.cpp mediante llama-server (--jinja, -ngl 99, -ctk/-ctv q8_0, -fa on); compatible con endpoints tipo OpenAI.
- Throughput: ~54,7 tok/s mediano en la clase de GPU indicada.
- Contexto con visión: se recomienda bajar a 24.576 tokens al cargar el mmproj.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Noah's Ark 9B | 8,95B | 32.768 | MIT | GGUF con imatrix, abliterado, visión opcional |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible en la información | Modelo original sin ablación ni ORPO |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | MIT | Base directa del ajuste, con rechazos intactos |

No se dispone de datos de benchmarks públicos para comparar rendimiento frente a estas alternativas; la única comparación numérica es la evaluación interna del autor frente a un profesor de 35B (83,3% vs 80,6%).

## Limitaciones y advertencias

- La abliteration elimina los rechazos integrados: el modelo no aplica salvaguardas de contenido y el desarrollador debe implementarlas a nivel de aplicación.
- Riesgo de alucinación inherente a modelos de 9B; no se documentan mitigaciones específicas más allá del muestreo recomendado.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano no está evaluado.
- Los benchmarks son internos (36 tareas) y no comparables con evaluaciones públicas estandarizadas.
- El conjunto de alineación ORPO es muy reducido (153 pares), lo que puede limitar la generalización del ajuste de comportamiento.
- Requiere configuración de muestreo específica (DRY) para controlar bucles en generación larga.
- Aunque la licencia es MIT, conviene revisar los avisos de los modelos base (MiMo-V2.6 y Qwen3.5) para uso comercial.
- Contexto efectivo menor si se carga el proyector visual (24.576 tokens recomendados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0mes/Noahs-Ark-9B-GGUF
- Modelo base intermedio: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
