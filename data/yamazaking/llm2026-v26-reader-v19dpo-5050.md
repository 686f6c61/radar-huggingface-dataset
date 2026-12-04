# yamazaking/llm2026-v26-reader-v19dpo-5050

## Resumen

`yamazaking/llm2026-v26-reader-v19dpo-5050` es un modelo de lenguaje de 852.985.920 parametros (~0,85B) especializado en respuesta extractiva sobre contexto recuperado (RAG) en japones. Lo desarrolla el usuario yamazaking en el marco del curso LLM Course 2 (2026) del laboratorio Matsuo-Iwasawa, concretamente para la competicion final de RAG identificada como `v26` (run `2611261718_v26`). No es un modelo de proposito general: su funcion es recibir fragmentos de Wikipedia recuperados y emitir una respuesta en JSON con los campos `answer` y `chunk_id`.

Tecnicamente es un fine-tune del modelo base `Qwen/Qwen3.5-0.8B` (licencia Apache-2.0, revision `2fc06364715b967f1860aea9cf38778875588b17`) construido mediante un merge de pesos 50/50 entre dos derivados: un modelo SFT alineado a recuperacion (`v19`, LoRA fusionado sobre el base) y un modelo SFT + DPO on-policy (`v23_dpo`, tambien LoRA fusionado sobre el base). El resultado conserva la arquitectura original del base (473 tensores, sin modificaciones de arquitectura ni de plantilla de chat) y anade un comportamiento muy especifico de citacion de chunks.

