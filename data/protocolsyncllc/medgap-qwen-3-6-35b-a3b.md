# protocolsyncllc/medgap-qwen-3.6-35b-a3b

## Resumen

MedGap Qwen 3.6 35B A3B es un ajuste fino (fine-tune) publicado por el usuario protocolsyncllc bajo el identificador `protocolsyncllc/medgap-qwen-3.6-35b-a3b`. A pesar del nombre comercial, la model card y los metadatos de Hugging Face indican que el modelo base real es `google/gemma-4-26B-A4B-it`, un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token. El ajuste se ha realizado sobre un corpus de cartas de advertencia de la FDA (Food and Drug Administration) relativas a dispositivos médicos.

El objetivo del modelo es especializar un LLM generalista en el dominio regulatorio sanitario estadounidense, de modo que pueda generar, resumir y razonar sobre documentos de cumplimiento normativo de dispositivos médicos. El entrenamiento se llevó a cabo con la librería Unsloth mediante LoRA durante una sola época, con un learning rate de 2e-4, sobre tres GPU NVIDIA GeForce RTX 5060 Ti. El repositorio ocupa 109,1 GB e incluye pesos en safetensors y una cuantización GGUF q8_0.

La relevancia actual del modelo radica en su nicho: la mayoría de los LLM open source no están especializados en texto regulatorio sanitario, y las cartas de advertencia de la FDA son documentos con estructura y terminología muy específicas. No obstante, conviene señalar que existe una discrepancia notable entre el nombre del modelo (que alude a Qwen y a 35B-A3B) y el modelo base declarado (Gemma 4 26B-A4B), lo que debe tenerse en cuenta al evaluarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basada en google/gemma-4-26B-A4B-it |
| Parámetros totales | 25.805.936.206 (≈25,8 mil millones) |
| Parámetros activos | ≈4 mil millones (según el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF q8_0 disponible; safetensors en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `google/gemma-4-26B-A4B-it`, un transformer con capas de mezcla de expertos (MoE) en las que se activan aproximadamente 4.000 millones de parámetros por token de un total de unos 25.800 millones. Esta configuración busca un equilibrio entre capacidad y coste de inferencia, ya que el cómputo por token se aproxima al de un modelo denso de 4B pese a disponer de la capacidad de representación de un modelo mucho mayor.

El ajuste fino se realizó con Unsloth mediante LoRA (Low-Rank Adaptation) durante una única época, con un learning rate de 2e-4, sobre el dataset `protocolsyncllc/fda-warning-letters` (archivo `medical-devices.jsonl`). El entrenamiento se ejecutó en tres GPU NVIDIA GeForce RTX 5060 Ti. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO posteriores. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Generación de texto en inglés orientada a documentación regulatoria de dispositivos médicos.
- Resumen y análisis de cartas de advertencia de la FDA.
- Razonamiento sobre cumplimiento normativo sanitario estadounidense.
- Conversación multi-turno (pipeline `text-generation` con tag `conversational`).
- Capacidad potencial de generación de código y matemáticas heredada del modelo base (no verificada específicamente en este fine-tune).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este fine-tune.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Revisión de cumplimiento regulatorio: el modelo puede analizar borradores de documentación de dispositivos médicos y señalar posibles incumplimientos comparándolos con el lenguaje típico de las cartas de advertencia de la FDA, gracias a su especialización en ese corpus.
- Asistencia legal interna: equipos de asuntos regulatorios pueden usar el modelo para resumir cartas de advertencia recibidas y extraer las observaciones clave, agilizando la respuesta corporativa.
- Formación de personal: generación de material didáctico y casos prácticos basados en infracciones reales documentadas por la FDA para entrenar a equipos de calidad y regulatory affairs.
- Redacción de respuestas a la FDA: borrador inicial de respuestas formales a observaciones regulatorias, que luego un especialista humano revisa y completa.
- Auditoría de documentación técnica: el modelo puede contrastar manuales, etiquetado e informes de vigilancia post-comercialización con los requisitos que la FDA suele exigir en sus cartas.
- Investigación académica en regulación sanitaria: análisis a escala de patrones en cartas de advertencia para estudiar tendencias regulatorias por tipo de dispositivo o tipo de infracción.
- Extracción de información estructurada: procesamiento de lotes de cartas para poblar bases de datos de incidencias regulatorias, aprovechando la ventana de contexto del modelo base (longitud no confirmada para este fine-tune).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (safetensors, ~25,8B parámetros): aproximadamente 52 GB en FP16, más overhead de contexto y caché KV.
- VRAM estimada con cuantización GGUF q8_0: en torno a 27-28 GB, según el tamaño del archivo publicado.
- GPU recomendadas: para FP16, una A100 80 GB o H100 80 GB; para q8_0, una RTX 6000 Ada (48 GB) o A6000 (48 GB) resultan suficientes.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en q8_0; sería necesario recurrir a cuantizaciones más agresivas (q4_K_M, q5_K_M) no publicadas en el repositorio, o a offloading parcial a CPU.
- Opciones de despliegue: llama.cpp u Ollama para el GGUF q8_0; vLLM o TGI para los pesos safetensors en servidores con GPU de 80 GB; Unsloth para reentrenamiento o ajustes adicionales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGap Qwen 3.6 35B A3B (este modelo) | ~25,8B totales / ~4B activos | no disponible | Cartas FDA, dispositivos médicos | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (base) | ~26B totales / ~4B activos | no disponible | Generalista | Apache 2.0 (según metadatos) | Hugging Face |
| Modelos médicos open source comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre benchmarks que permita una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Discrepancia de nomenclatura: el nombre del modelo alude a "Qwen 3.6 35B A3B", pero el modelo base declarado y los metadatos apuntan a `google/gemma-4-26B-A4B-it`; conviene verificar la procedencia antes de usarlo en producción.
- Entrenamiento muy ligero: una sola época con LoRA sobre un dataset de dominio estrecho puede provocar sobreajuste al estilo de las cartas de la FDA y degradar capacidades generales del modelo base.
- Riesgo de alucinación: como todo LLM, puede inventar referencias regulatorias, números de carta o requisitos legales; toda salida debe ser revisada por un profesional cualificado.
- No sustituye asesoramiento legal o regulatorio: el uso en decisiones de cumplimiento real conlleva responsabilidad profesional y no debe delegarse en el modelo.
- Idiomas: solo inglés documentado; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: el corpus de cartas de la FDA refleja la perspectiva regulatoria estadounidense y puede contener sesgos propios de ese organismo y de los casos documentados.
- Longitud de contexto no confirmada para este fine-tune; no asumir la del modelo base sin verificación.
- Sin datos de benchmarks ni evaluaciones independientes publicadas; el rendimiento real en tareas de dominio es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales que deben revisarse en su propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/protocolsyncllc/medgap-qwen-3.6-35b-a3b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/protocolsyncllc/fda-warning-letters
- GGUF q8_0: https://huggingface.co/protocolsyncllc/medgap-gemma-4-26b-a4b/blob/main/medgap-gemma-4-26b-a4b_q8_0.gguf
- Librería Unsloth: https://github.com/unslothai/unsloth
