# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s10

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s10 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (Apache-2.0), desarrollado por el usuario ryusuke8318, orientado especificamente a tareas de lectura dentro de pipelines de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. El modelo no es un asistente generalista: esta entrenado para recibir un contexto de chunks recuperados junto con una pregunta y devolver un objeto JSON con la respuesta y el identificador del chunk que la respalda.

El modelo parte de un "model soup" previo denominado Reader-s3r8, construido promediando elemento a elemento los pesos de tres ajustes LoRA independientes (r6, r11 y r8) sobre Qwen3.5-0.8B. Sobre esa base se aplico un entrenamiento adicional de refuerzo con GRPO durante 10 pasos (de ahi "rl6"), usando una recompensa compuesta al 50 % por coincidencia exacta de la respuesta y al 50 % por coincidencia del chunk_id de evidencia. El resultado es un modelo pequeno (873 millones de parametros) especializado en extraccion de respuestas con atribucion de fuente.

Su relevancia practica reside en el tamano: con menos de mil millones de parametros puede desplegarse en hardware modesto y ejecutarse con baja latencia en un bucle RAG, donde se invoca una vez por consulta. La licencia Apache-2.0 facilita su uso comercial, aunque el entrenamiento se apoya en datasets con licencias CC BY-SA que conviene revisar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA e integracion de pesos |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizacion a GGUF/AWQ no documentada) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de Qwen3.5-0.8B, un transformer denso de 873 millones de parametros. Sobre el modelo base se aplico ajuste fino mediante LoRA con integracion posterior de los pesos. La version s3r8 de partida es un model soup: los pesos de tres adaptaciones (r6, r11 y r8) se promediaron elemento a elemento con pesos de 1/3 cada una, sin entrenamiento adicional en ese paso.

Los datos de entrenamiento combinan JSQuAD (JGLUE), JEMHopQA, JaQuAD y auto-wiki-qa, todos ellos en japones. Ademas de las preguntas directas, se generaron de forma mecanica preguntas de dos etapas encadenando la pregunta con el titulo del articulo, incluyendo variantes con chunks negativos del mismo articulo y con material de distraccion. El conjunto r6 contiene 7.048 ejemplos de dos etapas; r11 anade 3.090 ejemplos de dos etapas en serie con negativos del mismo articulo; r8 anade ejemplos con material confuso. Sobre el soup s3r8 se aplico el paso final de RL con GRPO (recompensa 0,5 x coincidencia exacta de respuesta + 0,5 x coincidencia de chunk_id) durante 10 pasos, continuando el ciclo rl5. El formato de entrada replica el `answer_prompt` del notebook de envio y la salida esperada es un JSON con las claves `answer` y `chunk_id`.

## Capacidades

- Generacion de respuestas extractivas en japones a partir de un contexto de chunks recuperados.
- Atribucion de evidencia: devuelve el `chunk_id` del fragmento que respalda la respuesta, en formato JSON estructurado.
- Manejo de preguntas de dos etapas (pregunta encadenada con titulo de articulo).
- Robustez ante chunks negativos y material de distraccion del mismo articulo, gracias a los datos de entrenamiento con negativos.
- Ajuste especifico para el formato de prompt de un pipeline RAG concreto (no es un chat generalista).
- Capacidad multilingue limitada al japones segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento explicito.

## Casos de uso

- Lectura en pipelines RAG sobre Wikipedia japonesa: el modelo recibe la pregunta y los chunks recuperados por el retriever y devuelve la respuesta junto con el chunk de evidencia, lo que permite verificar la atribucion sin una segunda pasada.
- Sistemas de question answering con citas: al devolver `chunk_id`, el frontend puede enlazar directamente al fragmento fuente, util en asistentes documentales donde la trazabilidad es requisito.
- Preguntas de dos etapas: escenarios donde la consulta del usuario referencia un articulo concreto ("en el articulo X, quien...") y el modelo debe resolver la entidad y localizar el pasaje correcto.
- Filtrado de recuperacion: el `chunk_id` devuelto puede usarse como senal para descartar recuperaciones erroneas o reordenar resultados del retriever.
- Despliegue en entornos con recursos limitados: con 873 millones de parametros cabe en GPU de consumo y permite servir muchas consultas por segundo en un bucle RAG.
- Evaluacion de retrievers: al medir la coincidencia entre el chunk predicho y el chunk dorado se obtiene una metrica de calidad del pipeline de recuperacion de extremo a extremo.
- Prototipado rapido de asistentes documentales en japones con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 3-4 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB, aunque no se documentan pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100 son validas.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y tambien en CPU con llama.cpp si se generan pesos GGUF.
- Opciones de despliegue: transformers con safetensors (via oficial), vLLM y TGI para serving de alto throughput, llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera latencia de decenas de milisegundos por respuesta corta en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s10 | 873 M | No disponible | ja | Apache-2.0 | RAG extractivo con atribucion |
| Qwen/Qwen3.5-0.8B (base) | 873 M | No disponible | multilingue | Apache-2.0 | Generacion generalista |
| Reader-s3r8 (predecesor) | 873 M | No disponible | ja | Apache-2.0 | RAG extractivo (soup sin RL) |

La comparacion con alternativas de la misma categoria (lectores RAG en japones de menos de 1B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado en un unico formato de prompt y salida JSON; no debe usarse como chatbot general ni fuera del esquema `answer_prompt`.
- Entrenado unicamente en japones; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion en la respuesta aunque el `chunk_id` sea correcto, o de atribucion erronea cuando varios chunks contienen informacion solapada.
- El entrenamiento con RL se limito a 10 pasos sobre el soup; no se documenta una evaluacion exhaustiva de la mejora frente a s3r8.
- Los datasets de entrenamiento (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa y chunks de Wikipedia) tienen licencias CC BY-SA 3.0/4.0; aunque los pesos se distribuyen como Apache-2.0, el uso comercial debe revisar las obligaciones de atribucion y compartir igual de esas fuentes.
- No se documentan pesos cuantizados oficiales; la conversion a GGUF corre por cuenta del usuario.
- La model card esta redactada en japones y no incluye mediciones de rendimiento ni comparaciones con la linea base.
- El autor no publica informacion sobre sesgos especificos; al derivar de Wikipedia en japones, puede heredar sesgos de cobertura y sesgo de genero en biografias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
