# s-ds-hiro/qwen35-08b-matsuoken2-sft-v1-fast

## Resumen

qwen35-08b-matsuoken2-sft-v1-fast es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el marco del curso de LLM "松尾研 LLM講座2 2026" (Laboratorio Matsuo, Universidad de Tokio). El modelo parte de la arquitectura original de Qwen3.5-0.8B y aplica LoRA SFT durante 2 épocas sobre un conjunto de datos de pregunta-respuesta en japonés, fusionando después los adaptadores en los pesos base sin alterar la arquitectura. El pipeline declarado es image-text-to-text, aunque la model card no documenta ninguna capacidad de visión específica más allá de la heredada del modelo base.

El objetivo del ajuste es especializar un modelo pequeño (852.985.920 parámetros, aproximadamente 0,85 mil millones) en tareas de question answering extractivo y generativo sobre contexto documental en japonés, usando datasets públicos como JEMHopQA, NIILC QA, JSQuAD y JaQuAD, junto con fragmentos de Wikipedia japonesa como contexto de recuperación. Es relevante porque demuestra el flujo completo de SFT con LoRA sobre un modelo compacto y con licencia Apache-2.0, lo que permite reproducir el proceso y desplegarlo en hardware de consumo.

El resultado es un modelo de nicho, con solo 28 descargas y sin métricas de benchmarks publicadas en la información disponible, orientado a investigación y experimentación más que a producción general. Su interés principal reside en la receta de entrenamiento y en el uso de datos QA japoneses con licencias compatibles (CC BY-SA), no en un rendimiento competitivo frente a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B), ajustada con LoRA SFT y fusionada |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible (datos de entrenamiento en japones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen/Qwen3.5-0.8B original (revision 2fc06364715b967f1860aea9cf38778875588b17), un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado con LoRA durante 2 épocas, y los adaptadores se fusionaron posteriormente en los pesos del modelo, de modo que la arquitectura final es idéntica a la del modelo base y no requiere cargar adaptadores adicionales.

Los datos de entrenamiento combinan cuatro fuentes de QA en japonés: JEMHopQA (split train, excluyendo CV), NIILC QA (splits dev y test, excluyendo CV), JSQuAD de JGLUE (train-v1.3.json) y JaQuAD (train). Además se empleó el conjunto de fragmentos bumbuboon/llm-course-final-2026, derivado de Wikipedia japonesa, como contexto de recuperación. Las transformaciones aplicadas fueron mecánicas: emparejamiento, reordenación de contexto y filtrado por número de caracteres. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto y respuesta a preguntas en japonés, especialmente en formato extractivo y de respuesta corta sobre contexto documental.
- Question answering con contexto (reading comprehension), gracias al entrenamiento sobre JSQuAD, JaQuAD, JEMHopQA y NIILC QA.
- Manejo de preguntas de múltiples saltos (multi-hop), por la inclusión de JEMHopQA en el conjunto de entrenamiento.
- Capacidad image-text-to-text declarada en el pipeline, aunque no se documentan detalles ni evaluación de visión en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el entrenamiento multi-hop sugiere cierta capacidad, pero no hay evaluación.
- Capacidades multilingües: no documentadas; el entrenamiento es exclusivamente en japonés.
- Capacidades especiales (thinking mode, audio, visión evaluada): no disponible.

## Casos de uso

- Respuesta a preguntas sobre documentación interna en japonés: el modelo puede recibir un fragmento de contexto y una pregunta y devolver una respuesta corta, adecuado por su entrenamiento específico en QA extractivo con JSQuAD y JaQuAD.
- Sistemas de retrieval-augmented generation (RAG) en japonés: al haberse entrenado con fragmentos de Wikipedia como contexto de recuperación, encaja como generador final en pipelines RAG de bajo coste.
- Extracción de respuestas en formularios y bases de conocimiento: su enfoque en QA de respuesta corta lo hace útil para tareas de normalización y extracción de campos a partir de texto japonés.
- Asistente de estudio o tutor de comprensión lectora: puede formular respuestas a preguntas sobre pasajes, aprovechando el entrenamiento en reading comprehension.
- Prototipado e investigación educativa: sirve como caso reproducible de SFT con LoRA sobre un modelo de 0,85B, útil en cursos y experimentos de ajuste fino.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parámetros, puede ejecutarse en GPUs de consumo para demos y pruebas de concepto de QA en japonés.
- Evaluación de pipelines de QA multi-hop: su entrenamiento con JEMHopQA permite usarlo como baseline en experimentos de razonamiento sobre múltiples documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 1,7 GB para pesos, más overhead; viable en GPUs de consumo con 4-6 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,9 GB para pesos; en 4 bits, en torno a 0,5 GB (cuantizaciones no publicadas oficialmente, estimaciones a partir del número de parámetros).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para producción a mayor escala, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con holgura en fp16 y en cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: transformers (formato nativo safetensors); vLLM, llama.cpp, Ollama o TGI requerirían conversión o verificación de compatibilidad con la arquitectura Qwen3.5, no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen35-08b-matsuoken2-sft-v1-fast | 852.985.920 | no disponible | apache-2.0 | SFT en japonés sobre Qwen3.5-0.8B; sin benchmarks publicados |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | apache-2.0 | Modelo base sin ajuste; referencia directa |
| Modelos QA japoneses de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificables en la información proporcionada |

La comparación cuantitativa con alternativas no es posible con los datos disponibles; la referencia más directa es el propio modelo base Qwen3.5-0.8B, del que este modelo hereda arquitectura y licencia.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad; el rendimiento real en QA japonés es desconocido.
- El entrenamiento se limita a japonés y a dominios de QA documental; el comportamiento fuera de ese ámbito (otros idiomas, código, matemáticas) no está evaluado.
- Riesgo de alucinación inherente a un modelo de 0,85B ajustado con SFT; no se documenta alineación adicional (RLHF/DPO) que lo mitigue.
- Sesgos potenciales procedentes de los datasets de origen (Wikipedia japonesa y corpus QA con licencias CC BY-SA), no analizados en la model card.
- La longitud de contexto no está documentada; no debe asumirse la del modelo base sin verificación.
- Aunque la licencia es Apache-2.0, los datasets de entrenamiento tienen licencias CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede imponer obligaciones de atribución y compartir-igual en usos derivados de los datos.
- El pipeline declarado es image-text-to-text, pero no hay evidencia de evaluación de capacidades de visión; no debe asumirse un rendimiento visual fiable.
- Modelo de nicho con 28 descargas y sin mantenimiento documentado; no recomendado como dependencia crítica en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v1-fast
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
