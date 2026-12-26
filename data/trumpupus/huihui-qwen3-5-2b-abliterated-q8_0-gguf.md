# trumpupus/Huihui-Qwen3.5-2B-abliterated-Q8_0-GGUF

## Resumen
Huihui-Qwen3.5-2B-abliterated-Q8_0-GGUF es una cuantizacion en formato GGUF (tipo Q8_0) del modelo huihui-ai/Huihui-Qwen3.5-2B-abliterated, a su vez derivado de Qwen3.5-2B de Alibaba Qwen. La conversion la ha realizado el usuario trumpupus mediante el espacio GGUF-my-repo de ggml.ai, que emplea llama.cpp para generar el archivo de pesos.

El modelo base es una version "abliterated" de Qwen3.5-2B: se han eliminado las direcciones de rechazo en el espacio de activaciones, de modo que el modelo responde sin las restricciones de seguridad habituales del modelo original. El pipeline declarado es image-text-to-text, lo que indica que el modelo subyacente es multimodal, aunque la cuantizacion GGUF se distribuye principalmente para inferencia de texto con llama.cpp.

El checkpoint pesa aproximadamente 2,1 GB y contiene 1.942.653.248 parametros en el metadata del Hub. Con licencia Apache 2.0 se publica como un artefacto recien creado (26 de diciembre de 2026) que combina tres caracteristicas poco frecuentes en un unico archivo: tamano compacto de 2B, capacidad multimodal y ausencia de filtros de rechazo.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), segun pipeline_tag del Hub; detalle de capas y atencion no disponible |
| Parametros totales | 1.942.653.248 (metadata del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 2048` |
| Tipos de cuantizacion | Q8_0 (8 bits, bloque de 32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia original de Qwen3.5-2B enlazada en la card) |
| Formato de pesos | GGUF (archivo huihui-qwen3.5-2b-abliterated-q8_0.gguf) |
| Modelo base | huihui-ai/Huihui-Qwen3.5-2B-abliterated |
| Tamano del repo | 2,1 GB |
| Libreria | llama.cpp / transformers (tags) |

## Arquitectura y entrenamiento
No se han publicado en la informacion disponible detalles sobre la arquitectura interna (numero de capas, dimension de atencion, tipo de atencion o si emplea attention lineal o decodificacion especulativa) ni sobre el proceso de entrenamiento del modelo Qwen3.5-2B original. El pipeline_tag image-text-to-text indica que el modelo subyacente procesa imagenes y texto, pero la model card de esta cuantizacion no documenta el encoder visual ni la resolucion de imagen soportada.

El proceso de ablitered (desprendimiento) aplicado por huihui-ai sobre Qwen3.5-2B consiste en identificar y eliminar la direccion de activacion asociada al rechazo, de modo que el modelo pierde la tendencia a negarse a responder peticiones consideradas sensibles. La cuantizacion Q8_0 posterior se ha generado con llama.cpp via el espacio GGUF-my-repo de ggml.ai, sin recalibracion ni ajuste fino posterior documentado. No se indican datos de RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades
- Generacion de texto conversacional en formato multi-turno (tag conversational).
- Procesamiento de imagenes y texto (pipeline image-text-to-text), aunque la cuantizacion GGUF puede no conservar todas las capacidades multimodales del modelo original.
- Respuestas sin filtros de rechazo gracias al proceso de ablitered: acepta peticiones que el Qwen3.5-2B original rechazaria.
- Razonamiento y codigo generico propios de un modelo de 2B; sin datos especificos de rendimiento disponibles.
- Compatible con llama.cpp (CLI y server) y con el formato de pesos GGUF, por lo que puede integrarse en herramientas que soporten este formato (Ollama, LM Studio, etc. si aceptan Q8_0).
- No se documentan capabilities de tool calling, function calling, agentes, thinking mode, audio ni multilingueismo especifico.

## Casos de uso
- Inferencia local en portatil con GPU integrada o CPU: el archivo Q8_0 de ~2,1 GB cabe en memoria de 4 GB, y llama.cpp lo ejecuta en CPU sin GPU dedicada; util para prototipos y pruebas en local.
- Escritura creativa sin restricciones de contenido: el ablitered elimina los rechazos habituales, por lo que el modelo es adecuado para ficcion, guiones o roleplay con contenido adulto, donde los modelos alineados se niegan.
- Generacion de codigo en entornos aislados: al ser un modelo de 2B puede ejecutarse offline en maquinas sin conexion y usarse como asistente basico de autocompletado o explicacion de fragmentos.
- Analisis de imagenes acompanadas de texto: si la cuantizacion conserva la parte multimodal, puede usarse para descripcion de imagenes o preguntas visuales sencillas en un flujo local, aunque no hay garantias documentadas.
- Evaluacion de seguridad y red-teaming: investigadores pueden usar el modelo para generar prompts adversarios y probar la robustez de otros sistemas, aprovechando que no aplica rechazos.
- Despliegue en servidor llama-server para integrarse en una API local compatible con OpenAI (endpoints_compatible): util para aplicaciones internas que no pueden enviar datos a servicios en la nube.
- Pruebas de cuantizacion y comparativas: al estar disponible en Q8_0 sirve como referencia para comparar con otras cuantizaciones (Q4_K_M, Q6_K) del mismo modelo base en terminos de calidad y velocidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q8_0 ocupa 2,1 GB en disco; en memoria con overhead de contexto (~4-8 KB por token de contexto a 8 bits) se necesita aproximadamente 2,5-3,5 GB para contextos de 2K-8K tokens.
- GPU recomendadas: funciona en practicamente cualquier GPU con 4 GB o mas (GTX 1650 4GB, RTX 3050 4GB, RTX 3060 6GB, RTX 4060 8GB, A100/H100 para despliegue masivo o batching).
- Cabe en GPU consumer: si, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090 24GB, y en tarjetas de 4-8 GB con modelos mas pequenos; tambien en Apple Silicon con Metal (M1/M2/M3/M4 con 8GB de RAM unificada o mas) y en CPU puro con llama.cpp.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama (si se importa el GGUF manualmente o se publica en un registro), LM Studio, jan, kobold.cpp; vLLM y TGI no trabajan con GGUF de forma nativa, por lo que requeriria convertir a safetensors/transformers para esos entornos.
- Latencia y throughput estimados: no disponibles. Los ejemplos de la card invocan llama-server con `-c 2048`, lo que sugiere un uso conservador de contexto en hardware moderado.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| trumpupus/Huihui-Qwen3.5-2B-abliterated-Q8_0-GGUF (este) | 1,94B | no disponible | GGUF Q8_0 | Apache 2.0 | Ablitered, multimodal por pipeline_tag |
| Qwen/Qwen3.5-2B (original) | 2B aprox. | no disponible | safetensors | Apache 2.0 | Alineado con rechazos, sin cuantizar |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated (base) | 2B aprox. | no disponible | safetensors | Apache 2.0 | Version ablitered sin cuantizar, mayor tamano en disco |
| Otras cuantizaciones del mismo modelo (Q4_K_M, Q6_K) | 1,94B | no disponible | GGUF | Apache 2.0 | Menor peso y mas velocidad a costa de calidad; no presentes en esta ficha |

No hay datos de rendimiento disponibles para comparar numericamente con alternativas como Llama-3.2-3B-Instruct, Gemma-3-2B o Phi-3.5-mini.

## Limitaciones y advertencias
- Sesgos conocidos: el proceso de ablitered puede alterar el comportamiento general del modelo y amplificar sesgos al eliminar la capa de rechazo; no hay evaluaciones de seguridad publicadas.
- Riesgo de alucinacion: sin benchmarks publicados, no es posible cuantificar el riesgo; en modelos de 2B la tendencia a inventar hechos es elevada en tareas de conocimiento.
- Limitaciones de contexto: la card no declara la longitud de contexto del modelo (los ejemplos usan 2048 tokens); usar contextos mayores requiere verificar manualmente que el modelo base lo soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo original proviene de Qwen3.5-2B y la licencia enlazada del upstream debe respetarse; la redistribucion de una version ablitered no esta explicitamente prohibida pero conviene revisar la licencia del upstream.
- Capacidad multimodal incierta: aunque el tag image-text-to-text esta presente, no hay documentacion de como se procesan imagenes en el GGUF; en la practica llama.cpp puede no aceptar inputs de imagen en esta conversion.
- Disponibilidad: el repositorio tiene 0 descargas y 0 likes, con menos de un minuto de diferencia entre creacion y actualizacion; no hay evidencia de que el archivo haya sido probado extensamente. Conviene verificar la integridad del GGUF antes de usarlo en produccion.
- No apto para aplicaciones que exijan cumplimiento normativo de contenido (por ejemplo, filtros obligatorios por politica de proveedor): el modelo ignora sistematicamente los rechazos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/trumpupus/Huihui-Qwen3.5-2B-abliterated-Q8_0-GGUF
- Modelo base (ablitered): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Espacio de conversion GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
