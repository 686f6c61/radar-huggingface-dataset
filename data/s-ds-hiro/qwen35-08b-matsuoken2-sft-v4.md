# s-ds-hiro/qwen35-08b-matsuoken2-sft-v4

## Resumen

`qwen35-08b-matsuoken2-sft-v4` es un ajuste fino supervisado (SFT) del modelo base Qwen3.5-0.8B, desarrollado por el usuario s-ds-hiro en el marco del curso de LLM de Matsuo Lab (Universidad de Tokio) para el ano 2026. El modelo parte de la arquitectura original de Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text con aproximadamente 853 millones de parametros, y ha sido entrenado mediante LoRA sobre el modelo base y posteriormente fusionado, conservando la arquitectura original sin modificaciones estructurales.

La relevancia de este modelo es acotada: se trata de un experimento academico de ajuste fino orientado a tareas de question answering en japones con contexto de recuperacion (retrieval-augmented generation). El autor ha construido un pipeline de datos que combina varios conjuntos publicos de QA japoneses (auto-wiki-qa, JEMHopQA, JSQuAD/JGLUE y NIILC QA) con fragmentos de Wikipedia japonesa distribuidos como contexto de busqueda. El objetivo es que el modelo aprenda a responder preguntas utilizando pasajes recuperados como contexto.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, compatible con la libreria transformers, y con un tamano de repositorio de 6,8 GB. Tiene un uso muy limitado (24 descargas, 0 likes) y no cuenta con documentacion sobre idiomas soportados ni resultados de benchmarks publicados. Su interes principal es como ejemplo de pipeline de SFT con LoRA sobre un modelo pequeno y multimodal, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizaciones estandar) |
| Idiomas soportados | no disponible (los datos de entrenamiento son en japones) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B original: un transformer multimodal de tipo image-text-to-text con 852.985.920 parametros. El ajuste se realizo mediante LoRA con r=32, lora_alpha=64, dropout=0.05, learning_rate=8e-05, 2 epocas y seed=43, y posteriormente se fusiono con los pesos base, de modo que la arquitectura final es identica a la del modelo original (sin capas adicionales ni cambios de cabecera). El autor indica que la revision del modelo base utilizada fue `2fc06364715b967f1860aea9cf38778875588b17`.

Los datos de entrenamiento combinan cuatro fuentes: `cl-nagoya/auto-wiki-qa` (preguntas de un articulo y pares de dos articulos unidos mecanicamente por reglas de cadena, sin intervencion de un LLM), JEMHopQA (particion train, preguntas de tipo constructivo no si/no, excluyendo las de validacion cruzada), JSQuAD/JGLUE (particion train, excluyendo CV) y NIILC QA (particiones dev y test, excluyendo CV). Todos los ejemplos se transformaron mecanicamente a un formato de contexto de recuperacion usando fragmentos de Wikipedia japonesa del conjunto `bumbuboon/llm-course-final-2026` como contexto de busqueda. La seleccion de preguntas se realizo con procesos mecanicos (extraccion uniforme mediante k-means sobre embeddings del modelo permitido `cl-nagoya/ruri-v3-310m`, limite por articulo de respuesta correcta, deduplicacion y filtros de longitud). No se empleo un LLM para generar los datos. El autor no documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas en japones, especialmente en formato de QA con contexto de recuperacion.
- Procesamiento multimodal image-text-to-text heredado de la arquitectura Qwen3.5-0.8B (el autor no documenta el ajuste de la parte visual).
- Razonamiento multi-salto limitado: parte del entrenamiento incluye preguntas de dos articulos (JEMHopQA y pares de auto-wiki-qa), lo que sugiere cierta capacidad para combinar informacion de varias fuentes de contexto.
- Respuesta extractiva y generativa sobre pasajes de Wikipedia japonesa.
- Soporte de conversacion multi-turno segun el tag `conversational` del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas.
- Capacidades multilingues: no documentadas; el entrenamiento es exclusivamente en japones.
- Modo thinking, vision o audio: no documentados (la arquitectura base es image-text-to-text, pero el ajuste no especifica cambios en la torre visual).

## Casos de uso

