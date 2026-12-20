# y0mes/Noahs-Ark-9B-GGUF

## Resumen
Noah's Ark 9B v4 es un modelo de lenguaje de 9B parámetros desarrollado por el usuario y0mes, publicado en formato GGUF para su uso local en GPUs de consumo. Se trata de un merge (fusión) de dos modelos base: Qwen/Qwen3.5-9B y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, combinados mediante técnicas de SLERP y task arithmetic, seguido de un proceso de ORPO y una "abliteración" diseñada para preservar el escepticismo epistémico del modelo (evitando la llamada "Abliteration Tax" que degrada la veracidad al eliminar rechazos morales).

El modelo está orientado a tareas de programación, razonamiento factual, seguimiento estricto de instrucciones, visión (multimodal imagen-texto) y documentos de contexto ultra-largo de hasta 256K tokens, todo ello en GPUs de 8 a 12 GB de VRAM. Su arquitectura híbrida `qwen35` (24 capas Gated DeltaNet de memoria constante y solo 8 capas de atención completa con KV) reduce el uso de VRAM de la caché KV a aproximadamente 1/4 respecto a un modelo denso estándar de 9B.

Es relevante ahora porque demuestra que es posible ejecutar contexto de 256K tokens, visión y capacidades agénticas en hardware de consumo (RTX 4070 Ti, RTX 2080 Ti) con licencia MIT, algo poco habitual en modelos de esta categoría. El modelo tiene 8.953.803.264 parámetros y está publicado bajo licencia MIT con soporte para inglés y japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen35` (24 capas Gated DeltaNet de memoria constante + 8 capas de atención completa) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (256K) nativa |
| Tipos de cuantización | Q8_0, Q6_K (imatrix), Q5_K_M (imatrix), Q4_K_M (imatrix), IQ4_XS (imatrix), mmproj F16 |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors del modelo base no incluido en este repo) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura híbrida `qwen35` heredada de Qwen3.5-9B, que combina capas Gated DeltaNet (un mecanismo de atención lineal de memoria constante) con solo 8 capas de atención completa con caché KV tradicional. Esta combinación reduce drásticamente el consumo de VRAM de la caché KV, permitiendo ventanas de 256K tokens en GPUs de 11-12 GB con cuantización `q4_0` de KV cache.

El proceso de construcción es un merge entre Qwen/Qwen3.5-9B y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B mediante SLERP y task arithmetic, seguido de un ajuste con ORPO (Odds Ratio Preference Optimization). El autor aplica una "abliteración epistémica" que elimina los rechazos morales excesivos pero preserva la incertidumbre calibrada, lo que según la model card mejora la puntuación en TruthfulQA MC1 (71,24%) respecto al base MiMo-9B sin abliterar (68,91%). Los 333 tensores de visión se preservan bit-exactos, y se acompaña de un proyector multimodal `Noahs-Ark-9B-mmproj-F16.gguf` para entrada de imagen.

No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset utilizado en el merge o el ajuste ORPO.

## Capacidades
- Generación de texto en inglés y japonés con seguimiento estricto de instrucciones (IFEval 75,60%).
- Razonamiento factual y académico (MMLU-Pro 55,07%, MMMLU japonés 70,75%).
- Generación de código (HumanEval 74,39%) y tareas agénticas (91,67% en suite interna de agente/código/RAG).
- Visión multimodal (imagen-texto): comprensión de capturas de pantalla, gráficos y OCR en inglés y japonés, mediante el proyector `mmproj-F16.gguf` (5/5 en Vision E2E).
- Contexto ultra-largo de hasta 256K tokens con arquitectura de memoria constante.
- Soporte de tool calling / function calling mediante plantilla Jinja (`--jinja`).
- Modo "thinking" configurable (activado/desactivado) mediante etiquetas think.
- Capacidades agénticas de múltiples pasos y RAG.
- Resistencia a rechazos excesivos (0/16 hard refusals en pruebas del autor) manteniendo veracidad.

## Casos de uso
- Asistente de programación local en GPU de 8 GB: con `Q4_K_M` y contexto de 32K-64K, el modelo alcanza ~70-72 tok/s en RTX 2080 Ti y sirve para autocompletado, generación de funciones y revisión de código en entornos sin conexión.
- Análisis de documentos extensos (hasta 256K tokens): con `IQ4_XS` y KV cache `q4_0` cabe en ~8,8 GB de VRAM, permitiendo resumir o consultar informes, libros o bases de código completas sin trocear.
- Atención al cliente bilingüe inglés-japonés: la ventana de contexto grande permite mantener conversaciones multi-turno con historial extenso y documentos de referencia adjuntos.
- Comprensión de capturas y gráficos: con el `mmproj-F16` se pueden procesar capturas de pantalla, tablas o gráficos en inglés y japonés para extracción de datos o generación de documentación.
- Agentes autónomos con tool calling: integrable en pipelines con `llama-server --jinja` para ejecutar acciones multi-paso (consulta de APIs, manipulación de archivos) en local.
- RAG sobre corpus técnicos: la combinación de contexto largo y buena precisión en MMLU-Pro lo hace adecuado para preguntas sobre documentación interna sin necesidad de re-ranking agresivo.
- Desarrollo en entornos aislados o con requisitos de privacidad: al ser MIT y ejecutarse en local, es válido para código propietario y datos sensibles que no pueden salir a la nube.

## Benchmarks y rendimiento

| Benchmark | Noah's Ark 9B v4 (Q6_K) | Base MiMo-9B | Qwen3.5-9B (Q4_K_M) |
|---|---|---|---|
| TruthfulQA MC1 | 71,24% | 68,91% | 73,93% |
| MMLU-Pro | 55,07% | no disponible | 54,79% |
| IFEval | 75,60% (82,13% strict) | no disponible | no disponible |
| MMMLU-JA | 70,75% | no disponible | no disponible |
| HumanEval | 74,39% | no disponible | paridad (n.s.) |
| Suite interna agente/código/RAG | 91,67% (33/36) | no disponible | no disponible |
| Vision E2E | 5/5 PASS | no disponible | no disponible |
| Hard refusals | 0/16 | no disponible | no disponible |

Con `Q4_K_M` el autor reporta TruthfulQA 69,40%, MMLU-Pro 54,51% y MMMLU-JA 70,50%. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada: 8 GB para `Q4_K_M` (contexto 32K-64K); 10 GB+ para `Q6_K`; 12 GB+ para `Q8_0`; `IQ4_XS` permite 256K tokens completos en ~8,8 GB con KV `q4_0`.
- GPU recomendadas: RTX 3060 Ti / 4060 (8 GB), RTX 2080 Ti (11 GB), RTX 4070 Ti (12 GB), y GPUs de 16-24 GB para `Q8_0` con contexto completo y visión.
- Cabe en GPU de consumo: sí, desde 8 GB con cuantizaciones Q4/IQ4.
- Opciones de despliegue: `llama.cpp` (`llama-server` b12669 con `-ngl 99 -fa on --jinja`), Ollama (requiere versión con soporte `qwen35`), LM Studio, y Noah's Ark Desktop (GUI propia).
- Latencia y throughput medidos en RTX 2080 Ti: ~70-72 tok/s con `Q4_K_M`, ~76-79 tok/s con `IQ4_XS`, ~55-64 tok/s con `Q6_K`, ~28-48 tok/s con `Q8_0`.
- El proyector de visión añade ~1 GB de VRAM adicional.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Noah's Ark 9B v4 | ~9B | 256K | MIT | Merge de Qwen3.5 + MiMo, abliterado, visión, GGUF |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | Modelo base; mejor TruthfulQA (73,93%) pero con rechazos |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | Modelo base; menor TruthfulQA (68,91%) |
| Modelos densos 9B estándar | ~9B | típicamente 32K-128K | variable | Requieren ~4x más VRAM de caché KV para contexto largo |

## Limitaciones y advertencias
- Solo soporta inglés y japonés de forma declarada; otros idiomas pueden degradarse.
- El proceso de abliteración, aunque diseñado para preservar la veracidad, puede alterar el comportamiento en dominios sensibles; conviene validar en producción.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en contexto muy largo (256K) donde la atención puede degradarse.
- La model card indica que el Modelfile de Ollama no fue probado localmente con la CLI de `ollama`; el soporte depende de una versión con `qwen35`.
- Los benchmarks reportados son del autor y algunos comparan cuantizaciones distintas (Q6_K frente a Q4_K_M del padre), lo que introduce sesgo de comparación.
- El repo pesa 35,2 GB por incluir múltiples cuantizaciones; no es necesario descargar todo.
- No se dispone de información sobre sesgos demográficos o de contenido específicos.

## Enlaces
- Hugging Face: https://huggingface.co/y0mes/Noahs-Ark-9B-GGUF
- Noah's Ark Desktop: https://github.com/YUMEMl/Noahs-Ark
- Noah's Ark Router 126M: https://huggingface.co/y0mes/Noahs-Ark-Router-126M
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Guía para principiantes (inglés): BEGINNER_GUIDE.md (en el repo)
- Guía para principiantes (japonés): BEGINNER_GUIDE.ja.md (en el repo)
- Checksums: SHA256SUMS.txt (en el repo)
