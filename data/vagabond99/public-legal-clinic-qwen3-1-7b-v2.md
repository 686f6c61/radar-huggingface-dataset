# vagabond99/public-legal-clinic-qwen3-1.7b-v2

## Resumen

Public Legal Clinic (Awami Qanooni Clinic) es un ajuste fino de Qwen3-1.7B desarrollado por el usuario vagabond99 para ofrecer informacion legal gratuita y offline sobre problemas de tierras y propiedades en Punjab, Pakistan. El modelo resuelve un problema concreto: permitir que personas sin acceso a asistencia juridica consulten que dice la ley sobre mutaciones, herencias, ocupaciones ilegales (qabza), arrendamientos y expropiaciones, en un entorno sin conexion y sin GPU.

El sistema combina una busqueda local por palabras clave sobre el texto de 10 leyes de tierras y propiedades con un Qwen3-1.7B ajustado mediante QLoRA y entrenamiento estilo RAFT (retrieval-augmented fine-tuning). El modelo recibe las secciones legales recuperadas y genera una "tarjeta de clinica" estructurada con el problema, el foro competente, la ley y seccion aplicables, el plazo, los documentos necesarios, los siguientes pasos y preguntas para el abogado. Todo el texto legal real se imprime bajo cada respuesta para que el usuario pueda verificarlo.

Su relevancia radica en que demuestra que un modelo de 1.700 millones de parametros, cuantizado, puede ejecutarse en un portatil Intel de 2020 sin GPU y sostener una tarea de dominio fija con formato estricto y multilingue (ingles, urdu y roman urdu). El ajuste fino resuelve lo que el prompting no logra: el Qwen3-1.7B sin entrenar escribe la tarjeta completa en el 0% de los casos y responde en el idioma correcto solo el 43% de las veces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos completos), GGUF (4-bit, ~1.1 GB) |
| Idiomas soportados | en, ur (incluye roman urdu) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros. El ajuste se realizo con QLoRA sobre 224 ejemplos. La innovacion principal es el entrenamiento estilo RAFT: en aproximadamente la mitad de los ejemplos se anteponen al enunciado las tres secciones legales recuperadas por el buscador offline, mientras que la otra mitad permanece sin contexto legal para que el modelo funcione tambien sin busqueda. Como el recuperador es imperfecto, muchos ejemplos incluyen secciones que no encajan con la pregunta, de modo que el modelo aprende a usar la seccion correcta e ignorar el resto. Las respuestas ideales se redactaron a partir del texto completo del estatuto.

Las respuestas de referencia se construyeron desde el texto integro de 10 leyes de tierras y propiedades de Punjab. La version v1 se entreno con 118 ejemplos sin texto legal en la entrada; v2 duplica el volumen y anade contexto recuperado, lo que explica la mejora de formato del 13% al 100% cuando hay busqueda activa. No se documentan datos sobre numero total de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto estructurado: produce una tarjeta de clinica legal con ocho apartados fijos (problema, donde acudir, ley y seccion, plazo, documentos, siguientes pasos, que hacer ante negativas o retrasos y preguntas para el abogado).
- Multilingue con control de escritura: responde en ingles, urdu o roman urdu segun el idioma del usuario, con una tasa de acierto del 97% con busqueda y del 100% sin ella.
- Uso de contexto recuperado: integra secciones legales proporcionadas en la entrada y descarta las irrelevantes, gracias al entrenamiento RAFT.
- Citacion de normativa: cita actos y secciones legales; el 93% de los actos citados con busqueda son actos reales.
- Funcionamiento sin busqueda: mantiene el formato de tarjeta en el 97% de los casos incluso sin contexto legal inyectado.
- Conversacion: pipeline etiquetado como conversacional y compatible con endpoints.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido documentados.

## Casos de uso

- Punto de atencion en oficinas de ayuda juridica: el modelo se ejecuta en un portatil sin conexion y permite al personal o al ciudadano describir un problema de tierras y recibir una tarjeta con la ley aplicable y los pasos a seguir, sin que los datos salgan de la maquina.
- Verificacion de lo que dice un intermediario: un ciudadano puede contrastar lo que le ha dicho el patwari, el agente inmobiliario o su propio abogado, ya que cada respuesta imprime el texto legal real bajo la tarjeta.
- Consulta sobre plazos y documentacion: el modelo indica el limite temporal y los documentos que hay que reunir para tramites de mutacion, herencia o expropiacion, util para familias que preparan una reclamacion.
- Soporte a familias en el extranjero: al funcionar en ingles, urdu y roman urdu, permite a familiares emigrados entender un litigio de tierras en Punjab y preparar preguntas concretas para el abogado local.
- Despliegue en consejos sindicales o sedes judiciales: con un GGUF de 1,1 GB y Ollama, el modelo cabe en equipos de gama baja sin GPU, lo que facilita instalaciones en entornos con conectividad limitada.
- Filtro previo de consultas: el sistema recupera las secciones mas relevantes de 10 leyes y el modelo las sintetiza, reduciendo el tiempo que un abogado dedica a explicar conceptos basicos de derecho de tierras.
- Base para investigacion en IA juridica de bajos recursos: sirve como referencia reproducible de ajuste RAFT con QLoRA sobre un modelo pequeno y de un dominio legal con pocos recursos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 30 preguntas de prueba no vistas (10 en ingles, 10 en urdu, 10 en roman urdu). Todas las cifras son porcentajes.

