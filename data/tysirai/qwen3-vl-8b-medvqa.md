# tysirai/Qwen3-VL-8B-MedVQA

## Resumen

Qwen3-VL-8B-MedVQA es una variante de Qwen3-VL-8B-Instruct publicada por TysirAI (tysirai) orientada a respuesta visual a preguntas en el ambito medico (medical VQA). No se trata de un modelo entrenado desde cero: la model card indica explicitamente que es un uso zero-shot del checkpoint Qwen/Qwen3-VL-8B-Instruct (commit 0c351dd01ed8), cuyos pesos se cargan desde el repositorio original y no se copian en este. El modelo resuelve la tarea de responder preguntas cortas sobre imagenes medicas (por ejemplo, radiografias) con respuestas de una palabra o frase breve.

La relevancia de esta ficha es doble: por un lado, ofrece una receta reproducible de evaluacion de un VLM generalista de 8B en benchmarks medicos (VQA-RAD y SLAKE) con prompting fijo y decodificacion greedy; por otro, deja claro que no hay entrenamiento especifico ni datos de entrenamiento divulgados, por lo que su utilidad practica es la de un baseline de referencia mas que la de un modelo clinico. Se publica bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen3-VL-8B-Instruct (transformer multimodal, vision-language) |
| Parametros totales | 8B (segun el identificador del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (la evaluacion usa pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no divulgados |
| Formato de pesos | safetensors (el repo referencia los pesos externos de Qwen/Qwen3-VL-8B-Instruct) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Instruct, un modelo de lenguaje multimodal capaz de procesar imagenes y texto y generar texto. La model card no describe en detalle la arquitectura interna, la longitud de contexto ni la composicion del dataset; solo remite al informe tecnico de Qwen3-VL (Bai et al., arXiv:2511.21631, 2025) para los detalles del modelo base.

No hay entrenamiento adicional documentado para la tarea medica: la ficha describe un uso zero-shot del checkpoint instruct. El procedimiento de evaluacion fija un prompt concreto (medvqa_short_v1), que anade a cada pregunta la instruccion "Answer with one word or a short phrase.", con decodificacion greedy, un maximo de 32 tokens nuevos, pesos en bfloat16 y un parser (medvqa.AnswerParser@1) que toma la primera linea no vacia como respuesta. La model card advierte de que los datos de entrenamiento del modelo base no se divulgan, por lo que no se puede descartar contaminacion con imagenes o preguntas de VQA-RAD o SLAKE. Tambien indica que las comprobaciones de fidelidad se realizaron en AMD Instinct MI300X con imagenes sinteticas y que un VLM puede responder de forma distinta en otro dispositivo o version de libreria.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas, con respuestas de una palabra o frase corta.
- Procesamiento conjunto de imagen y texto como entrada (slot `images` de tipo image y slot `questions` de tipo text).
- Generacion de texto condicionada a la imagen, con decodificacion greedy y limite de 32 tokens nuevos en la configuracion evaluada.
- Salida estructurada: `text:answers` (respuestas) y `text:clean` (tensor booleano de limpieza por muestra).
- Capacidades generales heredadas de Qwen3-VL-8B-Instruct (razonamiento, codigo, multilingue, tool calling) no estan documentadas en esta ficha y deben consultarse en la model card del modelo base.
- No se documenta modo de razonamiento extendido, soporte de audio ni capacidades de agente en esta variante.

## Casos de uso

- Baseline de evaluacion en VQA medica: usar el modelo con el prompt medvqa_short_v1 y decodificacion greedy para reproducir las cifras publicadas en VQA-RAD y SLAKE y comparar nuevas variantes o prompts contra una referencia fija.
- Investigacion sobre prompting en dominios clinicos: medir el efecto de instrucciones de formato ("Answer with one word or a short phrase.") en la exactitud de respuestas abiertas y cerradas, gracias a que la receta de evaluacion esta completamente especificada.
- Prototipado de asistentes de lectura de imagen radiologica: generar descripciones breves de hallazgos en imagenes de prueba para validar pipelines de ingesta y postprocesado antes de pasar a modelos especializados.
- Generacion de datos sinteticos de entrenamiento: producir pares pregunta-respuesta sobre imagenes medicas de dominio publico para aumentar datasets de VQA, con revision humana obligatoria.
- Analisis de robustez y fidelidad: comparar las respuestas del modelo entre dispositivos (por ejemplo, MI300X frente a GPU NVIDIA) y versiones de libreria, dado que la model card advierte de posibles diferencias.
- Filtrado y anotacion asistida en conjuntos de imagenes medicas: clasificar imagenes por la respuesta generada a preguntas cerradas (si/no) y priorizar casos para revision por especialistas.
- Docencia y demostraciones: ilustrar en un aula o taller las limitaciones de los VLM generalistas en tareas clinicas, usando las metricas de exactitud abierta (21,0 en VQA-RAD) como evidencia cuantitativa.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) en el model-index de la model card:

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test, v1) | exact_match | 50,33 |
| VQA-RAD (test, v1) | exact_match_closed | 73,71 |
| VQA-RAD (test, v1) | exact_match_open | 21,00 |
| VQA-RAD (test, v1) | token_recall | 55,06 |
| VQA-RAD (test, v1) | token_recall_closed | 73,71 |
| VQA-RAD (test, v1) | token_recall_open | 31,67 |
| SLAKE (test, v1) | exact_match | 54,95 |
| SLAKE (test, v1) | exact_match_closed | 76,20 |
| SLAKE (test, v1) | exact_match_open | 41,24 |
| SLAKE (test, v1) | token_recall | 60,83 |
| SLAKE (test, v1) | token_recall_closed | 76,92 |
| SLAKE (test, v1) | token_recall_open | 50,45 |

