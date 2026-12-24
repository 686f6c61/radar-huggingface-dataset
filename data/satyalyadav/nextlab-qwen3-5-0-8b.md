# satyalyadav/nextlab-qwen3.5-0.8b

## Resumen

Next Lab Qwen3.5-0.8B es un ajuste fino completo en BF16 del modelo base Qwen/Qwen3.5-0.8B, desarrollado por satyalyadav en el marco del proyecto ASU Next Lab (Arizona State University) y publicado el 11 de diciembre de 2026. Su proposito es la generacion aumentada por recuperacion (RAG) conversacional y la respuesta a preguntas con base documental (grounded question answering) sobre el corpus privado de Next Lab, con citas verificables y rechazos honestos cuando el contexto no basta.

El modelo tiene 752.393.024 parametros y hereda la arquitectura `qwen3_5_text` del base, con licencia Apache 2.0 y soporte unicamente en ingles. Se distribuye en dos formatos: pesos BF16 en `model.safetensors` (repo de 2.3 GB) y un GGUF Q8_0 de 775 MB que cabe en una GPU de portatil con 4 GB de VRAM, lo que lo hace apto para inferencia local con `llama.cpp`.

El interes practico reside en su excelente comportamiento para rechazar preguntas sin soporte documental: en el benchmark de desarrollo de 70 preguntas obtiene 9/11 rechazos honestos frente a los 2/11 del modelo base, y 54/54 citas validas en las respuestas con recuperacion. Es un caso poco comun de ajuste fino orientado a la fiabilidad citacional mas que a capacidades generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (familia Qwen3.5, transformer decoder-only) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF); no se publican otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) en BF16 del checkpoint Qwen/Qwen3.5-0.8B en la revision `2fc06364715b967f1860aea9cf38778875588b17`. El entrenamiento se llevo a cabo en el cluster Sol de ASU Research Computing utilizando perdida token-mean sobre ventanas de acumulacion, ponderacion calibrada del primer token, ejemplos de rechazo con negativos duros no conflictivos y ejemplos de atribucion de dos entidades. Los pesos publicados combinan tres checkpoints de la misma ola de entrenamiento mediante fusion lineal en el espacio de pesos.

El ajuste esta orientado a `grounded-generation`: el modelo recibe pasajes recuperados y debe responder con hechos exigidos y citas validas, o declinar de forma explicita si la informacion no aparece en el contexto. La model card no detalla la arquitectura interna mas alla del identificador `qwen3_5_text`, ni si el entrenamiento incluyo RLHF o DPO; en la informacion disponible no se indica ninguno de los dos.

## Capacidades

- Generacion de texto y respuesta a preguntas con base documental (grounded QA) en ingles.
- RAG conversacional multi-turno con recuperacion hibrida BM25 y busqueda densa (top 5 pasajes en el benchmark publicado).
- Generacion de citas atribuidas a los pasajes proporcionados: 54/54 citas validas en el conjunto de desarrollo.
- Rechazo explicito de preguntas no respondibles: 9/11 en el benchmark frente a 2/11 del base.
- Modo closed-book funcionalmente desactivado: 2/70 aciertos totales y 0/59 en preguntas respondibles.
- No se documentan capacidades de codigo, matematicas, vision, tool calling ni razonamiento multi-paso en la informacion disponible.
- Compatible con endpoints y con `llama-server`; existe una guia de asistente local y una demo Gradio asociada al proyecto Next Lab.

## Casos de uso

- Asistente documental interno sobre el corpus Next Lab: con los pasajes recuperados como contexto, el modelo responde con hechos exigidos y citas validas, y declina cuando la informacion no aparece, evitando respuestas especulativas.
- Linea base de evaluacion de pipelines RAG: su separacion clara entre respuestas correctas, rechazos honestos (9/11) y citas validas (54/54) permite usar el checkpoint como referencia para comparar recuperadores y estrategias de chunking.
- Despliegue local en portatil con GPU de 4 GB de VRAM: el GGUF Q8_0 de 775 MB cabe holgadamente y permite servir un asistente de preguntas y respuestas sin conexion con `llama.cpp` y la API OpenAI-compatible de `llama-server`.
- Demo educativa en entorno universitario: el proyecto ASU Next Lab incluye una demo Gradio (`demo/run.sh --config configs/demo.toml`) pensada para ilustrar RAG con citas y rechazo controlado ante estudiantes.
- Filtrado de respuestas en entornos regulados: el entrenamiento con negativos duros de rechazo reduce la tendencia a completar huecos de informacion, lo que resulta util para escenarios donde una respuesta sin respaldo documental es mas danina que una negativa.
- Investigacion sobre atribucion de entidades: los ejemplos de atribucion de dos entidades usados en el entrenamiento permiten estudiar como un modelo de 0,75B gestiona la asignacion correcta de hechos a fuentes.

## Benchmarks y rendimiento

