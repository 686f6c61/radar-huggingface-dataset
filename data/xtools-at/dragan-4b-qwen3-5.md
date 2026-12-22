# xtools-at/Dragan-4B-Qwen3.5

## Resumen

Dragan 4B es un ajuste fino supervisado (SFT) orientado al croata, desarrollado por xtools-at sobre el modelo base `xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`, que a su vez se apoya en la arquitectura Qwen3.5-4B. El modelo cuenta con 4.659.865.088 parámetros y un pipeline declarado de image-text-to-text, aunque su enfoque principal es el razonamiento, la generación de código y el uso de herramientas en croata estándar.

El problema que aborda es concreto: los modelos Qwen ya conocen algo de croata, pero tienden a producir calcos rígidos del inglés, errores en el orden de clíticos, derivas hacia vocabulario ekaviano/serbio y una caída de calidad cuando se les pide razonar en croata. Dragan se entrena con trazas de razonamiento en croata (etiquetas think) para que el modelo piense y converse de forma nativa en croata estándar, manteniendo las capacidades de razonamiento y código heredadas del modelo base.

Se trata de una pre-release experimental bajo evaluación interna, con 0 descargas y 0 likes en el Hub en el momento de la consulta, y con una licencia genérica "other" que conviene revisar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5-4B (según modelo base) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_seq_len de entrenamiento: 8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hr, en, zh, es, ru, ja |
| Licencia | other |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 9.3 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-4B a través de la fusión SLERP `Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic`. El ajuste se realizó mediante LoRA SFT en bf16 con enmascarado de pérdida solo en el turno del asistente, con hiperparámetros r=16, alpha=32, learning rate 2e-4, 1.3 épocas y max_seq_len de 8192. La pérdida de entrenamiento fue de 0.699 y la de evaluación de 0.787 sobre un holdout proporcional del 5 %.

El mix de entrenamiento combina 7.500 entradas: 2.100 del dataset sintético propio `Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x` (escritura práctica, lektura, extracción, contexto croata, STEM, RAG, dialectos, decodificación legal/administrativa, tutoría, localización de UI, anti-sycophancy y uso de herramientas agéntico) y subconjuntos de 850 entradas de cuatro datasets de croguana (chat multi-turno, QA basado en Wikipedia, NER y aritmética), más un buffer de replay en inglés de 500 entradas por cada uno de cuatro datasets (DeepSeek-V4, Claude Opus 4.6 y 4.7, y trazas agénticas de Hermes). Las trazas de razonamiento en croata usan etiquetas think y el campo `reasoning_content`.

## Capacidades

- Generación de texto conversacional multi-turno en croata estándar y en los otros cinco idiomas declarados (en, zh, es, ru, ja).
- Razonamiento paso a paso en croata nativo, sin traducción intermedia desde el inglés.
- Generación y depuración de código, con workflows de depuración en terminal y recuperación de fallos.
- Uso de herramientas y function calling, incluyendo búsqueda web multi-paso.
- Flujos agénticos multi-paso con razonamiento encadenado.
- RAG con respuestas fundamentadas y diálogos anti-sycophancy.
- Corrección y lektura de croata: declinaciones, č/ć, ije/je, colocación de clíticos y eliminación de anglicismos rígidos.
- Comprensión de entradas sucias del mundo real: prompts sin diacríticos, dialectos regionales (kajkavski, čakavski) y code-switching Cro-English del ámbito IT.
- Reconocimiento de entidades nombradas y extracción estructurada en croata.
- Razonamiento matemático y cuantitativo paso a paso.
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque la model card no detalla su alcance.

## Casos de uso

- Atención al cliente en croata: el modelo gestiona conversaciones multi-turno con contexto de hasta 8192 tokens de entrenamiento y responde en croata estándar limpio, lo que reduce las quejas por calcos y errores gramaticales.
- Localización de interfaces y documentación: traducción y adaptación de textos de UI al croata con corrección de declinaciones y eliminación de anglicismos, usando el dataset de localización de UI incluido en el entrenamiento.
- Asistente de programación con herramientas: integración en pipelines de CI/CD como agente que ejecuta búsquedas web, depura en terminal y se recupera de fallos, aprovechando los workflows agénticos del mix.
- Corrección y lektura profesional: revisión de textos legales, administrativos y periodísticos en croata, con detección de errores de č/ć, ije/je y colocación de clíticos.
- Extracción estructurada de información: NER y extracción de entidades sobre documentos croatas, útil en backoffice y procesamiento de formularios.
- Tutoría y educación: explicaciones paso a paso de matemáticas y STEM en croata, con trazas de razonamiento visibles para el estudiante.
- Procesamiento de entradas reales de usuario: atención a prompts sin diacríticos o con dialectos regionales, respondiendo siempre en croata estándar, lo que encaja en sistemas de soporte con usuarios diversos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo de pesos, más overhead de activaciones y KV cache; con contexto de 8192 tokens conviene reservar 12-16 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en bf16 con margen.
- Consumer GPU: cabe en RTX 4090 y RTX 3090 en bf16; en GPUs de 8-12 GB sería necesario cuantizar, aunque no se documentan tipos de cuantización disponibles.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para serving; llama.cpp/Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan 4B | 4,66B | no disponible (entrenamiento 8192) | Croata nativo, razonamiento, código, tool use | other | Hugging Face, pre-release experimental |
| Wukong-4B-Qwen3.5 (base) | ~4B | no disponible | Fusión SLERP multi-modelo | no disponible | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | Multilingüe generalista | no disponible | Hugging Face |
| croguana (colección HR) | no disponible | no disponible | SFT croata | varias (Apache-2.0, CC BY-SA 4.0, CC BY 4.0) | Hugging Face |

La ventaja diferencial de Dragan frente al Qwen3.5-4B original es el razonamiento nativo en croata y la corrección lingüística; frente a los datasets de croguana, aporta el ajuste LoRA sobre un modelo fusionado con capacidades de razonamiento y agentes.

## Limitaciones y advertencias

- Es una pre-release experimental bajo evaluación interna; no hay benchmarks publicados que respalden su rendimiento.
- Licencia "other" sin términos detallados en la información disponible: revisar antes de uso comercial.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en conocimiento factual local croata.
- El contexto de entrenamiento es de 8192 tokens; no se documenta la ventana máxima real de inferencia.
- El modelo está etiquetado como uncensored/decensored/heretic, lo que implica que las salvaguardas de contenido pueden ser reducidas.
- El pipeline declarado es image-text-to-text, pero la model card no detalla capacidades de visión, por lo que no deben asumirse.
- Sesgos lingüísticos posibles hacia el croata estándar en perjuicio de variantes dialectales, aunque se entrenó con kajkavski y čakavski como entrada.
- El mix incluye datasets con licencias diversas (Tencent Hy License 1.0, CC BY-SA 4.0, etc.) que pueden afectar a la redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xtools-at/Dragan-4B-Qwen3.5
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Dataset sintético propio: https://huggingface.co/datasets/xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x
- Colección croguana: https://huggingface.co/croguana
- Perfil del autor: https://huggingface.co/xtools-at
