# SLM-Records/TobiasLogic__Museko-125M

## Resumen

Museko-125M es un modelo de lenguaje de tipo base, entrenado desde cero por SLM-Records (publicado tambien bajo el identificador TobiasLogic/Museko-125M), con aproximadamente 122,7 millones de parametros de pesos y una arquitectura Llama decoder-only de 12 capas. Se trata de un modelo de la clase por debajo de 150M de parametros, pensado como base generativa de texto en ingles y como baseline de investigacion para modelos pequenos.

El modelo resuelve el problema de disponer de una base de generacion de texto ligera, entrenable y desplegable en hardware modesto, con un enfoque inusual para su tamano: el preentrenamiento combina FineWeb-Edu con aproximadamente un 10% de aritmetica sintetica, lo que eleva de forma notable su rendimiento en tareas matematicas de eleccion multiple (74,3 en ArithMark 2.0 frente a 66,7 del mejor modelo previo de su clase, segun el autor). Su ventana de contexto es de 2048 tokens, lo que limita su uso a contextos cortos.

Es relevante ahora porque se publica bajo licencia Apache 2.0, con pesos abiertos en formato safetensors y compatibilidad con la libreria transformers, y porque sirve como referencia reproducible de un pipeline completo de preentrenamiento desde cero en la franja de 100-150M de parametros. Conviene insistir en que se distribuye como modelo base (no instruct ni chat): rinde bien en completado de texto y en evaluacion por verosimilitud, pero no como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (12 capas, hidden size 768, 12 cabezas de atencion) |
| Parametros totales | 122.702.592 (aprox. 123M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el autor no documenta cuantizaciones pregeneradas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tokenizer | SmolLM2-135M (vocabulario de 49.152 tokens) |
| Pipeline en el Hub | text-generation |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

Museko-125M es un transformer decoder-only denso con arquitectura Llama: 12 capas, dimension oculta de 768, 12 cabezas de atencion y una longitud de contexto de 2048 tokens, para un total de unos 123M de parametros. Utiliza el tokenizador de SmolLM2-135M con un vocabulario de 49.152 entradas. El modelo se entreno desde cero, sin inicializacion a partir de otro checkpoint.

El corpus de entrenamiento es FineWeb-Edu mezclado con aproximadamente un 10% de datos aritmeticos sinteticos; el autor atribuye a esa mezcla la ventaja del modelo en tareas matematicas de eleccion multiple frente a modelos de su misma clase. La optimizacion se realizo con AdamW, scheduler coseno que decae de 6e-4 a 6e-5, 1.000 pasos de warmup y weight decay de 0,1, con un batch efectivo de aproximadamente 0,52M de tokens por paso. No se documenta en la informacion disponible el numero total de tokens de entrenamiento ni el uso de RLHF, DPO o SFT posterior. La configuracion de generacion distribuida incluye por defecto un penalty de repeticion y un bloqueo por n-gramas, para evitar bucles tipicos en modelos base pequenos con decodificacion greedy.

## Capacidades

- Generacion de texto por completado en ingles, con especial enfasis en coherencia de continuacion a nivel de parrafo.
- Razonamiento y conocimiento general de tipo multiple choice, evaluados con lm-evaluation-harness (HellaSwag, ARC, PIQA).
- Aritmetica y tareas matematicas de eleccion multiple, reforzadas por la mezcla de datos sinteticos en el preentrenamiento (ArithMark 2.0).
- Evaluacion por verosimilitud: puntua correctamente candidatos de continuacion en tareas de clasificacion.
- Generacion por sampling configurable (temperature, top_p, repetition_penalty) documentada en la model card.
- No es un modelo instruct ni chat: no soporta instrucciones en lenguaje natural ni formateo conversacional.
- No se documenta soporte de tool calling, function calling, uso como agente, modo de razonamiento explicito ni multimodalidad.
- Modelo monolingue en ingles.
- Etiquetas think: no aplica segun la model card (no se mencionan).

## Casos de uso

- Completado de texto en aplicaciones editoriales o de asistencia a la escritura en ingles: el modelo es una base fresca de 123M que genera continuaciones coherentes a partir de un prefijo, util como primer modelo de una app de auto-completado o como generador de borradores con latencia muy baja.
- Investigacion en preentrenamiento de modelos pequenos: sirve como baseline reproducible de una receta completa (FineWeb-Edu mas aritmetica sintetica, AdamW, coseno) para comparar tecnicas de tokenizacion, mezcla de datos o arquitectura en la franja por debajo de 150M.
- Evaluacion de la brecha verosimilitud-generacion: caso de uso didactico y de analisis, ya que el autor documenta explicitamente la diferencia entre acertar por likelihood (aproximadamente 75% en ArithMark) y acertar generando (aproximadamente 16%), lo que lo hace adecuado para estudiar calibracion y metricas en modelos pequenos.
- Destilacion como modelo profesor-auxiliar ligero: por su tamano y su licencia Apache 2.0, se puede usar como magisterio o base para fine-tuning posterior sobre tareas especificas en ingles, con coste computacional bajo.
- Clasificacion y ranking de continuaciones: para tareas de multiple choice o de puntuacion de frases candidatas, el modelo funciona en el regimen donde fue evaluado (scoring por likelihood), por ejemplo en filtros de calidad de texto o verificacion de opciones.
- Prototipado de pipelines con text-generation-inference o transformers: el tamano de 0,5 GB del repositorio permite cargar el modelo en entornos de desarrollo, notebooks y contenedores ligeros, con endpoints compatibles segun las etiquetas del Hub.
- Generacion de datos sinteticos de baja complejidad (listas, enumeraciones, plantillas): util para poblar conjuntos de datos de arranque en ingles con coste minimo.

## Benchmarks y rendimiento

El autor reporta resultados 0-shot medidos con lm-evaluation-harness y ArithMark 2.0, comparados con el "mejor modelo previo de la clase" segun su propia informacion:

| Benchmark | Museko-125M | Mejor previo en su clase |
|---|---|---|
| HellaSwag | 33,2 | 30,6 |
| ARC-Easy | 54,0 | 48,6 |
| ARC-Challenge | 25,7 | 25,4 |
| PIQA | 63,2 | 64,5 |
| ArithMark 2.0 | 74,3 | 66,7 |
| Media del leaderboard (ARC-Easy + ARC-Challenge) | aprox. 52,6 | 49,71 |

El modelo lidera cuatro de las cinco metricas y queda por detras en PIQA. El autor advierte de que las cifras son de eleccion multiple por verosimilitud y no de generacion libre: en ArithMark, la tasa de acierto generando de forma autonoma baja a cerca del 16%, frente al 75% aproximado cuando se puntua por ranking de candidatos. No se han publicado en la informacion disponible resultados de benchmarks con otros arneses (MMLU, HumanEval, GSM8K, etc.), detalle de configuracion de evaluacion ni numero de runs.

## Requisitos de hardware

- VRAM estimada para inferencia: con 122,7M de parametros, el peso en float32 ocupa aproximadamente 0,49 GB y en bfloat16 o float16 unos 0,25 GB; los picos de memoria KV-cache para 2048 tokens son muy reducibles y, en cualquier caso, el modelo cabe holgadamente en menos de 1 GB de VRAM en bfloat16.
- GPU recomendadas: no requiere GPU de centro de datos. Cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4090) es mas que suficiente; tambien resulta practico en CPU para prototipado y en entornos de investigacion compartida.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU consumer de los ultimos anos, y tambien en iGPU modernas y en CPU con llama.cpp.
- Opciones de despliegue: transformers (pipeline documentado en la model card con AutoModelForCausalLM y AutoTokenizer), text-generation-inference segun las etiquetas del Hub, y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque el autor no publica cuantizaciones ni archivos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de generacion: el autor indica que el repositorio incluye por defecto repetition penalty y bloqueo por n-gramas para evitar bucles; para mayor variedad recomienda sampling con temperature 0.8, top_p 0.95 y repetition_penalty 1.3.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la model card solo cita un "mejor modelo previo de la clase" sin identificarlo. Como referencia estructural, el propio autor indica que utiliza el tokenizador de SmolLM2-135M, lo que sitúa a SmolLM2-135M como comparable natural por tamano y tokenizador, aunque no hay resultados comparativos publicados en los datos disponibles para elaborar una tabla.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Benchmarks comparados |
|---|---|---|---|---|---|
| Museko-125M | 122,7M | 2048 | Apache 2.0 | en | 52,6 (media ARC), HellaSwag 33,2, PIQA 63,2, ArithMark 2.0 74,3 |
| Mejor modelo previo en su clase (no identificado) | no disponible | no disponible | no disponible | no disponible | 49,71 (media ARC), HellaSwag 30,6, PIQA 64,5, ArithMark 2.0 66,7 |
| SmolLM2-135M (referencia de tokenizador) | no disponible en los datos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base, no instruct ni chat: no responde a instrucciones ni mantiene formato conversacional; su uso previsto es el completado de texto.
- Brecha importante entre verosimilitud y generacion: el autor reconoce que en ArithMark pasa de aproximadamente 75% de acierto por ranking de candidatos a aproximadamente 16% cuando debe generar la respuesta por si mismo, lo que desaconseja su uso para responder preguntas sin verificar.
- Riesgo de alucinacion elevado en generacion libre por ser un modelo pequeno de 123M y porque los benchmarks de la model card son de eleccion multiple, no de fidelidad factual.
- Contexto limitado a 2048 tokens: no apto para documentos largos, RAG con chunks extensos ni conversaciones largas.
- Modelo monolingue en ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no hay evaluacion de sesgos publicada en la informacion disponible; al entrenarse sobre FineWeb-Edu y datos sinteticos, cabe esperar los sesgos propios del corpus web educativo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con la obligacion de incluir el aviso de licencia y cambios.
- En produccion, conviene aplicar la configuracion de repeticion y bloqueo de n-gramas que distribuye el repositorio, o sampling controlado, para evitar degeneracion del texto.
- No se publican cuantizaciones GGUF ni recetas de despliegue en llama.cpp u Ollama; habria que generarlas manualmente si se necesita.
- El repo registra 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-31, por lo que la validacion externa de la comunidad es practicamente inexistente; las cifras de benchmark son autoinformadas.
- Configuracion y datos de evaluacion incompletos: no se documenta el numero total de tokens de entrenamiento, el detalle de la evaluacion ni semillas o repeticiones.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/TobiasLogic__Museko-125M
- Model card en el Hub (identificador alternativo citado por el autor): https://huggingface.co/TobiasLogic/Museko-125M
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador base (SmolLM2-135M, citado en la model card): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Referencia de evaluacion citada (Open SLM Leaderboard / lm-evaluation-harness): no disponible como enlace concreto en la informacion proporcionada
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
