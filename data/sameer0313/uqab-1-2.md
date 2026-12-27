# Sameer0313/uqab-1.2

## Resumen

Uqab 1.2 (عُقاب 1.2) es un ajuste fino bilingüe del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario Sameer0313 y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en kashmiri (ks, en escritura perso-árabe) e inglés, con un enfoque declarado en tareas STEM y traducción bidireccional entre ambos idiomas.

El modelo se construye a partir de Uqab 1.1 mediante un proceso de entrenamiento supervisado (SFT) y optimización directa de preferencias (DPO) sobre aproximadamente 94 622 filas bilingües de Wikipedia, STEM y Wikipedia en kashmiri, más 6 768 filas de refinamiento y 2 483 pares DPO. Los pesos finales resultan de una mezcla lineal con α = 0,65 (0,35 × SFT + 0,65 × DPO).

Su relevancia radica en cubrir un hueco de recursos para el kashmiri, una lengua de bajos recursos con poca presencia en modelos abiertos. El modelo incorpora un modo por defecto que responde siempre en kashmiri independientemente del idioma de entrada, con un conmutador a modo inglés para tareas de matemáticas, programación o inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kashmiri (ks, escritura perso-árabe) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B (ajuste fino) |
| Tamano del repositorio | 17,9 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5 en su variante de texto (`qwen3_5_text`), con 8,95 mil millones de parámetros totales. No se dispone de información en la model card sobre el número de capas, dimensiones ocultas ni longitud de contexto máxima.

El entrenamiento parte del modelo Qwen/Qwen3.5-9B y se ha realizado en dos fases: un ajuste fino supervisado sobre 94 622 filas bilingües de temática general, STEM y Wikipedia en kashmiri, más 6 768 filas de refinamiento de calidad, seguido de una fase DPO con 2 483 pares de preferencias. Los pesos finales se obtienen mediante una mezcla lineal de los checkpoints de SFT y DPO con un peso α = 0,65 a favor del modelo tras DPO. La model card menciona innovaciones de comportamiento (modo kashmiri por defecto con conmutador a inglés mediante prompt de sistema, y control de fugas de escrituras índicas en la salida) más que cambios arquitectónicos.

## Capacidades

- Generación de texto en inglés y kashmiri, con respuesta por defecto en kashmiri (escritura perso-árabe) independientemente del idioma de entrada.
- Modo inglés conmutable mediante prompt de sistema para tareas de matemáticas, programación y contenido en inglés.
- Traducción automática bidireccional inglés-kashmiri con métricas declaradas en la model card.
- Razonamiento STEM: la model card declara 8/8 en pruebas STEM con 0 fugas de escrituras índicas.
- Conocimiento gramatical y cultural del kashmiri: 22/35 (62,9 %) en el conjunto de sondas `probes_35`.
- Soporte de referencia a etiquetas think en la model card como parte de la familia Qwen3.5, aunque no se detallan modos de razonamiento extendido.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Traducción inglés→kashmiri: con 29,94 chrF++ y 4,66 BLEU en `ud_zaan`, el modelo es adecuado para localizar documentación, artículos y contenido educativo al kashmiri en flujos de trabajo editoriales con revisión humana.
- Traducción kashmiri→inglés: con 61,80 chrF++ y 40,21 BLEU, permite traducir contenido en kashmiri a inglés para archivo o publicación en plataformas internacionales.
- Asistencia educativa en kashmiri: responde por defecto en kashmiri a preguntas en inglés, lo que permite usar el mismo asistente para alumnos kashmiríes con materiales en inglés.
- Tareas STEM en inglés: el modo inglés conmutable permite resolver problemas de matemáticas y programación sin forzar respuestas en kashmiri, útil en entornos de tutoría técnica.
- Preservación lingüística y cultural: el rendimiento declarado en `probes_35` (22/35) permite construir herramientas de normalización, corrección gramatical o generación de contenido cultural en kashmiri.
- Generación de contenido bilingüe para medios: artículos y guiones que alternan inglés y kashmiri, aprovechando el control del idioma de salida mediante prompt de sistema.
- Procesamiento de corpus en kashmiri: normalización y generación de texto en escritura perso-árabe para proyectos de minería de datos o construcción de datasets.

