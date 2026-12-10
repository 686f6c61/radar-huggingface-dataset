# raghualgt/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba). Este repositorio concreto, publicado por el usuario raghualgt, es un empaquetado NInfer v3 del modelo en su variante abliterated (sin mecanismos de rechazo) y cuantizada en precisión mixta GSQ-RCO con bloques IQ3_XXS, pensado para ejecución local en GPUs de consumo con 16-24 GB de VRAM. El paquete incluye además una torre de visión en BF16, un bloque MTP (multi-token prediction) para decodificación especulativa y una tabla externa de n-gramas IQ4_NL de 10,73 GiB.

El modelo base tiene 35.000 millones de parámetros totales con 3.000 millones activos por token (de ahí el sufijo A3B), lo que permite un throughput alto con un coste computacional reducido por token. La arquitectura combina capas de atención dispersa (QSA), capas de Gated DeltaNet (GDN) y 40 capas MoE con 256 expertos enrutados cada una, además de expertos compartidos. La ventana de contexto alcanza los 131.072 tokens, y el modelo soporta entrada de imagen y texto.

La relevancia de este paquete radica en que permite desplegar un modelo de 35B con capacidades de visión, razonamiento y contexto largo en hardware de consumo, mediante una asignación de cuantización por capa y tensor que preserva la calidad en las partes críticas (embeddings en BF16, expertos compartidos en Q8_0) mientras comprime agresivamente los expertos enrutados. Requiere una build específica de NInfer (iamwavecut/ninfer-all) que no está disponible en las versiones upstream estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 10 capas con Sparse Attention (QSA) + Indexer, 30 capas con Gated DeltaNet (GDN), 40 capas MoE con 256 expertos enrutados, bloque MTP y torre de visión |
| Parámetros totales | 35.000 millones (aproximado, según nomenclatura del modelo) |
| Parámetros activos | 3.000 millones (aproximado, según nomenclatura del modelo) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Precisión mixta GSQ-RCO: expertos enrutados en IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S; expertos compartidos en Q8_0; proyecciones de atención y GDN en IQ4_XS, Q4_K, Q5_K, Q6_K; embeddings en BF16; cabeza de salida en Q6_K; MTP en Q4_K con hiperconexiones en Q8_0 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (NInfer v3); el modelo base está disponible en GGUF |
| Tamaño del artefacto principal | 15,48 GiB (16.617.375.488 bytes) |
| Tabla de n-gramas | 10,73 GiB (11.520.262.144 bytes), IQ4_NL, 160.003.584 × 128 filas |
| Torre de visión | mmproj-BF16, aproximadamente 0,9 GB |
| Cabeza de propuesta | 131.072 filas frecuentes en Q6_K con IDs int32 |
| Tamaño total del repo | 28,1 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B es un transformer MoE híbrido que alterna dos tipos de capas de atención: 10 capas con Sparse Attention (QSA) e Indexer en BF16, y 30 capas con Gated DeltaNet (GDN) con proyecciones en precisión mixta y controles en BF16/FP32. Las 40 capas MoE contienen 256 expertos enrutados organizados en modo expert-major, más expertos compartidos en Q8_0. Esta combinación busca equilibrar la eficiencia de la atención lineal (GDN) con la capacidad expresiva de la atención dispersa (QSA) en contextos largos. El modelo incluye un bloque MTP (multi-token prediction) que actúa como cabeza de borrador para decodificación especulativa, con 778 slices en Q4_K y router/indexer/norms en BF16.

