# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-s3r8

## Resumen

Qwen3.5-0.8B-JRAG-Reader-s3r8 es un ajuste fino de Qwen/Qwen3.5-0.8B publicado por el usuario ryusuke8318 en Hugging Face. No es un modelo de propósito general, sino un "lector" (reader) especializado para tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. Su función concreta es recibir un prompt con una pregunta y un conjunto de fragmentos candidatos (chunks) y devolver un JSON con la respuesta y el identificador del fragmento que la sustenta.

El modelo se ha construido mediante un "model soup": se entrenaron por separado tres variantes con LoRA sobre el mismo modelo base (denominadas r6, r11 y r8) y posteriormente se promediaron sus pesos elemento a elemento con pesos de 1/3 cada una. No se realizó ningún entrenamiento adicional tras la mezcla. Esta técnica de promediado de pesos busca mejorar la robustez y la generalización frente a un único ajuste fino.

Con 873.438.784 parámetros (aproximadamente 0,87 mil millones) y un repositorio de 1,8 GB en formato safetensors, el modelo es lo bastante pequeño para ejecutarse en hardware de consumo, lo que lo hace atractivo para pipelines de RAG en japonés con requisitos de latencia ajustados. Su licencia Apache 2.0 facilita su uso comercial, aunque los datos de entrenamiento derivan de fuentes con licencias CC BY-SA, lo que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); no se detalla en la model card |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión original) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,87 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA en tres configuraciones independientes, cada una con su propio conjunto de datos, y posteriormente se integraron los pesos LoRA en el modelo base. Finalmente, los tres modelos resultantes (r6, r11 y r8) se promediaron elemento a elemento con coeficientes de 1/3, sin entrenamiento adicional tras la mezcla.

Los datos de entrenamiento combinan JSQuAD (split de train, CC BY-SA 4.0), JEMHopQA (train, CC BY-SA 4.0) y, a partir de r6, JaQuAD (train, CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0) como componentes para construir preguntas de dos etapas. La variante r6 incluyó 7.048 preguntas de dos etapas generadas mecánicamente uniendo preguntas de JSQuAD, JaQuAD y auto-wiki-qa con nombres de artículos. La variante r11 añadió 3.090 preguntas de dos etapas en serie con negativos que contenían otro fragmento del mismo artículo. La variante r8 añadió preguntas de dos etapas con material confuso. Ninguna de las variantes utilizó el conjunto de evaluación propio ni el fichero de preguntas del concurso. El formato de entrada replica el `answer_prompt` del notebook de entrega, y la salida es un JSON con las claves `answer` y `chunk_id`.

## Capacidades

- Generación de respuestas extractivas y abstractivas en japonés a partir de contexto recuperado.
- Selección del fragmento (chunk) que sustenta la respuesta, devolviendo su identificador junto a la respuesta en formato JSON.
- Manejo de preguntas de dos etapas (multi-hop) construidas de forma mecánica, incluyendo casos con negativos del mismo artículo y material confuso.
- Comprensión de contexto en japonés procedente de Wikipedia.
- Salida estructurada en JSON con las claves `answer` y `chunk_id`.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de las preguntas de dos etapas del entrenamiento.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Atención al cliente en japonés sobre base documental: el modelo puede recibir la pregunta del usuario junto con los fragmentos recuperados de una base de conocimiento y devolver la respuesta junto al identificador del fragmento fuente, lo que permite citar la evidencia y auditar respuestas.
- Búsqueda documental con trazabilidad: al devolver `chunk_id`, facilita la verificación de que la respuesta procede de un fragmento concreto, útil en entornos legales, sanitarios o administrativos donde se exige citar la fuente.
- Pipelines de RAG sobre Wikipedia japonesa: encaja directamente en arquitecturas de recuperación-generación donde el recuperador entrega varios chunks y el lector debe extraer la respuesta y señalar el fragmento correcto.
- Preguntas multi-hop en japonés: su entrenamiento con preguntas de dos etapas lo hace adecuado para consultas que requieren combinar información de varios fragmentos o descartar negativos del mismo artículo.
- Asistentes de consulta interna: integrado en un chatbot corporativo en japonés, puede responder preguntas sobre manuales, políticas o documentación técnica a partir de fragmentos recuperados, con salida JSON fácil de parsear.
- Evaluación y anotación de datasets de QA: puede utilizarse para pre-anotar pares pregunta-respuesta-fragmento en corpus japoneses, reduciendo el trabajo manual de revisión.
- Prototipado rápido en hardware de consumo: con menos de mil millones de parámetros, permite desplegar un lector RAG en japonés en una GPU de gama media o incluso en CPU para pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (fp16/bf16): aproximadamente 1,8-2,0 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: en torno a 0,5-0,7 GB para pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas. En consumer GPU cabe sin problema.
- Despliegue: compatible con frameworks estándar para modelos transformers (vLLM, TGI, llama.cpp si se generan pesos GGUF, Ollama si se convierte). No se documentan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-s3r8 | 873 M | No disponible | Apache 2.0 | Hugging Face | Lector RAG especializado en japones, salida JSON |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Apache 2.0 | Hugging Face | Modelo base de proposito general; no especializado en RAG |
| Modelos QA japoneses de tamano similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (lectores RAG en japonés de tamaño similar) en términos de benchmarks, contexto o rendimiento.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente como lector RAG en japonés; su rendimiento fuera de ese formato de entrada y salida puede degradarse notablemente.
- Idioma limitado: la model card solo declara japonés; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas no sustentadas en los fragmentos proporcionados, aunque el formato de salida con `chunk_id` facilita la verificación.
- Sesgos: no se documentan análisis de sesgos; los datos de entrenamiento provienen de Wikipedia y datasets académicos japoneses, con los sesgos inherentes a esas fuentes.
- Licencia del modelo Apache 2.0, pero los datos de entrenamiento incluyen fuentes CC BY-SA 3.0 y 4.0 (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa, Wikipedia), lo que puede imponer obligaciones de atribución y compartir-al-igual sobre obras derivadas de esos datos.
- Contexto máximo no documentado: se desconoce la ventana de contexto efectiva, lo que limita la planificación de pipelines con muchos fragmentos.
- Sin datos de benchmarks: no hay evidencia pública de rendimiento comparativo frente a alternativas.
- Model soup sin entrenamiento posterior: la mezcla de pesos no garantiza mejoras uniformes; el comportamiento puede variar según el tipo de pregunta.
- Repositorio con 0 likes y 314 descargas: comunidad reducida, sin validación externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-s3r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
