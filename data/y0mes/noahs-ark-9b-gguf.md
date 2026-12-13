# y0mes/Noahs-Ark-9B-GGUF

## Resumen

Noah's Ark 9B v4 es un modelo de lenguaje de 9B parámetros distribuido en formato GGUF por el usuario y0mes, resultado de una fusión (merge) de Qwen/Qwen3.5-9B y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. Está diseñado como asistente local bilingüe (inglés y japonés) para programación, precisión factual, seguimiento estricto de instrucciones, visión y documentos de hasta 256K tokens en GPU de consumo de 8-12 GB. Se publica bajo licencia MIT, lo que facilita su uso comercial.

El modelo parte de la arquitectura híbrida `qwen35`, con 24 capas Gated DeltaNet de memoria constante y solo 8 capas de atención completa con KV, lo que reduce el uso de VRAM de la caché KV a aproximadamente un cuarto del de un modelo denso de 9B convencional. Esto permite ejecutar contexto nativo de 262.144 tokens en tarjetas de 11-12 GB con cuantización de KV en `q4_0`.

La propuesta diferencial es la técnica de "abliteration" con preservación epistémica: elimina el rechazo moral excesivo sin sacrificar el escepticismo factual, superando al modelo base sin abliterar en TruthfulQA MC1 (71,24 % frente a 68,91 %) con 0/16 rechazos duros. El repositorio incluye cinco cuantizaciones GGUF más un proyector multimodal opcional para entrada de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `qwen35` (24 capas Gated DeltaNet + 8 capas de atención completa) |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) nativo |
| Tipos de cuantización | Q8_0, Q6_K (imatrix), Q5_K_M (imatrix), Q4_K_M (imatrix), IQ4_XS (imatrix); proyector visión F16 |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF F16 |
| Modelos base | Qwen/Qwen3.5-9B y XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (merge) |
| Técnicas de merge | SLERP, task arithmetic, ORPO |
| Tamaño del repositorio | 150,8 GB |

## Arquitectura y entrenamiento

El modelo es una fusión de dos modelos base de 9B mediante técnicas de mezcla de pesos: SLERP y task arithmetic, seguidas de un ajuste con ORPO (Odds Ratio Preference Optimization). Adopta la arquitectura híbrida `qwen35`, que combina capas Gated DeltaNet (estado recurrente de memoria constante) con un número reducido de capas de atención completa. Esta combinación mantiene el coste de la caché KV bajo y permite ventanas de 256K en hardware de consumo.

La innovación principal es la abliteración con preservación epistémica: en lugar de eliminar indiscriminadamente las direcciones de rechazo, se conserva la capacidad de expresar incertidumbre y escepticismo factual. Según la model card, todos los tensores de visión (333/333) se preservan bit-exact respecto al modelo base multimodal, y se emplea cuantización con matrices de importancia (imatrix) para las variantes Q4-Q6. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento en inglés y japonés.
- Programación: 74,39 % en HumanEval según la model card.
- Seguimiento estricto de instrucciones: 75,60 % en IFEval (82,13 % en modo estricto).
- Razonamiento académico: 55,07 % en MMLU-Pro y 70,75 % en MMMLU japonés.
- Visión: comprensión de capturas de pantalla, gráficos y OCR en inglés y japonés mediante el proyector `mmproj` (5/5 Vision E2E PASS).
- Capacidades agénticas y de razonamiento multi-paso (suite interna agentic/coding/RAG con 33/36).
- Contexto largo de hasta 256K tokens para documentos extensos.
- Modo de razonamiento (thinking) activable o desactivable mediante etiquetas think.
- Soporte de tool calling a través de `llama-server` con `--jinja`.
- Compatible con endpoints OpenAI (`endpoints_compatible`).

## Casos de uso

- Asistente de programación local: con 74,39 % en HumanEval y soporte de tool calling, puede integrarse en editores y pipelines de CI/CD para generación, revisión y corrección de código en máquinas con GPU de 8-12 GB.
- Análisis de documentos extensos: el contexto nativo de 256K permite procesar contratos, informes o bases de código completas sin fragmentación, ejecutándose en ~8,8 GB de VRAM con IQ4_XS.
- Atención al cliente bilingüe inglés-japonés: gestiona conversaciones multi-turno con contexto largo y sin rechazos excesivos, adecuado para soporte técnico en ambos idiomas.
- Procesamiento de capturas y gráficos: con el proyector de visión puede extraer texto de imágenes (OCR) y describir gráficos, útil para digitalización de documentación japonesa.
- Agentes autónomos de investigación: la ventana de 256K y el razonamiento multi-paso permiten encadenar búsquedas, lectura de fuentes y síntesis en un solo contexto.
- Despliegue en estaciones de trabajo sin conexión: al ser GGUF con licencia MIT, puede ejecutarse en LM Studio, Ollama o llama.cpp en entornos aislados con requisitos de privacidad.
- Generación de código en producción: compatible con `llama-server` y endpoints OpenAI, facilita su integración en servicios internos con latencia controlada.

