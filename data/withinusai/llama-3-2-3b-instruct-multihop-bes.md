# WithinUsAI/Llama-3.2-3B-Instruct-multihop-BES

## Resumen

Llama-3.2-3B-Instruct-multihop-BES es un ajuste fino del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario WithinUsAI en Hugging Face. El modelo está especializado en respuesta a preguntas de múltiples saltos (multi-hop QA) mediante recuperación aumentada, es decir, resolver preguntas que requieren encadenar varios hechos recuperados de distintas fuentes documentales. El ajuste se ha realizado sobre el subconjunto de 3 a 4 saltos del conjunto de datos MuSiQue, con aproximadamente 5.500 ejemplos, y utiliza una técnica denominada Bidirectional Evolutionary Search (BES), descrita en el artículo arXiv 2605.28814.

Arquitectura transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros totales según los pesos en safetensors. El modelo base es instruction-tuned, por lo que hereda la ventana de contexto de 128.000 tokens de Llama 3.2 3B Instruct, aunque la model card no detalla cambios en la longitud de contexto durante el ajuste. El pipeline de recuperación empleado en el entrenamiento combina el modelo de embeddings E5 con un índice FAISS sobre el corpus wiki-18.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado explícitamente al estudio del razonamiento multi-hop y del post-entrenamiento. El propio autor indica que no está pensado para diálogo general ni para producción, lo que condiciona cualquier evaluación de uso práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino supervisado del modelo instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors en precisión original) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y activación SwiGLU, sin modificaciones arquitectónicas documentadas. El ajuste fino se realiza sobre el subconjunto de 3 a 4 saltos de MuSiQue, un dataset de preguntas multi-hop construido a partir de Wikipedia, con aproximadamente 5.500 ejemplos. La recuperación durante el entrenamiento emplea embeddings E5 indexados con FAISS sobre el corpus wiki-18, de modo que el modelo aprende a operar como agente de QA con recuperación iterativa.

La innovación declarada es Bidirectional Evolutionary Search (BES), una estrategia de búsqueda evolutiva bidireccional descrita en el artículo arXiv 2605.28814. La model card no especifica el número de tokens de entrenamiento, la composición exacta del dataset más allá de MuSiQue, ni si se aplicaron etapas de RLHF o DPO adicionales sobre el ajuste supervisado. Tampoco se documentan técnicas de decodificación especulativa ni variantes de atención lineal. El tag llama3.1 en el repositorio parece un residuo de la nomenclatura del autor y no refleja el modelo base real, que es Llama 3.2.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo instruct base.
- Respuesta a preguntas multi-hop con recuperación: el modelo está entrenado para encadenar evidencia de 3 a 4 documentos y producir una respuesta final.
- Razonamiento multi-paso sobre contexto recuperado, orientado a pipelines de RAG con recuperador externo (E5 + FAISS).
- Soporte de instrucciones y formato conversacional propio de Llama 3.2 Instruct.
- Capacidades multilingües: limitadas al inglés según la model card; no se declara soporte de otros idiomas.
- Tool calling y function calling: no documentado en la model card; el modelo base lo soporta de forma nativa, pero el ajuste fino no lo menciona.
- Capacidades de agente autónomo: parcialmente implícitas por el diseño como agente de QA con recuperación, aunque sin documentación de protocolos de herramientas.
- Sin soporte de visión, audio ni modo de razonamiento extendido documentado.

## Casos de uso