Las medias publicadas para `medvqa/vqa-rad@v1 average` y `medvqa/slake@v1 average` (revision 2026.1) coinciden con los valores anteriores. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia general para un VLM de 8B en bfloat16 se situa en torno a 16-20 GB, y en cuantizaciones de 4-8 bits puede bajar a 6-10 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; la model card solo menciona que las comprobaciones de fidelidad se ejecutaron en AMD Instinct MI300X.
- Cabe en GPU de consumo: no confirmado; por tamano del modelo base (8B) seria viable en tarjetas con 16 GB o mas en cuantizacion, pero no hay datos del autor.
- Opciones de despliegue: la model card documenta la libreria `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-8B-MedVQA@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de VQA medica del mismo tamano. Como referencia estructural, el modelo base Qwen/Qwen3-VL-8B-Instruct (Apache-2.0, pesos externos referenciados en el commit 0c351dd01ed8) es la alternativa directa, ya que esta variante no modifica los pesos.

| Modelo | Parametros | Contexto | Rendimiento VQA-RAD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-8B-MedVQA | 8B (base) | no disponible | exact_match 50,33 (declarado) | Apache-2.0 | Hugging Face (repo de 0,0 GB, pesos externos) |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros VLM medicos de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion, no un dispositivo medico: la model card prohibe explicitamente su uso para diagnostico.
- No hay entrenamiento especifico en dominio medico documentado; el rendimiento proviene de un uso zero-shot del modelo base.
- Los datos de entrenamiento del modelo base no se divulgan, por lo que no se puede descartar contaminacion con VQA-RAD o SLAKE.
- Las metricas de exactitud abierta son bajas (21,00 en VQA-RAD y 41,24 en SLAKE), lo que indica una capacidad limitada para respuestas libres.
- Riesgo de alucinacion en descripciones de imagenes medicas no cuantificado en la informacion disponible.
- Las respuestas pueden variar segun el dispositivo y la version de la libreria; la fidelidad solo se comprobo en AMD Instinct MI300X con imagenes sinteticas.
- El repositorio no contiene los pesos (tamano 0,0 GB): la inferencia depende de cargar Qwen/Qwen3-VL-8B-Instruct desde su propio repositorio, con la disponibilidad y los terminos de ese repositorio.
- La licencia Apache-2.0 cubre codigo y pesos, pero no los datos de entrenamiento (no divulgados).
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-MedVQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Commit del modelo base referenciado: 0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631, 2025 (https://arxiv.org/abs/2511.21631)
- Resultados VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