Su relevancia es acotada pero clara: es un ejemplo reproducible y de bajo coste (todo el pipeline se ejecuto en Google Colab) de como un modelo sub-1B puede especializarse en una tarea RAG concreta mediante SFT, DPO on-policy y merging de pesos. Con 4 descargas y 0 likes en el momento de la consulta, es un artefacto de competicion academica, no un modelo orientado a produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B; 473 tensores, sin arquitectura custom) |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se listan GGUF ni variantes cuantizadas) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Qwen/Qwen3.5-0.8B`, un transformer decoder-only de aproximadamente 0,85B parametros. La model card explicita que se mantienen los 473 tensores originales, que el LoRA se fusiono en los pesos del base y que no hay arquitectura custom ni modificacion de la plantilla de chat. El entrenamiento se articula en tres piezas: un SFT alineado a recuperacion (`v19`), un SFT + DPO on-policy (`v23_dpo`) y un merge final de pesos al 50/50 entre ambos (`reader_v19dpo_5050`). Todo el procesamiento de datos, entrenamiento, merging e inferencia se ejecuto en Google Colab.

Los datos de entrenamiento son exclusivamente los de la lista oficial permitida del curso: NIILC QA (CC BY-SA 4.0), `cl-nagoya/auto-wiki-qa` (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JSQuAD/JGLUE (CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0) y el corpus de chunks de Wikipedia distribuido en `bumbuboon/llm-course-final-2026` (derivado de Wikipedia japonesa, CC BY-SA 4.0). Sobre `auto-wiki-qa` y el corpus se generaron composiciones sinteticas multi-hop de forma mecanica. No se redistribuye contenido de datasets en el repositorio. La model card declara que las preguntas de test de la competicion nunca se visualizaron ni se usaron durante el entrenamiento o la seleccion del modelo. No se especifica el numero de tokens de entrenamiento ni la composicion exacta de las mezclas.

## Capacidades

- Generacion de respuestas extractivas en japones sobre contexto recuperado (chunks de Wikipedia).
- Salida estructurada en JSON con los campos `answer` y `chunk_id`, lo que permite trazabilidad directa de la cita.
- Alineacion a recuperacion: el modelo esta entrenado para trabajar con el pipeline oficial de inferencia RAG y citar el fragmento correcto.
- Razonamiento multi-hop mecanico: parte del entrenamiento incluye composiciones sinteticas multi-hop derivadas de `auto-wiki-qa` y del corpus distribuido.
- Preferencia optimizada con DPO on-policy en una de las ramas del merge, orientada a mejorar la calidad de la respuesta frente a alternativas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning general: no disponible (la unica capacidad multi-paso documentada es la composicion multi-hop de entrenamiento).
- Capacidades multilingues: solo japones declarado.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Respuesta extractiva sobre Wikipedia japonesa en un pipeline RAG: el modelo recibe los chunks recuperados y devuelve `answer` junto con el `chunk_id` de origen, lo que facilita la verificacion de la cita en sistemas de pregunta-respuesta documental.
- Evaluacion academica de pipelines RAG: sirve como "reader" de referencia en experimentos donde se quiere medir el impacto del retriever aislando la calidad del generador, al estar entrenado contra el corpus y el pipeline oficiales del curso.
- Prototipado de asistentes documentales en japones con presupuesto minimo: al ser un modelo de ~0,85B, puede ejecutarse en hardware modesto y desplegarse en entornos de desarrollo o notebooks, adecuado para pruebas de concepto.
- Generacion de citas verificables: la salida JSON con `chunk_id` permite construir interfaces que enlacen cada respuesta a su fragmento fuente, util en herramientas internas de consulta normativa o documental.
- Filtrado y seleccion de contexto: el modelo puede emplearse para comprobar si un chunk recuperado responde efectivamente a la pregunta, como paso intermedio de re-ranking en un pipeline mas amplio.
- Base para experimentos de DPO y merging: dado que documenta el proceso SFT + DPO on-policy + merge 50/50, sirve como punto de partida reproducible para quien quiera replicar tecnicas de alineacion en modelos pequenos.
- Educacion e investigacion: material didactico para cursos de LLM que ensenen a adaptar un modelo base a una tarea RAG concreta con recursos limitados (Colab).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (~0,85B parametros) y el repo en safetensors de 1,7 GB, la inferencia en fp16 requeriria del orden de 2 GB de pesos mas overhead de activaciones y KV cache, aunque esta cifra no la proporciona la model card.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia poder alojar el modelo en fp16; no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: previsiblemente si, dado el tamano sub-1B, pero no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no se listan en la model card (no hay referencias a vLLM, llama.cpp, Ollama ni TGI). El unico entorno documentado es Google Colab con el pipeline oficial de inferencia RAG.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| yamazaking/llm2026-v26-reader-v19dpo-5050 | ~0,85B | no disponible | ja | Apache-2.0 | Reader RAG extractivo (JSON con chunk_id) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Apache-2.0 | Modelo de proposito general |
| Alternativas RAG japonesas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base del que deriva. No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: esta entrenado para responder en JSON (`answer`, `chunk_id`) sobre chunks recuperados; usarlo como chatbot general o fuera del pipeline RAG oficial probablemente produzca resultados pobres.
- Solo japones: no se declaran capacidades en otros idiomas, incluido el castellano.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con contextos largos ni con muchos chunks simultaneos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no sustentadas en los chunks; la salida con `chunk_id` ayuda a detectarlo, pero no lo elimina.
- Sesgos: no documentados en la model card; al entrenarse sobre Wikipedia japonesa y datasets QA academicos, hereda los sesgos de esas fuentes.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datasets de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0) con obligaciones de atribucion y compartir-igual; conviene revisar la compatibilidad si se redistribuye o se usa comercialmente un derivado.
- Artefacto de competicion: con 4 descargas y 0 likes, no hay evidencia de uso en produccion ni de validacion externa; la model card declara que las preguntas de test no se usaron, pero no se aportan metricas publicas.
- Sin datos de cuantizacion ni de despliegue: no hay GGUF ni instrucciones para vLLM, llama.cpp u Ollama, lo que anade trabajo de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yamazaking/llm2026-v26-reader-v19dpo-5050
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset del corpus distribuido: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- NIILC QA: https://github.com/mynlp/niilc-qa
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
