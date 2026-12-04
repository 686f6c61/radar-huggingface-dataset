# s-ds-hiro/qwen35-08b-matsuoken2-sft-v5

## Resumen

Qwen3.5-0.8B Matsuoken2 SFT v5 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el marco del curso de LLM "松尾研 LLM講座2 2026" (Matsuo Lab, Universidad de Tokio). Se trata de un modelo de 852.985.920 parámetros (aproximadamente 0,85 mil millones) orientado a tareas de pregunta-respuesta sobre contexto recuperado, es decir, un modelo pequeño especializado en QA extractiva y generativa sobre documentos en japonés.

El modelo parte del checkpoint oficial de Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`) y aplica un ajuste LoRA con r=32 y alpha=64 que posteriormente se fusiona en los pesos, manteniendo la arquitectura original intacta. El pipeline declarado en Hugging Face es image-text-to-text, heredado de la modalidad multimodal del modelo base, aunque el entrenamiento se centra en texto y QA documental.

Su relevancia es acotada y muy específica: demuestra un flujo completo de SFT con datos japoneses de QA (JaQuAD, JEMHopQA, JSQuAD, NIILC QA y auto-wiki-qa) en un modelo de menos de mil millones de parámetros, con licencia Apache 2.0 y pesos en safetensors. No es un modelo de propósito general ni compite en benchmarks abiertos; es un artefacto de investigación docente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura original de Qwen3.5-0.8B, sin modificaciones; LoRA fusionado) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible en la model card; los datos de entrenamiento son en japones |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del checkpoint base Qwen3.5-0.8B sin alteraciones estructurales. Sobre esa base se aplicó un ajuste LoRA con rango 32, alpha 64, dropout 0,05, tasa de aprendizaje 6e-05, scheduler coseno, weight decay 0,01, una única época y semilla 43, con un peso de pérdida `cid_loss_weight=1.5`. Tras el entrenamiento, el adaptador se fusionó en los pesos del modelo, de modo que la inferencia no requiere cargar adaptadores adicionales.

El conjunto de entrenamiento combina cinco fuentes japonesas: `cl-nagoya/auto-wiki-qa` (revisión fijada), JEMHopQA (solo preguntas de tipo constructivo, excluyendo Yes/No), JSQuAD de JGLUE, NIILC QA (particiones dev y test) y JaQuAD (commit fijado, con filtrado de preguntas Yes/No y de más de 30 caracteres). Todas las muestras se reformatearon mecánicamente para incluir contexto de recuperación procedente de un conjunto de chunks de Wikipedia japonesa distribuido en `bumbuboon/llm-course-final-2026`, usando el modelo de embeddings `cl-nagoya/ruri-v3-310m` para la selección y el contexto (`stage2_mode=B_ruri`, `retrieval_hash=e58d1c3d4ca06034`). No se empleó un LLM para la generación o transformación de datos, solo reglas de cadena y filtros programáticos. Los identificadores de ejecución (`train_run_id=train_sft_v5_20261125_222344`, `data_run_id=sftdata5_20261125_210359`) permiten rastrear la reproducibilidad del pipeline.

## Capacidades

- Generación de texto y respuesta a preguntas en japonés sobre contexto documental recuperado.
- QA extractiva y generativa sobre pasajes de Wikipedia japonesa.
- Manejo de preguntas de tipo constructivo y de múltiples saltos (JEMHopQA), con contexto de varios chunks.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque no se documenta entrenamiento específico de visión.
- Soporte de conversación multi-turno según la etiqueta `conversational` del repositorio.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Respuesta a preguntas sobre documentación interna en japonés: el modelo puede recibir chunks recuperados por un sistema RAG y generar respuestas extractivas, aprovechando que fue entrenado exactamente con ese formato de contexto.
- Asistente de consulta sobre Wikipedia japonesa: adecuado para prototipos de búsqueda semántica donde el contexto se inyecta en el prompt y el modelo sintetiza la respuesta.
- Evaluación de pipelines de recuperación: al ser un modelo pequeño y entrenado sobre chunks concretos, sirve para medir la calidad del retrieval sin el coste de un modelo grande.
- Clasificación y extracción de respuestas en QA de dominio cerrado: útil en tareas de extracción de entidades o respuestas cortas a partir de pasajes.
- Prototipado académico y docencia: su tamaño (0,85B) permite ejecutarlo en hardware modesto para experimentos de SFT y evaluación de QA en japonés.
- Generación de pares pregunta-respuesta para aumento de datos: puede emplearse para sintetizar QA sobre nuevos documentos japoneses en un pipeline de destilación.
- Despliegue en entornos con restricciones de memoria: al caber en GPUs de consumo, es viable para demos locales de asistentes documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos (852.985.920 parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en int8: alrededor de 0,9 GB; en int4, alrededor de 0,5 GB (estimaciones teóricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint y requerirían conversión a GGUF u otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v5 | 852.985.920 | no disponible | apache-2.0 | SFT en japonés sobre QA documental |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | apache-2.0 | Modelo base sin ajuste; referencia directa |
| Otros SFT de Qwen3.5-0.8B | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos en japonés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Al ser un ajuste de una sola época sobre un modelo de 0,8B, la capacidad de razonamiento complejo y de conocimiento factual es limitada.
- Riesgo de alucinación en preguntas fuera del dominio de los datasets de entrenamiento (Wikipedia japonesa, JaQuAD, JEMHopQA, JSQuAD, NIILC QA).
- La model card no documenta sesgos específicos ni evaluaciones de seguridad.
- Aunque la licencia es Apache 2.0, los datos de entrenamiento tienen licencias CC BY-SA 3.0 y 4.0, lo que puede imponer obligaciones de atribución y compartir-igual si se redistribuyen derivados de esos datos.
- El pipeline declarado (image-text-to-text) puede inducir a error: no hay evidencia de entrenamiento multimodal específico en esta ficha.
- No se documentan formatos cuantizados ni soporte para motores de inferencia distintos de transformers, lo que limita el despliegue en producción.
- El número de descargas (10) y la ausencia de likes indican que es un artefacto de curso sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de chunks: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
