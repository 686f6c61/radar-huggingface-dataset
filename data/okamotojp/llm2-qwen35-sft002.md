# OkamotoJP/llm2-qwen35-sft002

## Resumen

llm2-qwen35-sft002 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-0.8B, desarrollado por OkamotoJP en el contexto del curso "LLM講座2 2026". El modelo está especializado en la generación de respuestas para sistemas de recuperación aumentada (RAG) en japonés, y se ha entrenado mediante LoRA con posterior fusión de los pesos en el modelo base, por lo que conserva la arquitectura original de Qwen3.5-0.8B.

El modelo cuenta con 873.438.784 parámetros totales (aproximadamente 0,87 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para despliegue eficiente. Su propósito es responder preguntas a partir de fragmentos de contexto documental, usando como material de entrenamiento conjuntos de datos japoneses de question answering como JEMHopQA y auto-wiki-qa, junto con fragmentos de Wikipedia en japonés.

Es relevante por su tamaño reducido, licencia Apache-2.0 y enfoque específico en RAG en japonés, lo que lo hace adecuado para prototipos y despliegues con recursos limitados. No obstante, se trata de un modelo de nicho con muy pocas descargas y sin benchmarks publicados, por lo que su evaluación debe hacerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-0.8B, pesos fusionados tras LoRA) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) y aplica un ajuste fino supervisado mediante LoRA con rango r=16 y alpha=32, tasa de aprendizaje 0,0001 y una única época sobre 1.152 ejemplos de entrenamiento. Tras el entrenamiento, los adaptadores se fusionan en los pesos originales, de modo que la estructura del modelo resultante es idéntica a la del base; según la model card, solo se actualizan los pesos de la parte lingüística.

Los datos de entrenamiento provienen de tres fuentes: JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y un conjunto de fragmentos derivados de Wikipedia en japonés (CC BY-SA 4.0), utilizados como contexto en los prompts de entrenamiento. No se menciona el uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del ajuste LoRA. El volumen de datos (1.152 ejemplos) y una sola época sugieren un ajuste ligero orientado a la tarea concreta de generación de respuestas RAG.

## Capacidades

- Generación de texto en japonés orientada a respuestas basadas en contexto documental (RAG).
- Respuesta a preguntas sobre fragmentos de Wikipedia y conjuntos de QA en japonés.
- Capacidad de condicionamiento sobre contexto recuperado (documentos o chunks) incluido en el prompt.
- Herencia de las capacidades generales del modelo base Qwen3.5-0.8B (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al japonés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de respuestas en sistemas RAG en japonés: el modelo está entrenado específicamente para responder a partir de fragmentos de contexto, por lo que encaja como generador final en pipelines de recuperación + generación sobre documentación corporativa o wikis internas.
- Asistente de preguntas y respuestas sobre Wikipedia japonesa: dado su entrenamiento con auto-wiki-qa y chunks de Wikipedia, puede responder consultas factuales citando el contexto recuperado.
- Prototipado rápido de chatbots documentales: su tamaño inferior a mil millones de parámetros permite iterar y desplegar en hardware modesto durante fases de prueba.
- Sistemas de QA sobre bases de conocimiento internas: integrado con un recuperador (por ejemplo, búsqueda vectorial), puede generar respuestas concisas a partir de manuales o políticas internas en japonés.
- Educación y experimentación académica: adecuado para cursos y proyectos de investigación que necesiten un modelo pequeño de código abierto con licencia permisiva para experimentar con técnicas de RAG.
- Evaluación comparativa de pipelines RAG: al ser un modelo de referencia ligero, sirve como línea base para medir mejoras en recuperación o prompting sin incurrir en costes elevados de inferencia.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo y con licencia Apache-2.0, puede ejecutarse en estaciones de trabajo locales para tareas de generación en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 873 millones de parámetros, en fp16 se requieren aproximadamente 1,8 GB solo para los pesos, y en cuantizaciones de 8 o 4 bits el requisito baja a alrededor de 1 GB o 0,5 GB, respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente en fp16.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no lo confirma.
- Opciones de despliegue: no especificadas en la model card; al ser un modelo transformers con safetensors, es compatible con frameworks habituales como transformers, vLLM o llama.cpp (previa conversión a GGUF), aunque no se documenta soporte explícito.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OkamotoJP/llm2-qwen35-sft002 | 873 M | no disponible | Apache-2.0 | Hugging Face (34 descargas) | Ajuste SFT para RAG en japones |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | Apache-2.0 | Hugging Face | Modelo base generalista multilingue |
| Otros ajustes japoneses de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

La comparación con alternativas de la misma categoría no puede completarse con datos verificables a partir de la información proporcionada; el único punto de referencia sólido es el modelo base Qwen3.5-0.8B, del que hereda arquitectura y licencia.

## Limitaciones y advertencias

- Entrenado únicamente con 1.152 ejemplos y una sola época, lo que limita la generalización y puede provocar sobreajuste a los formatos de los conjuntos de datos usados.
- Especializado en japonés; su rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas no sustentadas en el contexto recuperado, especialmente en preguntas fuera del dominio de entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo; los datos provienen de Wikipedia y conjuntos de QA, con los sesgos inherentes a esas fuentes.
- Licencia Apache-2.0 permite uso comercial, pero los conjuntos de datos de entrenamiento son CC BY-SA 4.0, lo que conviene revisar si se redistribuye el modelo o se derivan obras.
- No se han publicado benchmarks ni evaluaciones independientes; las 34 descargas y 0 likes indican escasa validación por parte de la comunidad.
- La longitud de contexto no está especificada en la información disponible, lo que impide planificar pipelines RAG con chunks largos sin verificarla empíricamente.
- No hay información sobre tool calling, agentes o modo de razonamiento, por lo que no debe asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OkamotoJP/llm2-qwen35-sft002
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
