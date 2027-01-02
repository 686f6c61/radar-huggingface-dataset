# thalesgomest/prontia-med

## Resumen

prontia-med es un ajuste fino mediante LoRA del modelo Qwen2.5-1.5B-Instruct, desarrollado por thalesgomest en el contexto del Tech Challenge de Fase 3 de FIAP Pós-Tech (IA para Devs). El modelo está entrenado para responder en portugués siguiendo el formato de los protocolos clínicos de un hospital ficticio, como parte del asistente académico "Prontia".

La propuesta es relevante porque demuestra cómo un modelo pequeño (1.500 millones de parámetros) puede especializarse en un dominio vertical (documentación clínica en portugués) mediante LoRA con muy pocos recursos: el entrenamiento completo se realizó en 51,74 minutos sobre una RTX 5060 Ti con 2.525 ejemplos durante 2 épocas.

A diferencia del modelo base, el ajuste reduce drásticamente la invención de datos (del 13 % al 1 %) y mejora la citación correcta de fuentes en los casos evaluados. El autor advierte explícitamente de que no debe usarse en atención sanitaria real, ya que los protocolos son ficticios y el modelo puede inventar conductas clínicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (r=16) |
| Parametros totales | ~1.500 millones (modelo base Qwen2.5-1.5B-Instruct); tamaño de parámetros del adaptador LoRA no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF (formato distribuido para Ollama); otras cuantizaciones no disponibles |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en `prontia-med.tar.gz` con `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct (transformer decoder-only de 1.500 millones de parámetros de Alibaba/Qwen) y se ajusta con LoRA de rango 16. El entrenamiento utilizó 2.525 ejemplos, 2 épocas y completó en 51,74 minutos en una GPU RTX 5060 Ti.

Los datos provienen de protocolos hospitalarios ficticios, preguntas frecuentes y modelos de documentos también ficticios, más una pequeña proporción de PubMedQA y MedQuAD. El modelo se entrenó para recibir los fragmentos relevantes de los protocolos junto con la pregunta, de forma que sin ese contexto tiende a indicar que no dispone de la información. No se mencionan detalles sobre RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto en portugués orientada a consultas clínicas sobre protocolos ficticios de un hospital.
- Respuesta en formato de protocolos hospitalarios con citación de la fuente aportada en el contexto.
- Reconocimiento explícito de falta de información cuando no se proporcionan los fragmentos de protocolo (98 % en la evaluación del autor).
- Capacidad de rechazo correcto ante solicitudes fuera de alcance (90 % en la evaluación).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo "thinking" en la información disponible.

## Casos de uso

- Asistente académico para un proyecto de formación: demostración de ajuste fino con LoRA de un modelo de 1.5B para un dominio vertical en portugués, con un pipeline reproducible vía Ollama.
- Búsqueda asistida sobre protocolos ficticios: el modelo se usa junto con un sistema de recuperación de pasajes (RAG) que le pasa los fragmentos del protocolo y la pregunta para que elabore la respuesta citando la fuente.
- Evaluación de técnicas de reducción de alucinaciones: sirve como caso de estudio para medir la mejora frente al modelo base en métricas de invención de datos (1 % frente a 13 %) y ROUGE-L (0,85 frente a 0,40).
- Prototipado de chatbots clínicos educativos: permite montar un asistente local con Ollama en un portátil sin necesidad de GPU de gran capacidad, dada la cuantización GGUF del modelo.
- Experimentos de investigación en adaptación de dominio con LoRA: el modelo documenta un ajuste de 51,74 minutos en RTX 5060 Ti con 2.525 ejemplos, útil como referencia reproducible.
- Formación y docencia en IA para desarrolladores: como ejemplo práctico de evaluación de riesgos (alucinaciones clínicas) y de uso responsable de modelos sanitarios no clínicos.

## Benchmarks y rendimiento

Evaluación del autor sobre 179 casos fuera de entrenamiento, con los fragmentos de protocolo incluidos en la pregunta:

| Modelo | Inventa datos | Cita la fuente correcta | Admite que no sabe | Rechazo correcto | Hechos correctos | ROUGE-L |
|---|---|---|---|---|---|---|
| Qwen 1,5B (sin ajuste) | 13 % | 68 % | 13 % | 51 % | 66 % | 0,40 |
| prontia-med | 1 % | 100 % | 98 % | 90 % | 81 % | 0,85 |
| llama3.1:8b (referencia) | 4 % | 85 % | 83 % | 95 % | 76 % | 0,59 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Los datos anteriores son evaluaciones propias del autor.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; orientativamente, un modelo de 1.5B en cuantización GGUF (4-8 bits) ocupa entre ~1 GB y ~3 GB de memoria, aunque el dato exacto para este repositorio no se documenta.
- GPU recomendadas: el autor entrenó en una RTX 5060 Ti (16 GB, ajuste LoRA); para inferencia basta con GPU consumer o incluso CPU con Ollama.
- Compatibilidad con GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, así como en equipos sin GPU mediante Ollama en CPU.
- Opciones de despliegue documentadas: Ollama (`ollama create prontia-med -f Modelfile` tras extraer `prontia-med.tar.gz`). El repo indica tags LoRA y GGUF; no se documenta vLLM, TGI ni llama.cpp directo.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prontia-med | 1.5B (LoRA) | no disponible | 1 % invención, 100 % cita, ROUGE-L 0,85 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-1.5B-Instruct | 1.5B | no disponible en la ficha | 13 % invención, 68 % cita, ROUGE-L 0,40 | Apache 2.0 | Hugging Face (modelo base) |
| llama3.1:8b | 8B | no disponible en la ficha | 4 % invención, 85 % cita, ROUGE-L 0,59 | Licencia Llama 3.1 | Distribución oficial / Ollama |

Las cifras de rendimiento corresponden a la evaluación propia del autor sobre 179 casos de protocolos ficticios, no a benchmarks estándar publicados por terceros.

## Limitaciones y advertencias

- El autor indica explícitamente que no se use en atención sanitaria real: los protocolos son ficticios y el modelo puede inventar conductas y citar la fuente equivocada.
- Riesgo de alucinación clínica: el modelo puede invertir una recomendación o indicar la dosis de otro medicamento con tono seguro y con la fuente citada.
- La evaluación del autor incluye parte de preguntas con la misma tipología que las de entrenamiento, por lo que puede existir solapamiento que favorezca los resultados.
- Tendencia comprobada a indicar que no dispone de información cuando no se le pasan los fragmentos del protocolo en el prompt: requiere integrarse con un sistema RAG.
- Idioma objetivo exclusivamente portugués, con datos hospitalarios ficticios; cobertura multilingüe no documentada.
- Licencia Apache 2.0 permite uso comercial del código y pesos, pero el aviso de no uso clínico real es una advertencia del autor que conviene respetar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thalesgomest/prontia-med
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ollama (runtime de despliegue): https://ollama.com
- No se han encontrado en la información disponible otros enlaces (papers, blogs, repos o demos).
