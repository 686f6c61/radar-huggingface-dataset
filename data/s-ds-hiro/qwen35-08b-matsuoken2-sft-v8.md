# s-ds-hiro/qwen35-08b-matsuoken2-sft-v8

## Resumen

Qwen3.5-0.8B Matsuo-ken 2 SFT v8 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el contexto del curso de LLM "Matsuo-ken LLM Koza 2" (2026). Se trata de un modelo multimodal de tipo image-text-to-text con 852.985.920 parámetros (aproximadamente 0,85 mil millones), entrenado mediante LoRA sobre el modelo base y posteriormente fusionado, conservando la arquitectura original sin modificaciones.

El modelo está especializado en tareas de question answering (QA) en japonés, particularmente en escenarios de QA con contexto recuperado (retrieval-augmented QA), QA multi-salto y comparaciones. El entrenamiento utiliza datasets públicos de QA japoneses como auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE, NIILC QA y JaQuAD, junto con fragmentos de Wikipedia japonesa distribuidos como contexto de recuperación.

Su relevancia radica en ser un ejemplo de ajuste fino eficiente sobre un modelo pequeño (sub-1000M) para dominios específicos de QA japonés, con licencia Apache 2.0 que permite uso comercial. El modelo mantiene las capacidades multimodales del base Qwen3.5-0.8B mientras se especializa en responder preguntas basadas en contexto documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (entrenado principalmente con datos en japones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17), un transformer multimodal de tipo image-text-to-text con aproximadamente 853M de parámetros. El ajuste se realizó mediante LoRA con r=32, lora_alpha=64, dropout=0.05, learning_rate=5e-05, scheduler cosine, weight_decay=0.01, 2 épocas, seed=43 y NEFTune con alpha=5.0. Los adaptadores LoRA se fusionaron posteriormente en los pesos base, sin cambios arquitectónicos.

El entrenamiento utilizó SFT sobre datasets públicos de QA en japonés: auto-wiki-qa (preguntas de un artículo, cadenas de razonamiento y comparaciones), JEMHopQA (preguntas bridge y comparaciones no Sí/No), JSQuAD/JGLUE, NIILC QA y JaQuAD, todos ellos transformados mecánicamente a un formato de QA con contexto de recuperación usando fragmentos de Wikipedia japonesa del dataset bumbuboon/llm-course-final-2026. Se aplicaron pesos específicos de pérdida (cid_loss_weight=1.5, ans_boundary_weight=1.5) para reforzar los límites de respuesta, y repetición de filas diferenciada por tipo de dato (rank2_repeat=2, jemhop_repeat=2, chain_repeat=1, comp_syn_repeat=1). No se menciona uso de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas en japonés, especialmente en formato QA con contexto documental recuperado.
- Razonamiento multi-salto (bridge questions) y comparación de atributos entre entidades.
- Procesamiento multimodal image-text-to-text heredado del base Qwen3.5-0.8B (visión e imagen).
- Soporte de conversación multi-turno (tag conversational).
- Capacidad de responder preguntas basadas en fragmentos de Wikipedia japonesa proporcionados como contexto.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en japonés.

## Casos de uso

- QA sobre documentación interna en japonés: el modelo puede recibir fragmentos de documentos recuperados por un sistema RAG y generar respuestas concisas, aprovechando su entrenamiento específico con contexto de recuperación de Wikipedia japonesa.
- Sistemas de preguntas y respuestas multi-salto: adecuado para preguntas que requieren combinar información de varias entidades o artículos (entrenado con JEMHopQA bridge questions).
- Comparación de entidades: puede comparar atributos entre dos entidades a partir de contexto documental, gracias al entrenamiento con preguntas de comparación de auto-wiki-qa y JEMHopQA.
- Asistente de lectura de documentos con imágenes: al conservar la capacidad image-text-to-text del base, puede procesar capturas o páginas escaneadas junto con texto para responder preguntas.
- Prototipado rápido y experimentación educativa: su tamaño reducido (~853M) permite desplegarlo en hardware modesto para pruebas de pipelines RAG en japonés.
- Filtrado y validación de datasets QA: puede usarse como modelo de referencia para generar o verificar respuestas en la construcción de datasets de QA japoneses.
- Chatbot de dominio acotado en japonés: para atención al cliente o soporte interno donde las respuestas se basen en una base documental controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7 GB para los pesos (853M parámetros × 2 bytes), más overhead de activaciones y contexto; en la práctica, entre 2 y 4 GB según longitud de contexto y batch.
- En cuantización de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits: alrededor de 0,5 GB (aunque no se publican cuantizaciones oficiales).
- GPU recomendadas: cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4060, RTX 4090; también en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en precisión completa; en cuantización, en GPUs con 2 GB o más.
- Opciones de despliegue: transformers (librería indicada en la model card); compatible con endpoints (tag endpoints_compatible). Para GGUF/llama.cpp/Ollama sería necesario convertir los pesos, ya que no se publican versiones GGUF. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v8 | ~853M | no disponible | apache-2.0 | QA japonés con contexto (SFT LoRA) | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~853M | no disponible | apache-2.0 | Modelo multimodal generalista | Hugging Face |
| Modelos QA japoneses pequeños (p. ej., variantes de llm-jp) | variable | variable | variable | QA en japonés | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el modelo base Qwen3.5-0.8B es la referencia directa más relevante, del cual este modelo hereda arquitectura y capacidades multimodales mientras se especializa en QA japonés con contexto.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos de QA en japonés; su rendimiento en otros idiomas o tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación inherente a modelos pequeños (~853M), especialmente cuando el contexto recuperado es insuficiente o irrelevante.
- No se documentan evaluaciones de sesgo; al derivar de Qwen3.5-0.8B y de datasets de Wikipedia, puede heredar sesgos de esas fuentes.
- La longitud de contexto no está documentada; no se debe asumir un contexto largo sin verificación empírica.
- Aunque la licencia es Apache 2.0 (permite uso comercial), los datasets de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0), lo que puede imponer obligaciones de atribución y compartir-igual sobre datos derivados; conviene revisar la procedencia antes de uso comercial.
- El modelo tiene pocas descargas (62) y ningún "like", lo que sugiere escasa validación por la comunidad; no hay benchmarks publicados que respalden su calidad.
- Es un modelo de curso académico (Matsuo-ken LLM Koza 2, 2026); no está pensado como producto listo para producción sin evaluación adicional.
- No se publican cuantizaciones GGUF ni versiones optimizadas para llama.cpp/Ollama, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v8
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de fragmentos Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
