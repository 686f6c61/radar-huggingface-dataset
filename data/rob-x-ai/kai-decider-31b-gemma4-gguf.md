# rob-x-ai/kai-decider-31b-gemma4-GGUF

## Resumen

kai-decider-31b-gemma4 es un modelo de decisión derivado de google/gemma-4-31B-it mediante ajuste fino supervisado. No es un modelo conversacional generativo al uso: lee un estado (state) y un conjunto de preguntas tipadas (choice, noul, score) y devuelve una probabilidad para cada opción de respuesta. Lo desarrolla el usuario kroonen-ai y esta version GGUF la publica rob-x-ai, con cuantizaciones listas para llama.cpp y Ollama.

El modelo resuelve un problema concreto: convertir tareas de clasificación y enrutamiento en un formato uniforme de decisión probabilística, en lugar de forzar al modelo a generar texto libre que luego hay que parsear. Cada pregunta declara su tipo, sus opciones y, opcionalmente, instrucciones, y el modelo emite una distribución de probabilidad sobre ellas. Esto lo hace util para enrutamiento de tickets, moderación, verificacion de afirmaciones o puntuacion de calidad.

Con 30.697.345.596 parametros (aproximadamente 30,7 mil millones), arquitectura transformer densa heredada de Gemma 4 y licencia propietaria Muse Spark Open, esta pensado para despliegue local en servidores con GPU de gama alta. La model card reporta una puntuacion de decision de 84,04 en el conjunto de test reservado, frente a 78,82 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de google/gemma-4-31B-it) |
| Parametros totales | 30.697.345.596 (30,7 B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama-server con -c 65536) |
| Tipos de cuantizacion | Q8_0 (32,6 GB), Q4_K_M (18,7 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Muse Spark Open (license: other), con Usage Policy |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de google/gemma-4-31B-it, un transformer denso de unos 30,7 mil millones de parametros. La innovacion principal no esta en la arquitectura, sino en el formato de interaccion: un template de decision (tokenizer.chat_template.systemone) y un conjunto de claves decision.* que definen temperaturas por tipo de pregunta: choice 1.02, noul 0.938 y score 0.88. El modelo recibe un estado y preguntas tipadas, y produce una probabilidad por opción.

Los datos de entrenamiento no se detallan en la informacion disponible mas alla de la descripcion del control de contaminacion. Antes del entrenamiento se elimino cualquier fila que coincidiera con items de los benchmarks publicos (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3), mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de secuencias de 13 palabras; se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets publicos como BANKING77, CLINC150, ARC, GoEmotions, UltraFeedback o SQuAD 2.0, entre otros. No se indica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación probabilística: devuelve una probabilidad por cada opción declarada en la pregunta.
- Tres tipos de pregunta: choice (selección entre criterios con etiqueta), noul (booleano si/no) y score (puntuación numérica).
- Enrutamiento y etiquetado multi-etiqueta: varias preguntas pueden enviarse en una misma petición sobre el mismo estado.
- Verificación de afirmaciones y detección de alucinaciones a nivel de respuesta (por exposición de entrenamiento a HoVer y RAGTruth).
- Detección de spam, moderación de sentimiento y emoción (por exposición a SMS Spam, Civil Comments y GoEmotions).
- Razonamiento lógico y espacial acotado (RuleTaker/ProofWriter, SpartQA).
- Clasificación de intención sobre conjuntos de etiquetas amplios (77 y 151 opciones en BANKING77 y CLINC150).
- Servicio mediante API compatible con POST /v1/systemone en Ollama (v0.40.21 o superior) y llama.cpp (b12973 o superior), sin Modelfile.
- Soporte de tool calling y agentes multi-paso: no disponible como capacidad propia; el modelo es un decisor, no un generador de acciones.

## Casos de uso

- Enrutamiento de tickets de soporte: se envia el texto del ticket como state y una pregunta choice con los equipos disponibles (billing, shipping, tech); el modelo devuelve la probabilidad de cada equipo y se deriva al de mayor valor. Adecuado por su entrenamiento en BANKING77, CLINC150 y MASSIVE.
- Detección de solicitud de reembolso: pregunta noul sobre el estado del ticket para activar flujos automaticos de devolución sin intervención humana.
- Moderación de contenido en comunidades: preguntas score o noul sobre toxicidad, sentimiento y emoción, aprovechando la exposición a Civil Comments y GoEmotions.
- Verificación de respuestas en pipelines RAG: pregunta noul sobre si una respuesta esta respaldada por el contexto, para descartar respuestas alucinadas antes de mostrarlas al usuario.
- Clasificación de contratos y cláusulas: pregunta choice sobre el tipo de cláusula en documentos legales, con contexto de hasta 65.536 tokens para fragmentos largos.
- Puntuación de calidad de respuestas generadas: pregunta score para rankear candidatos en un sistema de preferencia o evaluacion automatica.
- Detección de spam en formularios y mensajes: pregunta noul sobre si el texto es spam, con umbral calibrado por la temperatura del tipo noul (0,938).

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Decision score (test reservado, bf16) | 84,04 |
| Decision score del modelo base | 78,82 |

No se han publicado en la informacion disponible resultados desglosados por familia ni cifras de MMLU, HumanEval o GSM8K para esta version GGUF. La model card remite a la del modelo base para el desglose por familia y los benchmarks publicos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19-20 GB para Q4_K_M y 33-34 GB para Q8_0, mas overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q8_0; RTX 4090 (24 GB) o RTX 5090 para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 24 GB o mas; Q8_0 requiere 40 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server b12973 o superior) y Ollama (v0.40.21 o superior). No se documenta soporte de vLLM ni TGI, dado que el formato de pesos publicado es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-31b-gemma4 (este) | 30,7 B | 65.536 | Decisión probabilística tipada | Muse Spark Open | GGUF en HF |
| kroonen-ai/kai-decider-31b-gemma4 (base) | 30,7 B | no disponible | Decisión probabilística tipada | Muse Spark Open | Pesos originales en HF |
| google/gemma-4-31B-it | 31 B | no disponible | Generativo conversacional | Apache-2.0 | Pesos en HF |

No se dispone de datos de benchmarks comparativos con modelos de clasificación alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto libre, solo distribuciones de probabilidad sobre opciones declaradas. No debe usarse como chatbot.
- Riesgo de alucinación en el sentido de calibración: las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; conviene validar umbrales por caso de uso.
- Sesgos heredados del modelo base Gemma 4 y de los datasets de entrenamiento (BANKING77, Civil Comments, GoEmotions, etc.), con posible sobrerrepresentación de dominios concretos.
- Solapamiento a nivel de fuente con benchmarks publicos: las puntuaciones en BANKING77, CLINC150 y otros no son zero-shot a nivel de dataset, lo que puede inflar resultados en dominios similares.
- Licencia Muse Spark Open con Usage Policy: no es una licencia de codigo abierto estandar; es necesario revisar las restricciones de uso comercial antes de desplegar en produccion.
- El modelo base google/gemma-4-31B-it es Apache-2.0, pero la licencia del derivado prevalece para este artefacto.
- Ollama rechaza un state vacio; llama-server lo acepta. Tenerlo en cuenta en pipelines que puedan enviar estados vacios.
- Requiere versiones minimas de las herramientas (Ollama v0.40.21, llama.cpp b12973) para el endpoint /v1/systemone.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-31b-gemma4#results
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-31b-gemma4-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
