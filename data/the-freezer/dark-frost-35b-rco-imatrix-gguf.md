# The-freezer/Dark-Frost-35B-RCO-Imatrix-GGUF

## Resumen

Dark-Frost-35B-RCO-Imatrix-GGUF es una colección de cuantizaciones GGUF de precisión mixta del checkpoint experimental Dark-Frost-35B, publicado por Blackfrost AI y cuantizado por el usuario The-freezer. El modelo base es un MoE de 35B parámetros totales con 3B activos, derivado de Qwen/Qwen4-35B-A3B y afinado (PLE-tuned) para investigación en seguridad autorizada, OSINT y flujos forenses, con menor fricción de rechazo que el checkpoint original. Esta ficha cubre específicamente los archivos GGUF del repositorio de cuantización, no el modelo BF16 maestro.

El interés de esta publicación reside en su enfoque de cuantización: reproduce el mapa de precisión por tensor (911 asignaciones) publicado por ISTA-DASLab mediante optimización Riemannian Constrained Optimization (RCO, arXiv:2605.00649), pero aplicando después cuantización escalar con `llama-imatrix` específico del modelo, ya que el refinador GSQ de ISTA-DASLab no está disponible públicamente. Se ofrecen cuatro niveles entre 2,75 y 3,50 bpw, pensados para GPUs de consumo de 12-24 GB y Apple Silicon, preservando la arquitectura MoE completa, el contexto nativo de 1M tokens, el proyector de visión multimodal y la cabeza de Multi-Token Prediction actualizada el 7 de diciembre de 2026.

En el momento de redactar esta ficha, el repositorio está en construcción: los shards GGUF, las métricas de perplejidad WikiText-2 y los archivos SHA256SUMS aún no se han subido, y el tamaño del repositorio figura como 0.0 GB. Por tanto, los datos de rendimiento y los pesos finales deben considerarse pendientes de verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B) con MTP (Multi-Token Prediction) y proyector de visión |
| Parametros totales | 35B (modelo base); tabla n-gram de 20,5B almacenada aparte en `ngram/` |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); mezcla de precisión por tensor (Q8_0, BF16, Q5_K, Q6_K en tensores sensibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), layout nativo Qwen4 en 2 shards; `mmproj-BF16` para visión; tabla n-gram en BF16 o Q8_0 |
| Pipeline | image-text-to-text |
| Modelo base | Blackfrost-AI/Dark-Frost-35B (BF16 maestro) |
| Fecha de creación del repo | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo base Dark-Frost-35B es un transformer con mezcla de expertos (MoE) construido sobre Qwen/Qwen4-35B-A3B: 35B parámetros totales con 3B activos por token, lo que permite un coste de inferencia comparable a un modelo denso de 3B pese a la capacidad total. Incorpora un proyector de visión (`mmproj-BF16`) que lo habilita para tareas image-text-to-text, y una cabeza de Multi-Token Prediction (`mtp.*` / `blk.40`) actualizada el 7 de diciembre de 2026 (commit `e45bb95`), que permite decodificación especulativa nativa. El contexto nativo es de 1M tokens. Según la model card, se trata de un checkpoint "Layer-1 PLE-tuned" hermano de Cyber-Frost-35B, afinado con menor fricción de rechazo para investigación en seguridad autorizada y OSINT.

El proceso de cuantización de este repositorio combina dos etapas. Primero, se replica el mapa de precisión por tensor de ISTA-DASLab (911 asignaciones GGML) obtenido mediante RCO (arXiv:2605.00649): atención densa, expertos compartidos, hiperconexiones y `token_embd.weight` (BF16) permanecen fuertemente protegidos, mientras que las proyecciones de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) se asignan de forma no uniforme por sensibilidad. Segundo, como el refinador GSQ de ISTA-DASLab no está liberado (issue `IST-DASLab/GSQ#9`), cada tensor se cuantiza con `llama-quantize` guiado por una matriz de importancia `llama-imatrix` calculada específicamente sobre Dark-Frost-35B, incluyendo cobertura `--nextn` de la capa MTP `blk.40`. La model card advierte que si algún tier de 2 bits degrada materialmente respecto a GSQ, se señalará explícitamente.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (tag "reasoning").
- Procesamiento multimodal image-text-to-text mediante el proyector de visión `mmproj-BF16`.
- Contexto largo de hasta 1M tokens nativos, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante la cabeza MTP (`blk.40`), que acelera la generación.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agentes: no confirmadas explícitamente, aunque el contexto de 1M y el MTP son compatibles con flujos agénticos.
- Capacidades multilingües: no disponible.
- Orientación a investigación en seguridad, OSINT y forense digital (PLE-tuned, menor fricción de rechazo para uso autorizado).

## Casos de uso

