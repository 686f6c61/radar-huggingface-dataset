# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s40

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s40 es un ajuste fino del modelo base Qwen3.5-0.8B (Apache-2.0) publicado por el usuario ryusuke8318 en Hugging Face, orientado a tareas de lectura dentro de sistemas RAG (Retrieval-Augmented Generation) en japones. El modelo recibe un prompt con contexto recuperado y debe devolver un objeto JSON con dos campos: `answer` (la respuesta extraida) y `chunk_id` (el identificador del fragmento que respalda esa respuesta), lo que lo convierte en un componente especializado de lectura con atribucion de evidencia, no en un asistente generativo generalista.

El entrenamiento parte de una mezcla de pesos (model soup) de tres variantes previas denominadas r6, r11 y r8, todas ellas obtenidas mediante LoRA sobre Qwen3.5-0.8B y fusionadas por promedio elemento a elemento a partes iguales. Sobre ese punto de partida se aplico un ajuste adicional con aprendizaje por refuerzo (GRPO) durante 40 pasos, con una recompensa compuesta: 0,5 por coincidencia exacta de la respuesta y 0,5 por coincidencia del `chunk_id` de la evidencia. El resultado es un modelo de menos de mil millones de parametros (873.438.784 segun los metadatos del Hub), empaquetado en safetensors con un repositorio de 1,8 GB.

Su relevancia practica es acotada pero clara: demuestra un patron de entrenamiento de lectores RAG mediante RL con recompensa dual (respuesta correcta y cita correcta) sobre un modelo pequeno, lo que permite desplegar extraccion con atribucion verificable en hardware muy modesto. La contrapartida es que se trata de un experimento con 389 descargas, sin likes, sin benchmarks publicados y con soporte declarado unicamente para japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-0.8B; no se detalla la arquitectura interna en la informacion proporcionada) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, aunque la informacion proporcionada no desglosa detalles arquitectonicos internos (numero de capas, dimensiones, mecanismo de atencion). Lo que si se documenta es el proceso de ajuste en dos fases. Primero se construyo una "sopa" de pesos promediando elemento a elemento, a partes iguales, tres modelos previos entrenados con LoRA y fusionados sobre Qwen3.5-0.8B: r6, r11 y r8. r6 se entreno con los conjuntos de entrenamiento de JSQuAD y JEMHopQA junto con 7.048 preguntas de dos pasos generadas mecanicamente a partir de JSQuAD, JaQuAD y auto-wiki-qa, encadenando la pregunta con el titulo del articulo. r11 anadio a los datos de r6 un conjunto de 3.090 preguntas encadenadas en serie con negativos que incluyen otro fragmento del mismo articulo. r8 anadio a los datos de r6 preguntas encadenadas en serie con material de distraccion. Ninguno de los tres incluye preguntas ni fragmentos de evidencia del conjunto de evaluacion propio.

Sobre ese punto de partida se aplico una segunda fase de optimizacion con GRPO durante 40 pasos usando LoRA. La funcion de recompensa combina al 50 % la coincidencia exacta de la respuesta y al 50 % la coincidencia del `chunk_id` de la evidencia, de modo que el modelo es penalizado tanto por responder mal como por citar el fragmento equivocado. El formato de entrada sigue el esquema `answer_prompt` del notebook de entrega del autor, y la salida esperada es un JSON con las claves `answer` y `chunk_id`. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset en esta fase RL.

## Capacidades