Con busqueda legal activa:

| Metrica | Qwen3-1.7B sin entrenar | v1 | v2 |
|---|---|---|---|
| Escribe la tarjeta completa | 0% | 13% | 100% |
| Responde en el idioma del usuario | 43% | 80% | 97% |
| Seccion correcta en la tarjeta | 15% | 4% | 33% |
| Actos citados que son reales | 71% | 75% | 93% |
| Rechaza preguntas fuera de dominio | 0% | 0% | 0% |

Sin busqueda legal:

| Metrica | Qwen3-1.7B sin entrenar | v1 | v2 |
|---|---|---|---|
| Escribe la tarjeta completa | 0% | 63% | 97% |
| Responde en el idioma del usuario | 43% | 97% | 100% |
| Seccion correcta en la tarjeta | 0% | 0% | 0% |
| Actos citados que son reales | 0% | 35% | 81% |
| Rechaza preguntas fuera de dominio | 0% | 0% | 0% |

Desglose adicional de v2 con busqueda: seccion correcta cuando la busqueda encontro la ley adecuada, 82% (9 de 11); seccion correcta global, 33% (9 de 27). El recuperador por palabras clave encuentra la seccion correcta solo en el 41% de las preguntas (11 de 27), lo que limita el resultado global. Las etiquetas exactas de categoria de problema fueron del 0% en todos los modelos, ya que parafrasean las 11 etiquetas fijas.

## Requisitos de hardware

- VRAM estimada: el GGUF de 4 bits ocupa aproximadamente 1,1 GB, por lo que la inferencia cabe en menos de 2 GB de memoria.
- GPU recomendadas: no requiere GPU; el autor lo ejecuta en un portatil Intel de 2020 sin GPU. En GPU, cualquier tarjeta con 4 GB o mas es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual, e incluso en CPU.
- Opciones de despliegue: Ollama con el GGUF (probado por el autor), llama.cpp y, para los pesos safetensors, vLLM o TGI en configuracion 4-bit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| public-legal-clinic-qwen3-1.7b-v2 | 1,7B | no disponible | Ajuste legal Pakistan (RAFT + QLoRA) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7B | no disponible | Modelo base generalista | apache-2.0 | Hugging Face |
| v1 (public-legal-clinic) | 1,7B | no disponible | Primer ajuste, 118 ejemplos sin texto legal | apache-2.0 | Hugging Face |

Frente al modelo base, v2 mejora el formato de tarjeta del 0% al 100% y el idioma correcto del 43% al 97% con busqueda. Frente a v1, duplica los ejemplos de entrenamiento y anade contexto legal, lo que eleva la seccion correcta del 4% al 33% y los actos reales citados del 75% al 93%. No se dispone de comparacion con otros modelos legales especializados en el material proporcionado.

## Limitaciones y advertencias

- El modelo ofrece informacion legal general, no asesoramiento juridico; el autor recomienda confirmar siempre con un abogado o la oficina correspondiente.
- La tasa de rechazo de preguntas fuera de dominio es del 0%: el modelo no declina consultas ajenas al ambito de tierras y propiedades.
- La seccion correcta global es solo del 33%, lastrada por un recuperador por palabras clave que acierta en el 41% de las preguntas; mejorar la recuperacion es la via directa para subir esta cifra.
- Sin busqueda legal, la tasa de seccion correcta es del 0%: el modelo no memoriza numeros de seccion y depende del contexto recuperado.
- Riesgo de alucinacion en citas: el 7% de los actos citados con busqueda no son reales (93% de acierto).
- Las etiquetas exactas de categoria de problema no se reproducen (0%), ya que el modelo parafrasea las 11 etiquetas fijas.
- Ambito geografico y tematico limitado: 10 leyes de tierras y propiedades de Punjab, Pakistan; no cubre otras jurisdicciones ni materias.
- No se documentan sesgos especificos, aunque al entrenarse sobre normativa de Pakistan puede reflejar particularidades locales en terminologia y procedimiento.
- Licencia apache-2.0, que permite uso comercial, pero el contenido legal generado debe verificarse antes de cualquier uso en produccion.
- No hay datos publicados sobre longitud de contexto, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vagabond99/public-legal-clinic-qwen3-1.7b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Referencia RAFT (Retrieval-Augmented Fine-Tuning, UC Berkeley, 2024): no disponible en el material proporcionado
- Repositorio, demo o blog del autor: no disponible en el material proporcionado
