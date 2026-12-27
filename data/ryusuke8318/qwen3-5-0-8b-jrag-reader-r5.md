# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r5

## Resumen
Qwen3.5-0.8B-JRAG-Reader-r5 es un ajuste fino (LoRA fusionado) del modelo base Qwen/Qwen3.5-0.8B de Alibaba Qwen, creado por el usuario ryusuke8318. Su proposito es actuar como "lector" de RAG (retrieval-augmented generation) sobre Wikipedia en japones: recibe una pregunta junto con fragmentos de contexto recuperados y devuelve un objeto JSON con la respuesta y el identificador del fragmento que la respalda. Se trata, por tanto, de un modelo especializado en extraccion de respuestas con trazabilidad de evidencia, no de un asistente generalista.

El modelo cuenta con 873.438.784 parametros en bf16 (repo de 1,8 GB) y hereda del base la ventana de contexto, los idiomas y las cuantizaciones habituales del ecosistema Qwen3.5, aunque la model card no las detalla. Su licencia Apache 2.0 lo hace apto para uso comercial. Es relevante ahora como ejemplo de ajuste de bajo coste (LoRA en un modelo sub-1B) para tareas estrechas de QA con citacion de fuentes, y como referencia para quien quiera replicar el pipeline de JSQuAD/JEMHopQA con modelos compactos desplegables en CPU o en GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según base Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 873.438.784 (≈0,87B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en la información proporcionada (el base Qwen3.5-0.8B suele soportar bf16/GGUF, pero no se indica) |
| Idiomas soportados | Japones (etiqueta `ja`); el base puede cubrir mas idiomas, no confirmado |
| Licencia | Apache 2.0 (pesos del modelo); datos de entrenamiento CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Metodo de ajuste | LoRA rank 32, fusionado en los pesos finales |
| Tamaño del repo | 1,8 GB |
| Pipeline Hub | text-generation (etiquetas: conversational, text-generation) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-0.8B, un transformer autoregresivo decoder-only del que no se detallan en la model card ni el numero de capas, ni la dimension de atencion, ni el tipo de atencion (lineal/hiibrida). Sobre el base se aplico un ajuste fino con LoRA de rango 32, en precision bf16, con tasa de aprendizaje 2e-4, 2 epocas y seed 0, usando la libreria flash-linear-attention 0.5.2. Los adaptadores LoRA se fusionaron posteriormente en los pesos del modelo, por lo que la distribucion es un checkpoint completo en safetensors y no requiere cargar adaptadores.

Los datos de entrenamiento consisten en 5.480 ejemplos construidos a partir de las particiones train de JSQuAD (JGLUE) y JEMHopQA, ambos bajo CC BY-SA 4.0. Cada ejemplo combina pregunta y contexto recuperado eligiendo el fragmento (chunk) mas solapado con el parrafo original; para preguntas de dos saltos se incluyo la evidencia de todos los articulos recorridos. Se filtraron los ejemplos que contenian articulos presentes en el conjunto de evaluacion propio, evitando fuga de datos. La entrada sigue el formato `answer_prompt` del cuaderno de entrega y la salida objetivo es un JSON con las claves `answer` y `chunk_id`. La transformacion es mecanica: no hubo correccion manual de contenido, aunque si filtrado y reformateo ("Modified: filtered and reformatted for training"). No se documenta entrenamiento con RLHF o DPO; todo el supervisado es de tipo LoRA sobre data de QA extractivo con citacion.

## Capacidades
- Generacion de texto y QA extractivo en japones sobre contexto proporcionado.
- Salida estructurada en JSON con claves `answer` y `chunk_id`, lo que facilita el parseo en pipelines de RAG.
- Identificacion del fragmento de evidencia que respalda la respuesta (trazabilidad).
- Manejo de preguntas de dos saltos cuando la evidencia se incluye en el contexto (JEMHopQA).
- Conversacional segun etiquetas del Hub (`conversational`), pero disenado y entrenado para una unica respuesta dado un prompt de RAG.
- Capacidad multilingue no documentada; la model card solo declara japones (`language: ja`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso
- Buscadores de preguntas y respuestas sobre Wikipedia en japones: se recuperan los N chunks mas relevantes con un retriever y el modelo devuelve la respuesta y el `chunk_id`, permitiendo mostrar la fuente al usuario.
- Sistemas de atencion al cliente en japones con base documental: el modelo puede responder preguntas frecuentes citando el documento exacto que sustenta la respuesta, lo que facilita la verificacion humana.
- Auditoria y trazabilidad de respuestas: al devolver `chunk_id` en JSON, es posible enlazar cada respuesta a un registro de la base de conocimiento para cumplimiento normativo o control de calidad.
- Generacion de datasets sinteticos de QA verificados: como el output incluye la fuente, se pueden construir pares pregunta-respuesta con evidencia para entrenar modelos mayores o evaluar retrievers.
- Evaluacion de pipelines de retrieval: sirviendo como "reader" fijo, permite medir el rendimiento del retriever (recall, precision) aislando el efecto del lector.
- Despliegue en entornos con presupuesto de computo reducido: por su tamaño (<1B) y licencia permisiva, es candidato a servidores CPU o GPUs consumer para servicios internos de QA japones.
- Extraccion de informacion estructurada de pasajes: el formato JSON estricto permite integrarlo en flujos de enriquecimiento de documentos (p.ej., rellenar campos de una ficha con la evidencia asociada).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no hay cifra oficial. Orientativamente, por tamaño de pesos (873M parametros), en bf16/fp16 serian ~1,7 GB de pesos mas activaciones/KV cache; en cuantizacion de 8 bits ~0,9 GB y en 4 bits ~0,45 GB, aunque no se confirma que el modelo soporte GGUF.
- GPU recomendadas: cualquier GPU con >= 2-4 GB VRAM en bf16; en consumer, RTX 3060/4060, RTX 4090 o superiores sobran. Tambien es viable en Apple Silicon y CPU con suficiente RAM (>= 4 GB).
- Cabe en GPU consumer: si, presumiblemente en GPUs con >= 4 GB VRAM en precision completa; en cuantizacion, incluso en GPUs con 2 GB o en CPU.
- Opciones de despliegue: no se confirman frameworks especificos. Por formato safetensors y base Qwen, las opciones habituales serian transformers, vLLM, TGI y llama.cpp/Ollama si se genera GGUF (no verificado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no aporta datos de rendimiento de este modelo ni de alternativas directamente comparables (como Qwen3.5-0.8B base u otros readers RAG japoneses). El modelo base Qwen/Qwen3.5-0.8B (Apache 2.0) es el referente inmediato, pero no se ofrecen metricas para medir la mejora.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r5 | 0,87B | no disponible | Apache 2.0 | Hugging Face (12 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Apache 2.0 | Hugging Face |
| Otros lectores RAG japoneses | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: el modelo se ha entrenado exclusivamente con articulos de Wikipedia en japones (JSQuAD, JEMHopQA), por lo que hereda los sesgos y cobertura de esa fuente; el dominio fuera de Wikipedia no esta cubierto.
- Alucinacion: es un modelo pequeno (0,87B) y su calidad en la respuesta puede degradarse si la evidencia no esta en el contexto o si el prompt no sigue el formato `answer_prompt` esperado. No se documentan metricas de fidelidad.
- Contexto e idioma: solo se declara japones; su uso en castellano u otros idiomas no esta validado. La longitud de contexto no se especifica.
- Licencia y atribucion: los pesos estan bajo Apache 2.0, pero los datos de entrenamiento son CC BY-SA 4.0. Si bien el modelo resultante no es necesariamente derivado bajo CC BY-SA, conviene revisar el cumplimiento de atribucion y share-alike en caso de redistribucion derivada.
- Caveat de produccion: el modelo espera una entrada concreta (mismo formato que el cuaderno de entrega) y devuelve JSON; cualquier integracion debe respetar ese contrato. No hay validacion oficial de la fiabilidad del campo `chunk_id` en produccion.
- Adopcion: 12 descargas y 0 likes en el Hub; no existe aun comunidad ni evaluacion independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r5
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
