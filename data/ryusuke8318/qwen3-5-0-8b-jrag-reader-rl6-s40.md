# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s40

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s40 es un modelo de generacion de texto de 0,87 mil millones de parametros (~873 M), afinado por el usuario ryusuke8318 a partir de Qwen/Qwen3.5-0.8B. Su proposito es actuar como "lector" (reader) en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe un prompt con contexto recuperado y devuelve un JSON con la respuesta y el identificador del fragmento (chunk) que la respalda.

El modelo se construye por etapas: parte de un modelo amalgamado (model soup) denominado s3r8, que promedia 1/3 de los pesos de tres modelos afinados con LoRA (r6, r11 y r8) entrenados con datos derivados de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa, y despues se somete a un entrenamiento adicional de 40 pasos con GRPO (RL) y LoRA, con una recompensa compuesta por 0,5 x coincidencia exacta de la respuesta + 0,5 x coincidencia del chunk_id de evidencia.

Es relevante como ejemplo de afinado especializado y de bajo coste sobre un modelo base pequeno y permisivo (Apache-2.0), orientado a un caso concreto de evaluacion RAG en japones. El repositorio pesa 1,8 GB y registra 404 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (finetune de Qwen/Qwen3.5-0.8B; la model card no detalla la arquitectura interna) |
| Parametros totales | 873.438.784 (~0,87 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna mas alla de identificar el modelo base Qwen/Qwen3.5-0.8B. El proceso de afinado se articula en dos fases. Primero, un model soup (s3r8) obtenido promediando elemento a elemento 1/3 de los pesos de tres modelos afinados mediante LoRA e integrados en el modelo base:

- r6: entrenado con JSQuAD train y JEMHopQA train, mas 7.048 ejemplos de preguntas de dos pasos generadas automaticamente a partir de JSQuAD, JaQuAD y auto-wiki-qa.
- r11: r6 mas 3.090 ejemplos de preguntas secuenciales de dos pasos con negativos que incluyen otro fragmento del mismo articulo.
- r8: r6 mas ejemplos de dos pasos con documentos de distraccion.

La segunda fase, que da nombre al modelo (rl6-s40), continua desde s3r8 con 40 pasos de aprendizaje por refuerzo usando GRPO y LoRA, con una funcion de recompensa de 0,5 x coincidencia exacta de la respuesta + 0,5 x coincidencia del chunk_id de evidencia. El formato de entrada sigue el `answer_prompt` del cuaderno de participacion y la salida es un JSON con las claves `answer` y `chunk_id`. La card indica que los conjuntos de evaluacion propios no se incluyeron en el entrenamiento. No se documentan datos sobre numero total de tokens entrenados, composicion completa del dataset ni otras innovaciones tecnicas.

## Capacidades

- Generacion de texto conversacional con formato estructurado JSON (`{"answer", "chunk_id"}`).
- Extraccion de respuestas respaldadas por fragmentos: el modelo debe identificar la evidencia (chunk_id) ademas de la respuesta.
- Razonamiento de dos pasos (preguntas compuestas generadas y entrenadas explicitamente en las fases r6/r8/r11).
- Manejo de contextos con documentos de distraccion (ejemplos con negativos del mismo articulo y documentos confusos).
- Capacidad multilingue limitada al japones (idioma declarado en la model card y en los metadatos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso autonomo: no disponible.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Evaluacion y participacion en competiciones RAG sobre Wikipedia japonesa: el modelo devuelve directamente `answer` y `chunk_id`, encajando en pipelines de evaluacion que exigen fundamentar la respuesta.
- Sistema de preguntas y respuestas sobre articulos de Wikipedia en japones: dado un prompt con fragmentos recuperados, genera la respuesta y senala la evidencia, reduciendo alucinaciones al forzar la cita del chunk.
- Busqueda documental con justificacion: integrar en entornos corporativos donde se necesita que la respuesta cite un fragmento verificable de la fuente.
- Filtrado o re-ranking de contextos recuperados: el `chunk_id` devuelto permite identificar que fragmentos fueron realmente utiles y depurar el pipeline de recuperacion.
- Evaluacion de calidad de sistemas de retrieval: usar el modelo como juez de si la evidencia recuperada contiene la informacion necesaria para responder.
- Prototipado rapido en local: con ~0,87 B de parametros, es adecuado para experimentar con RAG en una GPU de consumo sin infraestructura dedicada.
- Educacion e investigacion: analisis de tecnicas de RL (GRPO) y model soup sobre modelos base pequenos en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0,87 B de parametros, en fp16 serian ~1,7 GB de pesos; en cuantizacion de 4 bits, del orden de ~0,4-0,5 GB. Son estimaciones basadas en el numero de parametros, no en documentacion del autor.
- GPU recomendadas: no disponible en la informacion; por tamano, modelo apto para GPUs de consumo modernas (p. ej. RTX 3060 o superiores) y compatibles con entornos CPU.
- Cabe en GPU consumer: si, por su tamano (~0,87 B), en la mayoria de GPUs de consumo actuales.
- Opciones de despliegue: formato safetensors, por lo que requiere frameworks habituales (vLLM, TGI, llama.cpp con conversion a GGUF, Ollama si se convierte). No se documentan configuraciones concretas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s40 | ~0,87 B | No disponible | RAG en japones (reader con chunk_id) | Apache-2.0 | Hugging Face (404 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8 B | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos Qwen 0.5-1 B de proposito general | ~0,5-1 B | No disponible | Generacion de texto general | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: entrenado y declarado exclusivamente para japones; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Formato de salida rigido: espera el formato del `answer_prompt` y responde con JSON `{"answer", "chunk_id"}`; usarlo con otros formatos de prompt puede degradar los resultados.
- Riesgo de alucinacion: como todo modelo de ~0,87 B, puede generar respuestas incorrectas o chunk_id inexistentes; el entrenamiento RL penaliza la incoherencia pero no la elimina.
- Sesgos: los datos proceden de Wikipedia (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa) y pueden heredar los sesgos y cobertura limitada de esas fuentes; no se documentan analisis de sesgo.
- Datos de evaluacion: la card indica que no se usaron sus propios conjuntos de evaluacion, pero no se publican metricas de rendimiento independientes.
- Licencia: Apache-2.0 en los pesos, pero los datos de entrenamiento incluyen fuentes CC BY-SA (JSQuAD/JEMHopQA/auto-wiki-qa CC BY-SA 4.0, JaQuAD CC BY-SA 3.0); conviene revisar las obligaciones de atribucion/ShareAlike si se redistribuye el modelo o derivados.
- Tamano reducido: poca capacidad de razonamiento complejo; orientado a tareas acotadas de extraccion y grounding.
- Corta duracion del RL: 40 pasos de GRPO; la ganancia respecto al modelo de partida (s3r8) no se cuantifica en la card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
