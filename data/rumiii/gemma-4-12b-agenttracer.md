# Rumiii/gemma-4-12B-AgentTracer

## Resumen

Gemma 4 12B AgentTracer es un ajuste fino (finetune) del modelo multimodal google/gemma-4-12B-it, desarrollado por el usuario Rumiii y publicado en Hugging Face. El modelo está especializado en razonamiento agéntico y uso de herramientas: genera una traza de razonamiento explícita antes de cada llamada a función o respuesta final, encadena llamadas a herramientas a lo largo de conversaciones multi-turno y está diseñado para abstenerse de forma calibrada cuando falta un parámetro, una herramienta o un identificador.

Se distribuye como un checkpoint final fusionado (merged model) listo para usarse con transformers, con aproximadamente 11.960 millones de parámetros (11,96B) y un tamaño de repositorio de 24 GB en precisión de 16 bits. Hereda del modelo base la arquitectura Gemma 4 Unified, la capacidad multimodal (texto, imagen y audio) y el soporte de contexto largo, y añade un entrenamiento orientado a flujos agénticos, resistencia a inyección de prompts y razonamiento de múltiples saltos.

Su relevancia actual radica en que aborda dos problemas habituales en pipelines de agentes: la fragilidad en el encadenamiento de llamadas a herramientas y la vulnerabilidad frente a instrucciones maliciosas embebidas en salidas de herramientas o contenido pegado. La licencia Apache 2.0 y su tamaño (desplegable en una sola GPU de 24 GB) lo hacen atractivo para prototipado y despliegue en producción de asistentes autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 Unified), base google/gemma-4-12B-it |
| Parametros totales | 11.959.730.224 (~11,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long-context support" sin cifra) |
| Tipos de cuantizacion | no disponible (el autor solo documenta carga en 16 bits) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 Unified de Google, un transformer multimodal capaz de procesar entradas de texto, imagen y audio, tal como se declara en el pipeline image-text-to-text y en las etiquetas del repositorio. El checkpoint publicado es un modelo fusionado completo (no un adaptador LoRA), con 11,96B parámetros y pesos en safetensors, pensado para cargarse con AutoModelForMultimodalLM y AutoProcessor de transformers.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste fino, ni si se emplearon técnicas de RLHF o DPO. La model card destaca que el ajuste está orientado a comportamientos agénticos concretos: razonamiento previo a la acción mediante una traza delimitada por etiquetas de canal de pensamiento, encadenamiento de llamadas a herramientas multi-turno, abstención calibrada y defensa frente a inyección de prompts. Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Razonamiento paso a paso: emite una traza de pensamiento (delimitada por etiquetas de canal de pensamiento) antes de actuar o responder, activable con el parámetro enable_thinking.
- Uso de herramientas multi-turno: planifica y encadena llamadas a funciones estructuradas, conservando el contexto intermedio entre turnos.
- Síntesis multi-salto: conecta evidencia de varios pasajes en una única respuesta fundamentada.
- Flujos de memoria: lee y actualiza memorias de tipo clave-valor, vectorial y de resumen.
- Abstención calibrada: señala herramientas o detalles ausentes en lugar de inventar llamadas o resultados.
- Defensa frente a inyección de prompts: trata el contenido no confiable (salidas de herramientas, texto pegado) como datos, no como instrucciones.
- Multimodalidad: soporte de entradas de texto, imagen y audio heredado del modelo base.
- Identidad clara: se presenta y explica sus capacidades de forma concisa.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistentes agénticos autónomos: el modelo planifica antes de cada acción y encadena llamadas a herramientas, lo que permite construir agentes que resuelven tareas de varios pasos manteniendo el contexto entre turnos.
- Orquestación de APIs y funciones: con esquemas de herramientas pasados a través del chat template, puede generar llamadas estructuradas a servicios externos (clima, bases de datos, CRMs) y componer los resultados en una respuesta final.
- Investigación y respuesta a preguntas multi-salto: su capacidad de síntesis multi-salto permite combinar evidencia de varios documentos recuperados (RAG) en una respuesta única y fundamentada.
- Pipelines con contenido no confiable: su resistencia a inyección de prompts lo hace adecuado para agentes que procesan correos, páginas web o salidas de herramientas de terceros, donde instrucciones maliciosas podrían intentar secuestrar el comportamiento.
- Flujos con memoria persistente: puede leer y actualizar memorias clave-valor, vectoriales o de resumen, útil en asistentes que recuerdan preferencias del usuario entre sesiones.
- Atención al cliente con abstención segura: cuando falta un dato o una herramienta, el modelo pregunta o declina en lugar de inventar, lo que reduce respuestas erróneas en entornos de soporte.
- Procesamiento multimodal de documentos: al heredar entrada de imagen y audio, puede integrarse en flujos que combinan capturas, imágenes o transcripciones con razonamiento y llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB en precisión de 16 bits para los ~11,96B parámetros; el autor indica que carga en una sola GPU de alta memoria de 24 GB o más.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16/BF16; con device_map="auto" puede repartirse entre varias GPU.
- GPU de consumo: cabe en una RTX 4090 de 24 GB en 16 bits; en GPUs con menos VRAM requeriría cuantización, aunque el autor no documenta formatos cuantizados.
- Opciones de despliegue: transformers con AutoModelForMultimodalLM y AutoProcessor; el repositorio está marcado como endpoints_compatible. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card advierte que el modo de pensamiento incrementa la longitud de salida y la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma 4 12B AgentTracer | ~11,96B | no disponible | Texto, imagen, audio | Apache 2.0 | Agéntico y tool-use |
| google/gemma-4-12B-it (base) | ~12B | no disponible | Texto, imagen, audio | Apache 2.0 | Asistente general |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la información proporcionada; la comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La calidad de salida depende de la calidad de los esquemas de herramientas y del contexto recuperado que se proporcione.
- Deben validarse los argumentos y resultados de las herramientas antes de ejecutar cualquier acción con efectos secundarios.
- El modo de pensamiento aumenta la longitud de salida y la latencia, lo que encarece el despliegue en producción.
- Idioma limitado al inglés según la model card; no se declara soporte de castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje, mitigado parcialmente por la abstención calibrada pero no eliminado.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad independientes.
- En conversaciones multi-turno debe pasarse solo la respuesta final visible del asistente, omitiendo los bloques de pensamiento previos salvo dentro de un turno activo de llamada a herramientas.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar los términos heredados del modelo base google/gemma-4-12B-it.

## Enlaces

- Hugging Face: https://huggingface.co/Rumiii/gemma-4-12B-AgentTracer
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/66e00ba55e4fd4bfead4a97c/lbBolJj_5crFkHLPANaaR.png