El proceso de entrenamiento del modelo base original no está detallado en la información proporcionada: no se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante abliterated aplica una abliteración quirúrgica de rango 2 (P3 Rank-2) sobre 78 escritores residuales en las capas L8-L33, eliminando direcciones de rechazo sin tocar los pesos restantes, los embeddings de tokens ni la capa MTP. La cuantización GSQ-RCO asigna precisión por capa y tensor según una receta de mixed-precision, preservando bloques GGUF compatibles de forma verbatim en el contenedor NInfer v3 (1.190 objetos). La conversión se realizó con la herramienta `iamwavecut/ninfer-all` (tag 2026-12-05.1, commit 09d8227) usando la receta `qwen3_8_flash_next_gguf` con componentes text, vision y mtp.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento explícito con modo thinking (etiquetas think) y control de esfuerzo de razonamiento (`--default-reasoning-effort high`).
- Procesamiento de imágenes y texto (pipeline image-text-to-text) mediante torre de visión BF16 con hasta 16.384 tokens fusionados.
- Decodificación especulativa con MTP y 3 tokens de borrador, más cabeza de propuesta de 131.072 tokens frecuentes para acelerar la generación.
- Tabla externa de n-gramas IQ4_NL para recuperación de tokens frecuentes y aceleración de inferencia.
- Capacidades multilingües limitadas a inglés y chino.
- Variante abliterated: sin mecanismos de rechazo entrenados, responde a solicitudes que el modelo base rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada, aunque el modo thinking y el contexto largo lo permiten.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones multi-turno de hasta 131.072 tokens en una sola GPU de 16-24 GB gracias a la cuantización IQ3_XXS y la residencia de expertos en dispositivo, adecuado para atención al cliente o asistentes personales con historial extenso.
- Análisis de documentos e imágenes: la torre de visión BF16 permite procesar capturas, diagramas o documentos escaneados junto con texto, útil para extracción de información estructurada o resumen de informes técnicos.
- Generación de código asistida en local: con 3B parámetros activos y decodificación especulativa MTP, el modelo ofrece latencia baja en GPUs de consumo, adecuado para autocompletado y revisión de código en entornos sin conexión.
- Razonamiento matemático y lógico con modo thinking: el control de esfuerzo de razonamiento (`high`) y el bucle de conclusión (`reasoning-loop conclude`) permiten resolver problemas de varios pasos con trazas de razonamiento explícitas.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el comportamiento del modelo sin mecanismos de rechazo, comparar respuestas con el modelo base y analizar direcciones de rechazo en el espacio residual.
- Despliegue en pipelines de CI/CD para revisión de código: el formato NInfer y la compatibilidad con `ninfer-serve` permiten integrar el modelo como servicio local en flujos automatizados de revisión, con residencia de n-gramas en disco y 4 GiB de RAM configurables.
- Prototipado de aplicaciones multimodales sin dependencia de la nube: el paquete completo (modelo, visión, MTP y tabla de n-gramas) cabe en 28,1 GB de disco y se ejecuta con `ninfer-serve`, lo que facilita entornos de desarrollo aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto principal ocupa 15,48 GiB; con residencia de expertos en dispositivo y torre de visión residente, se recomienda un mínimo de 16 GB de VRAM. La tabla de n-gramas (10,73 GiB) puede residir en disco con 4 GiB de RAM (`--ngram-residency disk --ngram-ram-mib 4096`).
- GPU recomendadas: el autor indica una GPU única de 16-24 GB para el ejemplo de residencia de expertos en dispositivo. Para mayor throughput, GPU de 24 GB o más (RTX 4090, RTX 3090) son adecuadas; A100/H100 permitirían mayor paralelismo y contexto completo.
- Cabe en GPU de consumo: sí, en GPUs de 16-24 GB (por ejemplo, RTX 4080, RTX 4090, RTX 3090) con la configuración de residencia de expertos en dispositivo.
- Opciones de despliegue: exclusivamente `ninfer-serve` de la build `iamwavecut/ninfer-all` (tag 2026-12-05.1 o superior). Las builds upstream de NInfer no soportan Qwen4-35B-A3B ni bloques `gguf_*`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación especulativa con MTP (3 tokens de borrador) y la cabeza de propuesta de 131.072 tokens están diseñadas para reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete, abliterated IQ3_XXS) | 35B / 3B | 131.072 | Apache-2.0 | NInfer v3, `ninfer-serve` | Visión, MTP, tabla de n-gramas, abliterated |
| Qwen4-35B-A3B (base, GGUF GSQ-RCO) | 35B / 3B | 131.072 | Apache-2.0 | GGUF, llama.cpp y derivados | Sin abliterar, sin empaquetado NInfer |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B / 3B | 131.072 | Apache-2.0 | GGUF | Variante abliterated en GGUF, base de este paquete |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | 131.072 | Apache-2.0 | GGUF | Cuantización GSQ-RCO de referencia |

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo del modelo base, lo que puede producir respuestas a solicitudes dañinas, ilegales o éticamente problemáticas sin filtro. No es adecuado para despliegues públicos sin moderación externa.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar del modelo base Qwen, cabe esperar sesgos presentes en los datos de entrenamiento originales, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización agresiva de los expertos enrutados (IQ1_M, IQ2_XXS) puede degradar la fidelidad factual respecto al modelo en BF16.
- Limitaciones de idioma: solo inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la abliteración y la cuantización pueden introducir obligaciones de atribución adicionales según el NOTICE del repositorio; conviene revisar LICENSE y NOTICE.
- Dependencia de una build específica: requiere `iamwavecut/ninfer-all` (tag 2026-12-05.1, commit 09d8227); las builds upstream estándar de NInfer no soportan este modelo. Esto limita la portabilidad y el soporte a largo plazo.
- La tabla de n-gramas debe verificarse con el SHA256 indicado (`cd720cc0...`); una tabla corrupta o desajustada puede degradar la generación.
- El contexto máximo de 131.072 tokens puede requerir ajustes de capacidad KV (`--kv-capacity auto`) y no está garantizado en GPUs de 16 GB con visión residente y contexto completo simultáneamente.
- No se documentan resultados de benchmarks ni evaluaciones de calidad para esta cuantización concreta, por lo que la degradación respecto al modelo original es desconocida.

## Enlaces

- [Hugging Face: raghualgt/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-NInfer-v3](https://huggingface.co/raghualgt/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-abliterated-NInfer-v3)
- [Modelo base abliterated: SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF](https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF)
- [Cuantización GSQ-RCO de referencia: ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio NInfer: iamwavecut/ninfer-all](https://github.com/iamwavecut/ninfer-all)
- [Release NInfer 2026-12-05.1](https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-05.1)
- [Torre de visión: unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)
- Papers referenciados en los tags: arXiv:2604.18556 y arXiv:2605.00649 (contenido no disponible en la información proporcionada)
