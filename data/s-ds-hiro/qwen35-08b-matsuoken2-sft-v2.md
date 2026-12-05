# s-ds-hiro/qwen35-08b-matsuoken2-sft-v2

## Resumen

Qwen3.5-0.8B Matsuoken2 SFT v2 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el contexto del curso de LLM "Matsuo Lab LLM Course 2" (edición 2026). El modelo parte de la arquitectura original de Qwen3.5 y ha sido entrenado mediante LoRA SFT durante 2 épocas, con posterior fusión de los adaptadores en los pesos base, sin alterar la arquitectura subyacente. Con 852.985.920 parámetros totales, se posiciona como un modelo compacto de la familia Qwen3.5 orientado a tareas de question answering y generación texto-imagen a texto.

El problema que aborda es el ajuste de un modelo pequeño a dominios concretos de QA en japonés, empleando datasets públicos de referencia como JEMHopQA, NIILC, JSQuAD y JaQuAD, combinados con fragmentos de Wikipedia japonesa como contexto de recuperación. El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidades multimodales de entrada (imagen y texto), aunque el ajuste se ha centrado en tareas conversacionales de QA.

Es relevante como ejemplo de fine-tuning reproducible y documentado sobre un modelo Qwen3.5 de menos de mil millones de parámetros, con licencia Apache-2.0 y pesos en safetensors, lo que facilita su despliegue en entornos con recursos limitados. No obstante, la información pública disponible es escasa: no se han publicado benchmarks, idiomas soportados ni detalles sobre hiperparámetros de entrenamiento más allá de las 2 épocas y la estrategia LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, sin modificaciones estructurales tras la fusión LoRA) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (los datasets de entrenamiento son en japonés, pero no se declara cobertura idiomática oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Tamano del repositorio | 3.4 GB |
| Epocas de entrenamiento | 2 |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura original de Qwen3.5-0.8B, un transformer de aproximadamente 853 millones de parámetros. El ajuste se realizó mediante LoRA SFT sobre el modelo base y posteriormente se fusionaron los adaptadores en los pesos, de modo que el checkpoint final mantiene la arquitectura sin cambios y puede cargarse con la librería transformers estándar. No se documentan innovaciones arquitectónicas propias ni modificaciones estructurales.

Los datos de entrenamiento combinan cuatro fuentes de QA en japonés: JEMHopQA (train, excluyendo los conjuntos de validación cruzada), NIILC Question Answering (dev/test, excluyendo CV), JSQuAD de JGLUE (train-v1.3.json) y JaQuAD (train). El contexto de cada ejemplo se construye mediante recuperación sobre un conjunto de fragmentos de Wikipedia japonesa distribuido en el dataset bumbuboon/llm-course-final-2026, con la configuración de recuperación k6_s2_qctx_q_rank10 (hash 93ec7953e2297460). No se especifican el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; solo se indica SFT con 2 épocas.

## Capacidades

- Generación de texto y respuestas conversacionales de question answering, con especial énfasis en japonés por la composición del dataset de entrenamiento.
- Procesamiento de entradas image-text-to-text según el pipeline declarado, heredado del modelo base Qwen3.5-0.8B.
- Respuesta a preguntas con contexto recuperado (retrieval-augmented QA): el entrenamiento usa fragmentos de Wikipedia como contexto, por lo que el modelo está adaptado a ese formato.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles oficialmente; el entrenamiento es en japonés.
- Modo thinking, visión o audio: no disponible en la información proporcionada (el pipeline image-text-to-text sugiere entrada visual, pero no se detalla).

## Casos de uso

- Question answering sobre Wikipedia japonesa: el modelo se ha ajustado con contextos recuperados de fragmentos de Wikipedia, por lo que puede usarse en pipelines RAG (retrieval-augmented generation) que recuperen pasajes y pidan al modelo una respuesta extractiva o generativa en japonés.
- Asistente de consultas documentales en japonés: adecuado para responder preguntas sobre dominios cubiertos por JEMHopQA, NIILC, JSQuAD y JaQuAD, como comprensión lectora y QA de dominio general.
- Prototipado rápido en entornos con recursos limitados: con menos de mil millones de parámetros, cabe en GPUs de consumo y permite iterar en local con transformers antes de escalar a modelos mayores.
- Evaluación de técnicas de fine-tuning LoRA: sirve como caso de referencia reproducible para comparar estrategias de SFT, recuperación de contexto y fusión de adaptadores en modelos pequeños.
- Filtrado y preprocesamiento de corpus QA: puede emplearse para generar respuestas candidatas o resúmenes de pasajes en japonés dentro de pipelines de anotación semiautomática.
- Investigación académica sobre modelos compactos multimodales: al conservar el pipeline image-text-to-text del base, permite experimentar con entradas imagen-texto en un tamaño manejable, aunque sin garantías documentadas de rendimiento en visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,7 GB solo para pesos (852.985.920 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 2 y 4 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB para pesos; en 4 bits, alrededor de 0,5 GB, aunque no se publican checkpoints cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes. Cabe holgadamente en GPUs de consumo.
- Despliegue: compatible con transformers (librería declarada). Para vLLM, llama.cpp, Ollama o TGI no se documenta soporte oficial; al ser un transformer estándar en safetensors, es probable que herramientas compatibles con Qwen3.5 puedan cargarlo, pero no está verificado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| s-ds-hiro/qwen35-08b-matsuoken2-sft-v2 | 852.985.920 | no disponible | Apache-2.0 | Hugging Face (14 descargas) | SFT en japonés sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste específico de QA japonés |
| Otros ajustes de Qwen3.5-0.8B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente al modelo base ni frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre Wikipedia japonesa y datasets de QA académicos, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo generativo de este tamaño; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el ajuste se centra en japonés; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias CC BY-SA 4.0 y CC BY-SA 3.0, lo que puede imponer obligaciones de atribución o compartición derivada sobre los datos; conviene revisar la compatibilidad antes de un uso comercial.
- Caveats para producción: solo 14 descargas y 0 likes, sin benchmarks ni validación externa; el modelo parece ser un artefacto de curso académico, no un modelo listo para producción.
- No se documentan cuantizaciones oficiales ni soporte verificado en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de fragmentos: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
