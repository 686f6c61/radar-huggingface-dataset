# shawaiz359/safebite-qwen2.5-3b-instruct-gguf

## Resumen

safebite-qwen2.5-3b-instruct-gguf es un ajuste fino por dominio del modelo Qwen2.5-3B-Instruct de Alibaba, publicado por el usuario shawaiz359. El modelo está especializado en responder consultas sobre metales pesados en alimentos mediante generación aumentada por recuperación (RAG), con un formato de respuesta que obliga a citar las fuentes recuperadas con marcadores del tipo [SRC:...]. Se distribuye principalmente como cuantización GGUF Q4_K_M, lo que lo hace desplegable en hardware modesto.

El entrenamiento se realizó con QLoRA sobre un conjunto de datos propio de SafeBite compuesto por 836 ejemplos de entrenamiento y 154 de evaluación con cierre de fuentes (source-closed), usando enmascaramiento de pérdida solo en la respuesta (response-only) y el formato de chat ChatML. El objetivo es reducir la alucinación en un dominio sensible para la salud, forzando que cada afirmación quede anclada a un fragmento de contexto recuperado.

Con 3.085.938.688 parámetros y una licencia Apache 2.0, el modelo es relevante para quienes necesitan un asistente especializado de bajo coste computacional en seguridad alimentaria, capaz de ejecutarse en GPU de consumo y de integrarse en pipelines RAG con citas verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino QLoRA |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-3B-Instruct; no confirmada en la información) |
| Tipos de cuantización | GGUF Q4_K_M (export principal); repo con safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención causal y RoPE, y se ajusta mediante QLoRA sobre un dataset de dominio de SafeBite centrado en metales pesados en alimentos. El conjunto consta de 836 ejemplos de entrenamiento y 154 de evaluación con fuentes cerradas, lo que implica que la evaluación mide la capacidad de responder usando únicamente el contexto recuperado y no conocimiento memorizado.

La innovación principal no está en la arquitectura sino en el procedimiento de ajuste: se aplica enmascaramiento de pérdida solo sobre la respuesta (response-only ChatML loss masking), de modo que el modelo no aprende a reproducir el contexto de entrada, y se exige un anclaje estricto mediante marcadores [SRC:...] en cada respuesta. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en formato ChatML, orientada a preguntas y respuestas sobre seguridad alimentaria y metales pesados.
- Respuestas ancladas a fuentes mediante marcadores [SRC:...], diseñadas para pipelines RAG con verificación de citas.
- Razonamiento sobre contexto recuperado (source-closed): el modelo responde a partir de los fragmentos proporcionados en el prompt.
- Capacidades heredadas de Qwen2.5-3B-Instruct (código, matemáticas, instrucciones generales), aunque el ajuste por dominio puede degradarlas fuera del ámbito de SafeBite.
- Soporte de tool calling y function calling: no confirmado en la información disponible para este ajuste.
- Capacidades de agente multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente RAG de seguridad alimentaria: el modelo recibe fragmentos recuperados de bases de datos regulatorias sobre límites de metales pesados y responde citando cada fuente con [SRC:...], lo que permite auditar la trazabilidad de cada afirmación.
- Verificación de etiquetado y cumplimiento: integrado en una herramienta interna que consulta fichas técnicas de productos y normativa, el modelo genera resúmenes de cumplimiento con referencia explícita a la fuente normativa recuperada.
- Atención al cliente especializada: para consultas de consumidores sobre contaminantes en alimentos, el modelo mantiene conversaciones multi-turno en ChatML y responde solo con base en la documentación corporativa inyectada.
- Generación de informes técnicos internos: a partir de resultados analíticos y textos de referencia recuperados, el modelo redacta borradores de informes con citas verificables, reduciendo el trabajo manual de revisión.
- Filtrado y clasificación de consultas en un pipeline mayor: al ser un modelo de 3B en Q4_K_M, puede desplegarse como primer eslabón que decide si una consulta requiere recuperación documental o puede responderse directamente.
- Despliegue en edge o en entornos con GPU de consumo: su tamaño permite ejecutarlo en una única GPU consumer para demos, prototipos o entornos de laboratorio con requisitos de privacidad.
- Evaluación de sistemas RAG: el conjunto de 154 ejemplos de evaluación con fuentes cerradas sirve como referencia para medir la fidelidad al contexto de otros modelos en el mismo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB para la cuantización Q4_K_M (pesos de aproximadamente 1,9 GB más overhead de contexto y caché KV); en safetensors FP16 serían necesarios unos 6-7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM para GGUF Q4_K_M; en FP16 requiere al menos 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; vLLM o TGI para el formato safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| safebite-qwen2.5-3b-instruct-gguf | 3,09 B | no disponible | RAG de metales pesados en alimentos con citas [SRC:...] | Apache 2.0 | Hugging Face (GGUF y safetensors) |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (modelo base, no confirmado para este ajuste) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Instrucciones generales | Llama 3.2 Community License | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | Instrucciones generales, razonamiento | MIT | Hugging Face |

La comparación directa de rendimiento no es posible porque el autor no publica benchmarks; la ventaja diferencial de este modelo es la especialización y el anclaje estricto a fuentes, no el rendimiento generalista.

## Limitaciones y advertencias

- El ajuste está acotado al dominio de metales pesados en alimentos; fuera de ese ámbito el rendimiento puede degradarse respecto al modelo base.
- Riesgo de alucinación persistente si el contexto recuperado es irrelevante o insuficiente; el anclaje [SRC:...] ayuda a detectarlo pero no lo elimina.
- El dataset de entrenamiento es pequeño (836 ejemplos), lo que limita la cobertura de casos límite y la generalización dentro del propio dominio.
- No se especifican idiomas soportados; no hay garantía de calidad en castellano ni en otros idiomas distintos del usado en el dataset.
- La longitud de contexto efectiva no está documentada para este ajuste.
- Aunque la licencia es Apache 2.0, el uso en producción sanitaria o regulatoria requiere validación humana: el modelo no sustituye la evaluación de un experto en seguridad alimentaria.
- El repositorio tiene 411 descargas y 0 likes, sin señales de validación por parte de la comunidad; conviene tratar los resultados con cautela.
- No se documentan sesgos específicos ni procesos de alineación adicionales más allá del ajuste QLoRA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shawaiz359/safebite-qwen2.5-3b-instruct-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct
- DOI asociado: https://doi.org/10.57967/hf/12025
