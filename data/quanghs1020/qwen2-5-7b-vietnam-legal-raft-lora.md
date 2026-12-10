# quanghs1020/qwen2.5-7b-vietnam-legal-raft-lora

## Resumen

El modelo `quanghs1020/qwen2.5-7b-vietnam-legal-raft-lora` es un ajuste fino (fine-tuning) del modelo instructivo Qwen2.5-7B, desarrollado por el usuario quanghs1020. Se trata de un LoRA entrenado sobre la versión cuantizada a 4 bits de Qwen2.5-7B-Instruct (`unsloth/Qwen2.5-7B-Instruct-bnb-4bit`) mediante la librería Unsloth, que acelera el entrenamiento aproximadamente el doble respecto a los métodos convencionales. El nombre del repositorio sugiere una especialización en el dominio legal vietnamita, aunque la model card no documenta explícitamente los datos de entrenamiento ni el proceso de ajuste.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con 7.610 millones de parámetros y una ventana de contexto de 32.768 tokens (ampliable a 131.072 mediante RoPE scaling, según las especificaciones del modelo base). El ajuste fino se realizó con TRL sobre el modelo cuantizado, y el resultado se publica en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es limitada: el repositorio no incluye documentación sobre el dataset de entrenamiento, hiperparámetros, métricas de evaluación ni ejemplos de uso. La model card es la plantilla automática de Unsloth, sin ninguna descripción del dominio legal ni del procedimiento de ajuste. Con cero descargas y cero likes en el momento de la consulta, se trata de un experimento personal más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA sobre modelo base cuantizado a 4 bits |
| Parámetros totales | 7.610 millones (heredados del modelo base Qwen2.5-7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base; ampliable a 131.072 con RoPE scaling, no verificado en este ajuste) |
| Tipos de cuantización | El modelo base se entrenó en formato bnb-4bit; el repo publicado contiene safetensors (no se especifica la precisión de los pesos publicados) |
| Idiomas soportados | La model card declara `en`; el nombre del repositorio sugiere vietnamita, pero no se documenta |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0.2 GB |
| Librería | transformers |
| Modelo base | unsloth/Qwen2.5-7B-Instruct-bnb-4bit |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El ajuste fino se realizó mediante LoRA (Low-Rank Adaptation) sobre la versión cuantizada a 4 bits del modelo base, utilizando la librería Unsloth, que aplica kernels optimizados para reducir el uso de memoria y acelerar el entrenamiento. La librería TRL aparece en las etiquetas, lo que indica el uso de su pipeline de entrenamiento supervisado (SFT).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. El nombre del repositorio menciona "vietnam-legal-raft", lo que sugiere un dataset de instrucciones legales vietnamitas posiblemente generado o filtrado con la técnica RAFT (Retrieval-Augmented Fine-Tuning), pero esta hipótesis no está confirmada por la documentación. Tampoco se indica si el adaptador LoRA se fusionó con los pesos base o si se publica por separado; el tamaño del repositorio (0.2 GB) es compatible con un adaptador LoRA sin fusionar, no con los pesos completos de un modelo de 7B.

## Capacidades

- Generación de texto y razonamiento general: heredadas del modelo base Qwen2.5-7B-Instruct, que destaca en tareas de comprensión lectora, matemáticas y código.
- Instrucciones multi-turno: el modelo base está ajustado para seguir instrucciones y mantener conversaciones.
- Tool calling y function calling: Qwen2.5-7B-Instruct soporta llamadas a herramientas, aunque no se ha verificado que esta capacidad se preserve tras el ajuste LoRA.
- Capacidades multilingües: el modelo base soporta más de 29 idiomas, incluido el vietnamita; la model card solo declara inglés.
- Dominio legal vietnamita: presumiblemente especializado en este dominio según el nombre del repositorio, pero sin documentación que lo respalde.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Consulta de normativa legal vietnamita: el modelo podría emplearse para responder preguntas sobre legislación de Vietnam si el ajuste fino se realizó con datos legales de ese país, aunque la falta de documentación impide confirmar la calidad y cobertura del dominio.
- Asistencia en redacción de documentos jurídicos: generación de borradores de contratos o escritos legales en vietnamita, siempre con revisión humana dado el riesgo de alucinación en un dominio de alta responsabilidad.
- Clasificación y extracción de información de textos legales: uso del modelo para etiquetar o resumir documentos jurídicos vietnamitas en pipelines de procesamiento documental.
- Prototipado rápido de aplicaciones de IA legal: al ser un adaptador LoRA de pequeño tamaño (0.2 GB), permite experimentar con despliegue ligero sobre el modelo base cuantizado.
- Investigación sobre fine-tuning eficiente: el repositorio sirve como ejemplo de ajuste LoRA con Unsloth sobre Qwen2.5-7B en 4 bits, útil para reproducir pipelines de entrenamiento de bajo coste.
- Evaluación comparativa de adaptadores de dominio: útil para estudiar cómo afecta un ajuste LoRA especializado al rendimiento general del modelo base en tareas fuera del dominio legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo de 7B, los requisitos son los del modelo base. En cuantización 4 bits, aproximadamente 5-6 GB de VRAM; en FP16, en torno a 15-16 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 para cuantización 4 bits; A100 o H100 para FP16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superior con cuantización 4 bits; en RTX 4090 con FP16 y contexto moderado.
- Opciones de despliegue: transformers, vLLM, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), TGI. El adaptador LoRA debe fusionarse o cargarse junto al modelo base.
- Latencia y throughput: no disponibles; dependen del hardware y del backend de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| quanghs1020/qwen2.5-7b-vietnam-legal-raft-lora | 7.610 M | 32.768 | Apache 2.0 | Hugging Face (0 descargas) | Adaptador LoRA sin documentación de entrenamiento |
| Qwen/Qwen2.5-7B-Instruct | 7.610 M | 32.768 (131.072 con RoPE scaling) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base, documentación completa y benchmarks publicados |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 131.072 | Llama 3.1 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor y licencia más restrictiva |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.250 M | 32.768 | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen soporte de tool calling |

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe el dataset, los hiperparámetros, las métricas de evaluación ni el procedimiento de entrenamiento, lo que impide evaluar la calidad del ajuste.
- Riesgo elevado de alucinación en el dominio legal: un modelo ajustado con datos no verificados puede generar referencias normativas falsas o desactualizadas, con consecuencias graves en un contexto jurídico.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible identificar sesgos de género, regionales o políticos en el ajuste.
- Idiomas no confirmados: la model card declara solo inglés, aunque el nombre sugiere vietnamita; el rendimiento en otros idiomas no está verificado.
- Capacidades del modelo base posiblemente degradadas: el ajuste LoRA puede haber reducido el rendimiento en tareas generales (código, matemáticas) en favor del dominio legal, sin que se hayan publicado evaluaciones.
- Estado del adaptador incierto: no se especifica si el LoRA está fusionado con los pesos base o si requiere cargarse por separado, lo que complica el despliegue directo.
- Sin soporte de la comunidad: cero descargas y cero likes indican que el modelo no ha sido validado por terceros.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre la calidad y legalidad de las salidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quanghs1020/qwen2.5-7b-vietnam-legal-raft-lora
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
