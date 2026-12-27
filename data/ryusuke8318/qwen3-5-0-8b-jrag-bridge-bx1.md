# ryusuke8318/Qwen3.5-0.8B-JRAG-Bridge-bx1

## Resumen

Qwen3.5-0.8B-JRAG-Bridge-bx1 es un ajuste fino por LoRA del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318 en Hugging Face. El modelo ha sido especializado para una tarea concreta de recuperacion aumentada por generacion (RAG) en japones: dado un conjunto de documentos recuperados de Wikipedia en japones y una consulta de dos pasos, debe extraer la "palabra puente" (bridge word) que permite responder la consulta, actuando como un paso intermedio de razonamiento dentro de un pipeline de busqueda multi-salto.

El modelo tiene 873.438.784 parametros segun los metadatos del Hub y un tamano de repositorio de 1,8 GB en formato safetensors. La salida esperada es un objeto JSON con las claves `"answer"` y `"chunk_id"`, lo que lo convierte en un componente de integracion dentro de un sistema RAG mayor y no en un asistente generalista. Su relevancia radica en que demuestra el uso de un modelo pequeno (sub-1000 millones de parametros) ajustado de forma barata (LoRA rank 32, 2 epocas en bf16) para una subtarea de razonamiento multi-salto en un idioma no ingles, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se deriva de Qwen/Qwen3.5-0.8B, familia qwen3_5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mergeados tras el ajuste LoRA) |

## Arquitectura y entrenamiento

La arquitectura subyacente no se detalla en la informacion disponible, mas alla de que el modelo se deriva de Qwen/Qwen3.5-0.8B y conserva sus pesos base. El ajuste se realizo mediante LoRA con rango 32, tasa de aprendizaje 2e-4, dos epocas y precision bf16, tras lo cual los pesos del adaptador se fusionaron en el modelo base.

El conjunto de entrenamiento consta de 5.380 ejemplos generados de forma determinista (sin uso de LLM en la generacion) a partir de los datasets auto-wiki-qa, JSQuAD y JaQuAD, combinando preguntas de dos pasos con sus documentos recuperados. La salida supervisada es la respuesta del primer paso ("palabra puente"). Se excluyeron los articulos y fragmentos de contexto de los conjuntos de desarrollo y test propios para evitar contaminacion. Fuentes: JSQuAD (JGLUE, CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0).

## Capacidades

- Generacion de texto condicionada a un formato de prompt especifico (`DRAFT_PROMPT_MODE="bridge"`) y devolucion de JSON con las claves `answer` y `chunk_id`.
- Extraccion de la palabra puente en preguntas multi-salto sobre Wikipedia en japones.
- Razonamiento de dos pasos limitado a la identificacion del paso intermedio, no a la respuesta final.
- Capacidad multilingue limitada al japones (etiqueta `ja`).
- No se documenta soporte de tool calling ni de agentes en la informacion disponible.
- El ajuste esta orientado a extraccion estructurada, no a generacion conversacional abierta, pese a la etiqueta `conversational`.

## Casos de uso

- Pipeline RAG de dos pasos sobre Wikipedia en japones: el modelo recibe los fragmentos recuperados para la primera consulta y devuelve la palabra puente y el `chunk_id` de procedencia, que el sistema usa para formular la segunda busqueda.
- Sistemas de question answering multi-salto: integrado como modulo intermedio en un grafo de razonamiento donde la primera respuesta es necesaria para construir la segunda consulta.
- Extraccion de entidades de respuesta intermedia: util como componente para identificar la entidad que conecta pregunta y respuesta en datasets tipo JEMHopQA.
- Ordenacion y filtrado de fragmentos: la combinacion de salida `answer` y `chunk_id` permite seleccionar el fragmento mas relevante para el siguiente salto de recuperacion.
- Prototipado de sistemas RAG con presupuesto computacional bajo: por su tamano (0,87B de parametros) puede ejecutarse en GPU de consumo y validar rapidamente una arquitectura multi-salto.
- Generacion de datos sinteticos de trazabilidad: los pares pregunta-fragmento-palabra puente generados por modelos de este tipo pueden servir para auditar o expandir sistemas RAG.
- Despliegue en entornos con restricciones de privacidad: al ser codigo y pesos abiertos bajo Apache 2.0, puede ejecutarse en local sin depender de APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: algo menos de 2 GB de pesos (873 M de parametros); con overhead de KV cache y activaciones, entre 3 y 5 GB segun contexto.
- Con cuantizacion en 8 bits o 4 bits, la huella de pesos baja por debajo de 1 GB.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, asi como en tarjetas con 8 GB o menos. Tambien puede ejecutarse solo en CPU dada su escala.
- Opciones de despliegue habituales para modelos safetensors de este tamano: transformers, vLLM, TGI y, si se convierte a GGUF, llama.cpp u Ollama. No obstante, no hay informacion oficial sobre compatibilidad verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Bridge-bx1 | 873.438.784 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873.438.784 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros ajustes RAG en japones sobre modelos sub-1B | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks ni de un mapeo detallado frente a alternativas de la misma categoria; la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en la tarea de extraccion de palabra puente con un formato de prompt concreto; usar otro prompt o expectativa (chat abierto, resumen, traduccion) probablemente producira resultados pobres.
- Idioma restringido al japones; no hay informe de capacidad multilingue.
- Riesgo de alucinacion en la tarea acotada: puede inventar terminos que no aparecen en los documentos recuperados o devolver un `chunk_id` incorrecto si los fragmentos son ambiguos.
- Dependencia del formato de entrada: los resultados son sensibles a la coincidencia con el prompt de `DRAFT_PROMPT_MODE="bridge"`.
- Dependencia de datos con licencias CC BY-SA en el entrenamiento: aunque el modelo se distribuya bajo Apache 2.0, los datasets subyacentes tienen condiciones de atribucion y comparticion que conviene revisar si se generan obras derivadas.
- No se ofrece evidencia publica de evaluacion independiente ni de robustez frente a dominios distintos de Wikipedia en japones.
- El numero de descargas (281) y la ausencia de "likes" indican un uso muy limitado, lo que reduce la validacion externa de la calidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Bridge-bx1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