- Lectura de contexto RAG en japones: extrae respuestas a preguntas formuladas en japones a partir de fragmentos recuperados de Wikipedia en japones.
- Salida estructurada: devuelve un objeto JSON con las claves `answer` y `chunk_id`.
- Atribucion de evidencia: identifica el fragmento concreto que respalda la respuesta, rasgo entrenado explicitamente mediante la recompensa de coincidencia de `chunk_id`.
- Preguntas encadenadas en dos pasos: el entrenamiento incluye preguntas de dos saltos (pregunta original y pregunta derivada), por lo que el modelo maneja razonamiento multi-paso de tipo hop-2.
- Tolerancia a distractores: las variantes r8 y r11 introducen fragmentos confusos y negativos dentro de la misma articulo, de modo que el modelo esta expuesto a contextos con ruido y evidencias parcialmente irrelevantes.
- Generacion de texto y conversacion: el pipeline del Hub es `text-generation` y los tags incluyen `conversational`, aunque el entrenamiento se centra en la tarea de lectura.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades de agente y multi-step general: no disponible (no se documenta mas alla de las preguntas de dos saltos).
- Capacidades multilingues: limitado a japones segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de respuestas con cita en un pipeline RAG sobre Wikipedia en japones: el modelo recibe el prompt con los fragmentos recuperados y devuelve la respuesta junto al `chunk_id` de respaldo, lo que permite mostrar al usuario la fuente exacta y auditar la respuesta. Es adecuado porque la tarea coincide exactamente con el formato de entrenamiento (`answer_prompt` y JSON de salida).
- Verificacion automatica de fidelidad de respuestas: al obtener el `chunk_id`, el sistema puede comprobar de forma programatica que el fragmento citado contiene la respuesta, y descartar respuestas cuya evidencia no coincida. La recompensa dual del entrenamiento RL favorece precisamente la concordancia entre respuesta y fragmento.
- Atencion al cliente o FAQ interna en japones sobre una base documental propia: con fragmentos de 100-500 tokens y preguntas de usuarios, el modelo devuelve la respuesta y el documento fuente. Es apropiado porque un modelo de 0,87 mil millones de parametros puede ejecutarse en CPU o en GPU de consumo, abaratando el coste por consulta.
- Sistema de busqueda con respuesta extractiva en un buscador corporativo japones: el pipeline de recuperacion entrega los top-k fragmentos y el modelo extrae la respuesta y el identificador del mejor fragmento, evitando que el usuario tenga que leer varios documentos.
- Clasificacion y enrutado de evidencia en conjuntos documentales: el modelo, dado un conjunto de fragmentos etiquetados por `chunk_id`, puede señalar cual respalda la pregunta, lo que sirve para reordenar o filtrar resultados intermedios de un retriever.
- Evaluacion comparativa de sistemas RAG: como lector de referencia en pruebas de extraccion sobre JSQuAD, JEMHopQA, JaQuAD o auto-wiki-qa, permite comparar la calidad del retriever medindo si el `chunk_id` correcto estaba en el contexto recuperado.
- Filtro de preguntas de dos saltos en un asistente de consulta sobre articulos enciclopedicos: el modelo esta entrenado con preguntas encadenadas en dos pasos, por lo que puede resolver preguntas del tipo "¿quien nacio en la ciudad donde se fabrico el modelo X?" en contextos que incluyen los dos fragmentos necesarios y distractores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona la existencia de un conjunto de evaluacion propio y de un proceso de seleccion basado en el que ninguno de los modelos de entrenamiento incluye preguntas de ese conjunto, pero no se publican cifras de precision, exact match ni recall del `chunk_id`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873.438.784 parametros, en precision fp16 o bf16 se necesita aproximadamente 1,7-1,8 GB solo para los pesos, mas el overhead de activaciones y KV-cache (del orden de 0,5-1 GB adicionales segun la longitud de contexto, dato no disponible). El repositorio de safetensors ocupa 1,8 GB.
- En cuantizacion de 8 bits se estima un consumo de unos 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB. Estas cuantizaciones no las publica el autor, por lo que habria que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM es suficiente en fp16; una RTX 3060 de 12 GB, RTX 4060 Ti de 8 GB o RTX 4090 de 24 GB lo ejecutan con holgura. En entornos de servidor, A100 (40/80 GB) o H100 (80 GB) son sobredimensionados para un modelo de este tamano, aunque permiten alta concurrencia.
- Caben en GPU de consumo si; tambien es viable la inferencia solo en CPU con memoria suficiente (del orden de 2-4 GB de RAM en fp16 o 1-2 GB en cuantizacion de 8 bits), si bien el autor no publica mediciones.
- Opciones de despliegue: al servirse safetensors para arquitectura Qwen3.5, es compatible con frameworks estandar de inferencia de transformers (vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF), aunque el autor no documenta ninguna de estas rutas ni publica archivos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s40 | 873.438.784 | No disponible | Lector RAG en japones con `chunk_id` | Apache-2.0 | Hugging Face (389 descargas) |
| Qwen/Qwen3.5-0.8B (modelo base) | No disponible en la informacion proporcionada | No disponible | Generacion de texto general | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (punto de partida) | No disponible | No disponible | Lector RAG en japones (model soup r6+r11+r8) | Apache-2.0 | Referenciado en la model card como origen del ajuste |
| Otros lectores RAG especializados en japones | No disponible | No disponible | Extraccion con evidencia | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible: la informacion proporcionada no incluye otros modelos lectores RAG en japones con los que comparar parametros, contexto o rendimiento. La unica comparacion documentada es ascendente, frente al modelo base Qwen3.5-0.8B y frente al punto de partida s3r8 sobre el que se aplico el GRPO.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Los datos de entrenamiento provienen de Wikipedia en japones (chunks con licencia CC BY-SA 4.0), JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa, por lo que heredara los sesgos y la cobertura tematica de esas fuentes.
- Riesgo de alucinacion: el modelo devuelve un JSON con `answer` y `chunk_id`; la cadena JSON puede ser sintacticamente valida pero contener una respuesta que no aparezca realmente en el fragmento citado. La recompensa de coincidencia exacta de `chunk_id` reduce ese riesgo, pero no lo elimina, y no se publican metricas para cuantificarlo.
- Limitaciones de contexto o idioma: el unico idioma declarado es japones y no se publica la longitud maxima de contexto, por lo que no se puede asegurar el comportamiento en prompts largos ni en preguntas fuera de la tarea de lectura.
- Restricciones de licencia para uso comercial: el modelo se distribuye bajo Apache-2.0, que permite uso comercial, pero los datos de entrenamiento incluyen JSQuAD (CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0), ademas de chunks de Wikipedia en japones (CC BY-SA 4.0). Esas licencias exigen atribucion y comparticion bajo la misma licencia de las obras derivadas, lo que debe revisarse antes de uso comercial en productos cerrados.
- Caveat de produccion: no se publican benchmarks, no hay archivos GGUF ni cuantizaciones listas, no se documenta la plantilla de chat ni el formato de prompt exacto (`answer_prompt` se menciona pero no se reproduce en la informacion disponible), y el modelo carece de likes y tiene un historial de descargas bajo (389), lo que indica un uso experimental y no un modelo validado en produccion.
- Entrenamiento corto y de baja trazabilidad: la fase RL consta de solo 40 pasos de GRPO y la model card no detalla hiperparametros, tamano de lote ni datos exactos de esa fase; la "sopa" de pesos previa combina tres variantes con datos solapados, lo que dificulta la reproducibilidad.
- Alcance funcional: es un lector RAG, no un asistente general; no se documenta soporte de tool calling, agentes, vision ni audio, por lo que no debe usarse como sustituto generico de un LLM de conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
