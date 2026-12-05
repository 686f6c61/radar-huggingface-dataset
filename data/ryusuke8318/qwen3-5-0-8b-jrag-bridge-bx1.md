# ryusuke8318/Qwen3.5-0.8B-JRAG-Bridge-bx1

## Resumen

Qwen3.5-0.8B-JRAG-Bridge-bx1 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318 en Hugging Face. Su proposito es muy concreto: resolver la primera etapa de preguntas de dos saltos (bridge questions) sobre Wikipedia en japones en un contexto de generacion aumentada por recuperacion (RAG). Dado un prompt con el formato del notebook de envio, el modelo produce un JSON con la "palabra puente" (el nombre que hay que identificar primero) y el identificador del fragmento de donde se extrae.

El modelo no es un asistente generalista, sino una pieza especializada dentro de un pipeline de recuperacion. Con 873.438.784 parametros (aproximadamente 0,87 mil millones) y un repositorio de 1,8 GB en safetensors, esta pensado para ejecutarse en hardware modesto y para integrarse como paso intermedio de un sistema mayor de busqueda y respuesta. Su relevancia actual radica en que demuestra como un modelo pequeno, ajustado con datos generados de forma mecanica (sin intervencion de un LLM generador), puede cubrir una subtarea estrecha de razonamiento multihop con un coste computacional minimo.

La licencia es Apache-2.0, heredada del modelo base, y el unico idioma declarado es el japones. El ajuste se realizo con LoRA de rango 32, tasa de aprendizaje 2e-4, dos epocas y precision bf16, fusionando despues los pesos en el modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajustado con LoRA y pesos fusionados |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con unos 873 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 32, tasa de aprendizaje 2e-4, dos epocas y precision bf16, tras lo cual los adaptadores se fusionaron en los pesos del modelo, de modo que el artefacto distribuido es un modelo denso estandar, no un adaptador separado.

Los datos de entrenamiento son el elemento mas distintivo. Se construyeron 5.380 ejemplos de preguntas de dos saltos combinando preguntas de auto-wiki-qa, JSQuAD, JaQuAD y JEMHopQA, encadenadas mediante el titulo del articulo con reglas y plantillas, sin emplear ningun LLM en la generacion. Cada ejemplo empareja la pregunta compuesta con los materiales de recuperacion correspondientes, y la salida objetivo es unicamente la respuesta de la primera etapa, es decir, la palabra puente. El conjunto de evaluacion propio (dev/test) y los fragmentos de evidencia de las preguntas de verificacion quedaron excluidos del entrenamiento, y no se utilizo el fichero de preguntas del concurso. La entrada replica el formato de prompt del notebook de envio en modo `DRAFT_PROMPT_MODE="bridge"`, y la salida es un objeto JSON con las claves `answer` y `chunk_id`.

## Capacidades

- Extraccion de la palabra puente en preguntas de dos saltos sobre Wikipedia en japones: identifica el nombre intermedio necesario antes de resolver la pregunta final.
- Generacion de salida estructurada en JSON con los campos `answer` y `chunk_id`, lo que facilita su consumo programatico en pipelines.
- Seleccion del fragmento de evidencia: devuelve el identificador del chunk del que procede la respuesta puente.
- Procesamiento de contexto de recuperacion: recibe resultados de busqueda como material de referencia y opera sobre ellos.
- Uso como subcomponente de un sistema RAG multietapa, no como generador de respuesta final.
- Capacidades multilingues limitadas: el modelo esta entrenado y declarado exclusivamente para japones.
- No se documenta soporte de tool calling, function calling, agentes autonomas, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Recuperacion multihop en buscadores documentales: el modelo se inserta como primer paso para transformar una pregunta compuesta ("quien dirigio la pelicula basada en la novela de X") en una consulta intermedia con la entidad puente, que despues se usa para una segunda busqueda.
- Sistemas RAG sobre Wikipedia japonesa: al devolver `chunk_id` junto con la respuesta, permite trazar la evidencia y encadenar una segunda fase de recuperacion y generacion con un modelo mayor.
- Desambiguacion de entidades en pipelines de QA: la palabra puente actua como ancla para resolver referencias ambiguas antes de responder.
- Preprocesado de preguntas para motores de busqueda: integrado en un backend que reescribe consultas de usuarios en subconsultas mas especificas y ejecutables.
- Evaluacion y prototipado de arquitecturas RAG: su tamano reducido (menos de mil millones de parametros) permite iterar rapidamente sobre el diseno del pipeline sin coste elevado de inferencia.
- Despliegue en entornos con recursos limitados: al caber en una sola GPU de consumo, sirve para demos locales o servicios internos de bajo trafico donde no se justifica un modelo grande.
- Generacion de datos de entrenamiento para etapas posteriores: sus salidas puente pueden alimentar el entrenamiento de un modelo de respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 873 millones de parametros ocupan aproximadamente 1,75 GB de pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y lote.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para servicio concurrente, A10, L4 o A100 con batching.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas consumer modernas con 6 GB o mas.
- Opciones de despliegue: vLLM, TGI, transformers con PyTorch, llama.cpp u Ollama si se convierte a GGUF (no se distribuye conversion oficial). El formato nativo es safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la inferencia es de baja latencia en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Bridge-bx1 | 873.438.784 | no disponible | Ajuste especializado en puente RAG japones | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 mil millones | no disponible | Modelo generalista multilingue | Apache-2.0 | Hugging Face |
| Modelos de QA japoneses de tamano similar | no disponible | no disponible | QA extractivo o generativo | variable | no disponible |

La comparacion directa con alternativas especializadas en japones no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es funcional: el ajuste restringe el comportamiento a una tarea concreta y a un formato de salida JSON especifico, a cambio de perder generalidad.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del formato de prompt del notebook de envio y de la tarea de palabra puente, su comportamiento no esta garantizado.
- Idioma unico: solo japones; no se ha validado su uso en castellano ni en otras lenguas.
- Datos de entrenamiento generados por reglas y plantillas, no por un LLM: la diversidad linguistica de las preguntas es limitada y puede no cubrir formulaciones reales de usuarios.
- Riesgo de alucinacion en la identificacion de la entidad puente, especialmente si los fragmentos recuperados no contienen la informacion necesaria.
- Tamano reducido: menor capacidad de razonamiento complejo que modelos de mayor escala en preguntas multihop especialmente dificiles.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Dependencia de la calidad del recuperador: si los chunks de entrada son irrelevantes, la salida sera incorrecta.
- El autor declara que no uso el fichero de preguntas del concurso en el entrenamiento, pero no se aporta auditoria independiente.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia de los datos de entrenamiento (JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa son CC BY-SA en distintas versiones), lo que puede imponer obligaciones de atribucion y comparticion sobre obras derivadas.
- No se distribuyen cuantizaciones oficiales; convertir a GGUF es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Bridge-bx1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
