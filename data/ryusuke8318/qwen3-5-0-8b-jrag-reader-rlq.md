# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rlq

## Resumen
Qwen3.5-0.8B-JRAG-Reader-rlq es un modelo derivado de Qwen/Qwen3.5-0.8B, desarrollado por ryusuke8318 como "lector" especializado para tareas de RAG sobre Wikipedia en japones. No es un entrenamiento adicional completo: los pesos publicados son una media ponderada elemento a elemento de tres variantes previamente ajustadas con LoRA SFT y RL (GRPO), fusionadas con la receta `s3r8:0.5 + rl5s50:0.3 + r13:0.2`.

El modelo recibe un prompt con formato de `answer_prompt` (documentos recuperados mas pregunta) y devuelve un JSON con las claves `answer` y `chunk_id`, es decir, la respuesta extraida y el identificador del fragmento que la respalda. Fue creado para el concurso final del curso "LLM講座2 2026", centrado en un sistema RAG que recupera de Wikipedia japonesa y responde con Qwen3.5-0.8B.

Su relevancia es acotada pero clara: demuestra tecnicas de especializacion barata (SFT con LoRA, fusion de pesos, GRPO con recompensas de coincidencia exacta y de chunk) sobre un modelo pequeno de 0,87 mil millones de parametros, con licencia Apache-2.0 y pesos en safetensors compatibles con transformers. El contexto y los idiomas no estan documentados en la informacion disponible mas alla de que la tarea esta orientada al japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible en metadatos; la tarea descrita es japones con instrucciones en japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B (Apache-2.0), un transformer pequeno con vision-language en el tag `image-text-to-text` del repositorio base, pero el uso publicado aqui es `text-generation`. Sobre esa base se entrenaron tres variantes mediante LoRA SFT y RL, cuyos pesos se fusionaron por promedio ponderado:

- `s3r8`: media a tercios de tres variantes `r6`, `r11` y `r8`, cada una resultado de LoRA SFT sobre Qwen3.5-0.8B.
- `r13`: Qwen3.5-0.8B ajustado con LoRA SFT sobre los datos de `r6` mas un conjunto de preguntas sinteticas con documentos re-recuperados mediante la busqueda de "014", durante una epoca.
- `rl5-s50`: a partir de `s3r8`, aplicacion de RL con GRPO durante 50 pasos, con recompensa basada en coincidencia exacta de la respuesta y coincidencia del chunk de evidencia, usando solo las preguntas sinteticas mas dificiles.

La fusion final es `s3r8:0.5 + rl5s50:0.3 + r13:0.2`, un promedio elemento a elemento sin entrenamiento adicional por encima. Los datos de entrenamiento provienen de JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y el conjunto de chunks distribuido en el curso (Wikipedia japonesa, CC BY-SA 4.0). Las preguntas de dos saltos se sintetizaron con reglas y plantillas que enlazan las preguntas existentes con nombres de articulo, sin generacion ni revision por LLM.

## Capacidades
- Generacion de texto orientada a preguntas: produce respuestas cortas a partir de contexto recuperado.
- Salida estructurada en JSON con las claves `answer` y `chunk_id`, permitiendo atribuir la respuesta a un fragmento concreto.
- Razonamiento de dos saltos para preguntas sinteticas que combinan entidades de articulos enlazados.
- Seleccion de evidencia: devuelve el identificador del chunk usado, util para evaluacion automatica y para trazabilidad.
- Funciona en modo conversacional segun el tag `conversational`, aunque la tarea principal es extraccion.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (etiquetas think) en la informacion proporcionada.
- El idioma principal de la tarea es japones; los idiomas soportados no estan listados en los metadatos.