## Benchmarks y rendimiento

| Benchmark | Q6_K | Q4_K_M | Modelo base comparable |
|---|---|---|---|
| TruthfulQA MC1 | 71,24 % | 69,40 % | 68,91 % (MiMo-9B sin abliterar) |
| MMLU-Pro | 55,07 % | 54,51 % | 54,79 % (Qwen3.5-9B) |
| IFEval | 75,60 % | no disponible | no disponible |
| IFEval (estricto) | 82,13 % | no disponible | no disponible |
| MMMLU japonés | no disponible | 70,50 % | no disponible |
| HumanEval | 74,39 % | no disponible | no disponible |
| Suite interna agentic/coding/RAG | 91,67 % (33/36) | no disponible | no disponible |
| Rechazos duros | 0/16 | no disponible | no disponible |

Velocidad medida en RTX 2080 Ti (según model card): Q8_0 ~28-48 tok/s, Q6_K ~55-64 tok/s, Q5_K_M ~55-63 tok/s, Q4_K_M ~70-72 tok/s, IQ4_XS ~76-79 tok/s.

## Requisitos de hardware

- VRAM para inferencia (32K de contexto): Q8_0 requiere 12 GB+, Q6_K 10 GB+, Q5_K_M 8-10 GB, Q4_K_M 8 GB, IQ4_XS 8 GB.
- Contexto completo de 256K: IQ4_XS con caché KV `q4_0` ocupa ~8.805 MiB en GPU de 11-12 GB.
- GPU de consumo compatibles: RTX 3060 Ti, RTX 4060, RTX 4070 Ti, RTX 2080 Ti; también A100/H100 para mayor throughput (no medido en la información disponible).
- El proyector de visión añade ~1 GB de VRAM adicional.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama (requiere soporte `qwen35` en GGUF), Noah's Ark Desktop.
- Latencia y throughput: medidos en RTX 2080 Ti con `llama-server` (ver sección de benchmarks); no se proporcionan datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Noah's Ark 9B v4 | ~9B | 256K | MIT | Merge abliterado con visión y contexto largo |
| Qwen/Qwen3.5-9B | ~9B | no disponible | no disponible | Modelo base; superado en MMLU-Pro y TruthfulQA según la model card |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | no disponible | no disponible | Modelo base sin abliterar; menor TruthfulQA MC1 |

No se dispone de datos de benchmarks de terceros ni de comparaciones independientes con otros modelos de 9B en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta oficialmente inglés y japonés; el rendimiento en castellano u otros idiomas no está documentado.
- La abliteración puede aumentar el riesgo de contenido sensible; aunque se preserva el escepticismo epistémico, conviene auditar las respuestas en producción.
- Riesgo de alucinación inherente a modelos de 9B; los benchmarks de veracidad no eliminan este riesgo.
- El contexto de 256K requiere cuantización de KV agresiva (`q4_0`), lo que puede degradar la precisión en documentos muy largos.
- El soporte en Ollama depende de versiones con compatibilidad `qwen35`; el Modelfile no fue probado localmente según la model card.
- Licencia MIT permite uso comercial, pero el modelo deriva de otros con sus propias condiciones; verificar la licencia de los modelos base.
- No se detallan los datos de entrenamiento ni posibles sesgos de los datasets de origen.

## Enlaces

- Hugging Face: https://huggingface.co/y0mes/Noahs-Ark-9B-GGUF
- Repositorio Noah's Ark Desktop: https://github.com/YUMEMl/Noahs-Ark
- Router asociado: https://huggingface.co/y0mes/Noahs-Ark-Router-126M
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Guía para principiantes (inglés): BEGINNER_GUIDE.md (en el repositorio del modelo)
- Guía para principiantes (japonés): BEGINNER_GUIDE.ja.md (en el repositorio del modelo)
