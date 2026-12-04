# raulgdp/qwen3-14b-acredita

## Resumen

qwen3-14b-acredita es un ajuste fino del modelo Qwen3-14B-Instruct de Alibaba, desarrollado por el usuario raulgdp. El modelo está especializado en el dominio de la acreditación académica del programa de Ingeniería de Sistemas y Computación (EISC) de la Universidad del Valle, Colombia, y se ha entrenado sobre el corpus de documentos del Consejo Nacional de Acreditación (CNA). Resuelve el problema de responder consultas precisas y exhaustivas sobre normativa, informes de autoevaluación y reglamentos internos de dicho programa, un dominio muy específico donde los modelos generalistas suelen dar respuestas incompletas o desactualizadas.

El ajuste se ha realizado mediante QLoRA en 4 bits (NF4) sobre el modelo base de 14.768 millones de parámetros, con una longitud máxima de secuencia de 4096 tokens y un batch efectivo de 16, empleando una GPU A100 de 40 GB. La estrategia de generación de datos sigue el formato RAFT (Retrieval-Augmented Fine-Tuning), donde cada par pregunta-respuesta incorpora un fragmento de contexto real junto con dos distractores, lo que entrena al modelo para discriminar la información relevante del ruido documental.

Es relevante ahora porque demuestra un patrón reproducible de especialización vertical: partir de un modelo abierto potente, generar datos sintéticos con un teacher de razonamiento (DeepSeek-R1-0528) y filtrar con técnicas de verificación (RAG-VSD) para obtener un asistente de dominio acotado. Su licencia Apache 2.0 y su compatibilidad con el ecosistema Transformers lo hacen directamente desplegable en entornos universitarios y administrativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste QLoRA |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en entrenamiento (contexto nativo del base no especificado en la informacion disponible) |
| Tipos de cuantizacion | NF4 4-bit durante el entrenamiento; pesos publicados en safetensors (cuantizacion de inferencia no especificada) |
| Idiomas soportados | es (espanol) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B-Instruct, un transformer decoder-only denso de 14.768 millones de parametros. Sobre el se aplica un ajuste QLoRA con cuantizacion NF4 de 4 bits, entrenado en una A100 de 40 GB con max_seq_length de 4096 y batch efectivo de 16. El corpus de entrenamiento consta de 487 PDFs que incluyen documentos del CNA, informes de autoevaluacion y reglamentos del programa EISC.

La generacion de datos sigue un pipeline RAFT: el teacher deepseek/deepseek-r1-0528, invocado via OpenRouter, produce pares pregunta-respuesta exhaustivos con listas completas; cada par se enriquece con un chunk de contexto real mas dos distractores. Posteriormente se aplica filtrado RAG-VSD y un filtro de longitud minima de salida superior a 100 tokens. Esta combinacion busca que el modelo aprenda a citar y priorizar el contexto correcto frente a distractores, una habilidad clave en tareas de recuperacion aumentada.

## Capacidades

- Generacion de texto en espanol con registro tecnico-administrativo.
- Respuesta a consultas sobre normativa CNA, autoevaluacion y reglamentos del programa EISC.
- Razonamiento sobre contexto documental con distractores (entrenado en formato RAFT).
- Produccion de respuestas exhaustivas con listas completas, segun el diseno del dataset.
- Capacidades heredadas del modelo base Qwen3-14B-Instruct (razonamiento general, codigo y matematicas) potencialmente preservadas, aunque no verificadas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este ajuste.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este ajuste.
- Capacidades multilingues: limitadas al espanol segun la model card.

## Casos de uso

- Atencion a estudiantes y aspirantes: responder consultas sobre requisitos, plazos y criterios de acreditacion del programa EISC, usando el corpus normativo como base y el formato RAFT para priorizar la fuente correcta.
- Asistencia a comites de autoevaluacion: redactar borradores de informes y sintetizar evidencias a partir de los documentos CNA, reduciendo el tiempo de preparacion de expedientes.
- Busqueda documental aumentada: integrarse como generador en un pipeline RAG sobre los 487 PDFs del corpus, aprovechando su entrenamiento con contexto y distractores para citar fragmentos relevantes.
- Formacion interna de personal administrativo: servir como tutor que explica reglamentos y procedimientos del programa con lenguaje consistente y exhaustivo.
- Soporte a la elaboracion de respuestas a observaciones del CNA: generar listas completas de acciones y evidencias requeridas para cada criterio de acreditacion.
- Prototipado de asistentes verticales en educacion superior: servir de plantilla reproducible para otros programas que quieran especializar un modelo abierto sobre su propia normativa.
- Generacion de FAQ institucional: producir pares pregunta-respuesta de referencia a partir de la documentacion, reutilizables en portales web o chatbots.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 30 GB para los 14.768 millones de parametros, mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8 bits: alrededor de 16 GB.
- VRAM estimada en cuantizacion 4 bits: alrededor de 9-10 GB.
- GPU profesionales recomendadas: A100 40 GB (usada en entrenamiento), H100, L40S, A6000.
- GPU de consumo: posible en RTX 4090 (24 GB) en 8 o 4 bits; en 4 bits podria caber en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: transformers (segun la model card), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-14b-acredita | 14.768 M | 4096 en entrenamiento | Acreditacion CNA / EISC Univalle | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14.768 M | no disponible en esta ficha | Generalista | Apache 2.0 | Hugging Face |
| deepseek/deepseek-r1-0528 (teacher) | no disponible | no disponible | Razonamiento general | no disponible | OpenRouter |

La comparativa con otros ajustes verticales de dominio no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: el ajuste esta orientado al corpus CNA y al programa EISC de la Universidad del Valle; su rendimiento fuera de ese ambito puede degradarse respecto al modelo base.
- Riesgo de alucinacion en consultas normativas: aunque el formato RAFT reduce el riesgo, no lo elimina; conviene verificar citas y cifras contra los documentos originales.
- Idioma: la model card declara solo espanol; el uso en otros idiomas no esta garantizado.
- Contexto de entrenamiento de 4096 tokens: documentos o conversaciones mas largas pueden requerir troceado o un pipeline RAG externo.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el corpus proviene de una unica institucion, lo que puede introducir sesgo institucional.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del contenido normativo.
- Datos sinteticos: parte del entrenamiento depende de salidas de un teacher externo, con el riesgo de heredar errores o estilo del mismo.
- Fecha de creacion registrada en 2026 y actualizacion en diciembre de 2026; conviene comprobar la vigencia normativa del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raulgdp/qwen3-14b-acredita
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Teacher referenciado: deepseek/deepseek-r1-0528 via OpenRouter (sin URL directa en la informacion disponible)
- Paper RAFT (referencia metodologica): no disponible en la informacion proporcionada
- Repositorio o demo del autor: no disponible en la informacion proporcionada
