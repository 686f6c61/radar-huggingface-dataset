# nlpai-lab/LEAN-large

## Resumen

LEAN-large es un compresor de contexto extractivo de tipo ligero, disenado especificamente para canalizaciones de generacion aumentada por recuperacion (RAG). Lo desarrolla el grupo nlpai-lab y se presenta en el articulo "LEAN: Lightweight Evidence Extraction for Advanced Context Compression through Goal-aligned Training" (arXiv:2612.03679), aceptado en AAAI 2027. El modelo resuelve el problema del exceso de contexto en RAG: en lugar de enviar al lector todos los pasajes recuperados, decide a nivel de frase que oraciones conservar y cuales descartar, produciendo un contexto comprimido que es un subconjunto literal del texto original.

Tecnicamente es un encoder ModernBERT-large (395M parametros) con pooling de atencion de 8 cabezas y una cabeza de decision keep/drop. Se entrena en dos fases: un calentamiento supervisado sobre hechos de soporte de HotpotQA y un ajuste con RLOO contra un lector congelado Llama-3.1-8B-Instruct, usando una recompensa que combina EM y F1 penalizando la proporcion de frases conservadas. Admite hasta 512 tokens por par (pregunta, pasaje) y procesa cada pasaje en una sola pasada del encoder.

Su relevancia actual radica en que reduce el coste y la latencia de las canalizaciones RAG sin degradar la calidad de la respuesta, manteniendo la trazabilidad (el contexto comprimido es texto original, no una reescritura generativa). Con licencia MIT y solo 1,6 GB de pesos, es facil de desplegar como paso previo al lector en sistemas de pregunta-respuesta sobre documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT-large con pooling de atencion (8 cabezas) y cabeza keep/drop |
| Parametros totales | 394.781.696 (aprox. 395M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por entrada (pregunta + pasaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; soporta bfloat16 en carga) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (encoder base ModernBERT-large bajo Apache 2.0) |
| Formato de pesos | safetensors |
| Modelo base | answerdotai/ModernBERT-large |
| Tamano del repositorio | 1,6 GB |
| Tarea (pipeline) | question-answering / compresion de contexto |
| Datasets de entrenamiento | hotpotqa/hotpot_qa, google-research-datasets/natural_questions |

## Arquitectura y entrenamiento

LEAN-large parte de un encoder ModernBERT-large, al que se anaden un pooling de atencion de 8 cabezas y una cabeza de clasificacion binaria keep/drop por frase. La innovacion clave es que la pregunta y todas las frases de un pasaje se codifican juntas en una unica pasada del encoder; todas las decisiones de conservar o descartar se derivan de esa misma pasada, lo que reduce el coste computacional frente a enfoques que evaluan cada frase por separado.

El entrenamiento sigue la receta de LEAN-base en dos etapas. Primero, un calentamiento supervisado sobre los hechos de soporte de HotpotQA. Despues, la politica se optimiza con RLOO (REINFORCE leave-one-out) contra un lector congelado Llama-3.1-8B-Instruct, con la recompensa `EM + F1 - F1^2 * (frases conservadas / frases totales)`, que premia la calidad de la respuesta final y penaliza conservar demasiado texto. Los datos se dividieron con spaCy `en_core_web_sm`, incorporando el titulo del pasaje en su primera frase con el formato `"{titulo}\n{frase}"`. La decodificacion en inferencia es codiciosa (argmax).

## Capacidades

- Compresion extractiva de contexto a nivel de frase: conserva o descarta oraciones completas de los pasajes recuperados, garantizando que el contexto comprimido sea un subconjunto literal del original.
- Decision keep/drop en una sola pasada del encoder por pasaje, con hasta 512 tokens por entrada (pregunta + pasaje).
- Optimizacion orientada al lector: la politica se entrena contra las respuestas de un lector concreto (Llama-3.1-8B-Instruct), no solo para relevancia superficial.
- Procesamiento por lotes de multiples pasajes con soporte de bfloat16 y Flash Attention 2 para mayor rendimiento.
- Integracion como paso previo en canalizaciones RAG de pregunta-respuesta sobre documentacion en ingles.
- No genera texto: es un modulo de seleccion, no un modelo generativo.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).

## Casos de uso

