# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s60

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s60 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318 y especializado en la tarea de lectura dentro de sistemas RAG (Retrieval-Augmented Generation) sobre contenido de la Wikipedia en japones. El modelo recibe una pregunta junto con un conjunto de chunks (fragmentos de documentos) y devuelve un objeto JSON con la respuesta y el identificador del chunk que la respalda.

Con 873.438.784 parametros totales, esta pensado para ser ejecutado en entornos de recursos limitados. El entrenamiento parte de un modelo previo (s3r8, un model soup de tres ajustes LoRA) y aplica aprendizaje por refuerzo con GRPO durante 60 pasos (rl6), usando una funcion de recompensa compuesta: 0,5 por coincidencia exacta de la respuesta y 0,5 por coincidencia del chunk_id de evidencia. La relevancia actual radica en su enfoque de alineacion con refuerzo sobre una tarea de recuperacion especifica, en japones, y con requisitos minimos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, ajuste LoRA integrado) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (licencia Apache 2.0), sobre el que se aplica un ajuste LoRA con integracion de pesos. El punto de partida, denomindado s3r8, es un model soup: la media ponderada por elementos (1/3 cada uno) de tres modelos previamente ajustados con LoRA (r6, r11 y r8) sobre Qwen3.5-0.8B.

Los datos de entrenamiento son de dominio japones y provienen de: JSQuAD (JGLUE) train, JEMHopQA train, JaQuAD train y auto-wiki-qa, vistos explotados con la Wikipedia en japones. Se incluyen preguntas de dos niveles construidas automaticamente a partir de los articulos: 7.048 (r6), 3.090 (r11) y una variante con documentos confusos con distractores (r8). No se usan preguntas ni chunks de evidencia del propio conjunto de evaluacion. La etapa rl6, sobre el s3r8, emplea GRPO con recompensa = 0,5 x coincidencia exacta de la respuesta + 0,5 x coincidencia del chunk_id de evidencia (LoRA), durante 60 pasos. La arquitectura de red, el numero de tokens de entrenamiento y detalles de la composicion exacta del dataset no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en japones orientada a QA extractiva sobre contexto documental.
- Salida estructurada: devuelve JSON con los campos `answer` y `chunk_id`.
- Localizacion de la evidencia (chunk) que respalda la respuesta, lo que permite trazar la respuesta hasta el pasaje del documento.
- Entrada en formato indicado como el del notebook de referencia `answer_prompt` (pregunta + chunks de contexto).
- No se documentan capacidades de vision, audio, code generation, tool calling ni agentes multi-paso; su proposito es la lectura RAG.
- Capacidades multilingues: solo se declara japones (ja).

## Casos de uso

- QA sobre Wikipedia en japones: el modelo responde preguntas extraidas de articulos y devuelve el chunk_id que justifica la respuesta, apropiado para sistemas de verificacion de fuentes.
- Componente lector de un pipeline RAG: tras recuperar los k mejores chunks (via BM25 o vectorial), el modelo aislado la respuesta extractiva y la evidencia asociada para el usuario final.
- Trazabilidad y auditoria: al emitir chunk_id junto a la respuesta, un sistema supervisor puede comprobar que el fragmento citado corresponde al documento origen antes de mostrar la respuesta.
- Extraccion de informacion de conjuntos documentales japoneses: obras sobre datasets como JSQuAD/JEMHopQA muestran la capacidad de resolver preguntas con salto de razonamiento en dos pasos.
- Sistemas conversacionales limitados a un turno: el modelo esta etiquetado como "conversational", pero su diseno de salida JSON lo hace mas adecuado a un modulo de lectura que a un asistente abierto.
- Prototipado en hardware modesto: con menos de 900 M de parametros, puede ejecutarse en GPU consumer para generar pruebas de preseleccion o anotacion de conjuntos de evaluacion en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas numericas de MMLU, HumanEval, GSM8K ni de las propias tareas JSQuAD/JEMHopQA. Solo se describe la funcion de recompensa usada durante el entrenamiento (0,5 x coincidencia exacta + 0,5 x coincidencia de chunk_id) y la existencia de un conjunto de evaluacion propio no incluido en los datos de entrenamiento, sin resultados publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no conviene da datos concretos que no consten; con 873 M de parametros y pesos en bfloat16/float32, la inferencia en fp16 rondaria ~1,8 GB de pesos mas KV cache. Debe tomarse como orientacion, no como dato publicado en la model card (no disponible).
- GPU recomendadas: no disponible en la informacion proporcionada; dado el tamano, una GPU consumer con 8 GB de VRAM deberia bastar para inferencia en fp16, pero no se aporta recomendacion oficial.
- Cabe en GPU consumer: previsiblemente si, por el numero de parametros; no se documenta en la model card (no disponible).
- Opciones de despliegue: el repo contiene safetensors; no se indican herramientas soportadas (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s60 | 873.438.784 | no disponible | no disponible | Apache 2.0 | Hugging Face (401 descargas, 0 likes) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (punto de partida) | no disponible | no disponible | no disponible | Apache 2.0 (segun base) | no disponible |
| Modelos RAG japoneses tipo lector (no identificados) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Sesgos: los datos de entrenamiento provienen de Wikipedia en japones y de datasets derivados (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa), por lo que pueden heredar los sesgos de esas fuentes.
- Alucinacion: al ser un modelo generativo, puede producir respuestas que no aparecen en el contexto recuperado; la recompensa por coincidencia de chunk_id minora el problema, pero no lo elimina.
- Idioma: solo se declara japones (ja); el rendimiento en otras lenguas no esta documentado.
- Restricciones de licencia: el modelo se distribuye con Apache 2.0, pero los datos de entrenamiento incluyen datasets con licencia CC BY-SA (JSQuAD CC BY-SA 4.0, JEMHopQA CC BY-SA 4.0, JaQuAD CC BY-SA 3.0, auto-wiki-qa CC BY-SA 4.0) y chunks derivados de Wikipedia CC BY-SA 4.0. Deben cumplirse las atribuciones correspondientes y, si se redistribuyen derivados, evaluar la compatibilidad con la licencia del modelo base.
- Caveat de produccion: es una variante muy especifica (lector RAG) y con 0 likes y 401 descargas; no se han documentado evaluaciones de robustez, seguridad ni latencia. La ausencia de datos sobre longitud de contexto limita su uso en prompts largos.
- La model card indica que el contenido de esta ficha se apoya en la del autor y en metadatos del Hub; los campos marcados como "no disponible" no deben reinterpretarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B (referenciado como base_model)
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE (CC BY-SA 4.0)
- JEMHopQA: https://github.com/aiishii/JEMHopQA (CC BY-SA 4.0)
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD (CC BY-SA 3.0)
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa (CC BY-SA 4.0)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