## Casos de uso
- Evaluacion de pipelines RAG en japones: el modelo espera el formato `answer_prompt` del concurso y devuelve JSON con `answer` y `chunk_id`, lo que permite medir exactitud de respuesta y de atribucion de chunk de forma automatica.
- Prototipos de asistentes de ayuda sobre Wikipedia japonesa: integrarlo detras de un retriever (por ejemplo BM25 o embeddings) para responder preguntas factuales con cita de fragmento, manteniendo bajo el coste de inferencia gracias a los 0,87 B de parametros.
- Extraccion con atribucion en entornos de investigacion ligera: la salida `chunk_id` sirve como mecanismo de auditoria rudimentario en cuadernos y pipelines de validacion.
- Experimentos de fusion de estudiantes y destilacion: la receta de pesos ponderados (`0.5 + 0.3 + 0.2`) sirve como referencia reproducible para probar combinaciones de SFT y GRPO en modelos pequenos.
- Benchmark interno de reconectores y rerankers: usar el modelo como "lector" fijo y comparar variaciones del retriever midiendo cambios en el `chunk_id` devuelto.
- Docencia y laboratorios: al caber en una GPU consumer y publicarse en safetensors con transformers, es practico para ejercicios sobre RAG, LoRA SFT y RL con GRPO.
- Filtrado de datasets: correr el modelo sobre pares contexto-pregunta para descartar preguntas sin evidencia clara o con respuesta inconsistente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 1,8 GB en FP16/BF16 para los 873 millones de parametros (coherente con el tamano del repositorio de 1,8 GB); aproximadamente 0,9 GB en int8 y 0,5 GB en int4 si se cuantiza.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 y GPUs de centro de datos A10, L4, A100 o H100 no presentan limitacion para el modelo en si.
- Cabe en GPU consumer: si, incluso en integradas con cuantizacion int4 y memoria compartida, aunque no se publican cuantizaciones GGUF especificas.
- Opciones de despliegue: transformers con safetensors (formato publicado, con tag `endpoints_compatible`); vLLM, TGI, llama.cpp u Ollama serian opciones tecnicas, pero no hay pruebas ni GGUF publicados por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rlq | 873,4 M | No disponible | Lectura RAG (JSON con `answer` y `chunk_id`) | Apache-2.0 | Hugging Face, 192 descargas |
| Qwen/Qwen3.5-0.8B | No disponible en la informacion | No disponible | Base generalista, multimodal segun tags | Apache-2.0 | Hugging Face |
| Otros modelos del mismo tamano (p. ej. Qwen2.5-0.5B/1.5B) | No disponible | No disponible | Base generalista | Apache-2.0 | Hugging Face |

No hay datos comparativos de rendimiento publicados; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias
- Entrenado especificamente para el formato `answer_prompt` y para Wikipedia en japones; fuera de ese dominio o formato el comportamiento puede degradarse notablemente.
- Riesgo de alucinacion: aunque devuelve `chunk_id`, no se documenta verificacion de que el chunk citado contenga realmente la respuesta; en preguntas fuera de dominio puede inventar.
- No se publican datos sobre sesgos; al estar entrenado con JSQuAD, JaQuAD, JEMHopQA y auto-wiki-qa, hereda los sesgos de Wikipedia japonesa y de los datasets JGLUE.
- La mezcla de pesos fue construida con prompts del conjunto de evaluacion; el autor advierte que el entrenamiento uso respuestas de un conjunto de evaluacion propio, lo que puede inflar resultados en esa evaluacion y no garantiza generalizacion.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento son CC BY-SA 4.0 y CC BY-SA 3.0; conviene revisar obligaciones de atribucion y share-alike en usos derivados, especialmente al distribuir.
- Los pesos proceden de una media ponderada de LoRA fusionados sobre Qwen3.5-0.8B; no hay garantia de que el modelo conserve las capacidades generales del base (vision, tool calling, razonamiento).
- No se documentan longitud de contexto, idiomas soportados ni cuantizaciones oficiales, lo que complica planificar despliegues en produccion.
- El modelo tiene 0 likes y 192 descargas en el Hub: no cuenta con validacion externa de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rlq
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
