# Sec365/sec365-textil-1.5b

## Resumen
Sec365 Textil 1.5B es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct desarrollado por Sec365 Tecnologia em Cibersegurança Ltda. (Brasil), orientado a tareas de logística textil y gestión de almacén. El modelo se presenta como un asistente especializado que se despliega 100% on-premise dentro del sistema de almacén de Urbano Textil, con el objetivo de responder consultas sobre tejidos, composiciones y vocabulario técnico del sector textil en portugués.

La relevancia del modelo radica en su enfoque de privacidad por diseño: los pesos no contienen datos reales de clientes (pedidos, cantidades, identificadores), sino que la información específica de cada cliente se inyecta en tiempo de ejecución mediante RAG. El modelo se distribuye como pesos fusionados en 16 bits (safetensors) y también en formato GGUF Q8 para Ollama, lo que facilita su despliegue en infraestructura local sin dependencia de APIs externas.

Se trata de un modelo pequeño (1.5B parámetros) basado en la arquitectura Qwen2, con una ventana de contexto declarada de 8192 tokens en la configuración de inferencia recomendada, y entrenado mediante LoRA sobre un dataset sintético de aproximadamente 30.000 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en inferencia recomendada (Ollama num_ctx); entrenamiento con max_seq 2048 |
| Tipos de cuantizacion | 16-bit bf16 (safetensors fusionado); GGUF Q8 (Ollama); entrenamiento en 4-bit |
| Idiomas soportados | Portugués (pt) |
| Licencia | CC-BY-NC-4.0 (uso no comercial con atribución) |
| Formato de pesos | safetensors (2.9 GB, bf16) y GGUF Q8 |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-1.5B-Instruct (Apache-2.0) y se ajusta mediante LoRA con rango r=16, alpha=16 y dropout=0, aplicado sobre las proyecciones q/k/v/o/gate/up/down. El entrenamiento se realizó en cuantización de 4 bits con gradient checkpointing, con una longitud máxima de secuencia de 2048 tokens y semilla 42. Posteriormente, el adaptador LoRA se fusionó en los pesos base en precisión de 16 bits, de modo que la identidad y el conocimiento textil quedan grabados en los pesos y no dependen de un prompt.

El dataset de entrenamiento consta de aproximadamente 30.000 ejemplos sintéticos (`sec365_sft.jsonl`), generados a partir de unas 200 semillas (identidad, reglas, vocabulario y conocimiento curado) y aumentados mediante un modelo local qwen2.5:7b, con anclaje y deduplicación. El vocabulario textil proviene de un Parquet real anonimizado (`vocab_textil.json`), que incluye tipos de tejido y composiciones. El pipeline de datos incluye scripts de extracción de vocabulario, generación de dataset, aumento y pruebas adversariales. El entrenamiento se llevó a cabo en una RTX 3060 de 12 GB en aproximadamente 1-2 horas.

## Capacidades
- Generación de texto conversacional en portugués, orientada a consultas de logística textil y almacén.
- Respuestas sobre vocabulario técnico textil (tipos de tejido, composiciones como 60%PES, etc.).
- Integración con RAG en tiempo de ejecución para incorporar datos específicos de cada cliente sin incluirlos en los pesos.
- Instrucción explícita de responder únicamente con el contexto recuperado y no inventar información.
- Soporte de chat multi-turno mediante plantilla de chat de Qwen2.5.
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles de forma explícita en la información proporcionada.
- Capacidades multilingües: limitadas al portugués según la model card.

## Casos de uso
- Atención al cliente en almacén textil: el modelo puede gestionar conversaciones multi-turno sobre composiciones de tejidos y referencias de producto, apoyándose en RAG para consultar el catálogo real de cada instalación.
- Consulta de fichas técnicas de tejidos: un operario pregunta por el significado de composiciones (por ejemplo, 60%PES) y el modelo responde con el vocabulario textil anonimizado incluido en el ajuste.
- Asistente embebido en el sistema de almacén (WMS): despliegue on-premise con Ollama que responde consultas operativas sin enviar datos a servicios externos, gracias a su diseño sin datos de cliente en los pesos.
- Soporte a logística de inventario: el modelo puede ayudar a interpretar reglas y procedimientos de almacén incluidos en el conocimiento curado durante el entrenamiento.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse 100% on-premise y no contener datos reales de clientes, es adecuado para instalaciones donde no se permite salida de datos a la nube.
- Prototipado de asistentes especializados de bajo coste: su tamaño de 1.5B permite ejecutarlo en GPU de consumo (RTX 3060 12 GB) para pruebas y validación de flujos RAG antes de escalar a modelos mayores.
- Generación de respuestas controladas con temperatura baja (0.3) y top_p 0.9: adecuado para respuestas directas y consistentes en entornos operativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3 GB en bf16 (pesos de 2.9 GB) más overhead de contexto; en GGUF Q8, alrededor de 1.5-2 GB.
- GPU recomendadas: RTX 3060 12 GB (utilizada para el entrenamiento), así como GPUs de consumo con 4 GB o más de VRAM para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4 GB de VRAM en cuantización Q8 o bf16.
- Opciones de despliegue: Ollama (formato GGUF Q8 incluido), Transformers (safetensors), y potencialmente llama.cpp o vLLM aunque no se mencionan explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sec365 Textil 1.5B | 1.5B | 8192 (inferencia) | CC-BY-NC-4.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32K (según Qwen2.5) | Apache-2.0 | Hugging Face |
| Modelos especializados en textil comparables | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen2.5-1.5B-Instruct ofrece una licencia permisiva (Apache-2.0) y una ventana de contexto mayor, mientras que Sec365 Textil 1.5B restringe el uso a no comercial (CC-BY-NC-4.0) pero incorpora conocimiento especializado en textil y logística en portugués. No se dispone de datos de benchmarks comparativos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo está instruido para usar solo el contexto recuperado y no inventar, pero no se han publicado evaluaciones cuantitativas de fidelidad.
- Limitaciones de contexto o idioma: entrenado con max_seq 2048; la ventana de 8192 en inferencia puede exceder la longitud vista durante el entrenamiento. El idioma soportado es únicamente portugués.
- Restricciones de licencia: CC-BY-NC-4.0 prohíbe el uso comercial sin licenciamiento separado; los componentes upstream (Qwen, Llama) mantienen sus licencias originales.
- Caveats para producción: el dataset es sintético (~30k ejemplos generados con un modelo local), lo que puede limitar la cobertura de casos reales; no se han publicado benchmarks ni pruebas de robustez más allá de las pruebas adversariales mencionadas en el pipeline.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos o VRAM a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/Sec365/sec365-textil-1.5b
- DOI: https://doi.org/10.57967/hf/12703
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- ORCID autores: https://orcid.org/0000-0002-4542-3926, https://orcid.org/0000-0002-7068-8889, https://orcid.org/0009-0006-6665-536X, https://orcid.org/0009-0002-4479-1337, https://orcid.org/0009-0007-7839-0749, https://orcid.org/0009-0004-4840-0932, https://orcid.org/0009-0002-9263-4299, https://orcid.org/0009-0003-2352-5942, https://orcid.org/0009-0008-9204-9122
