# ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s125

## Resumen

`rlcl-Qwen2.5-1.5B-Instruct-igbo-s125` es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario ronke21 en Hugging Face. El identificador y las etiquetas indican que forma parte de una línea de experimentos denominada "rlcl" (probablemente *Reinforcement Learning / Continual Learning* o *Replay-based Continual Learning*, aunque la expansión exacta no está documentada), orientada al estudio del olvido catastrófico (*forgetting*) al adaptar el modelo al idioma igbo. El sufijo `-s125` sugiere un paso o semilla concreta del procedimiento experimental.

El modelo se distribuye como un checkpoint LoRA fusionado (*lora-merged*) en formato safetensors, con 1.543.714.304 parámetros (aproximadamente 1,54 mil millones), lo que coincide con el tamaño del Qwen2.5-1.5B base. Su relevancia radica en que documenta un caso de adaptación lingüística de bajo coste sobre un modelo conversacional pequeño, útil para investigadores que trabajan en idiomas de bajos recursos como el igbo y en técnicas para mitigar el olvido de capacidades previas durante el ajuste.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, está marcado como acceso restringido (*gated*) y no incluye model card descriptiva, licencia ni lista de idiomas. Toda la información técnica disponible proviene de los metadatos del Hub y del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), según el modelo base Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 (~1,54 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se publican en safetensors (probablemente bf16/fp16), cuantizables a posteriori con herramientas estándar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | No disponibles; el nombre del checkpoint indica adaptación al igbo, pero no hay lista oficial |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers); etiqueta `lora-merged` |
| Tamano del repositorio | 3,1 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Libreria y pipeline | transformers, text-generation; compatible con text-generation-inference y endpoints |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención por grupos de consultas (GQA) y normalización RMSNorm, entrenado originalmente por Alibaba Qwen con datos multilingües y ajustado con instrucciones y preferencias (RLHF/DPO) para uso conversacional. El checkpoint aquí presentado no modifica la arquitectura: se trata de un LoRA fusionado sobre el modelo base, por lo que conserva la misma topología y el mismo número de parámetros.

