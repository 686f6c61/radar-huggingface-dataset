# Shan072/Llama-TD-8B

## Resumen

Llama-TD-8B es un adaptador LoRA (PEFT) publicado por el usuario Shan072 sobre el modelo base `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, es decir, una versión cuantizada en 4 bits de Meta Llama 3.1 8B Instruct. El modelo está especializado en un dominio muy concreto: asistencia de escritura y generación de texto en inglés sobre temáticas de adopción, derechos de los adoptados, adopción forzada, registros sellados, separación familiar e identidad, según se desprende de los tags de la model card.

El repositorio tiene un tamaño de 0,4 GB, coherente con un adaptador LoRA y no con los pesos completos del modelo base, que debe cargarse por separado. Se distribuye bajo licencia Llama 3.1 y con acceso restringido (gated), lo que exige aceptar las condiciones en Hugging Face antes de descargarlo. Su relevancia es limitada fuera de su nicho: se trata de un fine-tuning comunitario de bajo perfil (24 descargas, 0 likes en el momento de la consulta) orientado a un caso de uso editorial y de recuperación aumentada (RAG) muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), adaptado mediante LoRA/PEFT |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara su número de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.1 8B soporta hasta 128K tokens, pero el adaptador no lo especifica) |
| Tipos de cuantizacion | El modelo base referenciado está en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.1 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la librería PEFT sobre `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, una versión de Llama 3.1 8B Instruct cuantizada en 4 bits mediante bitsandbytes y optimizada para entrenamiento con Unsloth. La arquitectura subyacente es la de Llama 3.1: un transformer decoder-only con atención por grupos (GQA) y RoPE, aunque el adaptador no aporta cambios estructurales, solo pesos incrementales de bajo rango.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. El único dato disponible sobre los datos es la referencia a un dataset propio del autor, `Shan072/Llama-Unsealed-library`, que sugiere un corpus temático centrado en narrativas y documentación sobre adopción y derechos de los adoptados. No se documentan innovaciones técnicas destacables más allá del uso de LoRA y Unsloth para reducir el coste de fine-tuning.

## Capacidades

- Generación de texto en inglés con estilo conversacional y de asistencia de escritura.
- Redacción y reescritura de contenido sobre adopción, derechos de los adoptados, adopción forzada, registros sellados, separación familiar e identidad.
- Soporte de recuperación aumentada (RAG), según los tags del repositorio.
- Capacidad de conversación multi-turno heredada del modelo base Instruct.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base, no reforzadas específicamente por el adaptador.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistencia editorial especializada: redacción y revisión de artículos, ensayos o testimonios sobre adopción y derechos de los adoptados, aprovechando el ajuste temático del adaptador sobre el modelo base.
- Chatbot de apoyo informativo: atención a personas adoptadas o familias que buscan orientación sobre registros sellados o procesos de reunificación, con respuestas en inglés y tono conversacional.
- Sistemas RAG documentales: integración en pipelines de recuperación aumentada sobre bibliotecas de documentación legal o testimonial relacionada con adopción, tal como sugiere el tag `rag`.
- Generación de borradores para activismo y divulgación: creación de material de comunicación para organizaciones de derechos de los adoptados.
- Análisis y resumen de testimonios: procesamiento de textos largos sobre historias personales de separación familiar, apoyándose en la ventana de contexto del modelo base.
- Prototipado de asistentes conversacionales de nicho: base para experimentos de fine-tuning adicional o evaluación de adaptadores LoRA en dominios sensibles.
- Educación y formación: generación de material didáctico en inglés sobre identidad y derechos humanos en el contexto de la adopción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el modelo base en 4 bits (bnb-4bit) junto con el adaptador LoRA, se estima un consumo en torno a 6-8 GB de VRAM, aunque no hay mediciones oficiales publicadas.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, A100 o H100 para despliegues con mayor concurrencia; el modelo base en 4 bits cabe en GPUs consumer de gama alta.
- Compatibilidad con GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 o superiores, siempre que se use la versión cuantizada del modelo base.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama requieren fusionar el adaptador con el modelo base o cargarlo mediante PEFT; el adaptador por sí solo no es desplegable sin el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-TD-8B | 8B (base) + LoRA | No disponible (base: hasta 128K) | Fine-tuning temático sobre adopción | Llama 3.1 | Gated en Hugging Face |
| Meta Llama 3.1 8B Instruct | 8B | 128K | Modelo generalista instruct | Llama 3.1 | Público en Hugging Face |
| Mistral 7B Instruct | 7B | 32K | Modelo generalista instruct | Apache 2.0 | Público en Hugging Face |
| Qwen 2.5 7B Instruct | 7B | 128K | Modelo generalista multilingüe | Apache 2.0 | Público en Hugging Face |

Frente a los modelos generalistas, Llama-TD-8B ofrece una especialización temática muy concreta a cambio de perder versatilidad, requiere el modelo base para funcionar y tiene una disponibilidad más restringida (acceso gated). No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un fine-tuning temático sobre un corpus específico, puede reforzar narrativas particulares sobre adopción y presentar sesgos de perspectiva; no se documenta análisis de sesgo.
- Riesgo de alucinación: inherente al modelo base; en un dominio sensible como adopción y derechos humanos, las respuestas deben verificarse con fuentes primarias.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto efectiva del adaptador no está documentada.
- Restricciones de licencia: licencia Llama 3.1, que impone condiciones de uso comercial y de redistribución; además, el acceso es gated y requiere aceptar términos en Hugging Face.
- Caveat para producción: el repositorio contiene solo el adaptador LoRA (0,4 GB), no los pesos completos; es necesario cargar el modelo base `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit` y fusionar o aplicar el adaptador antes de desplegar.
- Perfil de uso muy bajo (24 descargas, 0 likes) y sin benchmarks publicados: no hay evidencia de calidad contrastada.
- Al tratarse de un modelo comunitario sin auditoría, no se recomienda su uso en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/Shan072/Llama-TD-8B
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Dataset referenciado: https://huggingface.co/datasets/Shan072/Llama-Unsealed-library
- Modelo original Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
