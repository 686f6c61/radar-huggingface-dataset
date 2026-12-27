# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s30

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s30 es un ajuste fino del modelo Qwen3.5-0.8B (873 millones de parametros) publicado por el usuario ryusuke8318 en Hugging Face. Se trata de un modelo "lector" (reader) especializado en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe un prompt con fragmentos de contexto y debe devolver un JSON con la respuesta y el identificador del fragmento que la respalda.

El modelo parte de la mezcla de pesos "s3r8" (un model soup de tres adaptaciones LoRA entrenadas sobre Qwen3.5-0.8B) y anade una fase de aprendizaje por refuerzo con GRPO (LoRA, 30 pasos), con una recompensa compuesta al 50 % por coincidencia exacta de la respuesta y al 50 % por coincidencia del chunk_id de evidencia. Es relevante porque ejemplifica un patron eficiente de especializacion de modelos pequenos para RAG en idiomas distintos del ingles, con licencia Apache 2.0 y un tamano que permite inferencia en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE, no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1.8 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-0.8B mediante LoRA con integracion de pesos. La version rl6-s30 parte de la mezcla s3r8, que promedia elemento a elemento los pesos de tres adaptaciones LoRA previas (r6, r11 y r8), todas entrenadas sobre Qwen3.5-0.8B. Sobre esa mezcla se aplico aprendizaje por refuerzo con GRPO durante 30 pasos usando LoRA, con una funcion de recompensa que combina un 0,5 de coincidencia exacta de la respuesta y un 0,5 de coincidencia del chunk_id de evidencia.

Los datos de entrenamiento provienen de JSQuAD (JGLUE, CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0), mas conjuntos de chunks derivados de Wikipedia en japones (CC BY-SA 4.0). Las adaptaciones r6, r11 y r8 anadieron preguntas de dos etapas construidas de forma mecanica (7.048, 3.090 y variantes con distractores, respectivamente), sin incluir preguntas ni chunks de evidencia del conjunto de evaluacion propio. La entrada sigue el formato `answer_prompt` del notebook de envio y la salida esperada es un JSON con las claves `answer` y `chunk_id`. No se indica el numero total de tokens de entrenamiento, ni si hubo RLHF/DPO adicional, ni detalles de la mezcla de datos por etapa mas alla de lo descrito.

## Capacidades

- Respuesta extractiva sobre contexto: dado un prompt con fragmentos de Wikipedia en japones, devuelve la respuesta y el chunk_id que la respalda en formato JSON.
- Razonamiento de dos etapas (preguntas compuestas): entrenado con preguntas de dos saltos generadas mecanicamente a partir de JSQuAD, JaQuAD y auto-wiki-qa.
- Manejo de distractores: las variantes r11 y r8 incluyen preguntas con chunks negativos del mismo articulo y material confuso.
- Generacion de texto conversacional en japones (pipeline text-generation, etiqueta conversational).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Multilingue limitado: solo japones segun los metadatos.

## Casos de uso

- Sistemas RAG sobre Wikipedia en japones: el modelo actua como lector final que, a partir de los chunks recuperados, extrae la respuesta y devuelve el chunk_id de evidencia, lo que permite auditar la fuente.
- Trazabilidad de respuestas: al emitir `chunk_id` junto a la respuesta, el pipeline puede enlazar cada respuesta con el fragmento exacto del corpus, util en entornos donde se exige citar la fuente.
- Preguntas de dos saltos sobre entidades japonesas: preguntas que requieren combinar informacion de dos pasos (por ejemplo, un articulo que enlaza a otro) estan cubiertas por el entrenamiento con JEMHopQA y preguntas compuestas.
- Evaluacion comparativa de lectores RAG: el modelo sirve como linea base pequena (0,8B) frente a lectores mas grandes en experimentos de QA sobre JGLUE/JSQuAD.
- Despliegue en entornos con recursos limitados: con 873 millones de parametros y licencia Apache 2.0, puede ejecutarse en una unica GPU de consumo para prototipos de busqueda aumentada.
- Filtrado y validacion de chunks: en un pipeline de recuperacion, el modelo puede usarse para seleccionar el fragmento relevante entre candidatos con distractores, gracias a las variantes con chunks negativos del mismo articulo.
- Fine-tuning continuado: al ser un checkpoint intermedio de una serie (rl6-s30), sirve de punto de partida para nuevas iteraciones de RL o LoRA sobre el mismo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos completos (safetensors) suman aproximadamente 1,8 GB en el repositorio; en precision completa (fp32) el modelo de 873 millones de parametros ocuparia en torno a 3,5 GB, y en fp16/bf16 aproximadamente 1,75-1,9 GB.
- En cuantizacion de 8 bits, la estimacion seria alrededor de 1 GB de VRAM; en 4 bits, en torno a 0,5-0,6 GB (estimaciones teoricas, no verificadas en la model card).
- No se especifican GPUs recomendadas en la informacion disponible; por tamano, es compatible con GPUs de consumo tipo RTX 3060/4060/4090 en fp16 y bf16.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion proporcionada.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion no incluye modelos comparables ni resultados de referencia.

## Limitaciones y advertencias

- El modelo solo esta declarado para japones; su uso en castellano u otros idiomas no esta validado.
- No hay datos publicados sobre sesgos, alucinacion ni evaluacion cuantitativa; el riesgo de alucinacion en respuestas extractivas depende del contexto recuperado.
- La salida esperada es un JSON con `answer` y `chunk_id`: fuera de ese formato de prompt y de ese dominio (Wikipedia en japones), el comportamiento no esta garantizado.
- Los datos de entrenamiento derivan de corpora con licencias CC BY-SA (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa y Wikipedia), lo que impone obligaciones de atribucion y compartir igual en los derivados de esos datos; la licencia del modelo es Apache 2.0, pero estos requisitos pueden afectar a distribuciones que incluyan datos modificados.
- Longitud de contexto, cuantizaciones soportadas y rendimiento no estan documentados, lo que limita planificar despliegues en produccion sin pruebas propias.
- Es un checkpoint intermedio de una serie experimental (rl6-s30); no se garantiza que sea el mejor de la serie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
