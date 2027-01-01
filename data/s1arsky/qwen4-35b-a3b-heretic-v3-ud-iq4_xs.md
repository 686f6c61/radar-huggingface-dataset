# s1arsky/Qwen4-35B-A3B-Heretic-v3-UD-IQ4_XS

## Resumen

Qwen4-35B-A3B-Heretic-v3-UD-IQ4_XS es una cuantización en formato GGUF de tipo IQ4_XS, generada con la metodología Unsloth Dynamic (UD), del modelo OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3. Se trata de una variante MoE (Mixture of Experts) de la familia Qwen4, con una nomenclatura que indica 35B de parámetros totales y aproximadamente 3B activos por token. El autor de la ficha en el Hub es s1arsky, y el modelo está pensado para ejecución local con llama.cpp.

El modelo de origen ha sido sometido a un proceso de "abliteration" o eliminación de rechazos ("Heretic v3"), lo que da lugar a un modelo sin las capas de censura típicas de los checkpoints alineados. La cuantización IQ4_XS reduce sustancialmente el tamaño de los pesos (el repositorio ocupa 32,9 GB en total, incluyendo el proyector de visión en BF16), lo que hace viable su uso en hardware de consumo con suficiente memoria.

Es relevante para desarrolladores que necesitan un modelo de razonamiento y generación de texto de gran tamaño con capacidades multimodales (incluye proyector de visión), ejecutable en local y sin restricciones de contenido conversacional, bajo licencia Apache 2.0. La ficha se centra exclusivamente en la variante IQ4_XS; no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, Mixture of Experts) |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub); la nomenclatura del modelo indica 35B-A3B |
| Parámetros activos | no disponible (la nomenclatura sugiere ~3B, sin dato confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (UD, Unsloth Dynamic); proyector de visión en BF16 |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards) + mmproj GGUF (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de la familia Qwen4, en la que solo una fracción de los parámetros se activa por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño total. El checkpoint es una cuantización IQ4_XS con calibración por imatrix y esquema Unsloth Dynamic, lo que preserva una precisión razonable en capas críticas a pesar de la compresión a 4 bits. Los shards GGUF y el proyector de visión son byte-idénticos a los del repositorio de origen; no se han modificado tensores.

El proceso de "abliteration" (etiquetado como Heretic v3) elimina o atenúa la dirección de rechazo aprendida durante el alineamiento, reduciendo la tendencia del modelo a negarse a responder. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF o DPO en el modelo base. La inclusión de un archivo `mmproj` en BF16 indica soporte de entrada de imagen mediante llama.cpp.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y japonés.
- Razonamiento y respuesta a instrucciones sin las capas de rechazo típicas del alineamiento estándar.
- Entrada multimodal de imagen a través del proyector de visión (`mmproj-Qwen4-35B-A3B-BF16.gguf`).
- Ejecución local mediante llama.cpp con carga automática de shards.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se ha documentado soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- No se ha documentado un "modo thinking" ni capacidades de audio.

## Casos de uso

- **Ejecución local en estación de trabajo**: cargar los dos shards con llama.cpp y el proyector de visión para asistencia de código y análisis de documentos con imágenes, aprovechando la arquitectura MoE para reducir el coste por token frente a un modelo denso equivalente.
- **Análisis de imágenes y texto combinados**: usar `--mmproj mmproj-Qwen4-35B-A3B-BF16.gguf` para transcribir, describir o razonar sobre capturas, diagramas o documentos escaneados en local.
- **Prototipado de asistentes sin filtros de contenido**: entornos de investigación en los que se necesita un modelo que no rechace solicitudes legítimas sobre temas sensibles (seguridad, red teaming, análisis de discurso), con la advertencia de que el usuario asume la responsabilidad del cumplimiento normativo.
- **Generación creativa en inglés y japonés**: redacción y adaptación de contenido bilingüe, aprovechando el soporte declarado de ambos idiomas.
- **Integración en pipelines de inferencia self-hosted**: servir el GGUF mediante llama.cpp o endpoints compatibles en un servidor propio, evitando dependencias de APIs cerradas.
- **Evaluación comparativa de cuantizaciones**: usar esta variante IQ4_XS como referencia para medir el impacto de la cuantización UD frente a otras (Q4_K_M, Q5_K_M, etc.) en calidad y uso de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repositorio ocupa 32,9 GB, de los cuales los dos shards IQ4_XS suman aproximadamente 20-30 GB y el proyector BF16 añade varios GB; en práctica se recomienda al menos 24-32 GB de VRAM o memoria unificada, según si se carga el proyector de visión.
- **GPU recomendadas**: A100 40/80 GB, H100, RTX 4090 de 24 GB (posible con offload parcial o sin proyector), RTX 3090 de 24 GB; configuraciones multi-GPU o CPU offloading para 16 GB.
- **¿Cabe en GPU de consumo?**: sí, en GPUs de 24 GB o superiores con cuantización IQ4_XS y posible offload de capas a CPU; en GPUs de 12-16 GB requiere offload considerable y la latencia aumenta.
- **Opciones de despliegue**: llama.cpp (indicado explícitamente en la model card); también cualquier backend que consuma GGUF (llama.cpp server, Ollama con GGUF importado, llama-box).
- **Latencia y throughput**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| s1arsky/Qwen4-35B-A3B-Heretic-v3-UD-IQ4_XS (este) | 56,4B totales (nomenclatura 35B-A3B MoE) | no disponible | Apache 2.0 | Cuantización IQ4_XS, con proyector de visión, abliterated |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF | 56,4B totales | no disponible | Apache 2.0 | Repo fuente con múltiples cuantizaciones GGUF |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3 | 56,4B totales | no disponible | Apache 2.0 | Modelo base en precisión completa |

No se dispone de información verificable sobre modelos comparables de otras familias con los mismos datos para realizar una comparativa cuantitativa.

## Limitaciones y advertencias

- **Contenido sin filtrar**: al ser un modelo "abliterated", la probabilidad de generar contenido sensible o inapropiado aumenta; debe desplegarse con controles adicionales si se expone a usuarios finales.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad ni benchmarks; el uso en producción debe validarse manualmente.
- **Idiomas limitados**: solo se declaran inglés y japonés; no hay soporte garantizado para español.
- **Longitud de contexto**: no disponible; no debe asumirse una ventana superior a la de la familia Qwen4 sin verificar la configuración de llama.cpp.
- **Tamaño de pesos**: los 32,9 GB del repo pueden resultar problemáticos en discos pequeños o en flujos automatizados con límites de descarga.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE.txt` para las condiciones de atribución y la naturaleza de las modificaciones respecto al modelo base.
- **Sin garantías**: la cuantización IQ4_XS introduce pérdida de precisión frente al modelo base; el impacto en tareas de razonamiento puede ser notable y no ha sido medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s1arsky/Qwen4-35B-A3B-Heretic-v3-UD-IQ4_XS
- Repositorio GGUF de origen: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Modelo base (repositorio de referencia): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF/tree/a31d2884817f3a887bf3df014d9ac4106a287b18
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
