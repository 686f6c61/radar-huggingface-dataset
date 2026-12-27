# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r7

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r7 es un modelo de generacion de texto en japones obtenido mediante ajuste fino con LoRA (y posterior fusion de pesos) de Qwen/Qwen3.5-0.8B. Lo publica el usuario ryusuke8318 en Hugging Face y esta disenado como "lector" dentro de un bucle de razonamiento de varios pasos para tareas de pregunta-respuesta aumentada por recuperacion (RAG) sobre Wikipedia en japones.

El modelo resuelve un problema concreto: dado un contexto recuperado (chunks de articulos de la Wikipedia japonesa) y una pregunta de varios saltos, el modelo planifica, lee, reescribe la consulta y devuelve una respuesta final en JSON con el identificador del chunk utilizado. Se entrena con ejemplos derivados de JSQuAD, JEMHopQA y datos adicionales de r6 (JaQuAD y auto-wiki-qa).

Es relevante por su tamano reducido (873 millones de parametros) y su especializacion en tareas de QA multi-salto en japones, lo que permite desplegarlo en escenarios RAG con restricciones de recursos. Su contexto maximo y su arquitectura interna dependen del modelo base Qwen3.5-0.8B, cuyos detalles tecnicos no figuran en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, bf16 segun la model card) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ha ajustado con LoRA durante 2 epocas en precision bf16, con posterior fusion de los adaptadores en los pesos base. La tarea se plantea como una inferencia en bucle: el modelo recibe prompts con formato `answer_prompt`, `plan_prompt` o `rewrite_prompt` (identicos al notebook de envio 006) y devuelve un JSON con las claves `{"answer", "chunk_id"}`. Esto implica que el modelo gestiona tres subtareas: planificacion de la siguiente consulta, reescritura de la consulta y generacion de la respuesta final enganchada a un chunk del contexto.

Los datos de entrenamiento combinan ejemplos de una y dos etapas (los mismos usados en r6) mas 2.707 ejemplos generados automaticamente a partir de cadenas de preguntas multietapa, construidas por reglas sobre nombres de articulo, fecha de nacimiento y lugar de nacimiento de los chunks distribuidos. Se excluyeron los ejemplos de articulos presentes en las cadenas de verificacion. Las fuentes reconocidas son JSQuAD (JGLUE) y JEMHopQA (ambos CC BY-SA 4.0), y en r6 adicionalmente JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0). El ajuste de datos es mecanico (reformateo y emparejamiento con contextos de busqueda), sin revision manual del contenido.

No se ha publicado informacion sobre tecnicas adicionales de entrenamiento (RLHF, DPO, decodificacion especulativa u otras).

## Capacidades

- Generacion de texto en japones orientada a tareas de QA sobre contexto recuperado.
- Planificacion de consultas de recuperacion en cadena, una etapa por turno (`plan_prompt`).
- Reescritura de consultas intermedias para el siguiente salto del bucle (`rewrite_prompt`).
- Generacion de respuestas finales con identificacion del chunk fuente en formato JSON (`{"answer", "chunk_id"}`).
- Capacidad de razonamiento de multiples pasos en tareas de QA con contexto externo.
- No se indica soporte de tool calling, function calling, vision, audio ni modo "thinking" mas alla del propio modelo base.
- Sin capacidades multilingues declaradas: solo japones.

## Casos de uso

- Sistemas de busqueda conversacional sobre Wikipedia en japones: el modelo puede consumir los chunks recuperados de una consulta y devolver una respuesta con el chunk de respaldo, lo que facilita la trazabilidad.
- QA de multiples saltos: mediante el bucle planificar-leer-reescribir, gestiona preguntas que requieren encadenar consultas (p. ej. "quien nacio en la ciudad X y en que anio").
- Extraccion y trazabilidad de fuentes: al devolver `chunk_id`, permite auditar de que fragmento proviene la respuesta en pipelines de RAG con requisitos de citacion.
- Asistentes de consulta documental interna en organizaciones japonesas: su tamano reducido (873 M de parametros) permite ejecutarlo en infraestructura modesta.
- Componente de un bucle agente en RAG: puede integrarse como nodo "reader" de un grafo de recuperacion iterativa.
- Generacion de datos de evaluacion: al reescribir consultas y responder, sirve para construir datasets de QA multi-salto verificables.
- Prototipado de I+D en entornos con presupuesto de GPU limitado: ejecuta en consumer GPU con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en bf16 para los pesos (873 M de parametros), mas el overhead del runtime. En cuantizacion de 4 bits se puede reducir a menos de 1 GB, aunque esta cuantizacion no esta publicada en la model card.
- GPU recomendadas: cualquier GPU moderna con al menos 4-6 GB de VRAM; el tamano permite usarlo en consumer GPU (RTX 3060, RTX 4060, RTX 4090) y tambien en GPUs de servidor (A100, H100).
- Opciones de despliegue: vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), TGI o transformers con la libreria de Qwen; la model card no especifica un runtime concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Rol |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r7 | 873 M | No disponible | ja | Apache-2.0 | QA multi-salto en RAG japones |
| Qwen/Qwen3.5-0.8B (base) | 0.8 B | No disponible | multilingue (segun modelo base) | Apache-2.0 | Generacion general, sin fine-tuning RAG |
| No disponible | - | - | - | - | - |

El modelo base Qwen3.5-0.8B es el referente directo: comparten arquitectura y licencia, pero el Reader esta especializado en el formato de prompts RAG (plan, reescritura, respuesta JSON) y en japones. No se dispone de datos de benchmarks para una comparacion cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con datos derivados de Wikipedia en japones (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa), por lo que hereda la cobertura y sesgos de esas fuentes.
- Riesgo de alucinacion: el modelo puede generar respuestas que no se apoyen realmente en el chunk citado; el `chunk_id` devuelto debe validarse en produccion.
- Contexto limitado: la longitud de contexto no se documenta; depende del modelo base, que no se especifica en la model card.
- Solo japones: no se declaran capacidades multilingues; no se recomienda su uso con prompts en otros idiomas.
- Restricciones de licencia: el modelo se publica con Apache-2.0, pero los datos de entrenamiento incluyen fuentes CC BY-SA 3.0 y CC BY-SA 4.0. Para produccion conviene revisar los terminos de esas fuentes y el regimen de obra derivada aplicable.
- Los datos de entrenamiento se han procesado de forma mecanica, sin revision manual; pueden existir errores de formato o de vinculacion chunk-pregunta.
- Estado de publicacion: 247 descargas y 0 likes en el momento de la consulta; la especializacion es muy estrecha (lector de un bucle RAG concreto) y los formatos de prompt estan acoplados a un notebook especifico (006).

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