- Canalizaciones RAG sobre documentacion tecnica: se recuperan N pasajes y LEAN-large elimina las frases irrelevantes antes de enviar el contexto al lector, reduciendo tokens de entrada y coste por consulta manteniendo las oraciones de evidencia.
- Pregunta-respuesta multi-salto: en dominios como HotpotQA, donde la respuesta requiere combinar hechos de varios documentos, el modelo conserva las frases de soporte y descarta el ruido, mejorando la precision del lector.
- Reduccion de latencia en atencion al cliente automatizada: al comprimir el contexto recuperado de bases de conocimiento, se acorta el prompt del LLM y baja la latencia de respuesta en conversaciones multi-turno.
- Sistemas de busqueda documental con trazabilidad: como el contexto comprimido es texto original, permite citar literalmente las frases conservadas en la respuesta final, algo que la compresion abstractiva no garantiza.
- Preprocesado en pipelines de CI/CD para asistentes de codigo: comprime fragmentos de documentacion o issues recuperados antes de pasarlos al modelo generador, reduciendo el consumo de contexto.
- Investigacion en compresion de contexto: sirve como referencia reproducible (licencia MIT, codigo en GitHub) para comparar politicas extractivas frente a compresores abstractivos en experimentos de RAG.
- Despliegue en hardware modesto: con 395M parametros y 1,6 GB de pesos, puede ejecutarse en una GPU consumer para preprocesar lotes de pasajes en entornos de prototipado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de LEAN-large en la informacion disponible. La model card indica que los resultados del articulo se reportan con LEAN-base y remite a su model card para la comparacion con compresores de referencia (la figura del repositorio muestra EM, tasa de compresion y latencia de compresion de LEAN-base frente a siete compresores en 2WikiMultihopQA con 5 a 20 pasajes), pero no se proporcionan cifras numericas de LEAN-large.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en bfloat16 (395M parametros) y alrededor de 1,6 GB en float32; con overhead de activaciones y lotes, se recomienda 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 y H100. Para maximizar throughput, usar bfloat16 y Flash Attention 2.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior).
- Opciones de despliegue: la clase del modelo reside en el repositorio de GitHub (no en `transformers`); se carga con `SentenceCompressor.from_checkpoint(path)` y se ejecuta con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles como cifras concretas; la model card recomienda cargar en GPU con bfloat16 y Flash Attention 2 y procesar pasajes por lotes para mejorar el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LEAN-large | 395M | 512 tokens por (pregunta, pasaje) | Compresion extractiva a nivel de frase, entrenada contra lector | MIT | Hugging Face + GitHub |
| LEAN-base | no disponible en la informacion | no disponible | Misma receta con encoder base | MIT | Hugging Face |
| Compresores abstractivos (genericos) | variable | variable | Reescriben el contexto con un modelo generativo | variable | variable |

No se dispone de datos numericos de rendimiento de LEAN-large ni de comparaciones cuantitativas con alternativas concretas en la informacion proporcionada; la comparacion cualitativa se limita a LEAN-base (misma receta, encoder menor) y a compresores abstractivos genericos, que reescriben el contexto en lugar de seleccionar frases literales.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni evaluado para otros idiomas.
- Ventana de 512 tokens por par (pregunta, pasaje): pasajes mas largos deben dividirse y las frases que excedan el limite pueden quedar fuera de la decision.
- Al ser extractivo, no puede reformular ni resumir: si la evidencia esta repartida de forma que ninguna frase individual sea suficiente, la compresion puede perder informacion.
- La politica esta optimizada contra un lector concreto (Llama-3.1-8B-Instruct); el rendimiento puede degradarse con otros lectores o tareas distintas de pregunta-respuesta.
- Riesgo de descartar frases relevantes por errores de clasificacion (falsos negativos), lo que afecta directamente a la calidad de la respuesta final.
- No es un modelo generativo: no debe usarse para responder preguntas por si mismo, solo para seleccionar contexto.
- La clase del modelo no esta integrada en `transformers`; requiere clonar el repositorio de GitHub, lo que anade complejidad de despliegue y mantenimiento.
- Licencia MIT permisiva para uso comercial, pero el encoder base ModernBERT-large esta bajo Apache 2.0; conviene revisar ambas licencias en productos derivados.
- No se han publicado cifras de benchmarks ni de latencia para esta variante concreta, por lo que la evaluacion en produccion debe hacerse con datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nlpai-lab/LEAN-large
- Modelo base LEAN-base: https://huggingface.co/nlpai-lab/LEAN-base
- Repositorio GitHub: https://github.com/dltmddbs100/LEAN
- Articulo arXiv: https://arxiv.org/abs/2612.03679
- Conferencia AAAI 2027: https://aaai.org/conference/aaai/aaai-27/
- Encoder base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Dataset Natural Questions: https://huggingface.co/datasets/google-research-datasets/natural_questions