- Question answering sobre Wikipedia japonesa en pipelines RAG: el modelo ha sido entrenado especificamente para responder preguntas usando pasajes recuperados como contexto, por lo que encaja en sistemas de recuperacion + generacion sobre corpus enciclopedicos en japones.
- Evaluacion academica de pipelines de SFT: sirve como referencia reproducible de un flujo completo (seleccion de datos, formato de contexto, LoRA, fusion) para cursos e investigacion sobre ajuste fino de modelos pequenos.
- Prototipado de asistentes de documentacion interna en japones: con 853 millones de parametros puede desplegarse en hardware modesto para probar flujos de QA sobre manuales o bases de conocimiento.
- Experimentos de destilacion o comparacion de estrategias de datos: al documentar el autor los hiperparametros y las fuentes de datos, permite comparar el efecto de distintas mezclas de QA japones.
- Base para ajustes posteriores en dominios verticales japoneses: al ser un modelo pequeno con licencia Apache 2.0, puede servir de punto de partida para SFT adicional en sectores como legal, sanitario o atencion al cliente en japones.
- Investigacion sobre QA multi-salto: los ejemplos de dos articulos permiten estudiar como un modelo pequeno combina informacion de multiples pasajes.
- Demostraciones educativas de modelos multimodales pequenos: la arquitectura image-text-to-text permite explorar tareas de imagen y texto en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos (853 M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,9 GB para pesos; en 4 bits, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder ejecutar el modelo en fp16 con contexto moderado; una RTX 3060, RTX 4060 o superior es suficiente. Para despliegue con mayor throughput, A100 o H100 no son necesarias dado el tamano, pero permiten servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en la mayoria de GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria nativa del repositorio), vLLM, TGI, llama.cpp u Ollama si se generan cuantizaciones GGUF (no incluidas en el repositorio).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| qwen35-08b-matsuoken2-sft-v4 | 853 M | no disponible | apache-2.0 | si (image-text-to-text) | SFT con LoRA sobre Qwen3.5-0.8B, enfocado a QA japones |
| Qwen/Qwen3.5-0.8B (base) | 853 M | no disponible | apache-2.0 | si (image-text-to-text) | Modelo base sin ajuste; capacidades generales |
| cl-nagoya/ruri-v3-310m | 310 M | no disponible | no disponible | no (embedding) | Modelo de embeddings usado en la seleccion de datos; no es generativo |
| Modelos QA japoneses pequenos (p. ej. variantes de 1B-3B) | variable | variable | variable | variable | Alternativas de la misma categoria; no se dispone de datos comparativos en la informacion proporcionada |

La comparacion cuantitativa de rendimiento con alternativas no esta disponible, ya que el autor no publica benchmarks.

## Limitaciones y advertencias

- Modelo de muy baja difusion (24 descargas, 0 likes) y sin validacion externa; no se han publicado resultados de evaluacion.
- Entrenado exclusivamente con datos en japones; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: al ser un modelo pequeno (853 M) ajustado para QA sobre contexto, puede generar respuestas incorrectas o inventar informacion cuando el contexto recuperado es insuficiente o irrelevante.
- Sesgos: los datos provienen de Wikipedia japonesa y conjuntos de QA academicos, por lo que puede heredar sesgos de esas fuentes; el autor no documenta analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de fuentes con licencia CC BY-SA 4.0 (Wikipedia japonesa, JEMHopQA, JSQuAD, NIILC QA), lo que puede imponer obligaciones de atribucion y compartir igual sobre obras derivadas; conviene revisar la compatibilidad antes de un uso comercial.
- El autor indica que no redistribuye los datasets originales, pero el modelo puede reproducir contenido de Wikipedia japonesa.
- No hay informacion sobre la longitud de contexto efectiva ni sobre el comportamiento en conversaciones largas.
- El ajuste se realizo solo sobre la parte de texto; no se documenta si la torre visual fue entrenada o congelada, por lo que las capacidades multimodales pueden ser las del modelo base sin mejoras.
- No se documentan fases de RLHF o DPO, por lo que el alineamiento y la seguridad del modelo dependen del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-ds-hiro/qwen35-08b-matsuoken2-sft-v4
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de fragmentos de Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- Modelo de embeddings ruri-v3-310m: https://huggingface.co/cl-nagoya/ruri-v3-310m
