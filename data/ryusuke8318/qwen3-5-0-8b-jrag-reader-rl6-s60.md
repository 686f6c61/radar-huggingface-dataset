# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s60

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s60 es un ajuste fino del modelo Qwen3.5-0.8B (0,8 mil millones de parametros, licencia Apache-2.0) desarrollado por el usuario ryusuke8318. Se trata de un modelo especializado en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe una pregunta junto con un conjunto de fragmentos (chunks) recuperados y devuelve un JSON con la respuesta y el identificador del chunk que la respalda. No es un modelo de proposito general, sino un componente de lectura dentro de una arquitectura RAG.

El modelo parte de un "model soup": la media elemento a elemento de tres ajustes previos (r6, r11 y r8) entrenados con LoRA sobre Qwen3.5-0.8B. Sobre esa base se aplico un entrenamiento adicional con aprendizaje por refuerzo (GRPO) durante 60 pasos, con una funcion de recompensa compuesta: 0,5 por coincidencia exacta de la respuesta y 0,5 por coincidencia del chunk_id de evidencia. Esta etapa (rl6) continua el entrenamiento rl5 previo.

Su relevancia es acotada pero concreta: demuestra un flujo completo de especializacion de un modelo pequeno mediante mezcla de pesos y RL con recompensa verificable, orientado a un unico formato de salida estructurado. El modelo esta pensado exclusivamente para japones y para el formato de prompt de un notebook de competicion concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajustado con LoRA e integrado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. Sobre el modelo base se aplico un ajuste con LoRA que posteriormente se integro en los pesos. El punto de partida del modelo publicado es un model soup: la media elemento a elemento de tres variantes (r6, r11 y r8), cada una entrenada con LoRA sobre Qwen3.5-0.8B con distintos conjuntos de datos sinteticos de preguntas de dos etapas construidos a partir de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa. La variante r6 usa 7.048 ejemplos; r11 anade 3.090 ejemplos de preguntas encadenadas con negativos del mismo articulo; r8 anade ejemplos con documentos distractores.

Sobre ese soup se ejecuto un entrenamiento por refuerzo con GRPO durante 60 pasos (variante rl6, continuacion de rl5), con recompensa = 0,5 x coincidencia exacta de la respuesta + 0,5 x coincidencia del chunk_id de evidencia, aplicado mediante LoRA. El modelo no se entreno con los ficheros de preguntas de la competicion. La entrada sigue el formato `answer_prompt` del notebook de envio y la salida es un JSON con las claves `answer` y `chunk_id`. No se documentan el numero de tokens de entrenamiento totales, la composicion exacta del dataset ni detalles de la longitud de contexto.

## Capacidades

- Generacion de respuestas extractivas a preguntas sobre fragmentos de Wikipedia en japones.
- Salida estructurada en JSON con dos campos: `answer` y `chunk_id` (identificador del fragmento que respalda la respuesta).
- Localizacion de evidencia: selecciona el chunk correcto entre los fragmentos proporcionados en el contexto.
- Manejo de preguntas de dos etapas (preguntas encadenadas) y de documentos distractores, segun los datos de entrenamiento.
- Ajuste fino con RL para alinear la salida con la recompensa de coincidencia exacta y de evidencia.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada: el modelo esta entrenado y etiquetado solo para japones.

## Casos de uso

- Lectura en pipelines RAG sobre Wikipedia japonesa: dado un conjunto de chunks recuperados por un buscador, el modelo extrae la respuesta y devuelve el identificador del fragmento de evidencia, lo que permite auditar la respuesta contra la fuente.
- Sistemas de preguntas y respuestas documentales en japones: integrado como componente final de un pipeline de recuperacion + lectura, con salida JSON facil de parsear y validar.
- Evaluacion de recuperadores: al devolver el chunk_id usado, permite medir si el recuperador esta aportando el fragmento correcto y comparar configuraciones de busqueda.
- Preguntas encadenadas o multi-salto: el entrenamiento con preguntas de dos etapas y distractores lo hace adecuado para consultas que requieren localizar evidencia entre fragmentos confusos.
- Prototipado en entornos con recursos limitados: con menos de 900 millones de parametros, puede desplegarse en una sola GPU de consumo para pruebas de concepto de RAG.
- Generacion de conjuntos de datos de entrenamiento para lectura: su salida estructurada (respuesta + evidencia) facilita la creacion de pares pregunta-respuesta-chunk verificables.
- Filtrado y validacion de respuestas: como verificador de que una respuesta propuesta esta respaldada por un fragmento concreto del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2 GB en fp16/bf16 (873 millones de parametros); en cuantizacion de 8 bits, alrededor de 1 GB; en 4 bits, en torno a 0,5-0,7 GB (estimaciones calculadas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (formato safetensors nativo); vLLM, TGI o llama.cpp/Ollama requeririan conversion a los formatos correspondientes, no documentada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s60 | 873 M | no disponible | ja | apache-2.0 | RAG extractivo con salida JSON (respuesta + chunk_id) |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | multilingue | apache-2.0 | Modelo de proposito general |
| JRAG-Reader-r6 / r11 / r8 (variantes del mismo autor) | ~873 M | no disponible | ja | apache-2.0 | Componentes del model soup; sin etapa RL |

La comparacion con alternativas de la misma categoria (lectores RAG especializados en japones) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo produce el formato JSON `{"answer", "chunk_id"}` esperado por el prompt de entrada; no es adecuado para generacion de texto libre, codigo, matematicas ni conversacion general.
- Entrenado exclusivamente en japones; el rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion: aunque la recompensa penaliza respuestas sin evidencia, el modelo puede generar respuestas no respaldadas por los chunks o seleccionar un chunk_id incorrecto, especialmente con contextos largos o fragmentos ambiguos.
- Longitud de contexto no documentada: no se especifica cuantos chunks o tokens puede manejar simultaneamente, lo que limita la planificacion de despliegues con contextos extensos.
- Dependencia del formato de prompt del notebook de competicion; cambios en la plantilla pueden degradar el rendimiento.
- Datos de entrenamiento derivados de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa bajo licencias CC BY-SA (3.0 y 4.0), lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas, pese a que los pesos se publican como apache-2.0.
- Sin likes ni validacion externa (0 likes, 363 descargas): no hay evidencia de evaluacion independiente de su calidad.
- No se documentan resultados de benchmarks ni comparaciones con alternativas, por lo que su rendimiento real en produccion es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
