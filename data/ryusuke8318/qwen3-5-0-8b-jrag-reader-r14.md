# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r14

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r14 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Se trata de un modelo pequeno, de aproximadamente 873 millones de parametros, especializado en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. El modelo no es un asistente generalista: esta entrenado para recibir un prompt con documentos recuperados y devolver una respuesta estructurada en JSON con dos campos, `answer` y `chunk_id`, lo que lo convierte en un componente de "lector" (reader) dentro de un pipeline RAG.

El modelo fue creado para el concurso final del curso LLM講座2 2026, en el que se evaluaba la capacidad de responder preguntas a partir de Wikipedia japonesa usando Qwen3.5-0.8B como base. La relevancia de esta ficha radica en que ilustra un caso de especializacion muy concreta sobre un modelo de menos de mil millones de parametros, con un formato de salida estricto y un dominio de idioma acotado (japones), lo que lo hace util para evaluar tecnicas de ajuste eficiente (LoRA + SFT) y de integracion en pipelines de recuperacion.

Arquitectura y contexto: la informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-0.8B, aunque la etiqueta `qwen3_5` y la pipeline `image-text-to-text` sugieren un modelo multimodal de la familia Qwen3.5. El contexto maximo no se especifica en la model card. La licencia es Apache-2.0 y el repositorio ocupa 1,8 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-0.8B; etiqueta `qwen3_5`) |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (entrenado para japones segun la model card; no se declara lista oficial) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se obtiene mediante un ajuste fino supervisado (SFT) con LoRA, que posteriormente se integra en los pesos. Segun la model card, el punto de partida es "s3r8", una media de pesos de las iteraciones r6, r11 y r8, sobre la que se aplica el LoRA. El entrenamiento consistio en un unico epoch sobre 6.085 ejemplos sinteticos, construidos con reglas y codigo (sin generacion por LLM ni correccion manual), combinando preguntas con material recuperado en lotes de 6, 8 y 10 documentos. Se incluyo ademas una parte de los datos de entrenamiento anteriores.

Los datos de entrenamiento provienen de JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), el dataset cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y el conjunto de chunks distribuido en el curso (Wikipedia japonesa, CC BY-SA 4.0). Las preguntas de dos saltos se sintetizaron encadenando preguntas existentes mediante el titulo del articulo con reglas y plantillas. El conjunto de evaluacion y el fichero de preguntas del concurso no se usaron en el entrenamiento. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de respuestas extractivas y abstractivas a partir de documentos recuperados, en japones.
- Salida estructurada en JSON con los campos `answer` y `chunk_id`, lo que facilita el parseo automatico en pipelines.
- Manejo de multiples documentos de contexto (el entrenamiento uso lotes de 6, 8 y 10 fragmentos).
- Razonamiento de dos saltos (preguntas multi-hop sintetizadas a partir de JSQuAD, JaQuAD y JEMHopQA).
- Lectura de contexto en el formato exacto del `answer_prompt` del notebook de entrega del concurso.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio, pese a la etiqueta `image-text-to-text` del modelo base.
- Capacidad multilingue: no declarada; el entrenamiento y la evaluacion son en japones.

## Casos de uso

- Lectura en pipelines RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados y devuelve la respuesta junto con el identificador del chunk de origen, permitiendo trazabilidad de la fuente.
- Concursos y evaluaciones de QA extractivo: encaja directamente en el formato de entrega del curso LLM講座2 2026, con salida JSON lista para puntuar.
- Sistemas de pregunta-respuesta documental en japones: para bases de conocimiento internas con estructura similar a Wikipedia, el modelo puede actuar como componente lector especializado.
- Extraccion de evidencia con cita: al devolver `chunk_id`, permite construir interfaces que muestren al usuario el pasaje exacto que sustenta la respuesta.
- Prototipado de bajo coste: con menos de mil millones de parametros, se puede desplegar en una sola GPU consumer para experimentar con pipelines RAG completos sin grandes presupuestos.
- Filtrado y validacion de recuperacion: si el modelo no encuentra respuesta en los chunks, la estructura de salida permite detectar recuperaciones fallidas y activar reformulaciones de la consulta.
- Educacion e investigacion: sirve como ejemplo reproducible de ajuste LoRA + SFT sobre un modelo pequeno para una tarea estrictamente definida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV (estimacion orientativa: 3-4 GB en total).
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, alrededor de 0,5 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100/H100 sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas.
- Opciones de despliegue: transformers (libreria declarada en el repo); vLLM, llama.cpp, Ollama o TGI no estan confirmados por el autor, aunque al ser un modelo transformers estandar deberian ser adaptables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r14 | 873 M | no disponible | Apache-2.0 | Ajuste especializado en RAG japones con salida JSON |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Modelo generalista; no especializado en RAG ni en salida JSON |
| Otros fine-tunes RAG de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos comparativos publicados en la informacion proporcionada |

No se dispone de benchmarks comparativos publicados que permitan contrastar el rendimiento de este ajuste frente a alternativas.

## Limitaciones y advertencias

- El modelo esta especializado en japones y en el formato exacto del `answer_prompt` del concurso; su uso fuera de ese formato puede degradar la calidad de la salida.
- Riesgo de alucinacion: al ser un modelo de 0,8 B, puede generar respuestas no sustentadas en los documentos recuperados, especialmente con contextos largos o ruidosos.
- La salida JSON puede no ser valida en todos los casos; conviene validar y parsear con tolerancia a errores.
- El entrenamiento uso solo un epoch sobre 6.085 ejemplos sinteticos, lo que limita la generalizacion a dominios distintos de Wikipedia japonesa.
- Los datos de entrenamiento incluyen datasets con licencia CC BY-SA (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), lo que puede imponer obligaciones de atribucion y compartir-al-igual sobre obras derivadas, aunque el autor declara el modelo bajo Apache-2.0.
- No se declaran sesgos especificos, pero al entrenarse sobre Wikipedia japonesa hereda los sesgos de esa fuente.
- El modelo tiene 0 likes y 138 descargas en el momento de la consulta, lo que indica poca validacion externa.
- No se documentan garantias de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r14
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
