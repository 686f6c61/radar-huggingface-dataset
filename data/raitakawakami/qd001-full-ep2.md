# raitakawakami/qd001-full-ep2

## Resumen

qd001-full-ep2 es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario raitakawakami. Se trata de un modelo de 873 millones de parametros orientado a una tarea muy concreta dentro de un pipeline de generacion aumentada por recuperacion (RAG) en japones: generar una pregunta auxiliar (denominada Q1) que sirva para reordenar los candidatos de una primera busqueda documental, o bien indicar que la pregunta original no requiere descomposicion. El modelo no es un asistente generalista, sino un componente especializado de un sistema RAG.

El modelo se construye mediante LoRA sobre el modelo base y posteriormente se fusionan los pesos del segundo epoch con los pesos originales, dando como resultado un checkpoint denso en formato safetensors. La arquitectura subyacente es la del Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text, aunque el ajuste se centra en texto japones. La licencia es Apache-2.0 y el idioma declarado es unicamente el japones.

Su relevancia es limitada fuera del contexto academico del que procede (un curso de LLM de 2026). Es un ejemplo de finetune de proposito muy especifico, con pocas descargas y sin datos publicados de rendimiento, por lo que debe evaluarse como una pieza de investigacion mas que como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-0.8B |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Metodo de ajuste | LoRA fusionado con los pesos base (epoch 2) |
| Tamano del repositorio | 1,8 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer multimodal capaz de procesar imagen y texto. Sobre esa base, el autor aplica un ajuste con LoRA y fusiona el delta del segundo epoch en los pesos originales, de modo que el artefacto distribuido es un modelo denso convencional cargable con transformers, sin necesidad de adaptadores separados.

El entrenamiento se orienta a una unica tarea: dada una pregunta y un conjunto de candidatos de una primera recuperacion, generar una pregunta auxiliar Q1 que ayude a reordenar dichos candidatos, o bien devolver una indicacion de que no hace falta descomponer la consulta. Los datos de entrenamiento provienen de varias fuentes japonesas: JEMHopQA (preguntas multietapa), JaQuAD y TyDi QA en japones (preguntas de un solo salto, usadas como ejemplos de "no descomponer"), cl-nagoya/auto-wiki-qa y los chunks distribuidos del curso (derivados de Wikipedia en japones) para construir ejemplos que requieren varias fuentes. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de preguntas auxiliares (Q1) para reordenar candidatos en un pipeline RAG en japones.
- Clasificacion implicita de la consulta: decide si la pregunta requiere descomposicion o no.
- Procesamiento de entrada multimodal imagen-texto, heredado del modelo base (aunque el ajuste se centra en texto).
- Generacion de texto en japones.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- Capacidad multilingue limitada al japones segun la model card.
- No se documenta modo de razonamiento (thinking) explicito ni otras capacidades especiales.

## Casos de uso

- Reordenacion de candidatos en RAG japones: el modelo recibe la pregunta original y los fragmentos recuperados, y genera una Q1 que se usa como consulta secundaria para reordenar esos candidatos antes de la generacion final.
- Enrutado de consultas en pipelines RAG: cuando la pregunta es de un solo salto, el modelo devuelve la indicacion de que no hace falta descomponer, evitando pasos innecesarios en el pipeline.
- Experimentacion academica: sirve como referencia para estudiar el ajuste LoRA de un modelo pequeno a una tarea de descomposicion de consultas.
- Prototipado de sistemas de busqueda documental en japones: util para validar la idea de preguntas auxiliares de reordenacion antes de invertir en modelos mayores.
- Evaluacion comparativa de tecnicas de query decomposition: al ser un modelo de 0,87B, es barato de ejecutar en experimentos controlados.
- Docencia y reproduccion de resultados: el modelo y sus fuentes de datos estan documentados, lo que facilita reproducir el flujo de entrenamiento en un entorno educativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; cabe holgadamente en GPUs de consumo.
- Cuantizacion: no documentada por el autor, pero al ser un modelo de 0,87B es viable en 8 bits o 4 bits con herramientas estandar.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090); tambien A100 o H100 si se despliega a gran escala, aunque es sobredimensionado para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI son opciones plausibles, aunque el autor no las documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qd001-full-ep2 | 873 M | no disponible | Generacion de Q1 para RAG en japones | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | Modelo multimodal generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en query decomposition | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas especializadas equivalentes.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: no es un asistente generalista y su uso fuera de la tarea de generacion de Q1 para RAG en japones no esta validado.
- Idioma limitado al japones segun la model card.
- Riesgo de alucinacion en la generacion de preguntas auxiliares, especialmente si los candidatos recuperados son irrelevantes.
- Sesgos potenciales derivados de los datasets de entrenamiento (JEMHopQA, JaQuAD, TyDi QA, auto-wiki-qa y chunks de Wikipedia en japones), no documentados por el autor.
- Sin datos publicados de benchmarks, evaluacion humana ni metricas de calidad.
- Longitud de contexto no documentada; conviene verificarla contra el modelo base antes de usarlo con entradas largas.
- Licencia Apache-2.0 permite uso comercial, pero las fuentes de datos incluyen material con licencias CC BY-SA (3.0 y 4.0), lo que puede afectar a la redistribucion de derivados.
- Modelo con muy pocas descargas y sin validacion externa; no recomendado como componente critico en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raitakawakami/qd001-full-ep2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0 Unported: https://creativecommons.org/licenses/by-sa/3.0/
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Chunks del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
