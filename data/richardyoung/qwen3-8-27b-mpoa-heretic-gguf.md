# richardyoung/Qwen3.8-27B-MPOA-heretic-GGUF

## Resumen

Qwen3.8-27B-MPOA-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen3.8-27B-MPOA-heretic, un derivado de la familia Qwen3 de Alibaba sometido a un proceso de "abliteration" (eliminacion de rechazos) mediante la herramienta Heretic y a un ajuste adicional con MPOA. El resultado es un modelo de 26.896 millones de parametros (aproximadamente 27B) orientado a generacion de texto conversacional sin las capas de rechazo tipicas de los modelos alineados convencionalmente.

El modelo se distribuye exclusivamente en formato GGUF con cuantizaciones generadas mediante imatrix, lo que lo hace desplegable en llama.cpp y Ollama, y esta etiquetado como compatible con endpoints. Su relevancia actual radica en que ofrece una via practica para ejecutar un modelo de ~27B en hardware de consumo con cuantizaciones agresivas, a costa de renunciar a los filtros de seguridad del modelo original.

La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El unico idioma declarado es el ingles. No se dispone de informacion publica sobre la composicion exacta del dataset de entrenamiento ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, detalles no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo base es richardyoung/Qwen3.8-27B-MPOA-heretic, un derivado de Qwen3 de aproximadamente 27B parametros. Sobre ese modelo se aplico el proceso de "abliteration" mediante Heretic, una tecnica que modifica los pesos para eliminar el comportamiento de rechazo aprendido durante el alineamiento, y posteriormente un ajuste con MPOA (mecanismo no documentado en la informacion disponible). La cuantizacion a GGUF se realizo con imatrix, que emplea una matriz de importancia para preservar las capas mas sensibles durante la compresion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones arquitectonicas especificas mas alla de las propias de la familia Qwen3, cuyos detalles tecnicos no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones sin los rechazos tipicos de modelos alineados (comportamiento "uncensored").
- Ejecucion local mediante llama.cpp y Ollama gracias al formato GGUF.
- Compatibilidad declarada con endpoints (integracion en servidores de inferencia).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta capacidad de vision, audio ni modo de pensamiento (thinking).
- Multilingue: solo ingles declarado.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen3 original en tareas sensibles, en un entorno controlado de laboratorio.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas que los modelos alineados suelen rechazar, ejecutada localmente para mantener la privacidad del contenido.
- Despliegue en hardware de consumo: con cuantizaciones GGUF de 4-5 bits, el modelo puede ejecutarse en una GPU de 24 GB (RTX 3090/4090) o en configuracion CPU+GPU mediante llama.cpp, sin depender de APIs externas.
- Prototipado de asistentes conversacionales offline: integracion en Ollama para pruebas de concepto de chatbots en ingles que no requieran conexion a internet.
- Analisis de texto y resumen en ingles: procesamiento de documentos y generacion de resumenes en pipelines locales donde la confidencialidad impide usar servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el uso de imatrix y las distintas variantes GGUF permiten medir la degradacion de calidad frente al modelo en precision completa en tareas de generacion libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en cuantizacion Q4, aproximadamente 15-17 GB; en Q5, en torno a 18-20 GB; en Q8, cerca de 28-30 GB. Son estimaciones basadas en el tamano del modelo, no datos oficiales.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para cuantizaciones Q4/Q5; A100 40 GB o H100 para precisiones mayores o contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y GPUs con 24 GB o mas para cuantizaciones de 4-5 bits; en GPUs de 16 GB solo con cuantizaciones muy agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con endpoints; no se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-MPOA-heretic-GGUF | ~26,9B | no disponible | Apache 2.0 | GGUF | Abliterated, solo ingles, acceso gated |
| Qwen3 original (27B, referencia) | ~27B | no disponible | Apache 2.0 | safetensors/GGUF | Alineado, con rechazos, multilingue |
| Gemma 3 27B | ~27B | no disponible | Gemma license | safetensors/GGUF | Alineado, multimodal, requiere aceptar terminos |
| Mistral Small 3 (24B) | ~24B | no disponible | Apache 2.0 | safetensors/GGUF | Alineado, multilingue, sin abliteration |

La comparativa se limita a caracteristicas generales; no hay datos de rendimiento publicados para el modelo analizado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o sexualmente explicito sin filtros; no es apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por la cuantizacion y por la falta de datos de evaluacion.
- Solo soporta ingles declarado; el rendimiento en castellano no esta garantizado.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede incumplir las politicas de los proveedores de servicios de inferencia o las normativas locales sobre contenido.
- La cuantizacion GGUF introduce degradacion de calidad respecto al modelo en precision completa, especialmente en cuantizaciones por debajo de Q5.
- No hay informacion sobre el contexto maximo soportado ni sobre el proceso MPOA, lo que dificulta evaluar su comportamiento en produccion.
- El modelo tiene 0 likes y unas 956 descargas, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-MPOA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-MPOA-heretic
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
