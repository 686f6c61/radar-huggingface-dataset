# s-ds-hiro/qwen35-08b-matsuoken2-sft-v7

## Resumen

Qwen3.5-0.8B MatsuoKen2 SFT v7 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el contexto del curso de LLM "松尾研 LLM講座2 2026" (Laboratorio Matsuo, edición 2026). Se trata de un modelo derivado de 853 millones de parámetros orientado a tareas de pregunta-respuesta sobre contexto documental en japonés, con capacidad multimodal de entrada imagen-texto según la etiqueta de pipeline de Hugging Face.

El modelo parte de una cadena de ajustes previos: el autor integró sus versiones SFT v4 y v5 mediante TIES-Merging (densidad 0,50) para producir el checkpoint `qwen35-08b-matsuoken2-sft-v4v5-blend`, sobre el que aplicó un LoRA SFT de baja tasa de aprendizaje y posterior fusión de pesos, manteniendo la arquitectura original sin cambios. El entrenamiento emplea exclusivamente datasets públicos de QA en japonés (auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE, NIILC QA, JaQuAD) enriquecidos con contexto de recuperación procedente de fragmentos de Wikipedia en japonés.

Su relevancia es acotada: se trata de un experimento académico con 11 descargas y sin resultados de benchmarks publicados, útil como referencia para quienes estudian técnicas de SFT con LoRA, fusión de modelos y aumento de datos sintéticos por reglas sobre corpus japoneses. La licencia Apache 2.0 facilita su reutilización, aunque la ausencia de evaluación cuantitativa limita su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), sin cambios respecto al modelo base |
| Parametros totales | 852.985.920 (aproximadamente 0,85 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible oficialmente; el corpus de entrenamiento es japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B original, un transformer denso de aproximadamente 853 millones de parámetros. No se introduce ninguna modificación estructural: el ajuste se realiza mediante LoRA con r=32, lora_alpha=64, dropout=0,05, tasa de aprendizaje 1,5e-05, scheduler coseno, weight_decay 0,01, una época y semilla 42, con un peso de pérdida `cid_loss_weight=1.5`. Tras el entrenamiento, los adaptadores se fusionan en los pesos base. El punto de partida no es el modelo original, sino el checkpoint intermedio `sft-v4v5-blend`, resultado de fusionar dos SFT previos con TIES-Merging.

Los datos de entrenamiento combinan cinco fuentes públicas de QA en japonés: `cl-nagoya/auto-wiki-qa` (con problemas de una y dos preguntas encadenadas por reglas, más problemas comparativos sintéticos `comp_syn`), JEMHopQA (preguntas puente y comparativas no binarias), JSQuAD/JGLUE, NIILC QA y JaQuAD. Cada ejemplo se transforma en un formato de QA con contexto recuperado a partir de fragmentos de Wikipedia en japonés del dataset `bumbuboon/llm-course-final-2026`. La selección de ejemplos es puramente mecánica (k-means sobre embeddings de `cl-nagoya/ruri-v3-310m`, límites por fuente, deduplicación y filtros de longitud), sin intervención de LLM ni de anotación humana adicional. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto y respuesta a preguntas en japonés sobre contexto documental.
- Razonamiento multi-salto limitado: el entrenamiento incluye preguntas puente (`bridge`) y comparativas de JEMHopQA.
- Procesamiento de entrada imagen-texto según la etiqueta de pipeline (`image-text-to-text`), aunque la model card no detalla el uso de datos visuales en el ajuste.
- Formato conversacional (`conversational`), apto para diálogo multi-turno.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido.
- Capacidades multilingües no declaradas; el entrenamiento es exclusivamente en japonés.

## Casos de uso

- **Sistema de QA sobre documentación interna en japonés**: el modelo puede recibir fragmentos de contexto y responder preguntas concretas, aprovechando el formato de entrenamiento con contexto recuperado para tareas de extracción de respuestas.
- **Prototipado de pipelines RAG en japonés**: por su tamaño reducido (menos de 1 GB en precisión completa) y su entrenamiento específico con contexto de recuperación, sirve como componente generador en experimentos de retrieval-augmented generation con corpus japoneses.
- **Investigación académica sobre SFT y fusión de modelos**: reproducible como caso de estudio de LoRA de baja tasa, TIES-Merging y generación de datos sintéticos por reglas sobre datasets públicos.
- **Evaluación de técnicas de aumento de datos**: útil para comparar el efecto de problemas encadenados (`chain`) y comparativos sintéticos (`comp_syn`) frente a QA de un solo salto.
- **Asistente educativo de bajo coste**: al caber en GPUs de consumo, puede desplegarse en entornos docentes para demostrar flujos de ajuste fino y despliegue local.
- **Clasificación y extracción en QA comparativo**: las preguntas de comparación entre entidades entrenadas permiten construir respuestas estructuradas sobre relaciones entre artículos de Wikipedia.
- **Base para nuevos ajustes**: al estar bajo Apache 2.0 y mantener la arquitectura original, puede servir como punto de partida para SFT adicionales sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en FP16 (853 M parámetros), en torno a 0,9 GB en cuantización de 8 bits y 0,5 GB en 4 bits, estimaciones teóricas dado que no se distribuyen pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o L4 para despliegue por lotes.
- Cabe en GPUs de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o más.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para servir el checkpoint; llama.cpp u Ollama requerirían conversión previa a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B MatsuoKen2 SFT v7 | 853 M | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 11 descargas |
| Qwen/Qwen3.5-0.8B (base) | 853 M | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face oficial |
| cl-nagoya/ruri-v3-310m | 310 M | No disponible | Modelo de embeddings, no generativo | No disponible en esta ficha | Hugging Face |

La comparación con alternativas generativas de la misma categoría no está disponible en la información proporcionada, ya que no se documentan modelos de QA japoneses de tamaño similar con benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia cuantitativa de calidad, por lo que no debe asumirse superioridad frente al modelo base sin evaluación propia.
- Entrenamiento exclusivamente en japonés: el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a modelos de 0,85 mil millones de parámetros, especialmente en preguntas que requieran conocimiento factual no presente en el contexto.
- La etiqueta `image-text-to-text` sugiere capacidades multimodales heredadas del base, pero la model card no documenta entrenamiento con datos visuales ni evaluación de las mismas.
- Sesgos potenciales derivados de Wikipedia en japonés y de los datasets de QA utilizados (auto-wiki-qa, JEMHopQA, JSQuAD, NIILC, JaQuAD), no analizados por el autor.
- Longitud de contexto no especificada: no es posible garantizar el manejo de contextos largos en producción.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos derivados y los datasets CC BY-SA subyacentes deben revisarse si se redistribuye el modelo o sus derivados.
- Modelo de nicho académico con 11 descargas y sin mantenimiento documentado; no se recomienda para producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint de continuación: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4v5-blend
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE/JSQuAD: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
