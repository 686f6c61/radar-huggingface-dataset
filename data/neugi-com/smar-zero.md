# neugi-com/smar-zero

## Resumen
SMAR Zero es un modelo de generacion de texto de 8B parametros desarrollado por NeuGI, un laboratorio de IA con sede en Yakarta (Indonesia) fundado en julio de 2025 por Rangga Prayoga Hermawan. El modelo esta disenado como la capa "lenguaje grande" de una pila de IA indonesia local-first: se distribuye como un unico archivo GGUF cuantizado en Q5_K_M de 5,45 GiB, pensado para ejecutarse de forma offline en hardware propio sin cuenta, sin costes por token y sin enviar datos fuera de la organizacion.

Deriva del modelo base `prism-ml/Bonsai-8B-unpacked` y se publica bajo licencia Apache 2.0 en Hugging Face. Su enfoque principal es el razonamiento y la redaccion en bahasa indonesia, con soporte secundario de ingles, y su distribucion usa el ecosistema GGUF/llama.cpp. Se posiciona como un baseline de investigacion publico y reproducible para IA indonesia ejecutada localmente: el autor invita a hacer fork, medir y construir sobre el.

La relevancia actual reside en su propuesta de IA regional privada y auditable: un modelo inspeccionable, con checksum publico del archivo y una pista de publicacion beta con verificaciones internas. No obstante, la informacion disponible sobre benchmarks publicos externos, datos de entrenamiento y arquitectura interna es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de `prism-ml/Bonsai-8B-unpacked`, sin detalles arquitectonicos publicados) |
| Parametros totales | 8.188.548.096 (aproximadamente 8,19B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (5,45 GiB); el repo ocupa 9,3 GB, lo que sugiere mas de un archivo/cuantizacion, no detallado |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | prism-ml/Bonsai-8B-unpacked |
| Checksum SHA-256 (Q5_K_M) | `af00cdc494326775d36aa48c69e453efc58c22347b5aef911bde81b3b4e5347f` |
| Libreria | gguf (compatible con llama.cpp) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
No se han publicado detalles sobre la arquitectura interna del modelo ni sobre el procedimiento de entrenamiento. La model card unicamente indica que el modelo es un derivado de `prism-ml/Bonsai-8B-unpacked`, de tamano aproximado de 8B parametros, y que se distribuye como GGUF cuantizado en Q5_K_M. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de tecnicas como RLHF, DPO o fine-tuning especifico.

Como innovaciones tecnicas destacables, la model card menciona una "identity verification" y una "topic verification" internas, asi como una pista de publicacion beta con checksums publicos y un programa de evaluacion indonesio publico en crecimiento. Sin embargo, no se describen detalles de arquitectura (attention, MoE, SSM, hibridos) ni innovaciones como decodificacion especulativa o attention lineal.

## Capacidades
- Generacion de texto conversacional en bahasa indonesia e ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento y redaccion en indonesio, segun la model card ("Indonesian-first reasoning and drafting").
- Seguimiento de instrucciones y formato estricto, respaldado por la verificacion interna 12/12 en "strict format".
- Potencial soporte de tool use, segun la pista de publicacion beta que menciona mejoras futuras en "instruction following, tool use, and long-form Indonesian drafting" (no se confirma soporte actual de function calling).
- Despliegue offline y local-first sobre hardware propio.
- Compatibilidad con runtimes de llama.cpp (formato GGUF).
- Capacidades multilingues limitadas a indonesio e ingles.
- Cualquier capacidad especial adicional (vision, audio, modo thinking) no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente en bahasa indonesia: el modelo puede gestionar conversaciones multi-turno en indonesio con despliegue local, lo que encaja con organizaciones que no pueden enviar datos de clientes a servidores externos. La longitud de contexto no esta publicada, por lo que la gestion de historiales largos requiere validacion previa.
- Redaccion de documentos internos en indonesia: generacion y borrador de correos, informes y contenido administrativo en bahasa indonesia, ejecutandose en la propia infraestructura de la empresa para cumplir requisitos de privacidad.
- Asistente interno offline: despliegue en entornos con poca o ninguna conectividad, como sucursales o instalaciones aisladas, usando un unico archivo GGUF de 5,45 GiB cargado con llama.cpp.
- Baseline de investigacion para IA indonesia: fork y evaluacion reproducible por parte de la comunidad academica local, aprovechando la licencia Apache 2.0 y el checksum publico del archivo.
- Prototipado de agentes y flujos multi-paso: la verificacion interna de formato estricto (12/12) sugiere que el modelo puede seguir plantillas de salida, util para pipelines estructurados; el soporte real de tool calling debe validarse.
- Educacion y tutoria en indonesio: asistente didactico local para estudiantes, sin costes recurrentes por token y con control total sobre los datos.
- Capa de razonamiento en una pila multimodal: segun la model card, SMAR Zero es el "cerebro" grande de la pila NeuGI, combinable con SWARAI para voz y con SMAR Atom para CPUs modestas.

## Benchmarks y rendimiento
La model card incluye unicamente verificaciones internas de NeuGI (diciembre de 2026), ejecutadas contra el archivo publicado exacto:

| Evaluacion | Resultado |
|---|---|
| Identity verification | 2/2 |
| Founder verification | 8/8 |
| Strict format | 12/12 |
| Topic verification (suite interna) | 17/18 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos externos en la informacion disponible. La propia model card reconoce que la tabla publica de evaluacion en indonesio con baselines externos es un hito pendiente.

## Requisitos de hardware
- VRAM estimada para inferencia con cuantizacion Q5_K_M: aproximadamente 5,45 GiB de peso del archivo, mas overhead de contexto y KV cache. Para un modelo de 8B en Q5, se suele recomendar un margen adicional; una estimacion razonable es entre 6 y 8 GiB de VRAM para contextos moderados (no publicado por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de 8B en Q5_K_M, una RTX 3080/4070/4090 con 10-24 GiB de VRAM es suficiente en principio; GPUs de datacenter como A100 o H100 sobran para este tamano, aunque el autor no las menciona.
- Cabida en consumer GPU: si, con una tarjeta de al menos 8 GiB de VRAM para la cuantizacion Q5_K_M; en Q4 seria aun mas holgado, pero no se confirman otras cuantizaciones en la informacion disponible.
- Opciones de despliegue: cualquier runtime compatible con llama.cpp, dado el formato GGUF; tambien es posible servirlo con Ollama, vLLM (compatibilidad GGUF limitada) u otros segun soporte. El repo esta etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a modelos de tamano comparable (8B). Para referencia estructural, la tabla siguiente senala datos conocidos de la informacion disponible; los valores de terceros no se detallan por no estar en la fuente.

| Modelo | Parametros | Contexto | Licencia | Distribucion |
|---|---|---|---|---|
| SMAR Zero | 8,19B aprox. | no disponible | Apache 2.0 | GGUF (Q5_K_M 5,45 GiB) |
| Bonsai-8B-unpacked (modelo base) | 8B aprox. | no disponible | no disponible en esta ficha | no disponible en esta ficha |
| Alternativas de 8B (p. ej. familias Llama/Mistral/Qwen) | 8B | no disponible | variable | safetensors/GGUF |

La comparativa de rendimiento con modelos similares no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no hay informacion publicada sobre sesgos, aunque el entrenamiento centrado en indonesio e ingles puede limitar el comportamiento en otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasa de alucinacion; como modelo generativo de 8B, debe aplicarse validacion en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica, y los idiomas soportados se limitan a indonesio e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y con las obligaciones de la licencia (incluir aviso de licencia y cambios). No se indican restricciones adicionales.
- Caveats para produccion: las verificaciones reportadas (identity, topic, strict format) son internas de NeuGI y no equivalentes a benchmarks independientes; no hay garantia de calidad objetiva comprobada por terceros. El autor publica un checksum SHA-256 que conviene fijar en el despliegue.
- Modelo en pista beta: la propia model card indica que las evaluaciones publicas en indonesio con baselines externos estan pendientes, por lo que las decisiones de produccion deben basarse en evaluacion propia.
- Soporte de tool calling no confirmado oficialmente; la card solo lo menciona como linea futura.

## Enlaces
- Hugging Face: https://huggingface.co/neugi-com/smar-zero
- Web del autor: https://neugi.com
- Seccion MotherShip: https://www.neugi.com/#mothership
- Listado de modelos NeuGI: https://www.neugi.com/models
- Modelo base: prism-ml/Bonsai-8B-unpacked (referenciado en la model card; no se ha proporcionado URL directa)
- Contacto del autor: rangga@neugi.com