## Benchmarks y rendimiento

| Evaluacion | Tarea | Resultado | Referencia |
|---|---|---|---|
| `ud_zaan` | EN→KS (chrF++) | 29,94 | Uqab 1.1: 26,89 |
| `ud_zaan` | EN→KS (BLEU) | 4,66 | Uqab 1.1: 4,03 |
| `ud_zaan` | EN→KS (diacriticos/palabra) | 1,132 | No disponible |
| `ud_zaan` | EN→KS (fugas indicas) | 0 | No disponible |
| `ud_zaan` | KS→EN (chrF++) | 61,80 | Uqab 1.1: 60,80 |
| `ud_zaan` | KS→EN (BLEU) | 40,21 | Uqab 1.1: 37,68 |
| `probes_35` | Gramatica y cultura | 22/35 (62,9 %) | Uqab 1.1: 15/35 (+47 % relativo) |
| Prueba Always-Kashmiri | Respuesta en kashmiri desde prompt en ingles | 6/6 | No disponible |
| STEM + Kashmiri V2 | Tareas STEM | 8/8, 0 fugas indicas | No disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; con cuantización de 8 bits, en torno a 9-10 GB; con cuantización de 4 bits, en torno a 5-6 GB.
- GPU recomendadas para fp16: A100 40 GB/80 GB, H100, L40S o dos RTX 4090 con tensor paralelismo.
- Compatibilidad con GPU de consumo: sí en 4 bits en RTX 4090 (24 GB) y en 8 bits con margen ajustado; no verificado en GPUs de 12-16 GB en punto flotante nativo.
- Opciones de despliegue: al ser un ajuste de Qwen3.5 con pesos safetensors, cabría esperar compatibilidad con vLLM, TGI y llama.cpp tras conversión a GGUF, aunque la model card no lista despliegues probados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uqab 1.2 | 8,95 B | No disponible | ks, en | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible | Multilingüe amplio | Segun modelo base | Hugging Face |
| Uqab 1.1 | No disponible | No disponible | ks, en | Apache 2.0 | Hugging Face |

Uqab 1.2 mejora a Uqab 1.1 en traducción EN→KS (+3,05 chrF++ / +0,63 BLEU) y KS→EN (+1,00 chrF++ / +2,53 BLEU), así como en gramática y cultura (+7 puntos absolutos). Frente al Qwen/Qwen3.5-9B base, Uqab 1.2 está especializado en kashmiri; no se dispone de comparativas directas con otros modelos abiertos centrados en kashmiri en la información proporcionada.

## Limitaciones y advertencias

- El modelo está orientado a dos idiomas (kashmiri e inglés); su calidad en otros idiomas no está documentada y podría degradarse respecto al modelo base.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la model card; aplica el riesgo general de modelos de ~9 B y de idiomas de bajos recursos.
- La respuesta por defecto en kashmiri puede ser indeseable si el usuario espera inglés; requiere configurar el modo inglés mediante prompt de sistema.
- Las métricas de traducción en kashmiri son aún bajas en BLEU (4,66 en EN→KS), lo que sugiere calidad limitada para producción sin revisión humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con atribución y mantenimiento de avisos; conviene revisar también la licencia del modelo base Qwen/Qwen3.5-9B para uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.
- Longitud de contexto no documentada: no se recomienda su uso en tareas que requieran ventanas extensas sin verificar empíricamente el límite.
- No se documentan cuantizaciones oficiales ni formatos GGUF en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Sameer0313/uqab-1.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo anterior: https://huggingface.co/Sameer0313/uqab-1.1 (referenciado en la model card)
- Paper, blog, repositorio o demo adicionales: no disponible