El procedimiento de ajuste, según las etiquetas del repositorio (`rlcl`, `forgetting`, `igbo`, `s125`), parece consistir en un ciclo de aprendizaje continuo o por refuerzo aplicado a datos en igbo, con el objetivo declarado de estudiar el olvido de capacidades. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la configuración del LoRA (rango, alpha, módulos objetivo) ni sobre si se emplearon técnicas de replay, regularización o destilación. Tampoco hay datos sobre hiperparámetros, duración del entrenamiento o hardware utilizado. Cualquier afirmación adicional sobre el proceso sería especulativa.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base Qwen2.5-1.5B-Instruct (seguimiento de instrucciones, respuestas multi-turno).
- Adaptación al idioma igbo, según indica el nombre del checkpoint; el grado real de competencia en igbo no está cuantificado en la información disponible.
- Razonamiento básico y resolución de problemas sencillos, heredados del modelo base.
- Generación de código y matemáticas elementales, limitada por el tamaño de 1,5 B parámetros del modelo base.
- Soporte de tool calling / function calling heredado de Qwen2.5-1.5B-Instruct (no verificado específicamente tras el ajuste).
- Capacidad de agentes y razonamiento multi-paso limitada por el tamaño del modelo.
- Capacidades multilingües del modelo base (Qwen2.5 cubre decenas de idiomas), potencialmente degradadas tras el ajuste al igbo por olvido catastrófico, que es precisamente el fenómeno que el checkpoint parece estudiar.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como punto de comparación en experimentos que miden la degradación de capacidades del modelo base (por ejemplo, MMLU o HumanEval en inglés) tras el ajuste al igbo, permitiendo evaluar técnicas de mitigación como replay o regularización.
- Adaptación de asistentes conversacionales al igbo: puede emplearse como base para prototipos de chat en igbo en entornos con recursos muy limitados, dado su tamaño de 1,5 B parámetros y su formato compatible con transformers y TGI.
- Evaluación comparativa de checkpoints de la serie `rlcl`: los sufijos `-s125` y similares permiten comparar pasos o semillas del procedimiento de entrenamiento continuo, midiendo la evolución de la pérdida en igbo frente a la retención de capacidades originales.
- Despliegue en entornos de baja VRAM: al ser un modelo de 1,5 B parámetros, puede ejecutarse en GPU de consumo (por ejemplo, RTX 3060 de 12 GB en fp16, o menos con cuantización a 8/4 bits) para servir endpoints de generación de texto con text-generation-inference.
- Generación de texto y resúmenes en igbo para proyectos de preservación lingüística: útil como línea base para pipelines de procesamiento de texto en igbo, siempre que se valide la calidad con hablantes nativos.
- Fine-tuning adicional: al estar en formato safetensors y ser compatible con transformers, puede usarse como punto de partida para ajustes LoRA posteriores en dominios específicos (educación, noticias, salud) en igbo o en otros idiomas de bajos recursos.
- Estudio de metodologías RLCL: el repositorio puede servir como referencia reproducible para quienes investigan métodos de aprendizaje continuo con refuerzo aplicados a modelos de lenguaje pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada con cuantización de 8 bits: alrededor de 1,6 GB de pesos; con 4 bits, aproximadamente 0,8-1 GB de pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090); A100 y H100 son sobredimensionadas para este tamaño y solo se justifican en despliegues por lotes o investigación a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en fp16, y en tarjetas de 4 GB con cuantización a 4 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp/Ollama tras conversión a GGUF, y servidores compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1,5 B en una RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-igbo-s125 | ~1,54 B | No disponible (base: 32.768) | Ajuste LoRA fusionado al igbo, estudio de olvido | No disponible | Gated en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,54 B | 32.768 tokens | Modelo base conversacional multilingüe | Apache 2.0 (según el modelo base) | Público |
| Qwen/Qwen2.5-3B-Instruct | ~3,09 B | 32.768 tokens | Modelo base conversacional de mayor tamaño | Apache 2.0 (según el modelo base) | Público |
| Llama-3.2-1B-Instruct | ~1,24 B | 128.000 tokens | Modelo conversacional multilingüe de Meta | Llama 3.2 Community License | Público con aceptación de términos |

La comparativa se limita a modelos de tamaño similar porque no se dispone de benchmarks del checkpoint `rlcl` ni de otros ajustes comparables al igbo en la información proporcionada. El principal diferencial de este checkpoint es su propósito experimental (medición de olvido) más que su rendimiento absoluto.

## Limitaciones y advertencias

- No hay model card, licencia ni lista de idiomas publicadas; el uso comercial queda en un limbo legal hasta que el autor o el modelo base (Apache 2.0 en Qwen2.5) aclaren los términos aplicables.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la reproducibilidad automatizada.
- Riesgo de olvido catastrófico: el propio nombre del checkpoint (`forgetting`) sugiere que el ajuste al igbo puede haber degradado capacidades del modelo base en inglés, código o matemáticas; no se han publicado evaluaciones que cuantifiquen esta degradación.
- La calidad en igbo no está validada por hablantes nativos ni por benchmarks; el sufijo `-s125` indica un punto intermedio de un proceso experimental, no necesariamente el mejor checkpoint de la serie.
- Riesgo de alucinación inherente a modelos de 1,5 B parámetros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos, contaminación de benchmarks o problemas de privacidad en los datos.
- El contexto máximo real tras el ajuste no está verificado; se asume el del modelo base (32.768 tokens), pero podría haberse reducido durante el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso ni reportes de errores.
- No se recomienda su uso en producción sin una evaluación previa exhaustiva en el dominio objetivo y sin claridad sobre la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-igbo-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentación de Qwen2.5 (blog oficial de Qwen): https://qwenlm.github.io/blog/qwen2.5/
- Repositorio de Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- No se han encontrado papers, blogs, demos ni repositorios adicionales específicos de este checkpoint en la información proporcionada.