- Investigación en seguridad autorizada: el modelo está afinado para reducir la fricción de rechazo en consultas legítimas de análisis de vulnerabilidades, lo que permite triage de informes y correlación de indicadores sin bloqueos espurios.
- OSINT y forense digital: con 1M de contexto puede ingerir grandes volúmenes de registros, correos o artefactos y resumir cronologías y entidades relevantes en una sola pasada.
- Análisis de documentos extensos con imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas y PDF escaneados junto con texto en un mismo contexto.
- Asistencia en respuesta a incidentes: integrado en pipelines locales con llama.cpp, puede resumir logs y proponer hipótesis de compromiso manteniendo los datos en infraestructura propia (relevante para entornos sensibles).
- Despliegue en estaciones de trabajo con GPU de consumo: los tiers de 2,75-3,50 bpw caben en 12-24 GB de VRAM, lo que permite ejecutar un MoE de 35B en una RTX 4090 o en Apple Silicon sin servidores dedicados.
- Evaluación de modelos de razonamiento con contexto largo: útil como banco de pruebas para medir degradación de cuantizaciones agresivas frente al maestro BF16 en tareas de razonamiento y recuperación de información.
- Generación asistida con decodificación especulativa: la cabeza MTP permite acelerar la inferencia en llama.cpp para aplicaciones interactivas de análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de perplejidad WikiText-2 frente al maestro BF16 y las comprobaciones de coherencia en vivo están pendientes ("Pending" / "Building") y se publicarán antes de finalizar los pesos.

## Requisitos de hardware

- VRAM estimada con `-ngl 99` (todo en GPU): IQ2_S ~11,88 GB; Q2_K_XL ~12,96 GB; IQ3_XXS ~14,03 GB; IQ3_S ~15,11 GB. La tabla de embeddings de tokens ocupa ~1,02 GB en RAM (BF16).
- La tabla n-gram de 20,5B parámetros se almacena una sola vez en `ngram/` y se mapea desde SSD (0 GB de VRAM); requiere ~40,96 GB en BF16 o ~21,76 GB en Q8_0 de espacio en disco.
- GPUs recomendadas: RTX 4090 (24 GB) para los cuatro tiers; GPUs de 16 GB para IQ2_S y Q2_K_XL; GPUs de 12 GB solo para IQ2_S con margen ajustado. A100/H100 no son necesarias para estos tamaños, aunque permiten mayor throughput y contexto.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080/4070 Ti Super (16 GB) para los tiers bajos, y en Apple Silicon con memoria unificada de 16-24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), con soporte de `mmproj` para visión y MTP para decodificación especulativa; Ollama y otros runners basados en llama.cpp son compatibles en principio, aunque no se confirman explícitamente en la información disponible.
- Latencia y throughput: no disponibles; dependen del hardware y del tier de cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Dark-Frost-35B-RCO-Imatrix (esta ficha) | 35B | 3B | 1M | Apache 2.0 | GGUF 2,75-3,50 bpw | Cuantización comunitaria RCO+imatrix, visión, MTP |
| Qwen4-35B-A3B (modelo original) | 35B | 3B | no disponible | no disponible | safetensors (BF16) | Base del modelo; sin afinado de seguridad |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | 3B | no disponible | no disponible | GGUF GSQ-RCO | Referencia del mapa de precisión por tensor; sin refinador GSQ público |
| Cyber-Frost-35B | 35B | 3B | no disponible | no disponible | no disponible | Hermano del modelo base, orientado a ciberseguridad |

## Limitaciones y advertencias

- Checkpoint 100% experimental: la model card lo califica explícitamente como research checkpoint, no apto para producción sin evaluación previa.
- Menor fricción de rechazo: el afinado PLE reduce los rechazos para uso autorizado, lo que implica un riesgo mayor de generar contenido sensible si se usa fuera de contextos legítimos; requiere salvaguardas adicionales en despliegue.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; los modelos afinados para dominios específicos pueden fabricar detalles plausibles en informes de seguridad.
- Repositorio incompleto: en el momento de la ficha los pesos, métricas de perplejidad y sumas SHA256 no están subidos; el tamaño del repo figura como 0.0 GB.
- Degradación por cuantización: los tiers de 2,75-3,00 bpw son agresivos; la propia model card advierte que si la cuantización imatrix-only degrada materialmente frente a GSQ, se señalará, lo que aún no se ha verificado.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingüe uniforme.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas; conviene revisar la licencia del checkpoint original.
- Dependencia de llama.cpp: el uso de visión y MTP requiere versiones recientes de llama.cpp con soporte para `mmproj` y `--nextn`; runners alternativos pueden no soportar estas funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/The-freezer/Dark-Frost-35B-RCO-Imatrix-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Issue GSQ de ISTA-DASLab: https://github.com/IST-DASLab/GSQ/issues/9