- Investigación en razonamiento multi-hop: el modelo sirve como punto de partida reproducible para experimentos sobre BES y post-entrenamiento, dado que el autor publica el artefacto junto al artículo. Es adecuado porque el ajuste está acotado al subconjunto 3-4 saltos de MuSiQue, lo que facilita comparaciones controladas.
- Evaluación de pipelines RAG: se puede integrar como generador final en un sistema con recuperador E5 + FAISS sobre wiki-18, reproduciendo la configuración de entrenamiento y midiendo la calidad de la respuesta encadenada.
- Baseline para ajustes finos especializados: al ser un modelo de 3.600 millones de parámetros, cabe en una GPU de 24 GB en precisión bf16 y sirve como referencia de bajo coste frente a variantes de 8B como Xkev/Llama-3.1-8B-Instruct-multihop-BES.
- Estudio de degradación por cuantización: al publicarse solo en safetensors, permite generar versiones GGUF o AWQ y medir la pérdida de exactitud en tareas multi-hop, un fenómeno poco documentado en modelos pequeños.
- Docencia y demostraciones de QA multi-hop: el tamaño reducido permite desplegarlo en un portátil con GPU consumer para sesiones prácticas sobre recuperación y encadenamiento de evidencia.
- Análisis de sesgos en QA sobre Wikipedia: al entrenarse sobre MuSiQue y wiki-18, es un sujeto de estudio para medir cómo el corpus de recuperación condiciona las respuestas en preguntas que requieren sintetizar fuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de exactitud, F1, EM ni comparaciones numéricas con otros modelos, y el artículo referenciado (arXiv 2605.28814) no se ha podido verificar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB para los pesos (tamaño del repositorio), más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB, aunque estas cuantizaciones no están publicadas en el repositorio y habría que generarlas.
- GPU recomendadas: A100 40 GB u H100 para despliegue con contexto largo y concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas; RTX 4060 Ti 16 GB o RTX 4070 12 GB para bf16 con contexto recortado.
- Cabe en GPU consumer: sí, en cualquier GPU con 12 GB o más en bf16, y en GPUs de 8 GB con cuantización de 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WithinUsAI/Llama-3.2-3B-Instruct-multihop-BES | 3,6B | no disponible (base: 128k) | QA multi-hop con BES sobre MuSiQue | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Instruct general | llama3.2 | Hugging Face, ampliamente usado |
| Xkev/Llama-3.1-8B-Instruct-multihop-BES | 8B | no disponible (base: 128k) | QA multi-hop con BES, variante 8B del mismo autor | llama3.1 | Hugging Face |
| Modelos QA multi-hop de referencia (p. ej. ajustes sobre HotpotQA) | variable | variable | QA multi-hop | variable | no disponible |

La comparación directa con alternativas de la misma categoría es limitada porque no se han publicado métricas de rendimiento para este modelo ni para la variante de 8B en la información disponible. La diferencia principal frente al modelo base es la especialización en MuSiQue 3-4 saltos; frente a la variante de 8B, el menor tamaño y el menor coste de despliegue, a costa de capacidad de razonamiento.

## Limitaciones y advertencias

- Uso restringido por el autor: la model card indica explícitamente que no está pensado para diálogo general ni para producción, solo para investigación en razonamiento multi-hop y post-entrenamiento.
- Idiomas: solo inglés declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: al ser un modelo de 3,6B ajustado sobre un dataset acotado, la probabilidad de generar evidencia inexistente o encadenar hechos incorrectos es alta, especialmente fuera del dominio de MuSiQue.
- Dependencia del recuperador: el rendimiento está ligado a la configuración E5 + FAISS sobre wiki-18; con otro recuperador o corpus, el comportamiento puede degradarse sin aviso.
- Sesgos: no documentados por el autor; al entrenarse sobre Wikipedia y MuSiQue, hereda los sesgos de cobertura y representación de esas fuentes.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso comercial y obligaciones de atribución; los pesos derivados siguen sujetos a la licencia de Meta.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin validación externa ni issues reportados; no hay garantía de reproducibilidad de los resultados del artículo.
- Contexto: aunque el modelo base soporta 128k tokens, la model card no confirma que el ajuste fino preserve esa ventana ni que el entrenamiento haya usado secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WithinUsAI/Llama-3.2-3B-Instruct-multihop-BES
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 8B del mismo autor: https://huggingface.co/Xkev/Llama-3.1-8B-Instruct-multihop-BES
- Dataset MuSiQue: https://huggingface.co/datasets/bdsaglam/musique
- Artículo BES: https://arxiv.org/abs/2605.28814
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