El autor publica un benchmark fijo de desarrollo con 70 preguntas. Los runs con recuperacion emplean los mismos 5 pasajes superiores de una busqueda hibrida (BM25 y densa). La evaluacion comprueba hechos exigidos, validez de citas y rechazos apropiados, con decodificacion greedy.

| Modelo | Precision estricta dev | Respondibles | Rechazos honestos | Citas validas | Respondibles closed-book |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base Qwen3.5-0.8B (sin RAG) | 3/70 (4,3%) | 1/59 | 2/11 | no aplica | 1/59 |
| Base Qwen3.5-0.8B + RAG | 38/70 (54,3%) | 30/59 | 8/11 | 54/54 (100%) | 1/59 |
| LoRA baseline inicial (media) | 42,1/70 (60,2%) | 35,0/59 | 7,1/11 | 100% | 0-2/59 |
| Modelo publicado (`w4-r2b1-tri-hnaw40-attr30-hn70-30-lin`) | 51/70 (72,9%) | 42/59 | 9/11 | 54/54 (100%) | 0/59 |

El modelo publicado supera al base con RAG en 18,6 puntos porcentuales, con un intervalo de confianza bootstrap del 95% emparejado de +8,6 a +28,6 puntos. Tres semillas con `ftok=3.0` y negativos duros no conflictivos obtuvieron 50, 49 y 47 sobre 70 (media 48,7/70, 69,5%), con una media de 10,0/11 rechazos honestos y reproduccion bit a bit. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Pesos BF16 (752M de parametros): aproximadamente 1,5 GB de VRAM solo para los pesos, mas overhead de contexto y KV cache; recomendable GPU de 4 GB o superior para inferencia comoda.
- GGUF Q8_0 de 775 MB: cabe en GPU con 4 GB de VRAM segun la model card, disenado explicitamente para portatiles. En hardware consumer es viable en RTX 3060/4060 o superiores e incluso en GPUs con menos VRAM si se reduce el contexto.
- GPU de datacenter compatibles (A100, H100): no se documentan requisitos especificos, pero el tamano del modelo permite inferencia en cualquier GPU de datacenter sin problemas de memoria.
- Despliegue: `llama.cpp` y `llama-server` (backend oficial documentado, puerto 8081 para la API compatible con OpenAI), `AutoModelForCausalLM` de Transformers con soporte para Qwen3.5 en `dtype=torch.bfloat16` y `device_map="auto"`, y la demo Gradio del proyecto (`http://127.0.0.1:7860`). No se documenta soporte explicito de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso en RAG con citas | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| nextlab-qwen3.5-0.8b | 752.393.024 | no disponible | Apache 2.0 | 51/70 dev, 9/11 rechazos honestos | Hugging Face (427 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 | 38/70 dev con RAG, 2/11 rechazos honestos | Hugging Face |
| LoRA baseline inicial del proyecto | no disponible | no disponible | no disponible | 42,1/70 dev, 7,1/11 rechazos | no disponible |

La comparativa se limita al modelo base y al baseline LoRA reportados por el autor, ya que en la informacion proporcionada no se enumeran alternativas de terceros con la misma tarea y tamano.

## Limitaciones y advertencias

- Orientado exclusivamente al corpus Next Lab: el corpus es privado porque las paginas, articulos y transcripciones originales carecen de licencia de redistribucion, de modo que el modelo no puede reproducir el rendimiento publicado sin acceso autorizado a la copia `v5.1/` y su indice.
- Sin RAG funcional en closed-book: 0/59 respuestas respondibles correctas y 2/70 totales; usarlo fuera de un pipeline de recuperacion carece de sentido.
- Idioma unico: solo ingles; no se documenta soporte multilingue aunque el base pertenezca a la familia Qwen.
- Riesgo de alucinacion controlado pero no eliminado: el entrenamiento penaliza respuestas sin respaldo, pero la precision estricta sobre el benchmark es del 72,9%, con 42/59 respondibles correctas.
- Longitud de contexto y tipos de cuantizacion limitados: solo se publican BF16 y Q8_0, y no se documenta la ventana de contexto, lo que complica dimensionar el KV cache en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Modelo con 427 descargas y 0 likes; la validacion independiente es escasa, por lo que conviene verificar el comportamiento con datos propios antes de uso productivo.
- No se documenta soporte de tool calling ni de modos de razonamiento, por lo que no es candidato para agentes que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/satyalyadav/nextlab-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Codigo y quickstart: https://github.com/asu-nextlab/nextlab-rag#quickstart
- Guia del asistente local: https://github.com/asu-nextlab/nextlab-rag/blob/main/docs/local-assistant.md
- Instrucciones de entrenamiento: https://github.com/asu-nextlab/nextlab-rag#training
- Corpus e indice (acceso restringido): https://huggingface.co/datasets/satyalyadav/nextlab-corpus
