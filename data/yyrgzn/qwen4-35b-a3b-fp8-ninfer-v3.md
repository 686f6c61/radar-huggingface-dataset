# yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3

## Resumen

Qwen4-35B-A3B-FP8-ninfer-v3 es un artefacto de inferencia en formato `.ninfer` (versión 3) del modelo Qwen4-35B-A3B, publicado por el usuario yyrgzn y generado mediante el motor NInfer (fork ninfer-all). El modelo base, Qwen/Qwen4-35B-A3B, fue publicado el 3 de diciembre de 2026 bajo licencia Apache-2.0 y emplea una arquitectura híbrida MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token.

El artefacto convierte el checkpoint oficial en BF16 a FP8 E4M3 con escalado por fila para las proyecciones de texto y los expertos MoE enrutados y compartidos, manteniendo en BF16 sin pérdida todo aquello para lo que el motor no tiene ruta FP8 (proyecciones GDN a/b, matrices HC, router, Vision, etc.). Incluye el bloque MTP oficial para decodificación especulativa y una torre de visión, con una ventana de contexto nativa de 1.048.576 tokens.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con contexto de un millón de tokens en GPUs de consumo con arquitectura sm_89 (RTX 4090/4080) gracias al soporte nativo de tensor cores FP8 E4M3, reduciendo el peso del artefacto a 34,84 GiB y manteniendo una calidad verificada equivalente a la ruta de cuantización oficial (MATH-500 87% = 87%, C-Eval 93,3% = 93,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (3 Gated DeltaNet linear-attention + 1 sparse-attention), 256 expertos enrutados de ancho 512 con top-8 + 1 experto compartido, PLE (hashed n-gram embedding), bloque MTP de 2B y torre Vision |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | FP8 E4M3 con escalado por fila (361 objetos), BF16 (864 objetos), FP32 (60 objetos), GGUF Q8_0 (4 objetos MTP), Q8 g32 fp16 (1 objeto embedding) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (artefacto propietario del motor NInfer); 1296 objetos tensoriales, 34,84 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B (`Qwen4ExpForCausalLM`) presenta un diseño híbrido poco convencional: 40 capas que repiten un patrón de 3 capas de Gated DeltaNet (atención lineal con estado recurrente) seguidas de 1 capa de atención dispersa. El bloque MoE contiene 256 expertos enrutados de ancho 512 con selección top-8, más un experto compartido. Adicionalmente incorpora un PLE (hashed n-gram embedding) para memorizar patrones de n-gramas, un bloque MTP de 2B parámetros para decodificación especulativa y una torre de visión, lo que apunta a un modelo multimodal. La dimensión oculta es 2048.

El artefacto se generó con Python 3.11.18 y torch 2.15.0+cpu en aproximadamente 43 minutos (2608 s) sobre CPU, aplicando la receta `qwen3_8_flash_next_q8` con la sobrescritura `qw4fp8ovr.py` del fork ninfer-all. La conversión es directa BF16 → FP8 en un solo paso, y un A/B emparejado contra la ruta de dos pasos (FP8 oficial → decodificar → recuantizar) no encontró diferencias de calidad. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento matemático y de dominio general (verificado en MATH-500 y C-Eval).
- Capacidades multimodales a través de la torre de visión incluida en el artefacto.
- Decodificación especulativa mediante el bloque MTP oficial (2B parámetros).
- Contexto extremadamente largo: 1.048.576 tokens nativos.
- Atención lineal (Gated DeltaNet) que reduce el coste computacional y de memoria frente a atención cuadrática en secuencias largas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- **Procesamiento de documentos extensos**: con 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes legales o bases de código enteras en una sola pasada sin técnicas de chunking ni RAG, manteniendo coherencia global sobre el documento.
- **Análisis multimodal de documentos**: la torre de visión permite procesar capturas de pantalla, diagramas técnicos o páginas escaneadas junto con texto, adecuado para extracción de información estructurada de PDFs con imágenes.
- **Inferencia en GPU de consumo**: el artefacto FP8 E4M3 con soporte nativo en sm_89 permite desplegar un MoE de 35B en RTX 4090/4080, algo inviable en BF16 (que requeriría ~70 GB solo de pesos), habilitando prototipado y desarrollo local sin infraestructura de datacenter.
- **Razonamiento matemático en producción**: los resultados verificados en MATH-500 (87% en 100 problemas difíciles) lo hacen apto para asistentes de resolución de problemas matemáticos o tutoría técnica en inglés y chino.
- **Generación de código y evaluación técnica**: el rendimiento en C-Eval (93,3%) sugiere buena capacidad en tareas de conocimiento técnico y evaluación académica, útil para pipelines de revisión de código o generación asistida.
- **Despliegue con decodificación especulativa**: el bloque MTP incluido permite acelerar la generación autoregresiva en el motor NInfer, reduciendo la latencia en aplicaciones interactivas de chat o generación de texto largo.
- **Investigación en arquitecturas híbridas**: el modelo combina Gated DeltaNet, atención dispersa, MoE y PLE, lo que lo convierte en un banco de pruebas para estudiar el comportamiento de arquitecturas híbridas a escala de 35B.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MATH-500 (100 problemas difíciles) | 87% | Verificado en A/B BF16→FP8 vs FP8 oficial→BF16→FP8 (87% = 87%) |
| C-Eval (60 problemas) | 93,3% | Verificado en el mismo A/B (93,3% = 93,3%) |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el artefacto ocupa 34,84 GiB en disco; en inferencia se necesita al menos esa cantidad más overhead de activaciones y KV cache. Con contexto largo (hasta 1M tokens) el KV cache puede crecer significativamente, aunque la atención lineal Gated DeltaNet reduce este coste frente a atención completa.
- **GPU recomendadas**: arquitectura sm_89 (RTX 4090, RTX 4080, L40S) para aprovechar los tensor cores FP8 E4M3 nativos. GPUs con más VRAM (A100 80GB, H100) también son aptas, aunque el artefacto está optimizado para sm_89.
- **Cabe en consumer GPU**: sí, en RTX 4090 (24 GB) no caben los 34,84 GiB completos; el motor NInfer soporta residencia de expertos en host/disk (PR #830), lo que permite ejecución con offloading. En GPUs de 48 GB (RTX A6000, L40S) cabría el artefacto completo.
- **Opciones de despliegue**: motor NInfer (ninfer-all), disponible en [releases](https://github.com/iamwavecut/ninfer-all/releases). No compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usa formato `.ninfer` propietario.
- **Latencia y throughput estimados**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | BF16 (safetensors) | Hugging Face oficial |
| Qwen4-35B-A3B-FP8-ninfer-v3 | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | `.ninfer` v3 (FP8 E4M3) | Este artefacto |
| Qwen3.8-27B-FP8 | 27B | no disponible | no disponible | FP8 E4M3 (contrato de referencia del motor) | Referenciado en la model card |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Formato propietario**: el artefacto solo es ejecutable con el motor NInfer; no es compatible con ecosistemas estándar (vLLM, llama.cpp, transformers). Esto limita la portabilidad y el soporte comunitario.
- **Idiomas limitados**: solo inglés y chino; no hay soporte declarado para español ni otros idiomas.
- **Riesgo de alucinación**: no se han publicado evaluaciones de factualidad ni tasas de alucinación; como todo LLM, puede generar contenido plausible pero incorrecto.
- **Sesgos**: no se ha publicado información sobre sesgos del modelo base ni del artefacto.
- **Restricciones de licencia**: Apache-2.0 permite uso comercial, pero el artefacto depende del motor NInfer cuyas condiciones de uso no se detallan en la información disponible.
- **Calidad de cuantización**: aunque el A/B no encontró diferencias en MATH-500 y C-Eval, estos benchmarks son limitados (100 y 60 problemas respectivamente); no hay evaluación exhaustiva en otras tareas.
- **Artefacto no verificado**: 175 descargas y 0 likes; el autor no es el desarrollador oficial de Qwen, por lo que la procedencia y reproducibilidad dependen de la documentación de conversión proporcionada.
- **PLE no incluido**: la tabla n-gram del PLE no forma parte del artefacto; debe obtenerse por separado en tiempo de ejecución, lo que añade un paso de configuración.
- **Sin DFlash2 drafter**: el artefacto no incluye el componente DFlash2, solo el bloque MTP oficial.

## Enlaces

- [Hugging Face: yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3](https://huggingface.co/yyrgzn/Qwen4-35B-A3B-FP8-ninfer-v3)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Motor NInfer (ninfer-all)](https://github.com/iamwavecut/ninfer-all)
- [PR #827: FP8 experts nativos + fallback a16/int8](https://github.com/iamwavecut/ninfer-all/pull/827)
- [PR #830: residencia de expertos en host/disk](https://github.com/iamwavecut/ninfer-all/pull/830)
- [Releases de ninfer-all](https://github.com/iamwavecut/ninfer-all/releases)
